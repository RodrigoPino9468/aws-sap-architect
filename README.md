# aws-sap-architect

Plugin de Claude Code con un arquitecto de soluciones AWS de nivel **AWS Certified Solutions Architect – Professional (SAP-C03)**.

- **Diseña** arquitecturas AWS complejas: multi-cuenta, redes híbridas, DR y multi-región, migraciones, GenAI/RAG/agentes.
- **Revisa** arquitecturas existentes desde código, IaC, documentación o una cuenta real, contra Well-Architected y el temario SAP-C03.
- **Diagrama** en draw.io (editable, con iconos y grupos oficiales de AWS) lo diseñado o lo que existe en una cuenta.
- **Verifica** contra la documentación oficial de AWS en vivo antes de afirmar cuotas, precios, disponibilidad regional o el estado de un servicio.
- **Nunca crea, modifica ni borra nada en AWS.**

## Instalación

```shell
claude plugin marketplace add RodrigoPino9468/aws-sap-architect
claude plugin install aws-sap-architect@aws-sap-architect
```

Después, abre una sesión nueva de Claude Code (o usa `/reload-plugins`). El repositorio es privado: la máquina necesita acceso de git a GitHub con tu cuenta.

Para actualizar: `claude plugin marketplace update aws-sap-architect` y luego `claude plugin update aws-sap-architect@aws-sap-architect`.

### Requisitos

| Requisito | Para qué |
|---|---|
| Claude Code | Recomendado 2.1.295 o superior: el guardia usa `onFailure: block` para fallar cerrado si el hook no puede ejecutarse |
| Git (en Windows, Git for Windows con Git Bash) | Clonar el marketplace y ejecutar el hook del guardia |
| Python 3.8 o superior (`python3`, `python` o `py`) | El guardia de solo lectura. Sin Python, el guardia bloquea todas las llamadas del agente a AWS |
| Opcional: draw.io Desktop | Exportar los diagramas a PNG, SVG o PDF |

En AWS no se necesita nada. El plugin trae configurado el [AWS Knowledge MCP Server](https://github.com/awslabs/mcp/tree/main/src/aws-knowledge-mcp-server), que es público y no requiere credenciales. Para analizar una cuenta real, el agente usa el MCP de AWS que ya tenga el proyecto (`aws-api-mcp-server` o el AWS MCP Server).

La primera vez que el agente use la documentación, Claude Code pedirá permiso para las herramientas del servidor `aws-knowledge`. Aprobarlas de forma permanente evita la pregunta en cada uso.

## Uso

| Comando | Qué hace |
|---|---|
| `/aws-sap-architect:design <sistema y requisitos>` | Diseño completo: requisitos, alternativas, arquitectura por capas, ADR, verificación, diagramas y revisión independiente |
| `/aws-sap-architect:review <qué revisar>` | Revisión con hallazgos priorizados, evidencia y plan de remediación |
| `/aws-sap-architect:diagram <cuenta, IaC o diseño>` | Diagramas draw.io (L0, L1 y vistas de red, seguridad, datos o DR) y modelo JSON de la arquitectura |

También se puede pedir en lenguaje natural ("diseña…", "revisa la arquitectura de…", "diagrama la cuenta…") o invocar directo al agente `aws-sap-architect`. Los entregables quedan en `docs/arquitectura/` del proyecto.

## Cómo funciona

```text
Conversación principal (skill)            Subagentes
──────────────────────────────            ──────────────────────────────────────────
reúne contexto y requisitos  ──────────▶  aws-sap-architect
                                           ├─ documentación AWS en vivo (aws-knowledge)
                                           ├─ MCP de AWS del proyecto, solo lectura
                                           ├─ corpus fechado (references/)
                                           └─ escribe documentos y diagramas
revisión independiente       ──────────▶  aws-sap-reviewer (solo lee)
valida XML y presenta
```

- `agents/`: el arquitecto y el revisor.
- `skills/`: `design`, `review` y `diagram`. Cada una tiene un `SKILL.md`, que coordina desde la conversación principal, y un `procedimiento.md`, que sigue el arquitecto.
- `references/`: corpus condensado de la investigación (examen SAP-C03, ciclo de vida de servicios, Well-Architected, fuentes oficiales, patrones, descubrimiento y diagramas). Lleva fecha: la documentación en vivo tiene prioridad.
- `hooks/`: el guardia de solo lectura.

## Seguridad: solo lectura en capas

1. **Herramientas del agente:** no tiene Bash, PowerShell ni la herramienta Agent, así que no puede usar el AWS CLI directo ni delegar en otro agente.
2. **Guardia (hook `PreToolUse`):** actúa solo cuando la llamada la hace un agente del plugin. Tu trabajo normal con los MCP de AWS no se ve afectado. Deja pasar documentación, `call_aws` con operaciones de lectura y `run_script` con scripts boto3 que solo leen, revisados con un analizador de Python (`ast`). Bloquea escrituras, lecturas de datos de negocio o secretos (`s3api get-object`, `secretsmanager get-secret-value`, `ssm get-parameter`…) y cualquier otra herramienta MCP. Ante cualquier duda, deniega.
3. **Instrucciones del agente:** nunca crear nada en AWS; los cambios se entregan como propuesta para que una persona los ejecute.
4. **Tus permisos de Claude Code y los permisos IAM** del MCP del proyecto siguen aplicando.

## Desarrollo

```shell
python -m unittest discover -s tests -v          # pruebas del guardia
claude plugin validate plugins/aws-sap-architect  # manifiesto del plugin
claude plugin validate .                          # manifiesto del marketplace
claude --plugin-dir plugins/aws-sap-architect     # probar sin instalar
```

`tests/fake_aws_mcp.py` es un servidor MCP que simula `call_aws` sin tocar AWS, para probar el guardia de punta a punta.

La investigación que dio origen al plugin está en [`research/`](research/00-INDICE.md).
