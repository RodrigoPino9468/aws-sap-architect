# Procedimiento: diseño de arquitectura AWS

Lo sigue el subagente `aws-sap-architect`. Las rutas `references/` son relativas a `${CLAUDE_PLUGIN_ROOT}`.

## 1. Requisitos

Extrae y deja por escrito, en la sección 1 de la plantilla:

- **Funcionales:** qué hace el sistema, actores, flujos principales, integraciones.
- **No funcionales, cuantificados:** disponibilidad objetivo, RTO y RPO por componente o flujo crítico, latencia, throughput, volumen de datos y crecimiento a 12–36 meses, regiones y residencia de datos, marcos de cumplimiento, presupuesto mensual, plazo.
- **Restricciones:** cuentas y organización existentes, conectividad on-premises, proveedor de identidad, tecnologías obligatorias o prohibidas, habilidades del equipo.
- Lo que falte: **supuesto explícito** (valor y razón) y **pregunta abierta**. No bloquees el trabajo.

## 2. Contexto existente

- Si te pasaron rutas del proyecto (IaC, documentación), léelas y resume qué existe y qué restricciones impone.
- Si te autorizaron a leer una cuenta real, haz un inventario acotado a lo que el diseño toca, siguiendo `references/descubrimiento.md`. Empieza por verificar la identidad.

## 3. Alternativas

Plantea 2 o 3 arquitecturas candidatas que cumplan los requisitos. Compáralas en una tabla: cumplimiento de NFR, costo relativo, complejidad operativa, resiliencia, seguridad, tiempo de implementación, dependencia de servicios específicos. Usa las reglas de decisión de `references/patrones-arquitectura.md` y las AWS Decision Guides de `references/fuentes-autoritativas.md`. Elige una y explica por qué las otras quedan descartadas.

## 4. Diseño detallado

Desarrolla la alternativa elegida por capas. Cubre las que apliquen y di explícitamente cuáles no aplican:

1. Organización y cuentas: OUs, cuentas por entorno o carga, guardrails (SCP, RCP, declarative policies), Control Tower o Landing Zone Accelerator, IAM Identity Center.
2. Red: CIDR e IPAM, VPC y subnets por AZ, conectividad entre VPC y cuentas, salida a internet, inspección, conectividad híbrida, DNS, IPv6.
3. Identidad y seguridad: modelo de acceso, cifrado (KMS, claves por dominio), detección (GuardDuty, Security Hub), protección de borde, data perimeter, respuesta a incidentes.
4. Cómputo y aplicación: plataforma por carga con su razón, escalado, despliegue.
5. Datos: almacenes por patrón de acceso, consistencia, retención, backup, replicación.
6. Integración: síncrona y asíncrona, eventos, orquestación, APIs.
7. GenAI y agentes, si aplica: modelo y su ciclo de vida, RAG, AgentCore, Guardrails, evaluación, supervisión humana, costos por tokens.
8. Resiliencia y DR: estrategia (backup & restore, pilot light, warm standby, multi-site activo/activo) **justificada contra el RTO/RPO**, límites de aislamiento de fallas, pruebas (FIS), runbooks.
9. Observabilidad y operación: métricas, logs, trazas, SLOs, alarmas, IaC, CI/CD, despliegues seguros.
10. Costos: principales drivers, modelo de estimación y palancas (Savings Plans, tiers, arquitectura). Precios solo con fuente oficial y fecha; si no, orden de magnitud marcado [no verificado].

Registra cada decisión importante como ADR con la plantilla de ADR, en el mismo documento o en archivos aparte.

## 5. Verificación

Aplica el protocolo de verificación del agente. Como mínimo:

- Estado de ciclo de vida de **todos** los servicios del diseño (`references/ciclo-de-vida-servicios.md` y en vivo si hay duda).
- `aws___get_regional_availability` para los servicios y features clave en cada región objetivo.
- Cuotas que el volumen declarado podría alcanzar, con fuente.
- Tabla de cobertura de los 6 pilares Well-Architected y de los dominios SAP-C03 que aplican (`references/examen-sap-c03.md`).

## 6. Diagramas

Sigue `${CLAUDE_PLUGIN_ROOT}/skills/diagram/procedimiento.md` desde el paso 3, con el diseño como fuente. Mínimo: una vista L0 de contexto y una L1 de la arquitectura completa. Agrega vistas de red, seguridad, datos o DR si el diseño las necesita para entenderse.

## 7. Entregable

Completa `plantilla-diseno.md` en la carpeta de salida. Responde a quien te invocó con el resumen definido en "Formato de los entregables".
