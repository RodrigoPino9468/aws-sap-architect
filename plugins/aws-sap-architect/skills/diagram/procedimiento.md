# Procedimiento: diagramas de arquitectura AWS

Lo sigue el subagente `aws-sap-architect`, también como paso final de los modos diseño y revisión. Las rutas `references/` son relativas a `${CLAUDE_PLUGIN_ROOT}`.

## 1. Inventario (solo si la fuente es una cuenta real)

Sigue `references/descubrimiento.md`:

1. Verifica la identidad (`aws sts get-caller-identity`) y que sea la cuenta autorizada.
2. Arma el informe de cobertura: regiones habilitadas, si existe un agregador o recorder de AWS Config, si Resource Explorer ya tiene índice y vista, y qué stacks de CloudFormation hay. No habilites ni crees nada: si una fuente no existe, anótala como no disponible.
3. Obtén el inventario con la fuente más completa disponible y completa las relaciones con operaciones `describe-*`, `get-*` y `list-*`.

## 2. Modelo intermedio

Si la fuente es IaC, extrae recursos y relaciones del código. Si es un diseño, tómalos del documento.

Construye el modelo JSON con el esquema de `references/descubrimiento.md` (nodos, grupos y aristas, cada uno con `evidence` y `confidence`: `declared`, `observed` o `inferred`) y guárdalo como `modelo-<nombre>.json` en la carpeta de salida. Es la fuente de verdad del diagrama: todo lo que se dibuja sale del modelo.

No pongas en el modelo valores de variables de entorno, secretos, datos personales ni contenido de datos.

## Alcance de la verificación en este modo

Un diagrama representa su fuente; no agrega afirmaciones. No consultes la documentación para validar decisiones de la fuente (eso es trabajo de los modos diseño y revisión). Consúltala solo si dudas de cómo se dibuja un servicio: si es global, regional o por AZ, dentro de qué grupo va, o qué forma oficial le corresponde. Si la fuente es una descripción del usuario, completa lo que falte con supuestos explícitos en la leyenda, sin investigarlos.

## 3. Vistas

- **L0, contexto:** el sistema como una caja, actores, sistemas externos y cuentas o regiones a alto nivel.
- **L1, arquitectura:** servicios principales agrupados por cuenta, región, VPC, AZ y subnet, con los flujos principales.
- **L2, por dominio (si se piden o hacen falta):** red (VPC, subnets, rutas, TGW, endpoints, conectividad híbrida), seguridad (límites de confianza, IAM, cifrado, inspección), datos (almacenes, replicación, flujos), DR (región primaria y secundaria, replicación, failover).

Máximo de 25 a 40 iconos por vista. Si hay más, divide por cuenta, región, VPC o dominio, o agrupa recursos iguales (por ejemplo, "12 × Lambda" en una sola forma) e indícalo en la leyenda.

## 4. Generar el draw.io

Sigue `references/diagramas-drawio.md`: estructura del archivo, estilos exactos de grupos e iconos `mxgraph.aws4`, reglas de anidamiento (cada recurso dentro de su grupo), coordenadas y aristas con etiqueta. Una página por vista dentro del mismo `.drawio`, o un archivo por vista si son muchas.

Cada página lleva leyenda y metadatos: cuenta (sin datos sensibles), regiones, fecha, fuente del inventario (cuenta, IaC o diseño) y cómo distinguir lo observado de lo inferido (por ejemplo, aristas inferidas punteadas).

## 5. Autocontrol

Antes de entregar, revisa el XML que escribiste:

- Cada `mxCell` tiene un `id` único, y cada `parent` y cada `source`/`target` apunta a un `id` existente.
- Los recursos con subnet están dentro de su subnet, las subnets dentro de su AZ y VPC, y las VPC dentro de su región y cuenta.
- Todo nodo del diagrama existe en el modelo, y los nombres de shape están en `references/diagramas-drawio.md`. Si usas uno que no figura ahí, márcalo en la respuesta como [no verificado].
- El XML no tiene caracteres sin escapar (`&`, `<`, `>` y comillas dentro de atributos).

## 6. Entregable

Rutas de los `.drawio` y del modelo JSON, qué muestra cada vista, la cobertura (qué no se pudo ver y por qué) y lo inferido.
