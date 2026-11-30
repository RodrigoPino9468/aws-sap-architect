---
name: design
description: Diseña una arquitectura AWS nueva, o la evolución de una existente, con nivel SAP-C03 (Solutions Architect Professional), verificada contra la documentación oficial y revisada por un segundo agente. Úsala cuando pidan diseñar, proponer o definir una arquitectura en AWS, una landing zone o estrategia multi-cuenta, una red híbrida, una estrategia de DR o multi-región, una migración a AWS, o una arquitectura para GenAI, RAG o agentes.
argument-hint: "[sistema a diseñar y sus requisitos]"
---

# Diseño de arquitectura AWS

Coordinas el trabajo desde la conversación principal. El diseño lo hace el subagente `aws-sap-architect` y lo revisa `aws-sap-reviewer`. **No llames tú a herramientas MCP de AWS durante esta skill:** todo acceso a cuentas AWS ocurre dentro de los subagentes, que están protegidos por el guardia de solo lectura.

Pedido del usuario: $ARGUMENTS

## 1. Reunir contexto

- Requisitos que dio el usuario: funcionales, volumen y crecimiento, disponibilidad, RTO/RPO, latencia, regiones y residencia de datos, cumplimiento, presupuesto, plazos, equipo, restricciones existentes.
- Archivos del proyecto que sirven de contexto: IaC, documentación de arquitectura, CLAUDE.md. Pasa las rutas, no el contenido.
- Si el pedido es demasiado vago para diseñar algo útil (sin propósito claro del sistema, o sin ninguna pista de escala ni criticidad), haz **hasta 3 preguntas** concretas al usuario antes de delegar, cada una con un valor por defecto propuesto. Si el usuario pidió avanzar, delega con supuestos.

## 2. Delegar el diseño

Lanza el subagente con la herramienta Agent, tipo `aws-sap-architect:aws-sap-architect` (si ese nombre no existe, `aws-sap-architect`). En el prompt incluye:

- `Modo: diseño. Sigue el procedimiento ${CLAUDE_SKILL_DIR}/procedimiento.md y usa la plantilla ${CLAUDE_SKILL_DIR}/assets/plantilla-diseno.md (ADR: ${CLAUDE_SKILL_DIR}/assets/plantilla-adr.md).`
- Los requisitos, supuestos acordados y respuestas del usuario, textuales.
- Las rutas de contexto del paso 1.
- Si puede leer una cuenta AWS real y con qué servidor MCP, según lo que diga el usuario o el CLAUDE.md del proyecto. Si no está claro, que no lea ninguna cuenta.
- La carpeta de salida (por defecto `docs/arquitectura/`).

## 3. Revisión independiente

Cuando el arquitecto termine, lanza `aws-sap-architect:aws-sap-reviewer` (o `aws-sap-reviewer`) con las rutas de los entregables y los requisitos originales.

- Si hay hallazgos **Crítico** o **Alto**, devuélvelos al arquitecto (continúa el mismo subagente si puedes; si no, lanza uno nuevo con las rutas y los hallazgos) para que corrija. Máximo 2 rondas.
- Los hallazgos Medio y Bajo que no se corrijan se informan al usuario.

## 4. Validar el diagrama

Si se generó un `.drawio`, comprueba que el XML esté bien formado, por ejemplo con `python -c "import sys, xml.dom.minidom as m; m.parse(sys.argv[1])" <archivo>`. Si falla, devuélvelo al arquitecto para que lo corrija.

## 5. Presentar

Al usuario: qué se diseñó y la decisión principal, rutas de los archivos, alternativas descartadas en una línea cada una, riesgos principales, lo que quedó [no verificado], preguntas abiertas y el veredicto del revisor. No pegues el documento completo.
