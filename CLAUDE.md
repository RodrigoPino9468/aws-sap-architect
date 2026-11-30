# aws-sap-architect: instrucciones para mantener este repo

Repo personal: marketplace de Claude Code (`.claude-plugin/marketplace.json`) con un plugin en `plugins/aws-sap-architect/`. Todo el contenido está en español; nombres de servicios AWS, APIs y código en inglés.

## Reglas

- El plugin **nunca crea, modifica ni borra nada en AWS**. No agregues herramientas, procedimientos ni ejemplos que lo hagan.
- `_local/` está en `.gitignore` y no se publica nunca. Antes de cada commit, revisa que no entren datos de trabajo: nombres de clientes, números de cuenta reales, rutas o perfiles de una máquina.
- Commits con la identidad local del repo (`git config user.email`), no la global.

## El contrato del guardia vive en tres lugares

Si cambias qué operaciones se permiten o bloquean, actualiza los tres juntos y corre las pruebas:

1. `plugins/aws-sap-architect/hooks/readonly_guard.py`: la implementación.
2. `plugins/aws-sap-architect/agents/aws-sap-architect.md`, sección "Contrato del guardia": lo que el agente sabe para no perder intentos.
3. `plugins/aws-sap-architect/references/descubrimiento.md`: los comandos de inventario deben cumplir el contrato.

## Pruebas

```shell
python -m unittest discover -s tests -v
claude plugin validate plugins/aws-sap-architect
claude plugin validate .
```

Prueba de punta a punta sin tocar AWS: `tests/fake_aws_mcp.py` simula `call_aws`. Se carga con `--mcp-config` y el plugin con `--plugin-dir`.

## Corpus

`plugins/aws-sap-architect/references/` se destiló de `research/` el 2026-11-29. Cada archivo indica su fecha. Revisar la tabla de ciclo de vida cada trimestre (AWS anuncia cierres por lotes) y todo el corpus después de re:Invent.
