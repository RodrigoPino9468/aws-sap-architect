---
name: review
description: Revisa o audita una arquitectura AWS existente con nivel SAP-C03, a partir de código, IaC (Terraform, CloudFormation, CDK), documentación o una cuenta real leída en solo lectura, y entrega hallazgos priorizados con evidencia y un plan de remediación. Úsala cuando pidan revisar, auditar, evaluar o diagnosticar una arquitectura AWS, buscar riesgos, puntos únicos de falla, brechas de seguridad, desperdicio de costos o preparación para DR.
argument-hint: "[qué revisar: ruta, repositorio, cuenta o descripción]"
---

# Revisión de arquitectura AWS

Coordinas desde la conversación principal. La revisión la hace el subagente `aws-sap-architect` y la valida `aws-sap-reviewer`. **No llames tú a herramientas MCP de AWS durante esta skill:** todo acceso a cuentas ocurre dentro de los subagentes, protegidos por el guardia de solo lectura.

Pedido del usuario: $ARGUMENTS

## 1. Definir alcance y evidencia

- Qué se revisa: carga de trabajo, cuentas, regiones, entornos.
- Fuentes de evidencia: rutas de IaC o código, documentos, y si corresponde una cuenta real. Para una cuenta real, el servidor MCP y la cuenta salen del pedido del usuario o del CLAUDE.md del proyecto. Si no está claro cuál usar, pregúntalo antes de delegar.
- Enfoque, si el usuario lo pidió: seguridad, resiliencia/DR, costos, preparación para producción, migración, o completa.

## 2. Delegar la revisión

Lanza el subagente con la herramienta Agent, tipo `aws-sap-architect:aws-sap-architect` (si no existe, `aws-sap-architect`). En el prompt incluye:

- `Modo: revisión. Sigue el procedimiento ${CLAUDE_SKILL_DIR}/procedimiento.md y usa la plantilla ${CLAUDE_SKILL_DIR}/assets/plantilla-revision.md.`
- Alcance, enfoque, rutas de evidencia y, si aplica, el servidor MCP y la cuenta autorizados.
- Requisitos conocidos de la carga (RTO/RPO, disponibilidad, cumplimiento), si el usuario los dio.
- La carpeta de salida (por defecto `docs/arquitectura/`).

## 3. Validación independiente

Lanza `aws-sap-architect:aws-sap-reviewer` (o `aws-sap-reviewer`) sobre el informe. Si encuentra hallazgos mal fundados o errores **Crítico** o **Alto**, devuélveselos al arquitecto para corregir. Máximo 2 rondas.

## 4. Validar el diagrama

Si se generó un `.drawio`, comprueba que el XML esté bien formado (`python -c "import sys, xml.dom.minidom as m; m.parse(sys.argv[1])" <archivo>`).

## 5. Presentar

Al usuario: veredicto general, cantidad de hallazgos por severidad, los críticos y altos en una línea cada uno, rutas de los archivos, lo que no se pudo revisar (cobertura) y el veredicto del revisor. No pegues el informe completo.
