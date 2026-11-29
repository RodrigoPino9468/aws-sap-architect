# Herramientas MCP, skills y validación para un agente arquitecto AWS (SAP-C03)

Fecha de consulta: 2026-11-26. No se instaló nada ni se tocó configuración, y no se llamó a ninguna cuenta AWS.

**Etiquetas:**
- **[oficial AWS]**: aws.amazon.com, docs.aws.amazon.com, github.com/aws, github.com/awslabs, o PyPI publicado por AWS.
- **[terceros]**: cualquier otra fuente.
- **[no verificado]**: no se pudo confirmar en una fuente primaria.
- **[inferencia]**: deducción mía a partir de lo anterior.

Las secciones 3 y 5 se armaron con dos subagentes de investigación web. Revisé sus fuentes clave, pero no todas las cifras.

---

## Resumen ejecutivo

1. **El AWS MCP Server ya está en GA** (2026-05-06) y es la pieza central del *Agent Toolkit for AWS*.
   - Reemplaza al `awslabs.aws-api-mcp-server` y al AWS Knowledge MCP Server.
   - No tiene costo adicional.
   - Expone docs, skills, disponibilidad regional y acceso a cualquier API: `aws___run_script` en sandbox, y quizás `aws___call_aws` (ver 1.2).
2. **Instalación del proxy:** fijar versión y usar el paquete `mcp-proxy-for-aws-cli`. `@latest` resuelve hoy a la 2.0.0, que trae un cambio incompatible. El proxy necesita credenciales al arrancar: sin perfil por defecto ni `--profile`, falla con "Connection closed".
3. **Para muchas cuentas de clientes distintos**, lo correcto es SigV4 con el proxy y perfiles explícitos (`--profile`). OAuth ata la sesión a una sola cuenta.
4. **Solo lectura:** no usar el flag `--read-only` del proxy. Oculta `aws___run_script`, y el agente queda **ciego**: solo puede leer docs. El solo lectura debe venir de **IAM**: un rol o permission set de lectura, más condition keys `aws:ViaAWSMCPService`.
5. **Ninguna política administrada sirve tal cual.**
   - `ReadOnlyAccess` lee datos: S3, DynamoDB, SSM, logs, código de Lambda. Además **recibe mensajes de SQS**, lo que altera las colas.
   - `ViewOnlyAccess` no alcanza para una revisión de arquitectura: no lee documentos de políticas IAM ni plantillas.
   - `SecurityAudit` es la mejor base, pero expone variables de entorno de Lambda y plantillas CFN.
   - Recomendación: `SecurityAudit` + `ViewOnlyAccess` + un pequeño allow de costos, más un **Deny explícito del plano de datos**.
6. **Catálogo awslabs/mcp:** se consolidó.
   - Los servidores de diagramas, CFN, CDK, Terraform (awslabs), core y cost-explorer se **borraron y sus versiones en PyPI están yanked**.
   - IAM y CCAPI están deprecados.
   - Siguen activos y sirven: pricing, billing-cost-management, aws-iac, well-architected-security, network, cloudwatch y documentation.
7. **Skills:** las `aws-*` instaladas vienen del Agent Toolkit for AWS (repo `aws/agent-toolkit-for-aws`, Apache-2.0). Se instalaron con `aws configure agent-toolkit` [inferencia].
   - No hay una skill genérica de "solutions architect".
   - Lo más cercano: `aws-well-architected-review`, el plugin `aws-startup-advisor`, el plugin `deploy-on-aws` (awslabs) y las *resilience-skills*.

---

## 0. Notas generales de instalación

| Hecho | Fuente | Etiqueta |
|---|---|---|
| El instalador de uv para Windows deja `uv.exe`, `uvx.exe` y `uvw.exe` en `$HOME\.local\bin`. `uvx` es un alias de `uv tool run`: si falta `uvx`, `uv tool run` funciona igual | https://docs.astral.sh/uv/getting-started/installation/ · https://docs.astral.sh/uv/guides/tools/ | [terceros] |
| AWS CLI mínimo: 2.32.0 para `aws login` y 2.35.0 para `aws configure agent-toolkit` | https://docs.aws.amazon.com/agent-toolkit/latest/userguide/aws-cli.md | [oficial AWS] |
| El wizard `aws configure agent-toolkit` *"configures the MCP Proxy for AWS to sign requests with your default AWS credentials"*. Sin perfil por defecto (ni `--profile`), el proxy falla con `No AWS credentials available ... JSON-RPC error: -32603` | https://docs.aws.amazon.com/agent-toolkit/latest/userguide/getting-started-aws-mcp-server.md | [oficial AWS] |
| `mcp-proxy-for-aws@latest` resuelve hoy a **2.0.0** (2026-11-18), con cambio incompatible: *"feat!: migrate to fastmcp 4 and the MCP Python SDK v2"* | https://github.com/aws/mcp-proxy-for-aws/releases | [oficial AWS] |
| El paquete sin sufijo es la *distribución de librería*, con dependencias laxas. Para CLI y uvx, AWS recomienda `mcp-proxy-for-aws-cli`, que fija todo el árbol de dependencias | https://pypi.org/project/mcp-proxy-for-aws-cli/ | [oficial AWS] |

---

## 1. AWS MCP Server administrado

### 1.1 Qué es, estado, costo y regiones

- **Qué es:** un servidor MCP remoto y administrado por AWS. Agentes como Claude Code, Kiro, Codex o Cursor lo usan para leer documentación y skills sin credenciales, y para ejecutar APIs con IAM, con métricas en CloudWatch y auditoría en CloudTrail [oficial AWS]: https://docs.aws.amazon.com/agent-toolkit/latest/userguide/mcp-server.md
- **Fechas:**
  - Preview anunciada en noviembre de 2025 (re:Invent): https://aws.amazon.com/about-aws/whats-new/2025/11/aws-mcp-server [oficial AWS]
  - **GA el 2026-05-06**, como "core component of the Agent Toolkit for AWS": https://aws.amazon.com/about-aws/whats-new/2026/05/aws-mcp-server/ [oficial AWS]
- **Costo:** *"No additional charge. You pay only for the AWS resources your agents use"* [oficial AWS] (mismo enlace del GA).
- **Regiones:**
  - En el GA y en el anuncio del CLI (2026-06-05) eran solo us-east-1 y eu-central-1.
  - **Hoy la guía lista 8 endpoints**, con el formato `https://aws-mcp.<región>.api.aws/mcp`: us-east-1, us-west-2, ap-southeast-1, ap-southeast-2, ap-northeast-1, eu-central-1, eu-west-1 y eu-west-2 [oficial AWS]: https://docs.aws.amazon.com/agent-toolkit/latest/userguide/getting-started-aws-mcp-server.md
  - No encontré la fecha de esa expansión [no verificado].
  - La región del endpoint no es la región de operación. Esa se fija con `--metadata AWS_REGION=<r>`; si se omite, se usa us-east-1 [oficial AWS] (mismo enlace).
- **Cambios desde la preview:** se agregaron una herramienta única para cualquier API, la ejecución en sandbox, el formato *skills* (reemplaza a los "Agent SOPs") y el descubrimiento sin credenciales [oficial AWS] (anuncio GA).

### 1.2 Herramientas

Fuente: https://docs.aws.amazon.com/agent-toolkit/latest/userguide/understanding-mcp-server-tools.md [oficial AWS], leída hoy en inglés y en francés con el mismo contenido.

| Herramienta | Grupo | Qué hace | ¿Credenciales? |
|---|---|---|---|
| `aws___search_documentation` | Knowledge | Busca en toda la doc de AWS (API reference, best practices, guías) **y en las skills**, con filtro por tema | No |
| `aws___read_documentation` | Knowledge | Convierte una página de doc a markdown | No |
| `aws___retrieve_skill` | Knowledge | Carga una skill completa con sus referencias | No |
| `aws___list_regions` | Knowledge | Lista de regiones | No |
| `aws___get_regional_availability` | Knowledge | Disponibilidad regional de servicios, features, **APIs del SDK y recursos de CloudFormation** | No |
| `aws___run_script` | API | Python en sandbox con acceso a APIs de AWS. Sirve para listar, llamar en paralelo, encadenar pasos y cruzar servicios | Sí |
| `aws___get_presigned_url` | API | URL prefirmada de S3, para subidas o para comandos que piden archivo local | Sí |
| `aws___get_tasks` | API | Consulta tareas largas lanzadas con `run_script` | Sí |

**Discrepancia sobre `aws___call_aws`:**
- La MIGRATION.md mapea `call_aws` a **`aws___call_aws` y `aws___run_script`** (*"same API coverage"*) [oficial AWS]: https://github.com/awslabs/mcp/blob/main/src/aws-api-mcp-server/MIGRATION.md
- El conector "AWS MCP" del directorio de Claude (publicado por AWS, *Anthropic verified*, agregado en agosto de 2026) lista 9 herramientas, con `aws___call_aws` incluida [terceros]: https://claude.com/marketplace/connectors/aws-mcp
- La página vigente de AWS lista 8 y **no menciona `aws___call_aws`**.
- `suggest_aws_commands` y `get_execution_plan` no tienen equivalente.
- **Conclusión:** el agente no debe asumir nombres fijos. Que descubra las herramientas con `tools/list`, y que cualquier hook contemple tanto `aws___call_aws` (comando CLI) como `aws___run_script` (código Python) [inferencia].

**Implicancia para hooks de solo lectura** (relacionada con el pendiente de `05-empaquetado-claude-code.md`):
- `aws___run_script` recibe código Python, no un comando CLI.
- Un hook `PreToolUse` que filtre por verbo (`describe`, `list`, `get`) no es confiable sobre ese input.
- El control real tiene que ser IAM [inferencia].

### 1.3 Autenticación

Fuentes [oficial AWS]: https://docs.aws.amazon.com/agent-toolkit/latest/userguide/getting-started-aws-mcp-server.md · https://docs.aws.amazon.com/agent-toolkit/latest/userguide/oauth-authentication.md

| | **OAuth 2.1 ("simple")** | **SigV4 vía MCP Proxy for AWS ("advanced")** |
|---|---|---|
| Proceso local | Ninguno: transporte HTTP directo | `uvx`/`uv` + Python 3.11–3.14 |
| Claude Code | `claude mcp add aws-mcp https://aws-mcp.us-east-1.api.aws/mcp --transport http` | `claude mcp add-json aws-mcp '{"type":"stdio","command":"uvx","args":["mcp-proxy-for-aws-cli@latest","https://aws-mcp.us-east-1.api.aws/mcp","--metadata","AWS_REGION=us-west-2"],"env":{}}'` |
| Identidades | Usuario IAM, root, IAM Identity Center o IdP federado (flujo authorization code + PKCE). Para headless, flujo client credentials: `aws signin create-oauth2-token-with-iam --grant-type client_credentials --resource aws-mcp.amazonaws.com` | Cadena local de credenciales: `aws login` (rota cada 15 min, sesiones de hasta 12 h), `aws sso login --profile X`, access keys, assume-role |
| Permiso extra | `signin:AuthorizeOAuth2Access` y `signin:CreateOAuth2Token` sobre `arn:aws:signin:*:*:service-principal/aws-mcp.amazonaws.com`. Política administrada **`AWSMCPSignInOAuthAccessPolicy`** (nueva el 2026-07-08) | Ninguno además de los permisos de cada servicio |
| Tokens | Access token de 1 h. Refresh de un solo uso, hasta 12 h. Se revoca al cambiar la política IAM | Credenciales STS del perfil |
| Multi-cuenta | **No**: *"Multi-profile switching for cross-account workflows is not supported with OAuth"* | **Sí**: parámetro `aws_profile` por llamada |
| Modo read-only del proxy | No | Sí (`--read-only`), con la salvedad de 1.5 |
| Gobierno | Condition keys `signin:OAuthClientId`, `signin:OAuthRedirectUri`, `signin:OAuthGrantType` y `signin:OAuthClientAuthentication`. Eventos en CloudTrail. Las llamadas llevan `aws:SignInSessionArn` | Condition keys `aws:ViaAWSMCPService` y `aws:CalledViaAWSMCP` (vale para ambos modos) |

**Para este usuario:** SigV4. La guía lo recomienda explícitamente cuando *"your agent need[s] access across multiple AWS accounts in the same session"*. OAuth además obliga a adjuntar `AWSMCPSignInOAuthAccessPolicy` en cada cuenta de cliente, lo que es un cambio en la cuenta.

### 1.4 Permisos IAM

- **No hay acciones `aws-mcp:*` que conceder.**
  - Las acciones antiguas `aws-mcp:InvokeMcp`, `aws-mcp:CallReadOnlyTool` y `aws-mcp:CallReadWriteTool` *"no longer have any effect"*.
  - Lo que importa son los permisos del servicio de destino: el servidor usa las credenciales del llamador mediante *forward access sessions* [oficial AWS]: https://docs.aws.amazon.com/de_de/agent-toolkit/latest/userguide/security_iam_troubleshoot.md (la versión en inglés está en el mismo path sin `de_de`).
- **Condition keys globales** [oficial AWS]: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html
  - `aws:ViaAWSMCPService` (Bool): `true` cuando un servicio MCP de AWS reenvía la petición en nombre del principal.
  - `aws:CalledViaAWSMCP` (String, de un solo valor): el service principal del MCP que llamó, por ejemplo `aws-mcp.amazonaws.com`.
  - `aws:IsMcpServiceAction` (Bool): `true` solo cuando se autoriza una acción *del propio servicio MCP*, no lo que ese MCP hace sobre otros servicios.
- **Política de job function `AWSMcpServiceActionsFullAccess`:** permite llamar cualquier acción de servicio MCP, sin dar permisos sobre los servicios de destino [oficial AWS]: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_job-functions.html. Aplica a los MCP administrados con acciones propias, como el EKS/ECS MCP gestionado [inferencia].
- **Patrón de defensa en profundidad** (doc de troubleshooting): denegar todo cuando la llamada viene del MCP, o solo las acciones sensibles.

```json
{ "Effect": "Deny", "Action": "*", "Resource": "*",
  "Condition": { "Bool": { "aws:ViaAWSMCPService": "true" } } }
```

  Para un agente de solo lectura conviene la variante acotada: un Deny de escritura y de plano de datos con esa condición. Ver la sección 6.
- **Auditoría:** CloudTrail registra cada llamada bajo el principal real, más los eventos OAuth (`AuthorizeOAuth2Access`, `CreateOAuth2Token`) [oficial AWS] (página OAuth).
- **Advertencia de terceros:** `aws:ViaAWSMCPService` **no se propaga** si el agente invoca una Lambda que luego actúa. Por eso conviene denegar `lambda:InvokeFunction` aparte [terceros]: https://builder.aws.com/content/3KD10sCcPIL5yqCidGQUAGuu7Ri/read-only-ai-agents-on-aws-two-guardrails-failed-in-2026-and-iam-held (post de un AWS Community Builder, 2026-10-04).

### 1.5 El modo `--read-only` del proxy

- **Doc del proxy** [oficial AWS]: `--read-only` = *"Disable tools which may require write permissions (tools which DO NOT require write permissions are annotated with readOnlyHint=true)"* (https://pypi.org/project/mcp-proxy-for-aws/).
- **Cambio en v1.6.4** (2026-07-20) [oficial AWS]: *"Enforces read-only mode on tools/call requests (#350)"*. Antes solo ocultaba las herramientas de la lista, y se podían invocar igual por nombre: https://github.com/aws/mcp-proxy-for-aws/releases
- **Efecto práctico** [terceros, consistente con lo anterior]: con `--read-only` desaparecen `aws___run_script` y `aws___get_presigned_url`, y quedan solo las herramientas de documentación. En palabras del post: *"Read-only mode does not give you an agent that only reads your account. It gives you one that cannot see it"* (enlace de 1.4).
- **Conclusión para el agente:** inspeccionar cuentas sin poder modificarlas = **sin** `--read-only` y **con** un perfil IAM de solo lectura (sección 6) [inferencia].

### 1.6 MCP Proxy for AWS: versiones y opciones

Fuentes [oficial AWS]: https://pypi.org/project/mcp-proxy-for-aws/ · https://pypi.org/project/mcp-proxy-for-aws-cli/ · https://github.com/aws/mcp-proxy-for-aws · releases.

- **Paquetes:**
  - `mcp-proxy-for-aws` es la librería, con dependencias laxas.
  - `mcp-proxy-for-aws-cli` es la distribución para uvx y clientes MCP: un wrapper que fija con `==` todo el árbol de dependencias. Existe desde v1.6.5 (2026-09-01).
  - Ambos van por la **2.0.0 (2026-11-18)** y piden Python >=3.11,<3.15.
- **Historial reciente:**

  | Versión | Fecha | Cambio |
  |---|---|---|
  | 1.6.0 | 2026-05-29 | Perfil por llamada. **Arregla un cuelgue de `credential_process` en Windows en modo stdio** (#293) |
  | 1.6.3 | 2026-06-26 | Versión que fijan la MIGRATION.md y la página del Toolkit |
  | 1.6.4 | 2026-07-20 | Read-only aplicado también a `tools/call` |
  | 1.6.5 | 2026-09-01 | Distribución `-cli` y muestra errores de credenciales al iniciar |
  | 1.7.0 | 2026-09-15 | Opción `--header` |
  | 1.8.0 | 2026-11-03 | — |
  | 2.0.0 | 2026-11-18 | **Breaking**: fastmcp 4 y MCP SDK v2 |

- **Opciones:**
  - `--profile` (uno o varios; el primero es el default)
  - `--region`
  - `--metadata k=v`
  - `--read-only`
  - `--skip-auth`: firma solo si hay credenciales; sin credenciales funcionan docs y skills.
  - `--retries` (0)
  - `--timeout` 180 s, `--connect-timeout` 60 s, `--read-timeout` 120 s, `--write-timeout` 180 s
  - `--tool-timeout` 300 s
  - `--header`, `--log-level`, `--disable-telemetry`
- **Variable `AWS_MCP_PROXY_PROFILES`:** tiene prioridad sobre `--profile` y sobre `AWS_PROFILE`.
- **Docker:** `public.ecr.aws/mcp-proxy-for-aws/mcp-proxy-for-aws`.
- **Recomendación:** fijar la versión, nunca `@latest`. La guía de AWS todavía cita 1.6.3 como "latest" y la 2.0.0 tiene 8 días. Fijar 1.8.0 o 2.0.0 recién después de probarla [inferencia].

### 1.7 Configuración sugerida en Claude Code (no aplicada)

Con `uv tool run` (equivale a `uvx`) y un servidor por cuenta o cliente, para que cada uno quede aislado:

```json
"aws-<cliente>": {
  "type": "stdio",
  "command": "uv",
  "args": [
    "tool", "run", "mcp-proxy-for-aws-cli@<versión-fijada>",
    "https://aws-mcp.us-east-1.api.aws/mcp",
    "--profile", "<perfil-ro-del-cliente>",
    "--metadata", "AWS_REGION=<región-del-cliente>"
  ],
  "env": {}
}
```

- Con varios perfiles del mismo cliente: `--profile <ro-default> <otro-ro> ...`. El proxy agrega `aws_profile` al esquema de `run_script`, `get_presigned_url` y `get_tasks`, y rechaza perfiles fuera de la lista.
- Para el ejecutable del paquete `-cli`, la doc usa `mcp-proxy-for-aws-cli <url> --profile ...` [oficial AWS]: https://docs.aws.amazon.com/agent-toolkit/latest/userguide/multi-account-access.md
- La forma exacta con `uv tool run` no está probada [no verificado].
- Claude Code espera 30 s para conectar (log: `Starting connection with timeout of 30000ms`). La primera descarga del proxy puede tardar más (*"this might take a few minutes on the first connection"* [oficial AWS]). Conviene precalentar la caché de uv o subir el timeout (variable `MCP_TIMEOUT` de Claude Code) [no verificado en esta consulta].
- Los perfiles SSO necesitan `aws sso login --profile …` vigente antes de abrir Claude Code. El proxy relee credenciales del disco en cada petición (desde 1.6.0), pero **los perfiles nuevos solo se leen al arrancar** [oficial AWS] (multi-account-access).

### 1.8 Multi-cuenta: comportamiento oficial

Fuente [oficial AWS]: https://docs.aws.amazon.com/agent-toolkit/latest/userguide/multi-account-access.md

- **Allowlist explícita:** el agente no ve otros perfiles de `~/.aws/config`. Cada llamada lleva su identidad, sin estado compartido.
- **Requisitos:** proxy >= 1.6.0, SigV4 y más de un perfil pasado al proxy.
- **Recomendación de AWS:** *"Consider using a read-only profile as the default and requiring explicit selection of write-capable profiles"*, y usar hooks o permisos del cliente para aprobar perfiles de producción.
- **Diseño sugerido** [inferencia]: un servidor `aws-<cliente>` por cliente, cada uno con sus perfiles. Claude Code antepone el nombre del servidor a cada herramienta (`mcp__aws-<cliente>__aws___run_script`), así que las reglas `allow`/`ask` por servidor del `settings.json` siguen funcionando.
- **Advertencia de AWS:** ejecutar el aws-api-mcp-server y el AWS MCP Server a la vez *"causes tool conflicts"*. En Claude Code el prefijo evita colisiones de nombre, pero no la confusión semántica del modelo. Conviene retirar cada servidor viejo al migrar ese cliente.

### 1.9 Causas típicas de "Connection closed" en Windows

1. **`uvx` no está en el PATH o no existe.** Arreglo: `uv tool run` (ruta absoluta a `uv.exe` si hace falta), o reinstalar uv.
2. **No hay credenciales al arrancar.** El proxy falla en la inicialización con `No AWS credentials available ...` (`-32603`). Arreglo: `--profile` o `AWS_PROFILE`, o `--skip-auth` solo para docs [oficial AWS] (troubleshooting de getting-started).
3. **Token SSO vencido:** `ExpiredTokenException`. Arreglo: `aws sso login --profile …` y reiniciar el cliente [oficial AWS].
4. **Reloj desfasado más de 5 minutos:** `InvalidSignatureException` [oficial AWS].
5. **`@latest` sin fijar:** salto a una versión incompatible o a un conflicto de dependencias, como el caso de 2.0.0 [inferencia].
6. **Primera descarga más larga que el timeout de 30 s** de Claude Code [inferencia].
7. **`credential_process` colgado en stdio en Windows:** resuelto en 1.6.0 [oficial AWS].
8. **Proxy corporativo o inspección TLS** que bloquea PyPI, GitHub o `*.api.aws` [no verificado; hipótesis general].

---

## 2. AWS Knowledge MCP Server

- **Estado:** **sigue existiendo separado y en GA**. Su README dice *"This MCP server is in general availability"*, sin aviso de deprecación [oficial AWS]: https://github.com/awslabs/mcp/tree/main/src/aws-knowledge-mcp-server
- **Endpoint:** `https://knowledge-mcp.global.api.aws`, Streamable HTTP. **No requiere autenticación** y tiene límites de uso (sin cifras publicadas).
- **Herramientas:** `search_documentation`, `read_documentation`, `list_regions`, `get_regional_availability` y `retrieve_skill`. Son las mismas que la parte *Knowledge* del AWS MCP Server, que las expone con el prefijo `aws___` [oficial AWS].
- **Fuentes de datos:** doc y API reference, What's New, blogs, guía Well-Architected, Amplify, CDK y CFN, Strands, skills y disponibilidad regional.
- **Relación con el AWS MCP Server:** AWS recomienda **quitarlo** si se usa el AWS MCP Server, *"to avoid tool conflicts"* [oficial AWS] (getting-started, paso 1). No está fusionado formalmente, pero está **funcionalmente cubierto**.
- **Configuración en Claude Code:** `claude mcp add --transport http aws-knowledge https://knowledge-mcp.global.api.aws`. Es la sintaxis estándar de Claude Code para un MCP HTTP [inferencia]. El README solo trae el JSON de Kiro: `"url": "https://knowledge-mcp.global.api.aws", "type": "http"`.
- **Utilidad aquí:** es un **plan B sin proceso local y sin credenciales**, y es la fuente de documentación que el agente trae por defecto. No conviene tenerlo a la vez que el AWS MCP Server.
- **Disponibilidad regional, fuente de datos:** *AWS Capabilities by Region*, en Builder Center desde el 2025-11-06. Cubre servicios y features, más de 19 000 operaciones de API y más de 5 000 tipos de recurso CFN, con descarga JSON desde S3 [oficial AWS]: https://aws.amazon.com/blogs/aws/introducing-aws-capabilities-by-region-for-easier-regional-planning-and-faster-global-deployments · https://aws.amazon.com/about-aws/whats-new/2025/11/aws-regional-planning-tool-builder-center

---

## 3. Catálogo awslabs/mcp: qué sirve hoy a un arquitecto

**Fuentes de esta sección:**
- README raíz: https://github.com/awslabs/mcp [oficial AWS]
- API de contenidos de `src/` (63 carpetas hoy).
- Los PR [#3165](https://github.com/awslabs/mcp/pull/3165) (2026-04-17, borra 12 carpetas deprecadas) y [#3096](https://github.com/awslabs/mcp/pull/3096) (2026-04-15, borra el de diagramas).
- Las guías `docs/migration-*.md` y PyPI.
- **El sitio https://awslabs.github.io/mcp/ está desfasado:** no muestra los avisos. La fuente fiable es el README y `src/`.

**Aviso del repo** [oficial AWS]:
- *"The Agent Toolkit for AWS is now live!"*
- Lo presenta como *"the successor to the MCP servers, plugins, and skills available on AWS Labs"*.
- *"This repo continues to work and accept contributions"*, y *"Over time, the most useful projects here will move into Agent Toolkit for AWS."*
- Anuncio: https://aws.amazon.com/about-aws/whats-new/2026/05/agent-toolkit/

**Instalación en Windows:** el patrón general es `uvx awslabs.<paquete>@latest`. Los README que traen bloque para Windows usan `uv tool run --from awslabs.<paquete>@latest awslabs.<paquete>.exe`.
### 3.A Activos

| Paquete | Versión (PyPI) | Para qué | Windows | ¿Escribe? | ¿Lo cubre el AWS MCP Server? |
|---|---|---|---|---|---|
| `awslabs.aws-pricing-mcp-server` | 1.1.2 (2026-11-17) | Precios en tiempo real, análisis de costo y escaneo de proyectos CDK/Terraform | Sí | Solo lee la Price List API (necesita `pricing:*`). Escribe reportes locales en `AWS_PRICING_MCP_OUTPUT_DIR` | Parcial, vía `run_script` |
| `awslabs.billing-cost-management-mcp-server` | 0.0.47 (2026-11-25) | Cost Explorer, Budgets, anomalías, SP/RI, Compute Optimizer, Cost Optimization Hub y Pricing Calculator | Sí | **Sin modo solo lectura.** `storage_lens_run_query` crea workgroup y tablas en Athena/Glue y hace `s3:PutObject`. Debe ir con rol de lectura | Parcial |
| `awslabs.aws-iac-mcp-server` | 1.0.27 (2026-11-17) | CloudFormation y CDK: validación, cfn-guard, troubleshooting, docs y constructs | Sí | No (Describe, LookupEvents y validación local) | No |
| `awslabs.well-architected-security-mcp-server` | 0.2.2 (2026-11-17) | Pilar de seguridad con GuardDuty, Security Hub, Inspector y Access Analyzer | No documentado | No; el README pide permisos de solo lectura | No hay herramienta equivalente |
| `awslabs.aws-network-mcp-server` | 0.0.18 (2026-11-17) | VPC, TGW, Cloud WAN, Network Firewall, VPN, flow logs y path-trace | Sí | No (*"All tools are read-only"*) | Parcial |
| `awslabs.cloudwatch-mcp-server` | 0.3.2 (2026-11-17) | Métricas, PromQL, alarmas, Logs Insights y causa raíz | Sí | Casi solo lectura; `StartQuery` tiene costo de Logs Insights | Parcial |
| `awslabs.cloudwatch-applicationsignals-mcp-server` | 0.2.2 (2026-11-17) | SLO, trazas y canarios | Sí | **Sí** (crea y borra instrumentación) | Parcial |
| `awslabs.cloudtrail-mcp-server` | 0.1.2 (2026-11-17) | `lookup_events` y SQL sobre CloudTrail Lake | No documentado | No (más `StartQuery`) | Parcial |
| `awslabs.aws-documentation-mcp-server` | 1.2.7 (2026-11-25) | Búsqueda y lectura de doc, incluida la partición aws-cn | Sí | No, sin credenciales | Sí, en la práctica |
| `awslabs.aws-support-mcp-server` | 0.1.24 | Casos de soporte (requiere plan Business o superior) | Sí | **Sí** (crea y resuelve casos) | Parcial |
| `awslabs.aws-serverless-mcp-server` | 0.2.3 | SAM | Sí | Con `--allow-write`, apagado por defecto | No |
| `awslabs.eks-mcp-server` | 0.2.4 | EKS y Kubernetes | Sí | Con `--allow-write`, apagado por defecto. Hay además un **EKS MCP gestionado en preview** | — |
| `awslabs.ecs-mcp-server` | 0.1.39 | ECS | Sí | `ALLOW_WRITE=false` por defecto. El README llama "legacy" a la instalación local y recomienda el **ECS MCP gestionado** | — |
| `awslabs.dynamodb-mcp-server` | 2.1.11 | Modelado de datos DynamoDB | Sí | Genera archivos y tablas locales | No |

### 3.B Deprecados pero todavía publicados

| Paquete | Estado | Reemplazo |
|---|---|---|
| `awslabs.aws-api-mcp-server` | PyPI 1.6.1 (2026-11-17) con banner *"This MCP server is superseded by the official AWS MCP server"* [oficial AWS]: https://pypi.org/project/awslabs.aws-api-mcp-server/ | AWS MCP Server. Ver la sección 7 |
| `awslabs.iam-mcp-server` | Deprecado (*"will no longer receive updates"*), no yanked. Por defecto puede mutar (`--readonly` es opcional) | AWS MCP Server más la skill `aws-iam`. Su guía de migración advierte que **se pierden los resguardos del lado del cliente**: lectura por defecto, `confirmed=True` y denylists. Recomienda permission boundaries, SCP y condition keys |
| `awslabs.ccapi-mcp-server` | Deprecado, **todas las versiones yanked** | `aws-iac-mcp-server` |

### 3.C Borrados del repo, con todas sus versiones yanked en PyPI

| Paquete | Deprecado y borrado | Reemplazo y pérdidas |
|---|---|---|
| `aws-diagram-mcp-server` | Deprecado 2026-03-09, borrado 2026-04-15 | No hay MCP de reemplazo. El plugin `deploy-on-aws` no trae skill de diagramas. Ver la sección 5 |
| `cost-explorer-mcp-server` | 2026-03-12 / 2026-04-17 | `billing-cost-management` (*"There are no gaps"*) |
| `cfn-mcp-server` | 2026-03-12 / 2026-04-17 | `aws-iac`. El CRUD directo no tiene reemplazo: se usa `aws cloudcontrol` |
| `cdk-mcp-server` | 2025-12-11 / 2026-04-17 | `aws-iac` |
| `terraform-mcp-server` (awslabs) | 2026-03-09 / 2026-04-17 | El de HashiCorp. **Se pierden** Checkov, Terragrunt y la ejecución local de CLI |
| `core-mcp-server` | 2026-03-20 / 2026-04-17 | Configurar cada servidor por separado |

Como todas las versiones están yanked, `uvx <paquete>@latest` probablemente ya no resuelva [inferencia].

**`hashicorp/terraform-mcp-server`** [terceros, oficial de HashiCorp]: https://github.com/hashicorp/terraform-mcp-server
- Última release v1.4.1 (2026-10-23).
- Se distribuye como Docker, como binario (incluido Windows) o con `go install`. No está en PyPI.
- `ENABLE_TF_OPERATIONS=false` por defecto. El toolset por defecto es `registry` (documentación de providers y módulos).

**No existe en awslabs** un servidor propio para Security Hub, GuardDuty o la Well-Architected Tool. Lo más cercano es `well-architected-security-mcp-server`.

---

## 4. Plugins y skills oficiales de AWS para agentes

### 4.1 De dónde vienen las skills `aws-*` instaladas

- **Repositorio:** **`aws/agent-toolkit-for-aws`**, con licencia **Apache-2.0** y más de 547 commits.
  - No publica releases. El versionado es **por skill** (`v1`, `v2`…), que coincide con el `.aws-skill-metadata` local.
  - Estructura: `plugins/`, `skills/` (`core-skills/` y `specialized-skills/`), `rules/`, `setup-instructions/` y `tools/` [oficial AWS]: https://github.com/aws/agent-toolkit-for-aws
- **Producto:** *Agent Toolkit for AWS*, anunciado en mayo de 2026. Lo componen el AWS MCP Server, las skills, los plugins y un rules file. Sin costo adicional [oficial AWS]: https://aws.amazon.com/products/developer-tools/agent-toolkit-for-aws/
- **Cómo se instalaron aquí** [inferencia]: con el wizard **`aws configure agent-toolkit`** (AWS CLI >= 2.35.0, anunciado el 2026-06-05). Evidencias:
  - Las 24 skills tienen el mismo timestamp (2026-10-30 11:55).
  - Todas traen el archivo `.aws-skill-metadata`.
  - La entrada `aws-mcp` tiene `INSTALL_SOURCE=aws-cli`.

  El wizard *"detects installed agents, installs default AWS skills, and configures the AWS MCP Server"* y firma *"with your default AWS credentials"* [oficial AWS]: https://docs.aws.amazon.com/agent-toolkit/latest/userguide/aws-cli.md · https://aws.amazon.com/about-aws/whats-new/2026/06/aws-cli-agent-toolkit
- **Cómo se gestionan** [oficial AWS] (mismo enlace):
  - `aws agent-toolkit list-installed-skills`
  - `aws agent-toolkit list-available-skills [--category-filter aws-core]`
  - `aws agent-toolkit search-skills --search-query <t>`
  - `aws agent-toolkit add-skill --skill-name X [--skill-version vN] [--agent <id>]`
  - **`aws agent-toolkit update-skill --skill-name X`**: compara la versión local contra el catálogo
  - `aws agent-toolkit remove-skill`
  - `aws agent-toolkit get-skill-metadata`
  - `aws agent-toolkit get-skill-file`

  No encontré un comando para actualizar todas las skills de una vez [no verificado].
- **Otras vías:**
  - Plugin `/plugin install aws-core@claude-plugins-official`, luego `/reload-plugins`.
  - `npx skills add aws/agent-toolkit-for-aws/skills`.
  - **En tiempo de ejecución, sin instalar nada:** `aws___search_documentation` (tema skills) y `aws___retrieve_skill` [oficial AWS]: https://docs.aws.amazon.com/agent-toolkit/latest/userguide/skills.md

### 4.2 Catálogo de skills del Agent Toolkit

`core-skills` en GitHub hoy: amazon-bedrock, aws-ai-ml, aws-auth, aws-billing-and-cost-management, **aws-cdk-blocks**, aws-cdk, aws-cloudformation, aws-compute, aws-containers, aws-database, aws-deployment, **aws-emulator**, aws-iam, **aws-investigation**, aws-messaging-and-streaming, aws-networking, aws-observability, aws-sdk-js-v3-usage, aws-sdk-python-usage, aws-sdk-swift-usage, aws-security, aws-serverless, aws-storage, aws-well-architected-review, launch-with-aws y signing-in-to-aws [oficial AWS] (API de contenidos de GitHub).

Una instalación local puede quedar atrasada frente a este catálogo: comparar con `aws agent-toolkit list-installed-skills` y actualizar con `update-skill`. `aws-blocks` (nombre antiguo) parece haberse renombrado a `aws-cdk-blocks` [no verificado].

`specialized-skills` agrupa 20 categorías:
- analytics, aws-marketplace, business-research, customer-communications, database, ec2, end-user-computing, media-services, **migration-and-modernization** (aws-transform, dms-schema-conversion)
- networking-and-content-delivery, ocr-document-processing, operations, quantum-computing
- **resilience** (arc-region-switch, aws-fault-injection-service, aws-resilience-lifecycle, recovery-controller-setup, resilience-hub-failure-mode-assessment, resilience-hub-getting-started, resilience-hub-multi-account, resilience-program-design)
- **security-and-identity**, serverless, storage, system-table, web-and-mobile-development, writing-agentcore-policy

### 4.3 Plugins

**Agent Toolkit for AWS** [oficial AWS] (README del repo):
- `aws-core`: *"Start here"*. Selección de servicios, CDK/CFN, serverless, contenedores, storage, observabilidad, billing, SDK y despliegue.
- `aws-agents`: Bedrock y AgentCore.
- `aws-data-analytics`.
- `aws-agents-for-devsecops`: DevOps Agent y Security Agent.
- `aws-continuum`.
- **`aws-startup-advisor`**: *"Puts an AWS Startups Solutions Architect in your coding assistant"*. Arquitectura, costo y seguridad para startups, más migraciones desde Azure y GCP.

Los cuatro primeros están en `claude-plugins-official`. Los dos últimos se instalan desde el marketplace del repo: `/plugin marketplace add aws/agent-toolkit-for-aws`.

**El `.mcp.json` de `aws-core`** [oficial AWS]: https://raw.githubusercontent.com/aws/agent-toolkit-for-aws/main/plugins/aws-core/.mcp.json
- Usa `uvx --from git+https://github.com/aws/mcp-proxy-for-aws@<commit> mcp-proxy-for-aws https://aws-mcp.us-east-1.api.aws/mcp --skip-auth --metadata INSTALL_SOURCE=agent-toolkit-core`.
- Fija la versión por commit y arranca **sin credenciales** (solo docs y skills).
- **También depende de `uvx`** (o `uv tool run`).

**Rules file recomendado** [oficial AWS]: https://github.com/aws/agent-toolkit-for-aws/blob/main/rules/aws-agent-rules.md
- Las reglas del proyecto mandan.
- Usar el AWS MCP Server, y el CLI como fallback.
- Buscar la skill antes de actuar y verificar contra la doc.
- No reportar ausencias sin revisar todas las páginas y regiones.
- Infraestructura solo con IaC (CDK o CFN), siguiendo Well-Architected.
- **Nunca `get-secret-value` / `batch-get-secret-value`**.

Es buen material para el CLAUDE.md del agente, adaptado a la regla de "MCP antes que CLI" del usuario.

**`awslabs/agent-plugins`** (marketplace `agent-plugins-for-aws`, Apache-2.0) [oficial AWS]: https://github.com/awslabs/agent-plugins
- Tiene el mismo aviso de sucesor.
- **`deploy-on-aws`**:
  - Hace *"architecture recommendations, cost estimates, and IaC deployment"*, con el flujo Analyze → Recommend → Estimate → Generate → Deploy.
  - Usa los MCP `awsknowledge`, `awspricing` y `aws-iac-mcp`.
  - Se instala con `/plugin marketplace add awslabs/agent-plugins` y luego `/plugin install deploy-on-aws@agent-plugins-for-aws`.
- Otros: `migration-to-aws` (GCP→AWS), `aws-transform`, `databases-on-aws`, `codebase-documentor-for-aws`, `aws-serverless`, `aws-amplify` y `sagemaker-ai`.

### 4.4 ¿Existe una skill o plugin oficial de "solutions architect"?

**No hay uno genérico** [oficial AWS: verificado contra los listados de skills y plugins de los dos repos]. Lo más útil para un perfil SAP-C03:

| Pieza | Para qué |
|---|---|
| `aws-well-architected-review` (core, v2) | Revisión WAFR completa, rápida o por pilar y lente, que descarga el framework desde la doc en vivo. Recomienda `aws___read_documentation` y cae a WebFetch si no está disponible [oficial AWS: SKILL.md de la skill] |
| `aws-startup-advisor` (plugin) | El único que se autodescribe como "Solutions Architect", orientado a startups |
| `deploy-on-aws` (awslabs) | Recomendación de arquitectura, estimación de costo e IaC |
| *resilience-skills*, *migration-and-modernization-skills*, `aws-billing-and-cost-management`, `aws-networking`, `aws-security`, `aws-iam` | Dominios del examen: continuidad, migración, costo, red multi-cuenta y gobierno |
| WA Agent, en el servicio `wellarchitected` (preview) | Revisión automática de IaC. Ver la sección 5 |

**Conector en Claude:** "AWS MCP", publicado por AWS como *Anthropic verified* y agregado en agosto de 2026. Es la vía OAuth para claude.ai, no para Claude Code CLI [terceros]: https://claude.com/marketplace/connectors/aws-mcp

---

## 5. Otras herramientas útiles para el agente

Detalle y fuentes completas en el informe del subagente. Los datos clave son estos:

### Costos

- **Price List API (`pricing`)** [oficial AWS]: https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/price-changes.html
  - **Query API:** `DescribeServices`, `GetAttributeValues`, `GetProducts`.
  - **Bulk API:** `ListPriceLists`, `GetPriceListFileUrl`.
  - Endpoints solo en us-east-1, eu-central-1 y ap-south-1.
  - Requiere credenciales y `pricing:*`. Throttling de 10 tokens con recarga de 5 por segundo.
  - No incluye precios de Savings Plans en la Query API.
  - También hay archivos de oferta por URL (`https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/index.json`). Si se descargan sin credenciales: [no verificado].
  - Costo de la API: [no verificado].
- **AWS Pricing Calculator:**
  - `calculator.aws` es público, exporta CSV y PDF, y sus links compartidos duran 1 año. **No tiene API pública documentada** [oficial AWS]: https://docs.aws.amazon.com/pricing-calculator/latest/userguide/export-estimate.html
  - La **Pricing Calculator de la consola** (GA 2025-05-30) **sí tiene API**: `bcm-pricing-calculator`, solo en us-east-1.
    - Operaciones de workload estimates, bill scenarios y bill estimates.
    - Las workload estimates son gratis. Las bill estimates cuestan **$2 cada una después de 5 al mes**.
    - **Crea recursos persistentes** (estimaciones) en la cuenta.
    - Fuentes [oficial AWS]: https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Operations_AWS_Billing_and_Cost_Management_Pricing_Calculator.html · https://aws.amazon.com/aws-cost-management/aws-pricing-calculator/pricing/

### Threat modeling

- **Threat Composer** (awslabs), v1.0.93 (2026-11-11) [oficial AWS]: https://github.com/awslabs/threat-composer
  - App web en https://awslabs.github.io/threat-composer/, con datos en el *local storage* del navegador.
  - Exporta `.tc.json`, Markdown, DOCX y PDF. También funciona en VS Code (AWS Toolkit).
  - **`threat-composer-ai` (experimental)** incluye `threat-composer-ai-mcp`. Se instala con `uv tool install --from "git+https://github.com/awslabs/threat-composer.git#subdirectory=packages/threat-composer-ai" threat-composer-ai`.
  - Requiere **credenciales de Bedrock**, con costo, y Graphviz. Windows no está documentado.

### Revisión Well-Architected

- **Well-Architected Tool API (`wellarchitected`):**
  - Cubre workloads, answers, lens reviews, milestones, custom lenses, profiles, review templates y consolidated report. **Sin cargo adicional**.
  - Política administrada de lectura: `WellArchitectedConsoleReadOnlyAccess` v4 (2026-10-29).
  - Fuentes [oficial AWS]: https://docs.aws.amazon.com/wellarchitected/latest/APIReference/API_Operations.html · https://aws.amazon.com/well-architected-tool/pricing/
- **Well-Architected Agent (preview, 2026-10-01; actualizado el 2026-11-16):**
  - `StartAgentRecommendationGeneration --types ARCHITECTURE` revisa IaC desde S3 y devuelve plantillas corregidas.
  - Límite de 5 revisiones por día y por perfil.
  - **Requiere soporte Business+ o Enterprise**.
  - La doc se contradice sobre las regiones y los formatos (CDK o CFN, y Terraform).
  - Fuente [oficial AWS]: https://docs.aws.amazon.com/wellarchitected/latest/userguide/agent.html

### Validación de IaC (local, sin credenciales, solo lectura)

| Herramienta | Versión | Notas |
|---|---|---|
| **cfn-lint** | 1.61.0 (2026-11-19) | `pip install cfn-lint[sarif]`, Python 3.11–3.15, salida SARIF y JUnit [oficial AWS]: https://github.com/aws-cloudformation/cfn-lint |
| **cfn-guard** | 3.4.0 (2026-11-24) | Binario para Windows o script de PowerShell. Valida CFN, **planes de Terraform en JSON** y Kubernetes; salida SARIF. Reglas en `aws-guard-rules-registry`: CIS, NIST 800-53, HIPAA, PCI, FedRAMP y pilares WA [oficial AWS]: https://github.com/aws-cloudformation/cloudformation-guard |
| **Checkov** | 3.4.11 (2026-11-25) | Python 3.10–3.13. Terraform y plan, CFN, SAM, Kubernetes, Helm; CDK vía synth. `--skip-download` evita llamadas a Prisma [terceros]: https://github.com/bridgecrewio/checkov |
| **cdk-nag** | 3.1.0 (2026-11-20) | Packs AwsSolutions, HIPAA, NIST 800-53 R4/R5, PCI DSS 3.2.1 y Serverless. La API v3 es `Validations.of(app).addPlugins(...)` [oficial AWS]: https://github.com/cdklabs/cdk-nag |
| **tflint / Trivy** | 0.66.0 / 0.76.2 | Trivy es el sucesor de tfsec [terceros] |
| **CloudFormation Hooks** | — | Del lado del servidor: **cambia la cuenta y puede bloquear despliegues**. Los hooks administrados son gratis; los custom cuestan $0.0009 por operación después de 1 000 al mes [oficial AWS]: https://aws.amazon.com/cloudformation/pricing/ |

### Políticas IAM

- **IAM Access Analyzer:**
  - `ValidatePolicy` es **gratis**.
  - `CheckNoNewAccess`, `CheckAccessNotGranted` y `CheckNoPublicAccess` cuestan **$0.0020 por llamada**.
  - Fuentes [oficial AWS]: https://aws.amazon.com/iam/access-analyzer/pricing/
  - Para pipelines: **`cfn-policy-validator`** 0.0.37 y **`tf-policy-validator`** 0.0.9, ambos de awslabs y ambos piden credenciales.
  - Ojo: `SecurityAudit` y `ViewOnlyAccess` incluyen `access-analyzer:Check*`, que se cobran por llamada [oficial AWS] (JSON de las políticas).

### Cumplimiento detectivo

- **AWS Config conformance packs:**
  - Plantillas de muestra en `awslabs/aws-config-rules`, incluidas "Operational Best Practices for AWS Well-Architected Security/Reliability Pillar".
  - Cuestan $0.001 por evaluación en las primeras 100 000.
  - **Desplegar uno modifica la cuenta**: el agente solo debería recomendarlos.
  - Fuentes [oficial AWS]: https://docs.aws.amazon.com/config/latest/developerguide/conformancepack-sample-templates.html · https://aws.amazon.com/config/pricing/

### Diagramas

- **AWS Infrastructure Composer:** la consola standalone llega a **fin de soporte el 2026-12-07**. No tiene API; sigue dentro de AWS Toolkit para VS Code. **No sirve para un agente** [oficial AWS]: https://docs.aws.amazon.com/infrastructure-composer/latest/dg/infrastructure-composer-end-of-support.html
- **AWS Architecture Icons:** paquete del 2026-07-31, en PPTX y zip [oficial AWS]: https://aws.amazon.com/architecture/icons/
- **draw.io:** librería `libs=aws4` [terceros]: https://www.drawio.com/blog/aws-diagrams
- **Opciones prácticas para el agente:** Mermaid o C4 en texto, o archivos `.drawio` (XML) generados por el agente. La librería Python `diagrams` con Graphviz era la base del MCP deprecado [no verificado aquí].

---

## 6. Solo lectura: qué política IAM usar

Fuente general [oficial AWS]: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_job-functions.html. AWS lo advierte: *"AWS managed policies don't grant least privilege permissions."*

### 6.1 Qué incluye cada política

Revisado sobre el JSON publicado hoy:
- `ReadOnlyAccess` **v192**: https://docs.aws.amazon.com/aws-managed-policy/latest/reference/ReadOnlyAccess.html
- `ViewOnlyAccess` **v49**: https://docs.aws.amazon.com/aws-managed-policy/latest/reference/ViewOnlyAccess.html
- `SecurityAudit` **v95**: https://docs.aws.amazon.com/aws-managed-policy/latest/reference/SecurityAudit.html

Las tres se editaron el 2026-11-13 [oficial AWS].

| Acción o dato | ReadOnlyAccess | ViewOnlyAccess | SecurityAudit |
|---|---|---|---|
| Objetos S3 (`s3:GetObject`) | **Sí** (`s3:Get*`) | No (solo `ListAllMyBuckets` y `ListBucket`, que **sí lista nombres de objetos**) | No (solo `GetObjectAcl`, `GetObjectTagging` y `GetObjectVersionAcl`) |
| Ítems DynamoDB (`GetItem`, `Scan`, `Query`) | **Sí** | No (solo `Describe*` y `List*`) | No |
| `secretsmanager:GetSecretValue` | No (solo `Describe*`, `GetResourcePolicy` y `List*`) | No | No |
| `ssm:GetParameter*` | **Sí** (`ssm:Get*`) | No | No |
| `kms:Decrypt` | No | No | No |
| `logs:GetLogEvents` y `logs:StartQuery` | **Sí** (`logs:Get*` y `logs:StartQuery`, que tiene costo) | No | No (solo `Describe*`) |
| `lambda:GetFunction` (URL del paquete de código, válida 10 min) | **Sí** (`lambda:Get*`) | No | No |
| Variables de entorno de Lambda | Sí | **Sí, vía `lambda:List*`** (`ListFunctions` devuelve la configuración) [terceros + inferencia] | **Sí** (`GetFunctionConfiguration`) |
| `sqs:ReceiveMessage` | **Sí** (`sqs:Receive*`): **altera la cola** | No | No |
| `kinesis:GetRecords` | **Sí** | No | No |
| `ec2:GetPasswordData` y consola | **Sí** (`ec2:Get*`) | No | No |
| `cloudformation:GetTemplate` | Sí | No (solo `GetTemplateSummary`) | **Sí** |
| Documentos de políticas IAM | Sí (lectura de IAM según la descripción oficial) | **No** (solo `iam:List*`, `GetAccountSummary` y `GetLoginProfile`) | Sí [inferencia; es su propósito] |
| `config:Describe*`, `cloudtrail:LookupEvents`, `organizations:List*` | Sí | Sí | Sí |
| Cost Explorer (`ce:*`) | Sí (Billing y Cost Management en lectura, según la descripción) | No | No verificado |

**Fuentes de las filas que no salen del JSON de las políticas:**
- Comportamiento de `GetFunction`: https://docs.aws.amazon.com/lambda/latest/api/API_GetFunction.html
- Visibilidad en SQS: https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html

**Riesgos concretos:**
- **`ReadOnlyAccess` no es "sin efectos".**
  - AWS lo advierte: *"This user will also have access to read data in storage services like Amazon S3 buckets and Amazon DynamoDB tables."*
  - Además, `sqs:ReceiveMessage` deja el mensaje invisible durante el visibility timeout, incrementa su conteo de recepciones y puede terminar en la DLQ [oficial AWS] (página de SQS).
  - Incluye acciones `Start*` con costo o efecto: `logs:StartQuery`, `servicequotas:StartQuotaUtilizationReport` y `xray:StartTraceRetrieval`.
  - Con `ssm:Get*` puede leer SecureStrings cifrados con la clave `aws/ssm`, cuya key policy autoriza a la cuenta vía SSM [inferencia, no verificado].
- **`ViewOnlyAccess` es "seguro" pero insuficiente para arquitectura.**
  - No lee documentos de políticas IAM ni plantillas CFN.
  - Igual expone las variables de entorno de Lambda y ECS (`ecs:Describe*` en las task definitions) y el user data de EC2 (`ec2:DescribeInstance*`) [terceros: post de 1.4; las acciones sí están en el JSON].
  - También incluye `bedrock-mantle:CallWithBearerToken` y `aws-external-anthropic:CallWithBearerToken`. No verifiqué qué habilitan.
- **`SecurityAudit`** es la mejor base para revisar seguridad y configuración. Aun así lee plantillas CFN y configuración de Lambda, donde pueden aparecer secretos.

### 6.2 Recomendación para el agente

Esto es una propuesta [inferencia basada en las fuentes anteriores]. Crear un permission set o rol `ArchitectAgentReadOnly` en cada cuenta de cliente:

1. **Allow base:**
   - `SecurityAudit` + `ViewOnlyAccess`.
   - Un pequeño allow de costo y optimización: `ce:Get*`/`ce:Describe*`/`ce:List*`, `budgets:View*`, `pricing:*`, `compute-optimizer:Get*`, `cost-optimization-hub:List*`/`Get*`, `wellarchitected:Get*`/`List*`, `trustedadvisor:Describe*`/`List*`/`Get*`, `resource-explorer-2:Search`/`List*`/`Get*`, `config:SelectResourceConfig`/`BatchGetResourceConfig`.
2. **Deny explícito del plano de datos** (inline o en un permissions boundary):
   - `s3:GetObject*`
   - `dynamodb:GetItem`, `BatchGetItem`, `Query`, `Scan`, `PartiQLSelect`
   - `secretsmanager:GetSecretValue`, `BatchGetSecretValue`
   - `ssm:GetParameter*`, `kms:Decrypt`
   - `logs:GetLogEvents`, `FilterLogEvents`, `StartQuery`, `StartLiveTail`
   - `sqs:ReceiveMessage`, `kinesis:GetRecords`
   - `lambda:GetFunction`, `lambda:InvokeFunction`
   - `ec2:GetPasswordData`, `GetConsoleOutput`, `GetConsoleScreenshot`
   - `rds:DownloadDBLogFilePortion`, `athena:GetQueryResults`
   - `sts:AssumeRole`, salvo que se quiera un salto controlado
3. **Defensa en profundidad para el MCP:** una SCP o boundary con `Deny` de escritura cuando `aws:ViaAWSMCPService = true`. Útil si el mismo humano usa luego un perfil con más permisos [oficial AWS: condition key; diseño propio].
4. **Sesiones de 1 h**, y opcionalmente `sts:SourceIdentity` = `agent-*` para distinguir al agente en CloudTrail [terceros: post de 1.4].
5. **En el proxy**, ese perfil va como **primer** perfil (default) y **sin** `--read-only`.
6. **En el agente:** tratar toda salida como sensible (variables de entorno, plantillas) y adoptar la regla oficial de no llamar nunca `get-secret-value`.

El post de terceros recomienda ir más lejos, con un allow-list por tarea en vez de políticas administradas más denies (*"deny lists are incomplete and allow lists fail closed"*). Es más seguro, pero más caro de mantener en muchas cuentas.

---

## 7. Qué hacer con `awslabs.aws-api-mcp-server`

- **Estado:**
  - PyPI 1.6.1 (2026-11-17), con el banner *"superseded by the official AWS MCP server"*.
  - El servidor muestra la deprecación al conectar: *"entering end of development"*.
  - **CVE-2026-16584:** el servidor saltaba silenciosamente la política de denegación si fallaba la carga inicial. Afecta de 0.2.13 a <1.3.47; corregido en 1.3.47 (boletín 2026-063-AWS del 2026-07-23) [oficial AWS]: https://aws.amazon.com/security/security-bulletins/2026-063-aws/
- **Relevancia para el agente:** muchos proyectos todavía lo usan, así que el agente debe reconocer su herramienta `call_aws` (prefijada por el nombre del servidor) y aplicarle la misma guarda de solo lectura que al AWS MCP Server.
- **Migración recomendada por AWS** [inferencia sobre la MIGRATION.md]:
  1. Mantener el servidor viejo mientras el nuevo no funcione.
  2. Fijar la versión del proxy con `mcp-proxy-for-aws-cli`.
  3. **Migrar cuenta por cuenta:**
     - Agregar `aws-<cliente>` (AWS MCP Server con `--profile` del cliente).
     - Probar `aws___run_script` con `sts.get_caller_identity()`.
     - Actualizar las reglas `ask`/`allow` del `settings.json` con los nuevos nombres de herramienta.
     - Recién entonces quitar el servidor viejo, como pide AWS para evitar conflictos de herramientas.
  4. **Mapeo de variables** (MIGRATION.md) [oficial AWS]:

     | Variable del servidor viejo | Equivalente en el AWS MCP Server |
     |---|---|
     | `AWS_PROFILE` / `AWS_API_MCP_PROFILE_NAME` | `--profile` |
     | `AWS_REGION` | `--metadata AWS_REGION=` |
     | `READ_OPERATIONS_ONLY` | IAM (no `--read-only`, por lo explicado en 1.5) |
     | `REQUIRE_MUTATION_CONSENT` | IAM |
     | `AWS_API_MCP_WORKING_DIR` | No aplica: los archivos van por `aws___get_presigned_url`. Esto elimina la limitación del servidor viejo, que solo leía archivos de su carpeta de trabajo |
     | `EXPERIMENTAL_AGENT_SCRIPTS` | `aws___retrieve_skill` |

  5. **Revisar hooks y prompts que asuman `call_aws`**. La MIGRATION.md pide quitar las líneas `call_aws` hardcodeadas y describir objetivos para que el agente escriba un script.

---

## 8. Recomendación para el agente

| Herramienta | Para qué | Estado (2026-11-26) | Instalación o acceso | Riesgo |
|---|---|---|---|---|
| **AWS Knowledge MCP** | Docs, What's New, disponibilidad regional y skills, **sin credenciales ni cuenta** | GA | `claude mcp add --transport http aws-knowledge https://knowledge-mcp.global.api.aws` | Bajo. Tiene límites de uso. Si el proyecto ya tiene el AWS MCP Server, este último cubre lo mismo |
| **MCP de AWS del proyecto** (AWS MCP Server o `aws-api-mcp-server`), si existe | Inspeccionar cuentas en solo lectura (`run_script` / `call_aws`) | Lo que el proyecto tenga configurado | No lo instala el agente | Los permisos son los del proyecto y pueden incluir escritura: la guarda de solo lectura del agente es obligatoria. `--read-only` deja al agente ciego |
| Roles IAM de solo lectura (sección 6) | Conocimiento para **recomendar** cómo dar acceso de lectura | — | El agente no los crea | Crear roles modifica cuentas: fuera del alcance del agente |
| **Skills del Agent Toolkit** (core + specialized) | Procedimientos actualizados por dominio: WAFR, red, seguridad, costo, resiliencia | Activas, versionadas por skill | `aws agent-toolkit list-installed-skills` / `update-skill`, o en tiempo de ejecución con `aws___retrieve_skill` | Bajo. Las instalaciones locales envejecen: revisar contra el catálogo (4.2) |
| `aws-well-architected-review` | Revisión WAFR con evidencia | Skill v2 | Ya instalada | Bajo; mejor con `aws___read_documentation` |
| Plugin `deploy-on-aws` (awslabs) | Arquitectura, estimación de costo e IaC | Activo; el repo apunta al Toolkit | `/plugin marketplace add awslabs/agent-plugins` | La fase *Deploy* despliega: limitarla al rol de lectura |
| `awslabs.aws-pricing-mcp-server` | Costos por SKU y escaneo de CDK/TF | 1.1.2 | `uv tool run --from awslabs.aws-pricing-mcp-server@<v> awslabs.aws-pricing-mcp-server.exe` | Necesita `pricing:*`. Escribe reportes locales |
| `awslabs.billing-cost-management-mcp-server` | Gasto real, SP/RI y rightsizing | 0.0.47 | Ídem | **Sin modo de solo lectura** (crea recursos de Athena y Glue): solo con rol de lectura |
| `awslabs.aws-iac-mcp-server` | Validar y depurar CFN/CDK, cfn-guard | 1.0.27 | Ídem | Bajo |
| `awslabs.well-architected-security-mcp-server` | Pilar de seguridad | 0.2.2 | Ídem | Bajo (lectura) |
| `awslabs.aws-network-mcp-server` | Diagnóstico de red multi-VPC/TGW | 0.0.18 | Ídem | Bajo (lectura) |
| Price List API y `bcm-pricing-calculator` | Estimaciones formales | GA | SDK/CLI | Requieren credenciales. `bcm` crea estimaciones; $2 por bill estimate después de 5 |
| cfn-lint, cfn-guard, Checkov, cdk-nag, tflint, Trivy | Validación estática de IaC generada | Vigentes (nov-2026) | pip, binario o npm | Ninguno: locales y sin credenciales |
| Access Analyzer (`ValidatePolicy` y custom checks) | Validar las políticas IAM que genera el agente | GA | API o `cfn-policy-validator`/`tf-policy-validator` | Requiere credenciales. Los custom checks cuestan $0.002 |
| Threat Composer (+ `threat-composer-ai`) | Threat modeling STRIDE | v1.0.93; la parte AI es experimental | Web o VS Code; AI con `uv tool install` | La parte AI usa Bedrock, con costo y credenciales |
| WA Tool API / WA Agent | Registrar revisiones y revisar IaC con IA | GA, gratis / preview | SDK/CLI | `Create*`/`Update*` escriben. El WA Agent requiere soporte Business+ |
| `hashicorp/terraform-mcp-server` | Docs del registry de Terraform | v1.4.1 | Binario para Windows o Docker | Bajo con `ENABLE_TF_OPERATIONS=false` |
| Mermaid, draw.io (`aws4`) y Architecture Icons | Diagramas | — | Texto o XML generado por el agente | Ninguno |
| Config conformance packs y CFN Hooks | Gobierno, como **recomendación**, no ejecución | GA | — | Modifican la cuenta y tienen costo: el agente no los despliega |
| ~~`aws-api-mcp-server`~~ | — | Superseded | El agente lo usa en solo lectura si el proyecto lo tiene; no se instala para el agente | Fin de desarrollo |
| ~~`aws-diagram`, `cfn`, `cdk`, `terraform` (awslabs), `core`, `cost-explorer`, `ccapi`, `iam` MCP~~ | — | Deprecados o yanked | No usar | Sin parches; `iam` muta por defecto |

---

## Pendientes de verificar antes de construir

- Si `aws___call_aws` sigue expuesto. Comprobarlo con `tools/list` cuando el proxy conecte.
- Comportamiento real de `uv tool run mcp-proxy-for-aws-cli@<v>` en Windows y compatibilidad de la 2.0.0 con Claude Code.
- Variable de timeout de arranque MCP en Claude Code (`MCP_TIMEOUT`).
- Lectura de SecureStrings `aws/ssm` con `ReadOnlyAccess`, y si `ce:*` está en `SecurityAudit`.
- Fecha de expansión del AWS MCP Server a 8 regiones.
- Costo de la Price List API, y si los archivos de oferta por URL piden credenciales.
