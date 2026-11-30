#!/usr/bin/env python3
"""Guardia de solo lectura del plugin aws-sap-architect.

Hook PreToolUse de Claude Code. Lee por stdin el JSON del evento y decide:

- Si la llamada NO la hace un agente del plugin (campo ``agent_type``), no opina:
  termina con código 0 y sin salida, y Claude Code sigue su flujo normal de permisos.
- Si la hace un agente del plugin, solo deja pasar herramientas MCP de lectura:
  documentación de AWS, ``call_aws`` con operaciones de lectura y ``run_script``
  con scripts boto3 que solo leen. Todo lo demás se deniega con un JSON
  ``permissionDecision: "deny"`` y un motivo que el agente puede leer.

Ante cualquier duda (entrada que no se entiende, script que no se puede analizar,
excepción inesperada) la decisión es denegar: el guardia falla cerrado.

Solo usa la biblioteca estándar, para correr en cualquier máquina con Python 3.8+.
"""

import ast
import json
import re
import shlex
import sys

# Nombres de los subagentes del plugin. Claude Code envía en ``agent_type`` el
# ``name`` del frontmatter, y en algunos contextos con el prefijo ``plugin:``.
GUARDED_AGENTS = {"aws-sap-architect", "aws-sap-reviewer"}

# ---------------------------------------------------------------------------
# Herramientas MCP
# ---------------------------------------------------------------------------

# Herramientas de documentación y metadatos: no tocan ninguna cuenta.
DOC_TOOLS = {
    "aws___search_documentation",
    "aws___read_documentation",
    "aws___list_regions",
    "aws___get_regional_availability",
    "aws___retrieve_skill",
    "aws___recommend",
    "search_documentation",
    "read_documentation",
    "recommend",
    "list_regions",
    "get_regional_availability",
    "retrieve_skill",
    # Sugiere comandos sin ejecutarlos.
    "suggest_aws_commands",
    "aws___suggest_aws_commands",
    # Consulta el estado de tareas largas lanzadas con run_script.
    "aws___get_tasks",
    "get_tasks",
}

CLI_TOOLS = {"call_aws", "aws___call_aws"}
SCRIPT_TOOLS = {"run_script", "aws___run_script"}

# ---------------------------------------------------------------------------
# Reglas para comandos del AWS CLI (call_aws)
# ---------------------------------------------------------------------------

READ_PREFIXES = (
    "describe-",
    "get-",
    "list-",
    "search-",
    "lookup-",
    "batch-get-",
    "head-",
    "simulate-",
    "validate-",
    "estimate-",
)

# Operaciones de lectura cuyo nombre no empieza con un prefijo de lectura. Son las
# fuentes principales de inventario: consultas avanzadas de AWS Config y búsqueda
# de AWS Resource Explorer.
EXTRA_READ_CLI = {
    "configservice": {"select-resource-config", "select-aggregate-resource-config"},
    "resource-explorer-2": {"search"},
}

# Operaciones con prefijo de lectura que devuelven datos de negocio, secretos,
# credenciales o código. El agente analiza arquitectura, no contenido.
SENSITIVE_CLI = {
    "appconfig": {"get-configuration"},
    "appconfigdata": {"get-latest-configuration"},
    "athena": {"get-query-results"},
    "cloudtrail": {"lookup-events"},
    "codeartifact": {"get-authorization-token"},
    "codebuild": {"batch-get-projects"},
    "codecommit": {"get-file", "get-blob", "get-folder"},
    "cognito-identity": {
        "get-credentials-for-identity",
        "get-open-id-token",
        "get-open-id-token-for-developer-identity",
    },
    "connect": {"get-federation-token", "get-contact-attributes"},
    "dynamodb": {"get-item", "batch-get-item"},
    "ec2": {
        "get-password-data",
        "get-console-output",
        "get-console-screenshot",
        "describe-launch-template-versions",
    },
    "ecr": {"get-authorization-token", "get-login-password", "get-download-url-for-layer"},
    "ecr-public": {"get-authorization-token", "get-login-password"},
    "glacier": {"get-job-output"},
    "glue": {"get-connection", "get-connections"},
    "iot-data": {"get-thing-shadow", "get-retained-message"},
    "kinesis": {"get-records", "get-shard-iterator"},
    "lambda": {"get-function", "get-layer-version", "get-layer-version-by-arn"},
    "lightsail": {"get-instance-access-details"},
    "logs": {"get-log-events", "get-query-results", "get-log-record", "get-log-object"},
    "mediastore-data": {"get-object"},
    "redshift": {"get-cluster-credentials", "get-cluster-credentials-with-iam"},
    "redshift-data": {"get-statement-result", "get-statement-result-v2"},
    "redshift-serverless": {"get-credentials"},
    "s3api": {
        "get-object",
        "get-object-torrent",
        "list-objects",
        "list-objects-v2",
        "list-object-versions",
    },
    "secretsmanager": {"get-secret-value", "batch-get-secret-value", "get-random-password"},
    "sso": {"get-role-credentials"},
    "ssm": {"get-parameter", "get-parameters", "get-parameters-by-path", "get-parameter-history"},
    "sts": {"get-session-token", "get-federation-token"},
}

# Banderas que hacen que una lectura devuelva valores secretos.
SENSITIVE_FLAGS = {"--with-decryption", "--include-value", "--include-values"}

# Opciones globales del CLI que pueden ir antes del servicio o de la operación.
GLOBAL_OPTS_WITH_VALUE = {
    "--region",
    "--profile",
    "--output",
    "--query",
    "--max-items",
    "--page-size",
    "--starting-token",
    "--color",
    "--cli-read-timeout",
    "--cli-connect-timeout",
}
GLOBAL_FLAGS = {"--no-paginate", "--no-cli-pager"}

# En el comando de alto nivel ``aws s3`` solo ``ls`` es lectura de metadatos.
S3_HIGH_LEVEL_ALLOWED = {"ls"}

SHELL_OPERATOR_TOKENS = {"|", "||", "&", "&&", ";", ">", ">>", "<", "<<"}
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")

# ---------------------------------------------------------------------------
# Reglas para scripts de Python (run_script)
# ---------------------------------------------------------------------------

ALLOWED_IMPORTS = {
    "boto3",
    "botocore",
    "json",
    "datetime",
    "collections",
    "itertools",
    "re",
    "math",
    "typing",
    "time",
    "decimal",
    "statistics",
    "concurrent",
    "concurrent.futures",
}

FORBIDDEN_CALL_NAMES = {
    "exec",
    "eval",
    "compile",
    "open",
    "__import__",
    "getattr",
    "setattr",
    "delattr",
    "globals",
    "locals",
    "vars",
    "input",
    "breakpoint",
    "exit",
    "quit",
}

# Atributos de una sola palabra que crean, borran, suben, invocan o leen datos de
# negocio. Se rechazan aunque solo se referencien sin llamarlos (por ejemplo, al
# pasarlos como argumento a ``executor.submit``).
FORBIDDEN_PLAIN_ATTRS = {
    "resource",
    "copy",
    "delete",
    "put",
    "upload",
    "download",
    "invoke",
    "send",
    "publish",
    "register",
    "events",
    "system",
    "popen",
    "remove",
    "unlink",
    "rmdir",
    "write",
    "writelines",
    "dump",
    "query",
    "scan",
    "select",
    "decrypt",
    "encrypt",
    "sign",
    "verify",
    "subscribe",
    "unsubscribe",
    "converse",
    "retrieve",
    "tag",
    "untag",
}

# Métodos de una sola palabra que un script puede llamar. Cualquier otra llamada
# ``objeto.metodo()`` de una palabra se rechaza, porque podría ser una operación de
# AWS sin guion bajo (``query``, ``scan``, ``decrypt``...).
SAFE_PLAIN_METHODS = {
    # boto3 / botocore
    "client", "Session", "Config", "paginate", "search",
    # dict, list, set, tuple
    "get", "items", "keys", "values", "update", "pop", "setdefault", "append",
    "extend", "insert", "sort", "reverse", "count", "index", "add", "discard",
    "union", "intersection", "difference", "issubset", "issuperset", "clear",
    # str
    "join", "split", "rsplit", "splitlines", "strip", "lstrip", "rstrip", "lower",
    "upper", "title", "casefold", "format", "replace", "startswith", "endswith",
    "encode", "decode", "zfill", "ljust", "rjust", "center", "partition",
    "rpartition", "isdigit", "isalpha", "isalnum", "isnumeric", "find", "rfind",
    # datetime / time
    "now", "utcnow", "today", "fromisoformat", "isoformat", "strftime", "strptime",
    "timestamp", "astimezone", "date", "timedelta", "datetime", "sleep", "time",
    "monotonic",
    # json / re
    "dumps", "loads", "match", "fullmatch", "findall", "finditer", "sub",
    "group", "groups", "groupdict", "compile",
    # collections / itertools / math / statistics / decimal
    "Counter", "defaultdict", "OrderedDict", "deque", "namedtuple", "popleft",
    "appendleft", "elements", "chain", "product", "permutations", "combinations",
    "groupby", "islice", "ceil", "floor", "sqrt", "log", "mean", "median",
    "Decimal", "quantize",
    # concurrent.futures
    "ThreadPoolExecutor", "submit", "map", "result", "done", "shutdown", "wait",
}

# Atributos con guion bajo que no son operaciones de AWS.
SAFE_SNAKE_ATTRS = {
    "get_paginator",
    "can_paginate",
    "get_available_regions",
    "get_available_services",
    "get_available_partitions",
    "build_full_result",
    "region_name",
    "as_completed",
    "total_seconds",
    "from_iterable",
    "most_common",
    "max_workers",
    "default_factory",
    "perf_counter",
    "zip_longest",
}

# Operaciones de lectura que boto3 expone en snake_case pero que no se permiten:
# ``get_waiter`` espera cambios de estado y ``describe_instance_attribute`` puede
# devolver el user data de EC2, que en un script no se puede filtrar por atributo.
FORBIDDEN_SNAKE_ATTRS = {"get_waiter", "describe_instance_attribute"}

SNAKE_RE = re.compile(r"^[a-z][a-z0-9]*(_[a-z0-9]+)+$")
READ_PREFIXES_SNAKE = tuple(p.replace("-", "_") for p in READ_PREFIXES)
SENSITIVE_SNAKE = {
    op.replace("-", "_") for ops in SENSITIVE_CLI.values() for op in ops
}
EXTRA_READ_SNAKE = {
    op.replace("-", "_") for ops in EXTRA_READ_CLI.values() for op in ops
}


class Denied(Exception):
    """La llamada no cumple el contrato de solo lectura."""


# ---------------------------------------------------------------------------
# Comandos del CLI
# ---------------------------------------------------------------------------


def _skip_options(tokens, i):
    """Avanza sobre opciones globales desde ``i`` y devuelve el siguiente índice."""
    while i < len(tokens) and tokens[i].startswith("--"):
        opt = tokens[i]
        name = opt.split("=", 1)[0]
        if name in GLOBAL_FLAGS:
            i += 1
        elif name in GLOBAL_OPTS_WITH_VALUE:
            i += 1 if "=" in opt else 2
        else:
            raise Denied(f"opción global no reconocida antes de la operación: {opt}")
    return i


def _has_positional_args(tokens, start):
    """Indica si hay argumentos posicionales desde ``start``, saltando opciones y sus valores."""
    i = start
    while i < len(tokens):
        tok = tokens[i]
        if tok.startswith("--"):
            name = tok.split("=", 1)[0]
            i += 2 if (name in GLOBAL_OPTS_WITH_VALUE and "=" not in tok) else 1
            continue
        return True
    return False


def check_cli_command(command):
    """Valida un comando ``aws <servicio> <operación> ...`` de solo lectura."""
    if not isinstance(command, str) or not command.strip():
        raise Denied("comando vacío o con un tipo inesperado")
    try:
        tokens = shlex.split(command, posix=True)
    except ValueError as exc:
        raise Denied(f"no se pudo interpretar el comando ({exc})")

    if not tokens or tokens[0] != "aws":
        raise Denied("el comando debe empezar con 'aws'")
    if any(tok in SHELL_OPERATOR_TOKENS for tok in tokens):
        raise Denied("el comando contiene operadores de shell")

    i = _skip_options(tokens, 1)
    if i >= len(tokens):
        raise Denied("falta el servicio")
    service = tokens[i]
    i = _skip_options(tokens, i + 1)
    if i >= len(tokens):
        raise Denied("falta la operación")
    operation = tokens[i]

    if not NAME_RE.match(service) or not NAME_RE.match(operation):
        raise Denied(f"servicio u operación con un formato inesperado: {service} {operation}")

    flags = {tok.split("=", 1)[0] for tok in tokens if tok.startswith("--")}
    hit = flags & SENSITIVE_FLAGS
    if hit:
        raise Denied(f"la bandera {sorted(hit)[0]} devuelve valores secretos")

    if service == "s3":
        if operation not in S3_HIGH_LEVEL_ALLOWED:
            raise Denied(f"'aws s3 {operation}' no es de solo lectura de metadatos; solo se permite 'aws s3 ls'")
        if _has_positional_args(tokens, i + 1):
            raise Denied("'aws s3 ls' con un bucket o prefijo lista claves de objetos (datos); solo se permite sin argumentos")
        return

    if (
        service == "ec2"
        and operation == "describe-instance-attribute"
        and any("userdata" in tok.lower() for tok in tokens)
    ):
        raise Denied("el user data de EC2 puede contener secretos")

    if operation in SENSITIVE_CLI.get(service, ()):
        raise Denied(f"'{service} {operation}' lee datos de negocio, secretos, credenciales o código")

    if operation in EXTRA_READ_CLI.get(service, ()):
        return

    if not operation.startswith(READ_PREFIXES):
        raise Denied(f"'{service} {operation}' no es una operación de lectura")


def collect_cli_commands(tool_input):
    """Extrae los comandos de la entrada de call_aws (string o lista)."""
    commands = []

    def walk(value):
        if isinstance(value, str):
            if value.strip().startswith("aws "):
                commands.append(value)
        elif isinstance(value, list):
            for item in value:
                walk(item)
        elif isinstance(value, dict):
            for item in value.values():
                walk(item)

    walk(tool_input)
    return commands


def check_cli_tool(tool_input):
    commands = collect_cli_commands(tool_input)
    if not commands:
        raise Denied("no se encontró ningún comando 'aws ...' que verificar")
    for command in commands:
        try:
            check_cli_command(command)
        except Denied as exc:
            raise Denied(f"{exc} — comando: {command}")


# ---------------------------------------------------------------------------
# Scripts de Python
# ---------------------------------------------------------------------------


def _check_snake_attr(attr):
    """Valida un atributo con forma de operación de boto3 (palabras_con_guion_bajo)."""
    if attr in FORBIDDEN_SNAKE_ATTRS:
        raise Denied(f"'{attr}' no está permitido")
    if attr in SAFE_SNAKE_ATTRS or attr in EXTRA_READ_SNAKE:
        return
    if attr in SENSITIVE_SNAKE:
        raise Denied(f"'{attr}' lee datos de negocio, secretos, credenciales o código")
    if not attr.startswith(READ_PREFIXES_SNAKE):
        raise Denied(f"'{attr}' no es una operación de lectura")


class _ScriptChecker(ast.NodeVisitor):
    def visit_Import(self, node):
        for alias in node.names:
            if alias.name not in ALLOWED_IMPORTS:
                raise Denied(f"import no permitido: {alias.name}")
        self.generic_visit(node)

    def visit_ImportFrom(self, node):
        module = node.module or ""
        if node.level or module not in ALLOWED_IMPORTS:
            raise Denied(f"import no permitido: from {module}")
        for alias in node.names:
            if alias.name.startswith("_"):
                raise Denied(f"import de un nombre privado: {alias.name}")
        self.generic_visit(node)

    def visit_Name(self, node):
        if node.id in FORBIDDEN_CALL_NAMES:
            raise Denied(f"uso de '{node.id}' no permitido")
        if node.id.startswith("__"):
            raise Denied(f"uso de un nombre interno: {node.id}")
        self.generic_visit(node)

    def visit_Attribute(self, node):
        attr = node.attr
        if attr.startswith("_"):
            raise Denied(f"acceso a un atributo privado: {attr}")
        if attr in FORBIDDEN_PLAIN_ATTRS:
            raise Denied(f"'{attr}' no está permitido")
        if SNAKE_RE.match(attr):
            _check_snake_attr(attr)
        self.generic_visit(node)

    def visit_Call(self, node):
        func = node.func
        if isinstance(func, ast.Attribute):
            attr = func.attr
            if not attr.startswith("_") and not SNAKE_RE.match(attr) and attr not in SAFE_PLAIN_METHODS:
                raise Denied(
                    f"llamada a '.{attr}()' no permitida en scripts de solo lectura; "
                    "usa operaciones boto3 de lectura (describe_*/get_*/list_*) y métodos básicos de Python"
                )
            if attr == "get_paginator":
                if not node.args or not (
                    isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str)
                ):
                    raise Denied("get_paginator debe recibir el nombre de la operación como texto literal")
                _check_snake_attr(node.args[0].value)
        self.generic_visit(node)


def check_script(source):
    try:
        tree = ast.parse(source)
    except SyntaxError as exc:
        raise Denied(f"el script no es Python válido ({exc.msg}, línea {exc.lineno})")
    _ScriptChecker().visit(tree)


def collect_scripts(tool_input):
    """Devuelve los textos de la entrada que son código Python con al menos una llamada."""
    scripts = []
    unparseable_code = []

    def walk(value):
        if isinstance(value, str):
            try:
                tree = ast.parse(value)
            except SyntaxError:
                if "boto3" in value or "import " in value:
                    unparseable_code.append(value)
                return
            if any(isinstance(n, (ast.Call, ast.Import, ast.ImportFrom)) for n in ast.walk(tree)):
                scripts.append(value)
        elif isinstance(value, list):
            for item in value:
                walk(item)
        elif isinstance(value, dict):
            for item in value.values():
                walk(item)

    walk(tool_input)
    if unparseable_code:
        raise Denied("el script no es Python válido y no se puede verificar")
    return scripts


def check_script_tool(tool_input):
    scripts = collect_scripts(tool_input)
    if not scripts:
        raise Denied("no se encontró ningún script que verificar")
    for script in scripts:
        check_script(script)


# ---------------------------------------------------------------------------
# Decisión
# ---------------------------------------------------------------------------


def is_guarded_agent(agent_type):
    if not isinstance(agent_type, str) or not agent_type:
        return False
    return agent_type.split(":")[-1] in GUARDED_AGENTS


def split_mcp_name(tool_name):
    """``mcp__<servidor>__<herramienta>`` → (servidor, herramienta)."""
    if not tool_name.startswith("mcp__"):
        return None, None
    rest = tool_name[len("mcp__"):]
    if "__" not in rest:
        return rest, ""
    server, tool = rest.split("__", 1)
    return server, tool


def evaluate(event):
    """Devuelve ``None`` si no hay objeción, o el motivo de la denegación."""
    if not is_guarded_agent(event.get("agent_type")):
        return None

    tool_name = event.get("tool_name") or ""
    tool_input = event.get("tool_input") or {}

    if tool_name in ("Bash", "PowerShell"):
        return "el agente no ejecuta comandos de shell; usa las herramientas MCP de lectura"

    server, tool = split_mcp_name(tool_name)
    if server is None:
        return None

    try:
        if tool in DOC_TOOLS:
            return None
        if tool in CLI_TOOLS:
            check_cli_tool(tool_input)
            return None
        if tool in SCRIPT_TOOLS:
            check_script_tool(tool_input)
            return None
    except Denied as exc:
        return str(exc)

    return (
        f"la herramienta '{tool_name}' está fuera del alcance de solo lectura del agente "
        "(solo documentación de AWS, call_aws de lectura y run_script de lectura)"
    )


def deny(reason):
    message = (
        "Bloqueado por el guardia de solo lectura de aws-sap-architect: "
        f"{reason}. El agente nunca crea, modifica ni borra nada en AWS ni lee datos "
        "de negocio o secretos. Usa una operación de lectura (describe/get/list) o "
        "entrega el cambio como propuesta para que lo ejecute una persona."
    )
    json.dump(
        {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": message,
            }
        },
        sys.stdout,
        # ASCII con escapes \uXXXX: el JSON llega intacto aunque la consola o el
        # pipe usen otra codificación (cp1252 en Windows).
        ensure_ascii=True,
    )


def main():
    try:
        event = json.loads(sys.stdin.read())
    except Exception:
        deny("no se pudo leer la entrada del hook")
        return 0
    try:
        reason = evaluate(event)
    except Exception as exc:  # falla cerrado ante errores inesperados
        reason = f"error interno del guardia ({type(exc).__name__})"
    if reason:
        deny(reason)
    return 0


if __name__ == "__main__":
    sys.exit(main())
