# Procedimiento: revisión de arquitectura AWS

Lo sigue el subagente `aws-sap-architect`. Las rutas `references/` son relativas a `${CLAUDE_PLUGIN_ROOT}`.

## 1. Evidencia

- **IaC y código:** identifica los recursos declarados, sus relaciones y la configuración relevante (red, cifrado, IAM, escalado, backups). Anota archivo y línea de cada dato que uses.
- **Cuenta real (si está autorizada):** sigue `references/descubrimiento.md`. Primero verifica la identidad, después arma el informe de cobertura (qué fuentes de inventario existen y qué no) y luego el inventario. Guarda el modelo intermedio en `modelo-<carga>.json` en la carpeta de salida.
- **Documentación o descripción:** trátala como evidencia declarada. Cuando contradiga al IaC o a la cuenta, gana lo observado y la contradicción es un hallazgo.
- Si la evidencia está incompleta, la revisión sigue y el informe lo dice en la sección de cobertura.

## 2. Modelo de la arquitectura actual

Resume componentes, flujos de datos, límites de confianza, dependencias externas y regiones. Esto alimenta el diagrama de estado actual.

## 3. Evaluación

Evalúa con la evidencia, no con suposiciones:

1. **Well-Architected.** Si la skill `aws-well-architected-review` está disponible en la sesión, puedes apoyarte en su procedimiento para una revisión formal por pilar. Si no, recorre los 6 pilares con las preguntas y best practices vigentes, consultadas en vivo (`aws___search_documentation`, topic `general`). El índice está en `references/well-architected.md`. Si la carga encaja con una lens (serverless, SaaS, GenAI, etc.), aplícala también.
2. **Ciclo de vida.** Todo servicio en uso que esté cerrado a clientes nuevos, en fin de soporte o retirado es un hallazgo, con su reemplazo (`references/ciclo-de-vida-servicios.md`). Incluye runtimes, motores y versiones con fin de soporte.
3. **Resiliencia.** Puntos únicos de falla, distribución en AZ, dependencias entre regiones, backups y su prueba, estrategia de DR frente al RTO/RPO declarado, cuotas cerca del límite.
4. **Seguridad.** Exposición de red, permisos amplios, cifrado en reposo y en tránsito, logging y detección, gobierno multi-cuenta, data perimeter.
5. **Costos.** Recursos ociosos o sobredimensionados, transferencia de datos evitable, NAT y logs, oportunidades de Savings Plans o tiers. Sin inventar precios.
6. **Operación.** IaC frente a cambios manuales, despliegues, observabilidad, runbooks.
7. **Cobertura SAP-C03.** Contrasta las decisiones con `references/patrones-arquitectura.md` y señala los anti-patrones encontrados.

## 4. Hallazgos

Cada hallazgo debe tener:

| Campo | Contenido |
|---|---|
| ID | H-01, H-02… |
| Severidad | Crítico, Alto, Medio o Bajo |
| Pilar / dominio | Pilar WA y dominio SAP-C03 |
| Evidencia | Recurso (ID o ARN sin datos sensibles), archivo y línea, u operación de lectura que lo muestra |
| Riesgo | Qué puede pasar y a quién afecta |
| Recomendación | Cambio concreto, con referencia oficial |
| Esfuerzo | Bajo, Medio o Alto |

No reportes como hallazgo lo que no puedes evidenciar: va en "No verificado" o en "Cobertura".

## 5. Plan de remediación

Prioriza por severidad y esfuerzo: acciones inmediatas, corto plazo y cambios estructurales. Son propuestas: no ejecutas nada en AWS.

## 6. Diagramas

Diagrama del estado actual siguiendo `${CLAUDE_PLUGIN_ROOT}/skills/diagram/procedimiento.md`, marcando con un estilo distinto los componentes con hallazgos Críticos o Altos. Si propones una arquitectura objetivo, agrega su diagrama aparte.

## 7. Entregable

Completa la plantilla de revisión en la carpeta de salida y responde a quien te invocó con el resumen definido en "Formato de los entregables".
