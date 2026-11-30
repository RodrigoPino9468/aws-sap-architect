---
name: diagram
description: Genera diagramas de arquitectura AWS en draw.io (editables, con iconos y grupos oficiales de AWS) a partir de una cuenta real leída en solo lectura, de IaC (Terraform, CloudFormation, CDK) o de un diseño o descripción. Úsala cuando pidan diagramar, dibujar o "llevar a diagrama" una arquitectura AWS o la infraestructura de una cuenta, o generar vistas de red, seguridad, datos o DR.
argument-hint: "[qué diagramar: cuenta, ruta de IaC o diseño]"
---

# Diagramas de arquitectura AWS

Coordinas desde la conversación principal. El inventario y el diagrama los hace el subagente `aws-sap-architect`. **No llames tú a herramientas MCP de AWS durante esta skill:** todo acceso a cuentas ocurre dentro del subagente, protegido por el guardia de solo lectura.

Pedido del usuario: $ARGUMENTS

## 1. Definir la fuente y las vistas

- **Fuente:** cuenta real (servidor MCP y cuenta según el pedido o el CLAUDE.md del proyecto; si no está claro, pregunta), rutas de IaC, o un diseño o descripción.
- **Alcance:** cuentas, regiones, VPC o cargas a incluir. En cuentas grandes conviene acotar.
- **Vistas:** por defecto L0 (contexto) y L1 (arquitectura completa). Opcionales: red, seguridad, datos, DR.

## 2. Delegar

Lanza el subagente con la herramienta Agent, tipo `aws-sap-architect:aws-sap-architect` (si no existe, `aws-sap-architect`). En el prompt incluye:

- `Modo: diagrama. Sigue el procedimiento ${CLAUDE_SKILL_DIR}/procedimiento.md.`
- Fuente, alcance, vistas pedidas y, si aplica, el servidor MCP y la cuenta autorizados.
- La carpeta de salida (por defecto `docs/arquitectura/`).

## 3. Validar

- Comprueba que cada `.drawio` sea XML bien formado: `python -c "import sys, xml.dom.minidom as m; m.parse(sys.argv[1])" <archivo>`. Si falla, devuélvelo al subagente para corregirlo.
- Si el usuario pidió revisión, o si el diagrama sale de una cuenta real con más de 40 recursos, lanza `aws-sap-architect:aws-sap-reviewer` (o `aws-sap-reviewer`) para contrastar diagrama y modelo.

## 4. Presentar

Rutas de los `.drawio` y del modelo JSON, qué muestra cada vista, la cobertura del inventario (qué no se pudo ver) y cómo abrirlos: draw.io Desktop, diagrams.net o la extensión de draw.io para VS Code. Exportar a PNG/SVG/PDF es opcional y lo hace el usuario con el CLI de draw.io Desktop (comando en `${CLAUDE_PLUGIN_ROOT}/references/diagramas-drawio.md`).
