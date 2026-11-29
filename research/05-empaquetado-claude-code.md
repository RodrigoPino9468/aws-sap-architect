# Empaquetado en Claude Code de un agente arquitecto AWS (SAP-C03)

Fecha de consulta: 2026-11-26.

> **Pendiente de verificar antes de construir:**
> - Esquema exacto de `marketplace.json` (página `plugins/marketplace-reference` no leída).
> - Si `memory` funciona en subagentes de plugin (la doc solo lista como ignorados `permissionMode`, `mcpServers` y `hooks`).
> - Si un plugin puede distribuir `permissions.deny` (lo leído sugiere que no).
> - Nombre real del campo de `tool_input` en `call_aws` del AWS MCP Server, para el hook de solo lectura.
> - Arranque de `npx`/`uvx` en Windows (si requiere `cmd /c`).
> - Páginas de Agent SDK, Managed Agents y output styles no consultadas.
> - El dato "`onFailure: block` desde v2.1.295" es muy específico: confirmar en la doc de hooks.

Fuentes leídas en esta consulta:
- https://code.claude.com/docs/en/sub-agents.md
- https://code.claude.com/docs/en/skills.md
- https://code.claude.com/docs/en/plugins/overview.md
- https://code.claude.com/docs/en/plugins/manifest-reference.md
- https://code.claude.com/docs/en/plugins/loading.md
- https://code.claude.com/docs/en/hooks.md (PreToolUse)
- https://code.claude.com/docs/en/permission-modes.md
- https://code.claude.com/docs/en/permissions.md (parcial)
- https://code.claude.com/docs/en/mcp.md
- Índice: https://code.claude.com/docs/llms.txt

Páginas no leídas: plugins/marketplace-reference, plugins/components, plugins/cli-reference, settings-reference, output styles y Agent SDK. Lo que se dice de ellas aquí es menos firme.

## 1. Subagentes (`.claude/agents/*.md`, `~/.claude/agents/`)

Fuente: https://code.claude.com/docs/en/sub-agents.md

Campos de frontmatter vigentes. Solo `name` y `description` son obligatorios. Los nombres distinguen mayúsculas y los campos desconocidos se ignoran sin error:

| Campo | Tipo | Notas |
|---|---|---|
| `name` | string | Obligatorio, hasta 256 caracteres, sin `:` ni guion inicial |
| `description` | string | Obligatorio. Es lo que usa Claude para delegar |
| `tools` | string o lista | Lista blanca |
| `disallowedTools` | string o lista | Lista negra, se aplica antes que `tools` |
| `model` | alias, ID completo o `inherit` | `sonnet`, `opus`, `haiku`, `fable`, `inherit` |
| `permissionMode` | enum | `default`, `acceptEdits`, `auto`, `dontAsk`, `bypassPermissions`, `plan`. Ignorado en subagentes de plugin |
| `maxTurns` | entero | Límite de turnos |
| `skills` | lista | Hasta 32 skills precargadas |
| `mcpServers` | lista | Ignorado en subagentes de plugin |
| `hooks` | objeto | Ignorado en subagentes de plugin |
| `memory` | `user`, `project`, `local` | Memoria persistente |
| `effort` | `low`...`max` | Esfuerzo |
| `isolation` | `worktree` | Worktree temporal |
| `color` | enum | Color en la interfaz |
| `background`, `omitClaudeMd`, `initialPrompt`, `autoCompactWindow`, `experimental` | varios | Existen según la tabla vigente |

Prioridad de alcance cuando hay colisión de nombres: managed settings, luego el flag `--agents`, luego `.claude/agents/` (proyecto), luego `~/.claude/agents/` (usuario), y por último el directorio `agents/` del plugin.

**Restringir herramientas.** Usar `tools` como lista blanca o `disallowedTools` como lista negra. Una entrada con especificador, como `Bash(git push *)`, quita la herramienta completa. Para bloquear solo algunos comandos de Bash, hay que usar `permissions.deny`.

**Restringir MCP a solo lectura.** La doc no ofrece un filtro de solo lectura por herramienta. Solo hay control por servidor: `tools: mcp__<servidor>__*`, `disallowedTools: mcp__<servidor>` o `disallowedTools: mcp__*`. Listar herramientas concretas podría funcionar con la sintaxis de reglas, pero la doc no lo documenta. Para solo lectura real hay que combinar el servidor elegido con un hook (ver sección 5).

**Memoria persistente.** `memory: user` guarda en `~/.claude/agent-memory/<nombre>/`. `memory: project` guarda en `.claude/agent-memory/<nombre>/`. Se inyectan las primeras 200 líneas o 25 KB de `MEMORY.md`. Read, Write y Edit se activan solos. La doc no dice si `memory` aplica a subagentes de plugin. Verificar.

Ejemplo:

```yaml
---
name: aws-architect-readonly
description: Arquitecto AWS experto (SAP-C03). Diseña y revisa arquitecturas con evidencia de documentación oficial. Usar para diseño, revisión o diagramas de arquitecturas AWS.
tools: Read, Grep, Glob, WebFetch, WebSearch, mcp__plugin_aws-sap-architect_aws-mcp__*
disallowedTools: Write, Edit, Bash
model: opus
memory: project
effort: high
---
Eres un arquitecto de soluciones AWS nivel SAP-C03. Antes de afirmar un límite, precio o comportamiento de un servicio, consúltalo en la documentación oficial y cita la URL. Lo que no puedas verificar, márcalo como no verificado.
```

## 2. Skills (`SKILL.md`)

Fuente: https://code.claude.com/docs/en/skills.md

Frontmatter (todos opcionales, `description` recomendada). Campos principales: `name` (por defecto el nombre de la carpeta), `description`, `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `disallowed-tools`, `model`, `effort`, `context` (`fork` para ejecutar en subagente), `agent`, `hooks`, `paths`, `shell` (`bash` o `powershell`), `metadata`, `license`, `compatibility` (hasta 500 caracteres).

Límites:
- `description` + `when_to_use` se truncan a **1.536 caracteres** en el listado. Poner primero el caso de uso.
- `SKILL.md` debe quedarse por debajo de **500 líneas**.
- Fuera de Claude Code (claude.ai, API de Skills) solo se admiten `name`, `description`, `license`, `compatibility`, `metadata` y `allowed-tools`. Otras claves dan error de validación.

Ubicaciones: `~/.claude/skills/<nombre>/SKILL.md` (usuario), `.claude/skills/<nombre>/SKILL.md` (proyecto), y dentro de plugin `skills/<nombre>/SKILL.md` (se invoca como `/<plugin>:<skill>`). Si hay colisión, gana la personal sobre la de proyecto.

Progressive disclosure: el `SKILL.md` es el índice y los detalles van en archivos que se abren bajo demanda (`reference.md`, `examples.md`, `scripts/`). Los scripts se referencian con `${CLAUDE_SKILL_DIR}`. La doc no define carpetas `references/` ni `assets/` como obligatorias; se usan carpetas propias enlazadas desde el `SKILL.md` (las skills oficiales de AWS instaladas en `~/.claude/skills` usan `references/` y `assets/`).

Ejemplo:

```yaml
---
name: aws-architecture-review
description: Revisa una arquitectura AWS existente contra Well-Architected y SAP-C03. Usar cuando el usuario pida revisar, auditar o diagnosticar una arquitectura AWS.
when_to_use: Peticiones como "revisa esta arquitectura", "qué le falta a mi VPC", "auditoría WAF".
argument-hint: "[ruta-o-cuenta]"
allowed-tools: Read Grep Glob
---
Revisa $ARGUMENTS siguiendo el corpus en ${CLAUDE_SKILL_DIR}/corpus/.

1. Lee primero el índice de servicios deprecados en corpus/deprecados.md.
2. Para cada hallazgo, cita la sección de corpus/well-architected.md y la URL oficial.
3. Marca explícitamente lo no verificado.

Detalle del formato de salida: [formato](formato.md).
```

## 3. Plugins: estructura, marketplace, instalación y portabilidad

Fuentes: https://code.claude.com/docs/en/plugins/overview.md, https://code.claude.com/docs/en/plugins/manifest-reference.md, https://code.claude.com/docs/en/plugins/loading.md

Estructura:

```text
aws-sap-architect/
├── .claude-plugin/plugin.json      # manifiesto
├── agents/aws-architect-readonly.md
├── skills/
│   ├── aws-architecture-design/SKILL.md
│   ├── aws-architecture-review/SKILL.md
│   └── aws-doc-grounding/SKILL.md
├── corpus/                         # guía SAP-C03, WA, whitepapers, deprecados
├── hooks/hooks.json
├── scripts/guard-readonly.sh       # o .ps1 con "shell": "powershell"
├── .mcp.json
└── README.md
```

Reglas de `plugin.json`:
- `name` es obligatorio, en kebab-case, y no puede empezar por `claude-`, `anthropic-`, `anthropics-` ni `cc-plugin-`.
- Las rutas de componentes empiezan por `./` y no pueden salir de la raíz del plugin (`..` da error).
- `version` fija la versión: si se pone, los usuarios no reciben cambios hasta que se modifique. Para seguir commits, omitirlo.

Ejemplo de manifiesto:

```json
{
  "name": "aws-sap-architect",
  "version": "0.1.0",
  "description": "Arquitecto AWS nivel SAP-C03: diseño, revisión y diagramas con evidencia oficial, solo lectura.",
  "userConfig": {
    "aws_profile": {
      "type": "string",
      "title": "Perfil AWS (solo lectura)",
      "description": "Nombre del perfil en ~/.aws/config de esta máquina",
      "default": "default"
    },
    "aws_region": {
      "type": "string",
      "title": "Región por defecto",
      "description": "Región para las consultas",
      "default": "us-east-1"
    }
  }
}
```

Secretos y perfiles por máquina: `userConfig` con `sensitive: true` guarda el valor en el almacén seguro del sistema. Los valores no sensibles se guardan en `pluginConfigs` de `settings.json`. Se referencian como `${user_config.aws_profile}` dentro de la configuración de MCP. Así el repo guarda solo el nombre del perfil, nunca credenciales. Las credenciales siguen en `~/.aws` de cada máquina.

`.mcp.json` del plugin (forma; sustituir URLs y paquetes reales):

```json
{
  "mcpServers": {
    "aws-mcp": {
      "type": "http",
      "url": "<URL-del-AWS-MCP-Server>"
    },
    "aws-docs-local": {
      "command": "uvx",
      "args": ["<paquete-awslabs-de-solo-lectura>"],
      "env": {
        "AWS_PROFILE": "${user_config.aws_profile}",
        "AWS_REGION": "${user_config.aws_region}"
      }
    }
  }
}
```

Las variables `${VAR}` y `${VAR:-default}` se expanden en `command`, `args`, `env`, `url` y `headers`. Las herramientas de un plugin se nombran `mcp__plugin_<plugin>_<servidor>__<herramienta>`.

Variables de ruta: `${CLAUDE_PLUGIN_ROOT}` apunta a la versión instalada (cambia al actualizar; no guardar estado ahí). `${CLAUDE_PLUGIN_DATA}` (`~/.claude/plugins/data/<id>/`) persiste entre actualizaciones. `${CLAUDE_PROJECT_DIR}` apunta a la raíz del proyecto.

Marketplace: un `.claude-plugin/marketplace.json` lista plugins y dónde obtenerlos. Puede vivir en un repo git privado o en una carpeta local. Los marketplaces locales cargan el plugin en su lugar, sin copiarlo. Los de git se copian a `~/.claude/plugins/cache/`.

Instalación en otra máquina:

```shell
claude plugin marketplace add <URL-git-privada-o-ruta-local>
claude plugin install aws-sap-architect@<nombre-del-marketplace> --scope user
```

Después, `/reload-plugins` o una sesión nueva. Claude pide los valores de `userConfig` (perfil y región) en esa máquina.

Alcances: `user` (todos los proyectos de esa máquina), `project` (se comparte por `.claude/settings.json` del repo), `local` (solo ese repo).

Portabilidad Windows / macOS / Linux:
- Usar barras `/` en las rutas de componentes. Las rutas con `\` solo cargan en Windows.
- Los hooks de shell usan bash. En Windows hace falta Git Bash, o usar `"shell": "powershell"` en el hook. Conviene un script portable (Node o Python) o duplicar el hook por SO.
- El arranque de `npx`/`uvx` en Windows puede necesitar `cmd /c` en el `command`. No verificado.
- Las dependencias Node del plugin se instalan solo con lockfile npm (`package-lock.json` o `npm-shrinkwrap.json`) o `bun.lock`, con versiones exactas. Un script Python debe instalarse con un hook al `${CLAUDE_PLUGIN_DATA}`.
- Un plugin no puede leer archivos fuera de su directorio. Todo el corpus debe estar dentro del plugin.

Validación: `claude plugin validate ./aws-sap-architect` (usar `--strict` en CI).

## 4. Agent SDK y Managed Agents (alternativa, no consultado en detalle)

El Agent SDK empaqueta el harness de Claude Code como librería que se aloja uno mismo. Managed Agents lo aloja Anthropic. Convienen para servicios, pipelines o automatización sin sesión interactiva. Para uso personal como arquitecto, Claude Code con plugin cubre el caso.

## 5. Buenas prácticas de precisión y seguridad

**Hook de bloqueo de escrituras (PreToolUse).** Fuente: https://code.claude.com/docs/en/hooks.md. El matcher es el `tool_name`; si contiene caracteres de regex se evalúa como regex JavaScript sin anclar. Para denegar: código de salida 2 (motivo a stderr), o JSON con `hookSpecificOutput.permissionDecision: "deny"` y salida 0. Salida 0 sin nada significa "sin decisión", no aprobación.

`hooks/hooks.json` (con el envoltorio `hooks` que exige el plugin):

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "^(Bash|Write|Edit|mcp__plugin_aws-sap-architect_.*__.*)$",
        "hooks": [
          {
            "type": "command",
            "command": "\"${CLAUDE_PLUGIN_ROOT}\"/scripts/guard-readonly.sh",
            "args": []
          }
        ]
      }
    ]
  }
}
```

`scripts/guard-readonly.sh` (requiere `jq`; el campo `tool_input.command` debe confirmarse con el esquema real de `call_aws`):

```bash
#!/bin/bash
tool=$(jq -r '.tool_name')
cmd=$(jq -r '.tool_input.command // empty')

# Bash, Write y Edit siempre se deniegan
if [[ "$tool" == "Bash" || "$tool" == "Write" || "$tool" == "Edit" ]]; then
  jq -n '{hookSpecificOutput:{hookEventName:"PreToolUse",permissionDecision:"deny",permissionDecisionReason:"Agente de solo lectura"}}'
  exit 0
fi

# Para MCP: solo se permite un verbo de lectura tras "aws <servicio>"
op=$(printf '%s' "$cmd" | grep -Eo 'aws[[:space:]]+[a-z0-9-]+[[:space:]]+[a-z0-9-]+' | awk '{print $3}')
if [[ -n "$op" && ! "$op" =~ ^(describe|get|list|search|lookup|head|batch-get|validate|simulate|estimate|select|query|scan)- ]]; then
  jq -n --arg op "$op" '{hookSpecificOutput:{hookEventName:"PreToolUse",permissionDecision:"deny",permissionDecisionReason:("Operacion no permitida por el agente de solo lectura: " + $op)}}'
fi
exit 0
```

Nota de diseño: el script lee `tool_input` dos veces de stdin; en la implementación real hay que leer stdin una sola vez a una variable. Es allowlist (denegar por defecto), más seguro que enumerar verbos de escritura. Es una capa más, no la única.

**Capas de defensa combinadas:**
1. Subagente con `disallowedTools: Write, Edit, Bash`.
2. `permissions.deny` en `~/.claude/settings.json` de cada máquina (no distribuible desde el plugin, a verificar). Los deny se aplican en cualquier modo, incluido `bypassPermissions`.
3. Hook de allowlist.
4. Credenciales IAM de solo lectura (la barrera más firme, fuera de Claude).

**Grounding.** Skill `aws-doc-grounding` con reglas fijas: consultar doc oficial antes de afirmar cuotas, precios, disponibilidad o comportamiento; citar URL y fecha; separar "verificado" de "según el corpus"; marcar lo no confirmado. El corpus propio lleva fecha de última revisión.

**Flujo de verificación.** Plan mode para proponer el diseño; subagente revisor de solo lectura con contexto limpio que revisa contra el corpus; recién entonces se entrega.

**Modos.** `default` pide confirmación. `plan` no edita. `dontAsk` deniega lo no pre-aprobado. `bypassPermissions` solo en contenedores aislados.

**Output styles.** Existen como componente de plugin (`outputStyles`). No leídos en detalle; útiles solo para formato de salida.

## 6. Recomendación

Un **plugin** (no una skill sola) en un repo git privado con marketplace:
- Una skill sola no puede empaquetar MCP, hooks ni subagentes.
- Un plugin se instala con un comando en cada máquina, versiona su contenido y lleva `userConfig` para datos por máquina.
- Los subagentes de plugin ignoran `mcpServers`, `hooks` y `permissionMode`: el MCP y el hook van a nivel plugin.
- El corpus queda dentro del plugin y se actualiza con `git pull` y nueva versión.

Fuera del plugin: `permissions.deny` en `~/.claude/settings.json` de cada máquina y el perfil IAM de solo lectura. Antes de dar por bueno el diseño: `claude plugin validate`, una llamada de solo lectura y una de escritura que debe ser denegada.
