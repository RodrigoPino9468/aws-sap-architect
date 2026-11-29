# Agente arquitecto AWS (SAP-C03): investigación previa

Investigación realizada el **2026-11-26**, verificada contra la web ese día. El agente **todavía no está construido**: esta carpeta es el insumo para construirlo.

La carpeta `aws-sap-architect-agent/` es independiente de cualquier proyecto. Se puede copiar tal cual a otra máquina o convertir en un repo git.

## Archivos

| Archivo | Contenido | Tamaño |
|---|---|---|
| [01-examen-sap-c03.md](01-examen-sap-c03.md) | Guía oficial SAP-C03 transcrita textual: formato, 5 dominios, 21 tareas, 115 skills, servicios in/out of scope, cambios vs SAP-C02, material oficial y de terceros evaluado | ~94 KB |
| [02-corpus-arquitectura-aws.md](02-corpus-arquitectura-aws.md) | Well-Architected (reorganizado el 2026-11-16) y sus 32 lenses; whitepapers y guías por dominio; fuentes vivas; tabla de servicios deprecados, cerrados o retirados; cómo mantener el corpus al día | ~850 líneas |
| [03-herramientas-mcp-y-skills.md](03-herramientas-mcp-y-skills.md) | AWS MCP Server administrado, Agent Toolkit for AWS (origen de las skills `aws-*`), catálogo awslabs/mcp con estado de cada servidor, validadores de IaC, políticas IAM de solo lectura, migración desde `aws-api-mcp-server` | ~55 KB |
| [04-descubrimiento-y-diagramas.md](04-descubrimiento-y-diagramas.md) | Cómo inventariar cuentas reales (Config, Resource Explorer, `Describe*`), modelo intermedio de nodos y relaciones, herramientas de diagrama evaluadas, iconos y convenciones oficiales, pipeline recomendado | ~77 KB |
| [05-empaquetado-claude-code.md](05-empaquetado-claude-code.md) | Cómo empaquetar el agente en Claude Code: subagentes, skills, plugins, marketplace, portabilidad entre máquinas, hooks y capas de solo lectura | ~16 KB |

Cada dato lleva su URL y una marca: **[oficial]**, **[terceros]**, **[no verificado]** o **[análisis propio]**.

## Hallazgos que definen el diseño

1. **El examen vigente es SAP-C03**, desde el 2026-11-17. Pesos de los dominios: Architecture Design 25%, Security/Compliance/Governance 25%, Cost 15%, Resilience/Migration/BC 15%, Operational Excellence 20%. El puntaje de aprobación es **750**.
2. **El material de terceros tiene errores.** Tutorials Dojo y Whizlabs publican un puntaje de aprobación de 720, que es el de los exámenes Associate, y el curso de Cantrill sigue en SAP-C02. El agente debe tratar el material de terceros como apoyo, nunca como fuente de verdad.
3. **SAP-C03 incorpora GenAI y agentes** (Bedrock, AgentCore, Knowledge Bases, Guardrails, RAG), criptografía post-cuántica, FIS, Resilience Hub, ARC, VPC Lattice, IPv6 y lakehouse con Iceberg. **Salen** IoT, End User Computing, Media, SES, Amplify, Batch, App Runner, Service Catalog y Wavelength.
4. **Well-Architected cambió hace 10 días** (2026-11-16): un solo documento con las secciones Cloud Foundations (45 prácticas) y Cloud Workloads (216). Todo resumen anterior a esa fecha está desactualizado. Hay que consultarlo en vivo, como ya hace la skill `aws-well-architected-review`.
5. **Muchos servicios cerraron en 2026.** Si el agente los recomienda, el diseño nace muerto: App Runner (usar ECS Express Mode), Kendra (Bedrock Knowledge Bases), Q Business (Amazon Quick), Bedrock Agents Classic (AgentCore), Migration Hub y Application Discovery Service (AWS Transform), App Mesh, familia Snow, Pinpoint, QLDB, Proton y otros. **CodeCommit volvió a GA** (2025-11-24). La tabla completa está en 02.
6. **La documentación oficial en vivo no requiere cuenta AWS.** El **AWS Knowledge MCP Server** (`https://knowledge-mcp.global.api.aws`, GA, sin autenticación) trae `search_documentation`, `read_documentation` y `get_regional_availability`. Es lo único que el plugin trae configurado. Para analizar infraestructura, el agente usa **el MCP de AWS que ya exista en la sesión del proyecto** (por ejemplo, un `call_aws` de `aws-api-mcp-server` o las herramientas del AWS MCP Server administrado), sin configurar ni reparar nada propio.
7. **Las skills `aws-*` de `~/.claude/skills` son oficiales** (Agent Toolkit for AWS, `aws/agent-toolkit-for-aws`). El agente debe apoyarse en ellas, no duplicarlas.
8. **Diagramas: draw.io XML** con las formas `mxgraph.aws4`, usando la skill oficial `aws-architecture-diagram` (plugin `deploy-on-aws` de `awslabs/agent-plugins`). `aws-diagram-mcp-server` fue retirado de PyPI y Workload Discovery on AWS fue archivado.
9. **El agente no crea, modifica ni borra nada en ninguna cuenta AWS.** Trabaja con el acceso que el proyecto ya tenga, que puede incluir permisos de escritura. Por eso la barrera está en el propio agente: una guarda que solo deja pasar operaciones de lectura (`describe-*`, `get-*`, `list-*`…) y rechaza todo lo demás. Tampoco usa lecturas que alteran estado o leen datos de negocio: `sqs receive-message`, `s3 get-object`, `dynamodb scan/query`, `secretsmanager get-secret-value`, `ssm get-parameter --with-decryption`. La comparación de políticas IAM del informe 03 (sección 6) queda como conocimiento de arquitecto para recomendar, no como algo que el agente aplique.
10. **El formato correcto es un plugin de Claude Code en un repo git**, con un subagente, varias skills con el corpus adentro, `.mcp.json`, un hook de solo lectura y `userConfig` para el perfil AWS de cada máquina. Se instala con un comando en cualquier PC.

## Arquitectura propuesta del agente (para la fase de construcción)

```text
aws-sap-architect/                    plugin en repo git privado + marketplace
├── .claude-plugin/plugin.json        userConfig: perfil AWS, región
├── agents/
│   ├── aws-sap-architect.md          diseña y analiza; herramientas de lectura
│   └── aws-architecture-reviewer.md  revisor con contexto limpio (segunda opinión)
├── skills/
│   ├── design/                       diseño nuevo: requisitos → opciones → trade-offs → ADR
│   ├── review/                       análisis de arquitectura existente vs WA + SAP-C03
│   ├── discover-and-diagram/         inventario de cuenta → modelo JSON → draw.io
│   └── grounding/                    reglas de verificación y citas
├── corpus/                           destilado de 01–04, con fecha de revisión
├── hooks/                            guarda de solo lectura (PreToolUse) sobre cualquier MCP de AWS
└── .mcp.json                         solo AWS Knowledge MCP (documentación, sin cuenta)
```

**Regla fija: el agente nunca crea nada en AWS.** Si en la sesión hay un MCP de AWS, lo usa solo para leer (inventario, análisis, diagramas). Si no lo hay, trabaja con la documentación, el código o el IaC del proyecto, o con lo que el usuario describa. Nunca pide configurar credenciales, roles ni servidores para poder funcionar.

**Jerarquía de fuentes que el agente debe respetar**, de mayor a menor confianza:
1. Documentación oficial de AWS consultada en vivo (AWS MCP Server, `docs.aws.amazon.com`).
2. Datos reales de la cuenta (cuando hay conexión).
3. Corpus local fechado (este material destilado).
4. Material de terceros, marcado como tal.
5. Memoria del modelo: nunca se cita como fuente de cuotas, precios, disponibilidad regional ni estado de un servicio.

## Requisitos

- **En AWS: ninguno.** El agente no necesita cuentas, roles ni MCP propios.
- **En la máquina:** Claude Code y git. Opcionales: draw.io Desktop, para exportar diagramas a PNG/SVG/PDF (sin él, el `.drawio` se abre en diagrams.net), y Graphviz, para el layout automático de diagramas grandes.

El informe 03 original traía un diagnóstico de la máquina donde se hizo la investigación. No afecta al agente y quedó fuera del repo.

## Pendientes de verificar (consolidado)

- Si el WA Tool ya evalúa con el framework del 2026-11-16 o sigue con la versión 2024.
- El nombre exacto de las herramientas del AWS MCP Server (la documentación se contradice sobre `aws___call_aws`) y del campo de `tool_input` que leerá el hook, tanto en ese servidor como en `aws-api-mcp-server`.
- Si el hook de un plugin puede saber que la llamada viene del agente (campos como `agent_type` en la entrada del hook). Si no puede, la guarda bloquearía también el uso normal de los MCP de AWS en los proyectos, y habría que mover el agente a `~/.claude/agents/`, donde los hooks del frontmatter sí aplican solo a él.
- El comportamiento de `mcp-proxy-for-aws-cli` 2.x en Windows.
- Si existe un examen de práctica oficial de SAP-C03 y el contenido del Exam Prep Plan de Skill Builder (no carga sin JavaScript).
- El esquema exacto de `marketplace.json` y si `memory` funciona en subagentes de plugin.
- Algunas fechas de deprecación que solo vienen de terceros: Data Pipeline, Elastic Inference, Macie Classic y CloudEndure.

## Caducidad

Este material envejece rápido: hubo un examen nuevo, un framework reorganizado y cierres trimestrales de servicios, todo en 2026. Revisarlo:
- **En cada diseño:** el agente verifica en vivo el estado y la disponibilidad regional de cada servicio que propone.
- **Trimestral:** la tabla de deprecados (AWS anuncia cierres por lotes).
- **Anual, después de re:Invent (diciembre):** revisión completa de 01–04.
