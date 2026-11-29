# 02 — Corpus de conocimiento autoritativo: arquitectura AWS a nivel SAP-C03

- **Fecha de captura:** 2026-11-26. Todo lo de este documento se verificó en la web ese día, sin llamar a cuentas AWS.
- **Uso:** es el corpus que el agente de arquitectura consulta antes de diseñar o revisar. Cada fila trae su URL y su fecha. Si la página no tiene fecha, se anota "sin fecha visible" y la fecha de captura pasa a ser la referencia.
- **Etiquetas:**
  - **[oficial]**: dato leído en una página de AWS (aws.amazon.com, docs.aws.amazon.com, blogs o What's New de AWS, builder.aws.com, github.com/aws-samples o awslabs).
  - **[terceros]**: fuente que no es de AWS.
  - **[no verificado]**: dato que sale sólo de un resumen de búsqueda, de una inferencia o de una página que no se pudo abrir.

---

## 0. Cambios recientes que rompen supuestos

Si el agente aprendió AWS antes de 2026, estos cambios lo pueden llevar a error:

1. **Well-Architected Framework reorganizado el 2026-11-16.**
   - Los 6 *pillar whitepapers* se fusionaron en un solo documento con dos secciones: **Cloud Foundations** (45 best practices en 7 *capabilities*) y **Cloud Workloads** (216 best practices; antes eran 307).
   - Las URL viejas `/<pilar>-pillar/` redirigen a `/wellarchitected/latest/framework/<pilar>.html`.
   - Se retiraron las best practices de estrategia, personas y procesos, y también las referencias a servicios cerrados a clientes nuevos. [oficial]
2. **Existe un AWS Well-Architected Agent (preview), lanzado el 2026-10-01.**
   - Revisa cuentas de forma continua y revisa IaC (CloudFormation y Terraform) bajo demanda, a través de la API `wellarchitected`. [oficial]
3. **El examen SAP-C03 está vigente desde el 2026-11-17.**
   - SAP-C02 se usó hasta el 2026-11-16.
   - El examen agrega GenAI y agentes (Bedrock, AgentCore, KB y RAG, Guardrails), RCPs, criptografía post-cuántica en KMS, VPC Lattice, Cloud WAN y AWS Transform, entre otros. [oficial]
4. **Lotes trimestrales de cierres.** Desde 2026, AWS publica a fin de marzo, junio y septiembre tandas de servicios que pasan a *Maintenance* (cerrados a clientes nuevos) o a *Sunset*. Algunos se usan mucho en diseños: App Runner, Kendra, Q Business, Bedrock Agents "Classic", Migration Hub, Snow Family, CloudTrail Lake, Audit Manager y Simple AD (detalle en §4). [oficial]
5. **Renombres:**
   - Application Migration Service → **AWS Transform MGN** (junio de 2026).
   - El Security Hub anterior → **Security Hub CSPM**; hay un **AWS Security Hub** unificado nuevo (GA en diciembre de 2025).
   - Route 53 Resolver → **Route 53 VPC Resolver**.
   - AWS CodeCommit **volvió a GA** el 2025-11-24.
   - Todos [oficial] (detalle en §2 y §4).
6. **Whitepapers que ya no existen como tales.** Su URL redirige a la documentación del servicio o al Framework: Hybrid Connectivity, PrivateLink, Hybrid Cloud DNS Options, Advanced Multi-AZ Resilience Patterns, AWS Security Incident Response Guide y CAF for AI (§2). [oficial]

---

## 1. AWS Well-Architected Framework

### 1.1 Versión vigente

| Ítem | Dato | URL | Tag |
|---|---|---|---|
| Framework (documento único) | **Last updated: November 16, 2026** | https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html | [oficial] |
| Release notes | La entrada del 11-16-2026 describe: consolidación de los 6 pilares en un documento, *best practice overhaul* con plantilla estándar, la sección nueva Cloud Foundations, la sección Cloud Workloads y una sección nueva de conceptos | https://docs.aws.amazon.com/wellarchitected/latest/framework/release-notes.html | [oficial] |
| Blog del anuncio | "Announcing updates to the AWS Well-Architected Framework", 16-NOV-2026 | https://aws.amazon.com/blogs/architecture/announcing-updates-to-the-aws-well-architected-framework-3/ | [oficial] |
| Portada de la documentación | Dice "Framework (new!)", "Updated 11-16-2026" y lista todos los lenses por categoría | https://docs.aws.amazon.com/wellarchitected/ | [oficial] |
| Página del programa | Pilares, lenses destacados, partners, WA Tool | https://aws.amazon.com/architecture/well-architected/ | [oficial] |
| PDF | Framework completo | https://docs.aws.amazon.com/pdfs/wellarchitected/latest/framework/wellarchitected-framework.pdf | [oficial] |

**Versiones anteriores congeladas** (sirven para comparar o para revisiones que se hicieron con una versión vieja), todas [oficial]:

| Versión | Fecha | URL |
|---|---|---|
| v13 | 2024-11-06 | https://docs.aws.amazon.com/wellarchitected/2024-11-06/framework/welcome.html |
| v12 | 2024-06-27 | https://docs.aws.amazon.com/wellarchitected/2024-06-27/framework/welcome.html |
| v11 | 2023-10-03 | https://docs.aws.amazon.com/wellarchitected/2023-10-03/framework/welcome.html |
| v10 | 2023-04-10 | https://docs.aws.amazon.com/wellarchitected/2023-04-10/framework/welcome.html |
| v9 | 2022-03-31 | https://docs.aws.amazon.com/wellarchitected/2022-03-31/framework/welcome.html |

La versión del 2026-11-16 no lleva número "v14" en la página. Llamarla v14 es inferencia. [no verificado]

### 1.2 Estructura nueva: Cloud Foundations y Cloud Workloads

Según el blog del 2026-11-16 [oficial]:

- **Cloud Foundations.** Reúne las decisiones de cuenta y organización que todos los workloads heredan.
  - Son **45 best practices en 7 capabilities**: Multi-account environment; Identity and access management; Central observability management; Resource and inventory management; Security and compliance; Cloud financial management; Networking and connectivity.
  - 33 de esas best practices vienen de los pilares.
  - Son nuevas: monitoreo centralizado de eventos, un registro auditable del inventario cloud y DNS centralizado.
  - URL: https://docs.aws.amazon.com/wellarchitected/latest/framework/cloud-foundations.html
- **Cloud Workloads.** Contiene los 6 pilares aplicados a cada workload: **216 best practices** (antes eran 307) "with no loss of technical coverage".
  - URL: https://docs.aws.amazon.com/wellarchitected/latest/framework/workloads.html
- **Novedades por pilar:**

  | Pilar | Qué cambió |
  |---|---|
  | Operational Excellence | Sigue el ciclo de operaciones. Agrega rollouts de dependencias externas y el uso de asistentes o agentes de IA con validación y un dueño humano. |
  | Security | Root, sign-in, guardrails, break-glass, logging central y *forensic readiness* pasan a Foundations. Agrega permisos centralizados del workload, métricas de detección y *secure coding*. |
  | Reliability | Subnets, hub-and-spoke y rangos que no se solapan pasan a Foundations. Agrega *cyber resilience* de backups (ransomware). |
  | Performance Efficiency | Elección de arquitectura con KPIs. Fusiona compute configuration con compute selection, y load testing con evaluación de rendimiento. |
  | Cost Optimization | Lo de nivel cuenta (estructura, atribución, herramientas de billing, controles) pasa a Foundations. Agrega IA generativa para eficiencia operativa. |
  | Sustainability | Usar el método o modelo de ML menos intensivo que cumpla. Usar datos de carbono (Sustainability Console/API y Data Exports). |

- **Retirados:** las best practices de estrategia de negocio, personas y procesos organizacionales. Según AWS, el motivo es que no se pueden verificar contra la configuración ni la telemetría, lo que impide automatizar las revisiones con agentes.
- **Servicios en las referencias:** se quitaron los que no aceptan clientes nuevos o llegaron a fin de soporte.
- **Para revisar en WA Tool con el contenido nuevo**, la página del Framework ofrece dos *custom lenses* en JSON que se importan con `ImportLens` [oficial]:
  - Cloud Foundations: https://github.com/aws-samples/sample-well-architected-custom-lens/blob/main/well-architected-framework/cloud-foundations.json
  - Cloud Workloads: https://github.com/aws-samples/sample-well-architected-custom-lens/blob/main/well-architected-framework/well-architected-framework.json
  - Repo: https://github.com/aws-samples/sample-well-architected-custom-lens
- **Pendiente:** no está confirmado si el lens por defecto "AWS Well-Architected Framework" de WA Tool ya trae la versión 2026-11-16 o sigue en la v13. [no verificado]

### 1.3 Los 6 pilares (URL vigentes)

| Pilar | URL vigente (2026-11-16) | URL antigua (redirige) | Tag |
|---|---|---|---|
| Operational Excellence | https://docs.aws.amazon.com/wellarchitected/latest/framework/operational-excellence.html | …/operational-excellence-pillar/welcome.html | [oficial] |
| Security | https://docs.aws.amazon.com/wellarchitected/latest/framework/security.html | …/security-pillar/welcome.html | [oficial] |
| Reliability | https://docs.aws.amazon.com/wellarchitected/latest/framework/reliability.html | …/reliability-pillar/welcome.html | [oficial] |
| Performance Efficiency | https://docs.aws.amazon.com/wellarchitected/latest/framework/performance-efficiency.html | …/performance-efficiency-pillar/welcome.html | [oficial] (no probé la redirección) |
| Cost Optimization | https://docs.aws.amazon.com/wellarchitected/latest/framework/cost-optimization.html | …/cost-optimization-pillar/welcome.html | [oficial] |
| Sustainability | https://docs.aws.amazon.com/wellarchitected/latest/framework/sustainability.html | …/sustainability-pillar/sustainability-pillar.html | [oficial] (no probé la redirección) |

### 1.4 Lenses oficiales vigentes (catálogo completo al 2026-11-26)

**Fuente del listado:** la portada https://docs.aws.amazon.com/wellarchitected/ [oficial], que los agrupa en AI Guidance, Industry, Technology, Operations and Migration, y Data and Sovereignty. Un lens que no aparezca ahí no cuenta como vigente.

**Cómo se obtuvieron las fechas:** de la página "Document revisions" o "Release notes" de cada lens. La fecha que se muestra es la de la **última revisión**.

**Columna "Lens Catalog"** (tabla de https://docs.aws.amazon.com/wellarchitected/latest/userguide/lens-catalog.html):
- **Sí:** el lens viene incorporado en WA Tool.
- **No:** se usa como *custom lens* (JSON importable) o sólo como documento.

Base de todas las URL: `https://docs.aws.amazon.com/wellarchitected/latest/`

| Categoría | Lens | URL (sufijo) | Última revisión | Qué fue ese cambio | Lens Catalog | Tag |
|---|---|---|---|---|---|---|
| AI | **Generative AI Lens** | generative-ai-lens/generative-ai-lens.html | **2025-11-19** | Versión nueva: sección de agentic AI y 8 escenarios | Sí | [oficial] |
| AI | **Agentic AI Lens** | agentic-ai-lens/agentic-ai-lens.html | **2026-06-10** | Publicación inicial | No | [oficial] |
| AI | **Responsible AI Lens** | responsible-ai-lens/responsible-ai-lens.html | 2025-11-19 | Publicación inicial | No | [oficial] |
| AI | **Machine Learning Lens** | machine-learning-lens/machine-learning-lens.html | 2025-11-19 | Versión nueva: reescritura de todas las best practices | Sí | [oficial] |
| Industry | Financial Services Industry Lens | financial-services-industry-lens/financial-services-industry-lens.html | 2026-01-27 | Actualización mayor: GenAI en todos los pilares | Sí | [oficial] |
| Industry | Games Industry Lens | games-industry-lens/games-industry-lens.html | 2025-12-09 | Versión nueva | No | [oficial] |
| Industry | Government Lens | government-lens/government-lens.html | 2024-01-10 | Actualización menor: custom lens y planes de mejora | Sí | [oficial] |
| Industry | Healthcare Industry Lens | healthcare-industry-lens/healthcare-industry-lens.html | 2022-11-17 | Publicación inicial; no se actualizó después | Sí | [oficial] |
| Industry | Life Sciences Lens | life-sciences-lens/life-sciences-lens.html | 2025-12-30 (fecha de publicación de la portada) | No pude abrir su página de revisiones | No | [oficial] |
| Industry | Telco Lens | telco-lens/telco-lens.html | **2026-11-11** (v1.1) | Reemplaza la guía de Fargate y App Mesh por EKS | No | [oficial] |
| Industry | Streaming Media Lens | streaming-media-lens/streaming-media-lens.html | 2026-09-11 | Revamp a gran escala: 57 BPs y modelo de madurez de 5 niveles | No | [oficial] |
| Industry | Video Streaming Advertising Lens | video-streaming-advertising-lens/video-streaming-advertising-lens.html | 2026-11-10 | Versión nueva: escenarios de agentic ads | No | [oficial] |
| Industry | Supply Chain Lens | supply-chain-lens/supply-chain-lens.html | 2025-09-09 | Publicación inicial | No | [oficial] |
| Industry | Modern Industrial Data Technology Lens | modern-industrial-data-technology-lens/modern-industrial-data-technology-lens.html | 2025-10-30 | Publicación inicial | No | [oficial] |
| Industry | Connected Mobility Lens | connected-mobility-lens/connected-mobility-lens.html | 2024-01-03 | Publicación inicial | Sí | [oficial] |
| Technology | **Serverless Applications Lens** | serverless-applications-lens/welcome.html | **2022-07-14** ⚠️ | Actualización mayor de 2022. Es vieja: contrastar los servicios con §4 | Sí | [oficial] |
| Technology | Container Build Lens | container-build-lens/container-build-lens.html | 2022-10-20 ⚠️ | Publicación inicial | Sí | [oficial] |
| Technology | Data Analytics Lens ("Analytics Lens") | analytics-lens/analytics-lens.html | 2023-12-22 | Actualización mayor | Sí | [oficial] |
| Technology | IoT Lens | iot-lens/iot-lens.html | 2025-07-02 | Actualización mayor. ⚠️ Varios servicios IoT se retiraron después (§4) | Sí | [oficial] |
| Technology | **SaaS Lens** | saas-lens/saas-lens.html | 2023-04-04 | Agrega sostenibilidad | Sí | [oficial] |
| Technology | High Performance Computing Lens | high-performance-computing-lens/high-performance-computing-lens.html | 2025-06-23 | Actualización mayor | No en la tabla del Catalog; la página del lens sí lo menciona (discrepancia) | [oficial] |
| Technology | **Hybrid Networking Lens** | hybrid-networking-lens/hybrid-networking-lens.html | **2026-02-02** | Actualización mayor. Reemplaza en la práctica al whitepaper Hybrid Connectivity | No | [oficial] |
| Technology | End User Computing Lens | end-user-computing-lens/end-user-computing-lens.html | 2025-09-18 | Publicación inicial | No | [oficial] |
| Technology | DevOps Guidance | devops-guidance/devops-guidance.html | 2023-09-20 | Publicación inicial | Sí ("DevOps") | [oficial] |
| Ops & Migration | **SAP Lens** | sap-lens/sap-lens.html | 2023-04-06 (publicado el 2022-10-04) | Actualización menor: links | Sí | [oficial] |
| Ops & Migration | Microsoft Workloads Lens | microsoft-workloads-lens/microsoft-workloads-lens.html | 2026-02-02 | Publicación inicial | No | [oficial] |
| Ops & Migration | **Migration Lens** | migration-lens/migration-lens.html | 2024-01-24 | Publicación inicial. ⚠️ Es anterior a AWS Transform | Sí | [oficial] |
| Ops & Migration | **Mergers and Acquisitions Lens** | mergers-and-acquisitions-lens/mergers-and-acquisitions-lens.html | 2024-05-15 | Publicación inicial | Sí | [oficial] |
| Ops & Migration | Management and Governance Cloud Environment Guide | management-and-governance-guide/management-and-governance-cloud-environment-guide.html | 2022-11-17 (publicado el 2021-11-22) | Actualización menor | — (es guía, no lens) | [oficial] |
| Data & Sovereignty | **Digital Sovereignty Lens** | digital-sovereignty-lens/digital-sovereignty-lens.html | 2026-09-15 | Publicación inicial | No | [oficial] |
| Data & Sovereignty | Data Residency with Hybrid Cloud Services Lens | data-residency-hybrid-cloud-services-lens/data-residency-with-hybrid-cloud-services-lens.html | 2025-04-03 | Publicación inicial | No | [oficial] |
| Data & Sovereignty | Māori Data Lens | maori-data-lens/maori-lens.html | 2024-08-01 | Publicación inicial | No | [oficial] |

**Notas sobre los lenses:**

- **Prioridad para SAP-C03:**
  - Generative AI, Agentic AI y Responsible AI (dominio 1.2 y 2.5).
  - SaaS y Serverless (multi-tenant y event-driven).
  - Hybrid Networking (1.3 y 1.4).
  - Migration y M&A (4.1 y 2.3).
  - Financial Services y Digital Sovereignty (data residency, 2.4).
  - Container Build y DevOps Guidance (5.1 y 5.2).
- **Antigüedad:** Serverless, Container Build, Healthcare, SAP y SaaS no se actualizan desde 2022–2023. Pueden recomendar servicios que hoy están en Maintenance o Full Shutdown, como App Mesh o Cloud9. El agente debe cruzarlos siempre con §4.
- **Lenses pedidos que no existen con ese nombre:**
  - No hay un "Agentic lens" aparte del **Agentic AI Lens**.
  - "Data Analytics" es el **Analytics Lens**.
  - "DevOps Guidance" es guía, aunque en WA Tool aparece como lens "DevOps".
- **FTR lens:** se quitó de WA Tool el 2022-12-14 (release notes del user guide). [oficial]

### 1.5 Guías no-lens de Well-Architected (siguen listadas)

| Título | URL | Fecha | Tag |
|---|---|---|---|
| Reducing the Scope of Impact with Cell-Based Architecture | https://docs.aws.amazon.com/wellarchitected/latest/reducing-scope-of-impact-with-cell-based-architecture/reducing-scope-of-impact-with-cell-based-architecture.html | 2023-09-20 | [oficial] |
| Change Enablement in the Cloud | https://docs.aws.amazon.com/wellarchitected/latest/change-enablement-in-the-cloud/change-enablement-in-the-cloud.html | 2024-06-27 (ITIL 4) | [oficial] |
| Operational Readiness Reviews (ORR) | https://docs.aws.amazon.com/wellarchitected/latest/operational-readiness-reviews/wa-operational-readiness-reviews.html | 2022-07-14 | [oficial] |
| Disaster Recovery of Workloads on AWS | https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-workloads-on-aws.html | Publicado el 2021-02-12; revisado el 2022-04-01 | [oficial] |

### 1.6 AWS Well-Architected Tool, Lens Catalog, custom lenses y WA Agent

| Ítem | Dato | URL | Tag |
|---|---|---|---|
| User Guide | Índice de WA Tool y WA Agent | https://docs.aws.amazon.com/wellarchitected/latest/userguide/ | [oficial] |
| Release notes del user guide | WA Agent (preview) lanzado el **2026-10-01**. Feature update del **2026-11-16**: integración con AWS Organizations (perfiles organizacionales, admin delegado, reportes por OU), compartir perfiles y recomendaciones, *basic profiles* y *on-demand refresh* (una vez cada 7 días) | https://docs.aws.amazon.com/wellarchitected/latest/userguide/release-notes.html | [oficial] |
| Hitos anteriores de WA Tool | GA 2018-11-29 · Trusted Advisor y AppRegistry 2022-11-07 · Profiles 2023-06-13 · Review Templates 2023-10-03 · **Lens Catalog 2023-11-26** · Jira connector 2024-04-16 · lenses nuevos 2024-03-26, 2024-06-27 y 2025-04-17 · sección WAFR 2025-10-13 | (misma página) | [oficial] |
| Lenses en WA Tool | Hay dos tipos: Lens Catalog (oficiales, sin instalación) y Custom lenses (JSON propio, compartible). Límites: **5 lenses por vez**, máximo **20 por workload** | https://docs.aws.amazon.com/wellarchitected/latest/userguide/lenses.html | [oficial] |
| Lens Catalog (lista oficial) | AWS Well-Architected Framework (por defecto), Connected Mobility, Container Build, Data Analytics, DevOps, Financial Services Industry, Generative AI, Government, Healthcare Industry, IoT, Mergers and Acquisitions, Machine Learning, Migration, SaaS, SAP, Serverless Applications | https://docs.aws.amazon.com/wellarchitected/latest/userguide/lens-catalog.html | [oficial] |
| Custom lenses | Crear, compartir y versionar lenses propios en JSON | https://docs.aws.amazon.com/wellarchitected/latest/userguide/lenses-custom.html | [oficial] |
| AWS Well-Architected Agent (preview) | Servicio con IA que analiza cuentas cada semana. Da recomendaciones por recurso, aplicación (beta) y arquitectura, con *runbooks* SSM o IaC listos para desplegar, ordenadas por objetivos de negocio. Revisa IaC (CloudFormation y Terraform) bajo demanda. Un perfil cubre hasta 1000 cuentas y todas las Regiones comerciales. Se aloja en us-east-1, us-east-2 o us-west-2. **Requiere un Support plan Business+ o superior** (Business+, Enterprise On-Ramp, Enterprise, Unified Operations). Se puede usar por consola, por la API `wellarchitected` o por el AWS MCP Server | https://docs.aws.amazon.com/wellarchitected/latest/userguide/agent.html | [oficial] |
| Otras secciones del user guide | WAFR, workloads, review templates, tool profiles, Jira, milestones, sharing, EventBridge | wa-framework-review.html · workloads.html · review-templates.html · tool-profiles.html · jira.html · milestones.html · sharing.html · eventbridge.html | [oficial] |

### 1.7 API de Well-Architected (para registrar workloads y milestones)

**Datos generales:**
- API Reference: https://docs.aws.amazon.com/wellarchitected/latest/APIReference/Welcome.html [oficial]
- Lista de acciones: https://docs.aws.amazon.com/wellarchitected/latest/APIReference/API_Operations.html [oficial]
- CLI: `aws wellarchitected <comando>`. El servicio es regional y los *shares* también.

**Operaciones por grupo** (los nombres son los de la lista oficial; la agrupación es mía):

| Grupo | Operaciones |
|---|---|
| Workloads | `CreateWorkload`, `GetWorkload`, `UpdateWorkload`, `ListWorkloads`, `DeleteWorkload`, `CreateWorkloadShare`, `ListWorkloadShares`, `UpdateWorkloadShare`, `DeleteWorkloadShare`, `UpdateShareInvitation`, `ListShareInvitations` |
| Revisión y respuestas | `GetAnswer`, `ListAnswers`, `UpdateAnswer`, `GetLensReview`, `UpdateLensReview`, `ListLensReviews`, `ListLensReviewImprovements`, `GetLensReviewReport`, `UpgradeLensReview`, `GetConsolidatedReport` |
| Milestones | `CreateMilestone`, `GetMilestone`, `ListMilestones` |
| Lenses | `AssociateLenses`, `DisassociateLenses`, `ListLenses`, `GetLens`, `ImportLens`, `ExportLens`, `CreateLensVersion`, `GetLensVersionDifference`, `DeleteLens`, `CreateLensShare`, `ListLensShares`, `DeleteLensShare` |
| Profiles | `CreateProfile`, `GetProfile`, `UpdateProfile`, `ListProfiles`, `DeleteProfile`, `AssociateProfiles`, `DisassociateProfiles`, `GetProfileTemplate`, `UpgradeProfileVersion`, `CreateProfileShare`, `ListProfileShares`, `DeleteProfileShare`, `ListProfileNotifications` |
| Review templates | `CreateReviewTemplate`, `GetReviewTemplate`, `UpdateReviewTemplate`, `ListReviewTemplates`, `DeleteReviewTemplate`, `GetReviewTemplateAnswer`, `UpdateReviewTemplateAnswer`, `ListReviewTemplateAnswers`, `GetReviewTemplateLensReview`, `UpdateReviewTemplateLensReview`, `UpgradeReviewTemplateLensReview`, `CreateTemplateShare`, `ListTemplateShares`, `DeleteTemplateShare` |
| Trusted Advisor | `ListCheckSummaries`, `ListCheckDetails` |
| Configuración e integraciones | `GetGlobalSettings`, `UpdateGlobalSettings` (Organizations, discovery), `UpdateIntegration` (Jira), `ListNotifications`, `TagResource`, `UntagResource`, `ListTagsForResource` |
| WA Agent (preview) | `CreateAgentProfile`, `CreateAgentBasicProfile`, `CreateAgentOrganizationalProfile`, `Get/List/Update/DeleteAgentProfile`, `UpdateAgentOrganizationalProfile`, `StartAgentRecommendationGeneration`, `GetAgentRecommendationGeneration`, `ListAgentRecommendationGenerations`, `ListAgentRecommendations`, `ListAgentRecommendationItems`, `GetAgentRecommendation`, `UpdateAgentRecommendationStatus`, `PutAgentRecommendationFeedback`, `Create/Get/List/Update/DeleteAgentGoal`, `Create/Get/List/Update/DeleteAgentContext`, `Get/PutAgentPreferences`, `Get/Put/DeleteAgentProfilePolicy`, `Get/Put/DeleteAgentRecommendationPolicy`, `CreateAgentOrganizationalReport`, `GetAgentOrganizationalReport`, `GetAgentOrganizationalReportData`, `ListAgentOrganizationalReports`, `DeleteAgentOrganizationalReport`, `SendAgentOrganizationalReportDataToS3` |

**Flujo típico para que el agente registre un diseño.** La secuencia es mía; los nombres de las operaciones son oficiales.

1. Si se quiere evaluar contra el Framework 2026-11-16, importar el lens nuevo con `ImportLens` (custom lens JSON de §1.2).
2. Crear el workload con `CreateWorkload`: nombre, descripción, entorno, Regiones y cuentas, `Lenses=["wellarchitected", …]`, dueño de la revisión y, opcionalmente, `ProfileArns` o `ReviewTemplateArns`.
3. Responder pregunta por pregunta con `UpdateAnswer`, usando `ListAnswers` para recorrerlas.
4. Fijar un hito en cada entrega con `CreateMilestone`.
5. Leer los riesgos con `GetLensReview`, `ListLensReviewImprovements` y `GetLensReviewReport` (PDF en base64).
6. Para el portafolio completo, usar `GetConsolidatedReport`.

Los alias exactos de los lenses del catálogo (por ejemplo, para Serverless o SaaS) se obtienen con `ListLenses`. No los fijé. [no verificado]

---

## 2. Whitepapers y guías clave por dominio SAP-C03

**Avisos generales:**
- Muchas páginas de docs.aws.amazon.com no muestran fecha. En esos casos la columna dice "sin fecha visible" y la fecha de captura (2026-11-26) es la referencia.
- Si una fila dice **redirige**, el whitepaper ya no existe como documento propio y hay que usar el destino.

### 2.0 Guía oficial del examen SAP-C03 (marco de alcance)

El detalle completo está en `01-examen-sap-c03.md`. Aquí van sólo las URL ancla:

| Ítem | Dato | URL | Tag |
|---|---|---|---|
| Exam guide (HTML) | AWS Certified Solutions Architect – Professional (SAP-C03) | https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.html | [oficial] |
| Exam guide (PDF) | — | https://docs.aws.amazon.com/pdfs/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.pdf | [oficial] |
| Comparación C02 vs C03 | SAP-C02 "in use until November 16, 2026"; SAP-C03 "in use beginning November 17, 2026" | https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/sap-03-comparison.html | [oficial] |
| In-scope / out-of-scope services | Lista de servicios del examen. El agente la usa para filtrar | https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/sap-03-in-scope-services.html | [oficial] |
| Dominios C03 | D1 Architecture Design and Implementation 25% · D2 Security, Compliance, and Governance 25% · D3 Cost-Optimized 15% · D4 Resilience, Migration, and BC 15% · D5 Operational Excellence and Automation 20% | (exam guide) | [oficial] |
| Servicios nuevos en el alcance | Bedrock, Data Lifecycle Manager, MemoryDB, Security Lake, Verified Permissions, VPC Lattice, Application Auto Scaling, CDK, Clean Rooms, Cloud WAN, CodeCommit, Cost Categories, Data Transfer Terminal, ADOT, FIS, Local Zones, Resilience Hub, AWS Transform, Verified Access, Reserved Instances | (in-scope services) | [oficial] |

### 2.A Multi-cuenta y gobierno

| Title | URL | Fecha | Para qué sirve en SAP | Tag |
|---|---|---|---|---|
| Organizing Your AWS Environment Using Multiple Accounts | https://docs.aws.amazon.com/whitepapers/latest/organizing-your-aws-environment/organizing-your-aws-environment.html | 2025-04-30 | OUs base (Security, Infrastructure, Workloads, Sandbox, Policy Staging, Suspended…), separación por cuenta | [oficial] |
| AWS Well-Architected Cloud Foundations | https://docs.aws.amazon.com/wellarchitected/latest/framework/cloud-foundations.html | 2026-11-16 | 7 capabilities del landing zone. Hoy es el reemplazo práctico de "Establishing Your Cloud Foundation" | [oficial] |
| AWS Control Tower User Guide | https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html (historial: …/doc-history.html) | Doc al 2026-09-16 | Landing zone, controles (preventivos, detectivos, proactivos), Account Factory y AFT | [oficial] |
| Control Tower landing zone **v4.0** | https://docs.aws.amazon.com/controltower/latest/userguide/landing-zone-v4-migration-guide.html | 2025-11-17 | Integraciones opcionales (Config, CloudTrail, Backup, Security Roles). Ya no exige Security OU. Permite un entorno sólo de controles | [oficial] |
| Landing Zone Accelerator on AWS | https://docs.aws.amazon.com/solutions/latest/landing-zone-accelerator-on-aws/solution-overview.html · releases: https://github.com/awslabs/landing-zone-accelerator-on-aws/releases | Guía de 2022-05, revisiones a 2025-12. Última versión **v1.17.1** (19-nov; el año 2026 es inferido); v1.17.0 del 2026-10-28 | Landing zone para sectores regulados, configurada por archivos | [oficial] |
| AWS Security Reference Architecture (SRA) | https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture/introduction.html | Última revisión mayor **2026-10-30** | Cuentas Security Tooling y Log Archive, delegated admins. Prefiere CloudWatch Unified Data Store para logs; Security Lake queda como opción secundaria | [oficial] |
| SRA code examples | https://github.com/aws-samples/aws-security-reference-architecture-examples | sin fecha visible | CloudFormation y Terraform, con o sin Control Tower | [oficial] |
| AWS SRA – AI security | https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture-generative-ai/introduction.html | 2025-12-22; actualizada 2026-02-24 y 2026-11 | Controles para Bedrock, AgentCore y SageMaker ("AI that answers / connects / acts") | [oficial] |
| Organizations: tipos de policy | https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies.html | sin fecha visible | De autorización: **SCP, RCP**. Declarativas y de gestión: EC2 declarative, Backup, Tag, Chat apps, AI opt-out, Security Hub, Inspector, **Bedrock (Guardrails)**, Upgrade rollout, S3, GuardDuty | [oficial] |
| SCPs | https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html | sin fecha visible | Permisos máximos de los *principals* | [oficial] |
| RCPs | https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html | sin fecha visible | Permisos máximos sobre recursos: *data perimeter* | [oficial] |
| Declarative policies | https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative_policies.html | sin fecha visible | Configuración base que se mantiene aunque el servicio agregue APIs nuevas | [oficial] |
| Tag / Backup / Bedrock policies | …/orgs_manage_policies_tag-policies.html · …/orgs_manage_policies_backup.html · …/orgs_manage_policies_bedrock.html | sin fecha visible | *Chargeback*, backup central, Guardrails impuestos a toda la organización | [oficial] |
| IAM Identity Center User Guide | https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html | Multi-Region desde 2026-02-02; PrivateLink 2026-11-13 | *Permission sets*, ABAC, *trusted identity propagation* | [oficial] |
| Organizations best practices | https://docs.aws.amazon.com/organizations/latest/userguide/orgs_best-practices.html | sin fecha visible | Gestión centralizada de *root access* | [oficial] |
| Establishing your best practice AWS environment | https://aws.amazon.com/organizations/getting-started/best-practices/ | sin fecha visible | Página de entrada | [oficial] |
| Management and Governance Cloud Environment Guide | https://docs.aws.amazon.com/wellarchitected/latest/management-and-governance-guide/management-and-governance-cloud-environment-guide.html | 2021-11-22 (rev. 2022-11-17) | Antigua; la complementa Cloud Foundations | [oficial] |
| Establishing Your Cloud Foundation on AWS | https://docs.aws.amazon.com/whitepapers/latest/establishing-your-cloud-foundation-on-aws/welcome.html | 2023-09-13, marcada **historical reference only** | No usar como fuente primaria | [oficial] |

### 2.B Redes

| Title | URL | Fecha | Para qué sirve en SAP | Tag |
|---|---|---|---|---|
| Building a Scalable and Secure Multi-VPC AWS Network Infrastructure | https://docs.aws.amazon.com/whitepapers/latest/building-scalable-secure-multi-vpc-network-infrastructure/welcome.html | 2024-04-17 | TGW, PrivateLink, egress e inspección centralizados, DNS híbrido, IPAM | [oficial] |
| Hybrid Connectivity (whitepaper) | https://docs.aws.amazon.com/whitepapers/latest/hybrid-connectivity/hybrid-connectivity.html | **Redirige** a la Direct Connect User Guide | Usar en su lugar el Hybrid Networking Lens y la documentación de DX | [oficial] |
| Hybrid Networking Lens | https://docs.aws.amazon.com/wellarchitected/latest/hybrid-networking-lens/hybrid-networking-lens.html | 2026-02-02 | Fuente híbrida vigente | [oficial] |
| Amazon Virtual Private Cloud Connectivity Options | https://docs.aws.amazon.com/whitepapers/latest/aws-vpc-connectivity-options/welcome.html | 2023-04-05 | Catálogo de opciones VPN, DX, TGW y Cloud WAN. No está marcado *historical* | [oficial] |
| Securely Access Services Over AWS PrivateLink | https://docs.aws.amazon.com/whitepapers/latest/aws-privatelink/aws-privatelink.html | **Redirige** a https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html | Incluye resource endpoints y service-network endpoints (integración con Lattice) | [oficial] |
| AWS Cloud WAN | https://docs.aws.amazon.com/network-manager/latest/cloudwan/what-is-cloudwan.html | sin fecha visible | Core network con política declarativa, segments, network function groups (*service insertion*) | [oficial] |
| Amazon VPC Lattice | https://docs.aws.amazon.com/vpc-lattice/latest/ug/what-is-vpc-lattice.html | Historial al 2026-11-19 | Conectividad de servicio a servicio entre cuentas y VPCs; resource gateways. Reemplaza a App Mesh en EKS | [oficial] |
| Amazon VPC IPAM | https://docs.aws.amazon.com/vpc/latest/ipam/what-it-is-ipam.html | sin fecha visible | Pools jerárquicos multi-cuenta y multi-Region | [oficial] |
| Transit Gateway design best practices | https://docs.aws.amazon.com/vpc/latest/tgw/tgw-best-design-practices.html | sin fecha visible | Subred /28 por attachment, un TGW por Region, ASN único | [oficial] |
| AWS Direct Connect Resiliency Recommendations | https://aws.amazon.com/directconnect/resiliency-recommendation/ | sin fecha visible | Modelos Maximum / High / Development | [oficial] |
| Route 53 **VPC Resolver** (DNS híbrido) | https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver.html | sin fecha visible | Endpoints inbound y outbound, reglas compartidas por RAM. El whitepaper "Hybrid Cloud DNS Options" **redirige** aquí | [oficial] |
| AWS Network Firewall: example architectures | https://docs.aws.amazon.com/network-firewall/latest/developerguide/architectures.html | sin fecha visible | Inspección distribuida o centralizada (no sirve con VPC peering) | [oficial] |
| Deployment models for AWS Network Firewall (blog) | https://aws.amazon.com/blogs/networking-and-content-delivery/deployment-models-for-aws-network-firewall/ | fecha [no verificado] | Modelos distribuido, centralizado y combinado | [oficial] |

### 2.C Resiliencia y DR

| Title | URL | Fecha | Para qué sirve en SAP | Tag |
|---|---|---|---|---|
| Disaster Recovery of Workloads on AWS: Recovery in the Cloud | https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-workloads-on-aws.html | 2021-02-12 (rev. 2022-04-01) | Backup/restore, pilot light, warm standby, multi-site; RTO y RPO; control plane vs data plane | [oficial] |
| Reliability (Framework) | https://docs.aws.amazon.com/wellarchitected/latest/framework/reliability.html | 2026-11-16 | Incluye BP nueva de *cyber resilience* de backups | [oficial] |
| **AWS Fault Isolation Boundaries** | https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/abstract-and-introduction.html | **2026-10-29** | AZ, Region, partition, servicios globales, control plane vs data plane, *static stability* | [oficial] |
| Static stability using Availability Zones (Builders' Library) | https://builder.aws.com/content/3K9SiqiJ369TGkkGzqPM95BuYWI/static-stability-using-availability-zones | 2019-12-05 | Capacidad pre-aprovisionada; recuperarse sin depender del control plane | [oficial] |
| Advanced Multi-AZ Resilience Patterns | https://docs.aws.amazon.com/whitepapers/latest/advanced-multi-az-resilience-patterns/advanced-multi-az-resilience-patterns.html | **Redirige** a Framework/reliability | *Gray failures*; hoy el tema está cubierto en ARC zonal shift | [oficial] |
| AWS Resilience Hub (classic) | https://docs.aws.amazon.com/resilience-hub/latest/userguide/what-is.html | Historial classic 2024-12-17 | Políticas de RTO y RPO, evaluaciones | [oficial] |
| Next generation Resilience Hub | https://docs.aws.amazon.com/resilience-hub/latest/userguide/next-gen-what-is.html | Lanzado 2026-05-19; última entrada 2026-11-20 | Descubrimiento de dependencias, modos de falla, pruebas sobre FIS, políticas para toda la organización | [oficial] |
| Amazon Application Recovery Controller (ARC) | https://docs.aws.amazon.com/r53recovery/latest/dg/what-is-route53-recovery.html | Doc al 2026-11-18 | Zonal shift, **zonal autoshift**, routing control, **Region switch** | [oficial] |
| ARC Region switch | https://docs.aws.amazon.com/r53recovery/latest/dg/region-switch.html | Desde 2025-08-01 | Planes de failover multi-Region y multi-cuenta orquestados | [oficial] |
| ARC zonal autoshift | https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-autoshift.html | Desde 2023-11-30 | AWS mueve el tráfico ante una AZ degradada | [oficial] |
| ⚠️ ARC Readiness Check | https://docs.aws.amazon.com/r53recovery/latest/dg/arc-readiness-availability-change.html | **Maintenance desde 2026-04-30** | No recomendarlo | [oficial] |
| AWS Elastic Disaster Recovery (DRS) | https://docs.aws.amazon.com/drs/latest/userguide/what-is-drs.html | sin fecha visible | Replicación de bloques, RPO de segundos. Reemplazo de CloudEndure DR | [oficial] |
| AWS Backup: logically air-gapped vault | https://docs.aws.amazon.com/aws-backup/latest/devguide/logicallyairgappedvault.html | sin fecha visible | Vault Lock compliance, compartible entre cuentas; defensa contra ransomware | [oficial] |
| Resilience lifecycle framework | https://docs.aws.amazon.com/prescriptive-guidance/latest/resilience-lifecycle-framework/introduction.html | sin fecha visible | 5 etapas: objetivos, diseño, evaluación y pruebas, operación, respuesta y aprendizaje | [oficial] |
| AWS Fault Injection Service | https://docs.aws.amazon.com/fis/latest/userguide/what-is.html | sin fecha visible | Chaos engineering, escenarios de AZ y Region | [oficial] |

### 2.D Migración

| Title | URL | Fecha | Para qué sirve en SAP | Tag |
|---|---|---|---|---|
| Migration strategies (**7 Rs**), dentro de la guía de *large migrations* | https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html | Guía de 2022-02-28; el contenido ya menciona AWS Transform MGN | Retire, Retain, Rehost, Relocate, Repurchase, Replatform, Refactor | [oficial] |
| Migration Lens | https://docs.aws.amazon.com/wellarchitected/latest/migration-lens/migration-lens.html | 2024-01-24 | Fases assess / mobilize / migrate & modernize | [oficial] |
| Migration Acceleration Program (MAP) | https://aws.amazon.com/migration-acceleration-program/ | sin fecha visible | Las mismas 3 fases, con financiamiento | [oficial] |
| ⚠️ AWS Migration Hub: availability change | https://docs.aws.amazon.com/migrationhub/latest/ug/migrationhub-availability-change.html | **Maintenance desde 2025-11-07** | Reemplazo: **AWS Transform**. Incluye Strategy Recommendations, Orchestrator, Journeys y Refactor Spaces | [oficial] |
| ⚠️ AWS Application Discovery Service | https://docs.aws.amazon.com/application-discovery/latest/userguide/application-discovery-service-availability-change.html | **Maintenance desde 2025-11-07** | La función de discovery pasa a AWS Transform | [oficial] |
| **AWS Transform** | https://docs.aws.amazon.com/transform/latest/userguide/what-is-service.html | Lanzado 2025-05; sin fecha visible | Agentes para mainframe (z/OS, GS21); VMware, Hyper-V y bare metal hacia EC2 (discovery, wave planning, red, rehost); .NET a Linux; assessment | [oficial] |
| **AWS Transform MGN** (antes Application Migration Service) | https://docs.aws.amazon.com/mgn/latest/ug/what-is-mgn.html · anuncio: https://aws.amazon.com/about-aws/whats-new/2026/06/aws-transform-mgn-rebrand/ | Renombre 2026-06 (el día 08 es [no verificado]) | Rehost; mismas APIs | [oficial] |
| AWS DMS | https://docs.aws.amazon.com/dms/latest/userguide/Welcome.html | sin fecha visible | Migración homogénea y heterogénea, CDC | [oficial] |
| DMS Schema Conversion (con GenAI) | https://docs.aws.amazon.com/dms/latest/userguide/CHAP_SchemaConversion.html | sin fecha visible | Reemplaza a SCT en la consola | [oficial] |
| DMS Serverless | https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Serverless.html | sin fecha visible | Capacidad automática | [oficial] |
| An Overview of the AWS Cloud Adoption Framework | https://docs.aws.amazon.com/whitepapers/latest/overview-aws-cloud-adoption-framework/welcome.html | 2021-11-22 | 6 perspectivas. La página no muestra número de versión: "CAF 3.0" es dato previo [no verificado] | [oficial] |
| AWS CAF for AI, ML, and Generative AI | https://docs.aws.amazon.com/whitepapers/latest/aws-caf-for-ai/aws-caf-for-ai.html | **Redirige** al Machine Learning Lens | Ya no es una fuente viva | [oficial] |
| AWS DataSync | https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html | sin fecha visible | Transferencia en línea; reemplaza a Snow | [oficial] |
| ⚠️ Snow Family | https://docs.aws.amazon.com/snowball/latest/developer-guide/snowball-edge-availability-change.html | **Cerrada a clientes nuevos (2025-11-07)** | Reemplazo: DataSync, Data Transfer Terminal; Outposts para edge | [oficial] |
| AWS Data Transfer Terminal | https://docs.aws.amazon.com/datatransferterminal/latest/userguide/what-is-dtt.html | sin fecha visible | Carga física en instalaciones de AWS; **en el alcance de C03** | [oficial] |
| AWS Transfer Family | https://docs.aws.amazon.com/transfer/latest/userguide/what-is-aws-transfer-family.html | sin fecha visible | SFTP, FTPS y AS2 administrados | [oficial] |
| Migration Evaluator | https://aws.amazon.com/migration-evaluator/ | sin fecha visible | Caso de negocio y TCO. Reemplaza a DMS Fleet Advisor | [oficial] |
| Optimization and Licensing Assessment (OLA) | https://aws.amazon.com/optimization-and-licensing-assessment/ | sin fecha visible | Licencias Microsoft, Oracle y VMware | [oficial] |

### 2.E Costos

| Title | URL | Fecha | Para qué sirve en SAP | Tag |
|---|---|---|---|---|
| Cost Optimization (Framework) | https://docs.aws.amazon.com/wellarchitected/latest/framework/cost-optimization.html | 2026-11-16 | Lo de nivel cuenta quedó en Cloud Foundations → Cloud financial management | [oficial] |
| Guidance for Cloud Financial Management on AWS | https://docs.aws.amazon.com/solutions/cloud-financial-management-on-aws/ | sin fecha visible | Tagging, cost categories, CUR, Budgets, Anomaly Detection | [oficial] |
| Cloud Intelligence Dashboards (CUDOS, CID, KPI) | https://docs.aws.amazon.com/guidance/latest/cloud-intelligence-dashboards/cudos-cid-kpi.html | CUDOS v5.10.0 del 2026-10-23 | CUR 2.0 → Athena → QuickSight, en una cuenta de recolección de datos | [oficial] |
| Savings Plans User Guide | https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html | sin fecha visible | Compute, EC2 Instance, SageMaker AI, **Database Savings Plans** | [oficial] |
| Database Savings Plans (anuncio) | https://aws.amazon.com/about-aws/whats-new/2025/12/database-savings-plans-savings/ | 2025-12-02; ampliado en 2026-03 | Skill 3.4 de C03 | [oficial] (vía búsqueda) |
| Reserved Instances (EC2) | https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-reserved-instances.html | sin fecha visible | Nuevo en el alcance de C03 | [oficial] |
| AWS Compute Optimizer | https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html | sin fecha visible | EC2, ASG, EBS, Lambda, ECS/Fargate, RDS/Aurora, NAT GW, DynamoDB, ElastiCache… | [oficial] |
| Cost Optimization Hub | https://docs.aws.amazon.com/cost-management/latest/userguide/cost-optimization-hub.html | sin fecha visible | Recomendaciones deduplicadas entre cuentas | [oficial] |
| AWS Billing Conductor | https://docs.aws.amazon.com/billingconductor/latest/userguide/what-is-billingconductor.html | sin fecha visible | Facturación *pro forma* y *chargeback* | [oficial] |
| AWS Data Exports (CUR 2.0 y FOCUS) | https://docs.aws.amazon.com/cur/latest/userguide/what-is-data-exports.html | sin fecha visible | CUR 2.0, **FOCUS 1.2 y 1.0**, recomendaciones de COH, emisiones de carbono. El CUR anterior queda como *legacy* | [oficial] |
| Split cost allocation data | https://docs.aws.amazon.com/cur/latest/userguide/split-cost-allocation-data.html | sin fecha visible | Costos de ECS y EKS por tarea o pod | [oficial] |
| AWS Cost Categories | https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-cost-categories.html | sin fecha visible | *Showback* y *chargeback* | [oficial] |
| Bedrock: cost allocation por IAM principal | https://docs.aws.amazon.com/bedrock/latest/userguide/cost-mgmt-iam-principal-tracking.html | 2026 | Costo de tokens por equipo (skill 3.3) | [oficial] |
| How AWS Pricing Works | https://docs.aws.amazon.com/whitepapers/latest/how-aws-pricing-works/ | Marcado **historical** (2024-12-18 [no verificado]) | Sólo para conceptos generales | [oficial] |

### 2.F Seguridad

| Title | URL | Fecha | Para qué sirve en SAP | Tag |
|---|---|---|---|---|
| Security (Framework) | https://docs.aws.amazon.com/wellarchitected/latest/framework/security.html | 2026-11-16 | Lo de nivel cuenta quedó en Cloud Foundations | [oficial] |
| AWS SRA (core) y SRA – AI security | (ver 2.A) | 2026-10-30 y 2026-11 | — | [oficial] |
| AWS KMS best practices | https://docs.aws.amazon.com/prescriptive-guidance/latest/aws-kms-best-practices/introduction.html | sin fecha visible | Key policies, multi-account, multi-Region keys, ABAC | [oficial] |
| Encryption best practices and features for AWS services | https://docs.aws.amazon.com/prescriptive-guidance/latest/encryption-best-practices/aws-cryptography-services.html | sin fecha visible | Algoritmos, incluidos ML-KEM y ML-DSA (la URL welcome.html da 404) | [oficial] |
| Post-Quantum Cryptography | https://aws.amazon.com/security/post-quantum-cryptography/ · https://aws.amazon.com/blogs/security/aws-post-quantum-cryptography-migration-plan/ | sin fecha visible | ML-DSA en KMS y ML-KEM en TLS (skill 2.2 de C03) | [oficial] |
| AWS Security Incident Response (servicio) | https://docs.aws.amazon.com/security-ir/latest/userguide/what-is.html | GA 2024-12-01; doc al 2026-11-17 | Respuesta gestionada con agente de investigación | [oficial] |
| AWS Security Incident Response Technical Guide (ex whitepaper) | https://docs.aws.amazon.com/security-ir/latest/userguide/security-incident-response-guide.html | Integrada en la User Guide; NIST SP 800-61r3 desde 2025-08-07. La URL del whitepaper redirige aquí | Proceso de respuesta a incidentes | [oficial] |
| **AWS Security Hub** (nuevo, unificado) | https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub-v2.html | GA 2025-12 | Correlación de GuardDuty, Inspector, Macie, CSPM y Access Analyzer; OCSF; *attack path* | [oficial] |
| **AWS Security Hub CSPM** (antes "Security Hub") | https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html | sin fecha visible | Estándares FSBP, CIS, PCI y NIST; formato ASFF | [oficial] |
| GuardDuty / Detective / Macie | https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html · https://docs.aws.amazon.com/detective/latest/userguide/what-is-detective.html · https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html | sin fecha visible | Detección, investigación y datos sensibles | [oficial] |
| Amazon Verified Permissions | https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/what-is-avp.html | sin fecha visible | Autorización con Cedar; nuevo en C03 | [oficial] |
| AWS Verified Access | https://docs.aws.amazon.com/verified-access/latest/ug/what-is-verified-access.html | sin fecha visible | Acceso zero-trust sin VPN; nuevo en C03 | [oficial] |
| Amazon Security Lake | https://docs.aws.amazon.com/security-lake/latest/userguide/what-is-security-lake.html | sin fecha visible | Lago de seguridad en formato OCSF | [oficial] |
| AWS Best Practices for DDoS Resiliency | https://docs.aws.amazon.com/whitepapers/latest/aws-best-practices-ddos-resiliency/ | **Revisión mayor 2026-08** | Shield, WAF (AntiDDoS AMR, JA3 y JA4), CloudFront | [oficial] |

### 2.G GenAI, agentes y RAG (nuevo en C03)

| Title | URL | Fecha | Para qué sirve en SAP | Tag |
|---|---|---|---|---|
| Amazon Bedrock User Guide | https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html | Historial al 2026-11-25 | Inferencia, cross-Region inference, cuotas | [oficial] |
| Bedrock inference service tiers | https://docs.aws.amazon.com/bedrock/latest/userguide/service-tiers-inference.html | Priority y Flex desde 2025-11-18; Reserved desde 2025-11-26 | Costo de IA (skill 3.1) | [oficial] |
| ⚠️ **Bedrock Agents Classic**: maintenance mode | https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html | **Cerrado a clientes nuevos desde 2026-07-30** | Migrar a AgentCore (Harness) | [oficial] |
| **Amazon Bedrock AgentCore** | https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html | Preview 2025-07 · **GA 2025-10** | Harness, Runtime, Memory, Gateway (MCP), Identity, Code Interpreter, Browser, Observability, Evaluations, Policy (Cedar), Optimization, Registry, Payments (preview) | [oficial] |
| Hitos de AgentCore | (historial de la misma guía) | Policy y Evaluations GA 2026-03 · Harness GA 2026-06 · Registry GA 2026-08 · Payments en preview desde 2026-05 | Policy e Identity son los controles del skill 2.5 | [oficial] |
| Knowledge Bases for Amazon Bedrock | https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html | KB totalmente gestionadas con *agentic retrieval* desde 2026-03-02 | Diseño de RAG (skill 1.2). Reemplaza a Kendra | [oficial] |
| Amazon Bedrock Guardrails | https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html | Compartibles en la organización desde 2025-11-21; además existe la Bedrock policy de Organizations | Skill 2.5 | [oficial] |
| Amazon Bedrock Evaluations | https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html | sin fecha visible | Skill 5.2 | [oficial] |
| Bedrock model lifecycle | https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle.html · modelos anteriores: …/model-lifecycle-legacy.html | sin fecha visible | Estados Active, Legacy y EOL de cada modelo | [oficial] |
| Generative AI Lens / Agentic AI Lens / Responsible AI Lens | (ver §1.4) | 2025-11-19 / 2026-06-10 / 2025-11-19 | Buenas prácticas por pilar | [oficial] |
| Índice de Prescriptive Guidance sobre agentic AI | https://aws.amazon.com/prescriptive-guidance/agentic-ai/ | — | 9 guías | [oficial] |
| Operationalizing agentic AI on AWS | https://docs.aws.amazon.com/prescriptive-guidance/latest/strategy-operationalizing-agentic-ai/ | 2025-08-12 | Estrategia | [oficial] |
| Foundations of agentic AI on AWS | https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-foundations/introduction.html | 2025-07-14 | Conceptos | [oficial] |
| Agentic AI patterns and workflows on AWS | https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-patterns/introduction.html | 2025-07-14 | Patrones de orquestación | [oficial] |
| Agentic AI frameworks, protocols, and tools on AWS | https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-frameworks/frameworks.html | 2025-07-14 (Platforms agregado 2026-01-16) | Strands, MCP, A2A | [oficial] |
| Building serverless architectures for agentic AI on AWS | https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-serverless/ | 2025-07-14 (AgentCore agregado 2026-01-09) | Step Functions, EventBridge, Lambda | [oficial] |
| Security for agentic AI on AWS | https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/introduction.html | 2026-01-08 | Controles de seguridad | [oficial] |
| Economics for agentic AI on AWS | https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-economics/introduction.html | 2026-01-28 | Costos | [oficial] |
| Building multi-tenant architectures for agentic AI on AWS | https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-multitenant/introduction.html | fecha [no verificado] | Multi-tenant | [oficial] |
| Governing and architecting agentic AI (título aproximado) | https://docs.aws.amazon.com/prescriptive-guidance/latest/govern-architect-agentic-ai/introduction.html | Da 404 al pedirla directo | Registries y gateways | [no verificado] |
| Generative AI Security Scoping Matrix | https://aws.amazon.com/ai/generative-ai/security/scoping-matrix/ | sin fecha visible | 5 scopes | [oficial] |
| Agentic AI Security Scoping Matrix | https://aws.amazon.com/ai/security/agentic-ai-scoping-matrix/ | sin fecha visible | 4 scopes de autonomía | [oficial] |
| Navigating the security landscape of generative AI | https://docs.aws.amazon.com/whitepapers/latest/navigating-security-landscape-genai/navigating-security-landscape-genai.html | 2025-04-08 | Para CISOs | [oficial] |
| Decision guide: Choosing a generative AI service | https://docs.aws.amazon.com/decision-guides/latest/decision-guides/genai-guide.html | Last updated 2026-11 | Foundation models, customización y agentes (no revisé el detalle de los servicios que incluye) | [oficial] |
| Decision guide: vector database for GenAI | https://docs.aws.amazon.com/decision-guides/latest/decision-guides/vector-database-guide.html | Last updated 2026-10 | Compara opciones de RAG gestionado, búsqueda, bases operacionales, *in-memory* y almacenamiento de bajo costo (no revisé los servicios de cada categoría) | [oficial] |
| Amazon Q Developer → Kiro | https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/upgrade-to-kiro.html | Plugins de IDE en Sunset hasta 2027-04-30 | Relevancia periférica para arquitectura | [oficial] |

## 3. Fuentes de referencia vivas

Todas las URL de esta sección respondieron 200 (o la redirección indicada) el 2026-11-26.

### 3.1 Portales de arquitectura y guías

| Fuente | URL | Estado / fecha | Uso por el agente | Tag |
|---|---|---|---|---|
| AWS Architecture Center | https://aws.amazon.com/architecture/ | Vivo | Puerta de entrada a arquitecturas de referencia, patrones y Well-Architected | [oficial] |
| Reference Architecture Diagrams | https://docs.aws.amazon.com/reference-architecture-diagrams/ (la URL antigua aws.amazon.com/architecture/reference-architecture-diagrams/ responde **301** a esta) | Vivo | Diagramas con pasos numerados por industria y tecnología | [oficial] |
| This Is My Architecture | https://aws.amazon.com/architecture/this-is-my-architecture/ | Vivo | Casos reales de clientes (videos) | [oficial] |
| AWS Prescriptive Guidance (portal) | https://aws.amazon.com/prescriptive-guidance/ | Vivo. La raíz docs.aws.amazon.com/prescriptive-guidance/ dio **403** a curl, pero las guías individuales abren bien | Estrategias, guías y patrones (de 3 tipos), incluidas las 9 guías de agentic AI | [oficial] |
| AWS Whitepapers & Guides (índice) | https://aws.amazon.com/whitepapers/ | Vivo | Índice filtrable de whitepapers. Ojo con los marcados **historical** y con los que redirigen (§0) | [oficial] |
| AWS Solutions Library | https://aws.amazon.com/solutions/ (docs.aws.amazon.com/solutions/ responde 301 aquí) | Vivo | Soluciones y "Guidance for …" desplegables con IaC | [oficial] |
| AWS Solutions Constructs | https://docs.aws.amazon.com/solutions/latest/constructs/welcome.html | Vivo | Patrones multi-servicio de CDK con buenas prácticas | [oficial] |
| AWS Decision Guides | https://docs.aws.amazon.com/decision-guides/ | Cada guía muestra su "Last updated" (tabla 3.2) | Elegir entre servicios ("Choosing an AWS … service") | [oficial] |
| Amazon Builders' Library | https://builder.aws.com/learn/topics/builders-library (la URL aws.amazon.com/builders-library/ responde **301** aquí) | Se mudó a **AWS Builder Center** | Prácticas internas de Amazon: static stability, timeouts, retries con backoff y jitter, shuffle sharding, cell-based | [oficial] |
| AWS samples (GitHub) | https://github.com/aws-samples | Vivo | Código de referencia (SRA, custom lenses, etc.) | [oficial] |
| AWS re:Post | https://repost.aws/ | Vivo | Q&A y artículos de conocimiento de AWS. Usarlo como señal, no como fuente primaria | [oficial] |

### 3.2 Decision guides vigentes (con su "Last updated")

Base: `https://docs.aws.amazon.com/decision-guides/latest/decision-guides/`. Todas [oficial].

| Guía | Sufijo | Last updated |
|---|---|---|
| Choosing an AWS storage service | choosing-aws-storage-service.html | 2026-11 |
| Choosing an AWS application integration service | application-integration-on-aws-how-to-choose.html | 2026-11 |
| Choosing an AWS database service | databases-on-aws-how-to-choose.html | 2026-11 |
| AWS WAF or AWS Shield? | waf-or-shield.html | 2026-11 |
| Choosing an AWS monitoring and observability service | monitoring-on-aws-how-to-choose.html | 2026-11 |
| AWS CloudTrail or Amazon CloudWatch? | cloudtrail-or-cloudwatch.html | 2026-11 |
| Choosing an AWS analytics service | analytics-on-aws-how-to-choose.html | 2026-11 |
| Choosing a generative AI service | genai-guide.html | 2026-11 |
| Choosing an AWS container service | choosing-aws-container-service.html | 2026-11 |
| Choosing an AWS compute service | choosing-aws-compute-service.html | 2026-11 |
| Choosing a modern application strategy | modern-apps-strategy-on-aws-how-to-choose.html | 2026-11 |
| Choosing a vector database for your generative AI applications | vector-database-guide.html | 2026-10 |
| Choosing an AWS serverless service | choosing-aws-serverless-service.html | 2026-09 |
| Amazon Lightsail, AWS Elastic Beanstalk, or Amazon EC2? | lightsail-elastic-beanstalk-ec2.html | 2026-09 |
| AWS Fargate or AWS Lambda? | fargate-or-lambda.html | 2026-08 |
| Amazon Bedrock or Amazon SageMaker AI? | bedrock-or-sagemaker.html | 2026-07 |
| Choosing a purchasing option for Amazon EC2 | ec2-purchasing-options-aws-how-to-choose.html | 2026-06 |
| Choosing AWS security, identity, and governance services | choosing-aws-security-services.html | 2025-06 |
| Choosing an AWS identity service | identity-on-aws-how-to-choose.html | 2025-06 |
| Choosing AWS frontend web and mobile services | front-end-mobile.html | 2025-03 |
| Choosing an AWS cloud governance service | cloud-governance-on-aws-how-to-choose.html | 2025-03 |
| Choosing an AWS cost management strategy | cost-management-on-aws-how-to-choose.html | 2025-03 |
| ⚠️ Choosing AWS migration services and tools | migration-on-aws-how-to-choose.html | 2025-03 (anterior a los cierres de Migration Hub y ADS del 2025-11: contrastar con §4) |
| Choosing an AWS networking and content delivery service | choosing-networking-and-content-delivery-service.html | 2025-03 |
| Choosing an AWS cryptography service | guide.html | 2025-01 |
| ⚠️ Choosing an AWS machine learning service | ml-guide.html | 2024-12 (anterior a que varias funciones de SageMaker AI pasaran a Maintenance) |
| ⚠️ Choosing an AWS IoT service | iot.html | 2024-12 (anterior a los retiros de IoT Analytics, IoT Events y Greengrass v1) |
| Amazon SQS, Amazon SNS, or Amazon EventBridge? | sns-or-sqs-or-eventbridge.html | 2024-09 |

### 3.3 Disponibilidad regional, cuotas y precios

| Fuente | URL | Estado / fecha | Uso | Tag |
|---|---|---|---|---|
| **AWS Capabilities by Region** (Builder Center) | https://builder.aws.com/build/capabilities · blog: https://aws.amazon.com/blogs/aws/introducing-aws-capabilities-by-region-for-easier-regional-planning-and-faster-global-deployments/ · What's New: https://aws.amazon.com/about-aws/whats-new/2025/11/aws-regional-planning-tool-builder-center/ | Lanzado el **2025-11-06** | Compara Regiones en servicios, **features**, **operaciones de API** y **recursos de CloudFormation**. Estados: Available, Planning, Not Expanding o un trimestre objetivo (roadmap) | [oficial] |
| AWS Services by Region ("Regional Services List") | https://aws.amazon.com/about-aws/global-infrastructure/regional-product-services/ | Sigue publicada ("updated daily") y enlaza a Capabilities by Region | Vista a nivel servicio; para el detalle de features y APIs, usar Capabilities by Region | [oficial] |
| AWS Knowledge MCP Server: `get_regional_availability` y `list_regions` | https://knowledge-mcp.global.api.aws (ver 3.5) | GA (What's New del 2025-10-01) | Disponibilidad regional por servicio, feature, API del SDK y recurso de CloudFormation, desde un agente | [oficial] |
| Service endpoints and quotas (General Reference) | https://docs.aws.amazon.com/general/latest/gr/aws-service-information.html | Vivo | Endpoints y cuotas por defecto de cada servicio | [oficial] |
| Service Quotas User Guide | https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html | Vivo | Cuotas ajustables, plantillas de cuotas por organización | [oficial] |
| AWS Pricing Calculator | https://calculator.aws/ | Vivo | Estimaciones de costo | [oficial] |
| Price List API / cambios de precio | https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/price-changes.html | Vivo | Notificaciones de cambios de precio y Price List API | [oficial] |
| Service FAQs | Patrón `https://aws.amazon.com/<servicio>/faqs/` (por ejemplo https://aws.amazon.com/inspector/faqs/) | Patrón, no catálogo | Límites, matices y comportamiento. A veces son la única fuente de un detalle | [oficial] (patrón) |
| AWS Health Dashboard | https://health.aws.amazon.com/health/status | Vivo | Estado de servicios; no es fuente de diseño | [oficial] |

### 3.4 Ciclo de vida de servicios, runtimes y modelos (se consultan antes de recomendar)

| Fuente | URL | Tag |
|---|---|---|
| AWS Lifecycle Changes (índice; la URL antigua aws.amazon.com/products/lifecycle/ responde 301 aquí) | https://docs.aws.amazon.com/general/latest/gr/service-lifecycle.html | [oficial] |
| Services in Maintenance (cerrados a clientes nuevos) | https://docs.aws.amazon.com/general/latest/gr/maintenance_services.html | [oficial] |
| Services in Sunset (con fecha de fin) | https://docs.aws.amazon.com/general/latest/gr/sunset_services.html | [oficial] |
| Full Shutdown (retirados) | https://docs.aws.amazon.com/general/latest/gr/full_shutdown_services.html | [oficial] |
| Historial de la LC | https://docs.aws.amazon.com/general/latest/gr/lifecycle-doc-history.html | [oficial] |
| Lambda runtimes / política de deprecación | https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html · https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html | [oficial] |
| Bedrock model lifecycle | https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle.html · https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html | [oficial] |

### 3.5 Acceso para agentes (MCP y formatos legibles por máquina)

| Fuente | URL | Estado | Uso | Tag |
|---|---|---|---|---|
| **AWS Knowledge MCP Server** (remoto, administrado) | Endpoint: `https://knowledge-mcp.global.api.aws` (con GET a la raíz responde 302 al README) · README: https://github.com/awslabs/mcp/tree/main/src/aws-knowledge-mcp-server · GA: https://aws.amazon.com/about-aws/whats-new/2025/10/aws-knowledge-mcp-server-generally-available/ | **GA**. No requiere cuenta AWS; tiene límite de tasa | Herramientas: `search_documentation`, `read_documentation`, `list_regions`, `get_regional_availability`, `retrieve_skill`. Fuentes: docs, API refs, What's New, blogs, arquitecturas, Well-Architected, CDK y CloudFormation | [oficial] |
| **AWS MCP Server** (administrado, con credenciales IAM) | https://docs.aws.amazon.com/agent-toolkit/latest/userguide/mcp-server.html | GA desde el **2026-05-06**, según otro informe de este proyecto | Ejecuta APIs de AWS, incluida la API `wellarchitected` del WA Agent. El agente de arquitectura sólo lo necesita si va a leer cuentas reales | [oficial] |
| `aws-api-mcp-server` (awslabs, local) | Guía de migración: https://github.com/awslabs/mcp/blob/main/src/aws-api-mcp-server/MIGRATION.md | El propio servidor avisa que entra en *end of development* y recomienda migrar al AWS MCP Server | No usarlo en diseños nuevos del agente | [oficial] (aviso del servidor; no busqué un anuncio aparte) |
| Versión Markdown de cada página de docs | Se agrega `.md` a la URL. Ejemplos: https://docs.aws.amazon.com/wellarchitected/latest/framework/release-notes.md · https://docs.aws.amazon.com/general/latest/gr/service-lifecycle.md | Las dos devuelven 200 con `text/markdown` (la página HTML también lo declara como `<link rel="alternate" type="text/markdown">`) | Ingesta limpia para el corpus: sin JavaScript ni navegación | [oficial] |
| Herramientas retiradas que reportaron otros informes del proyecto | `aws-diagram-mcp-server` retirado de PyPI; Workload Discovery on AWS archivado el 2026-08-14; consola independiente de Infrastructure Composer cierra el 2026-12-07 | Ver `04-descubrimiento-y-diagramas.md` | No recomendarlas | (citado de esos informes) |

## 4. Servicios deprecados, cerrados a clientes nuevos o retirados

### 4.1 Fuente primaria y estados

**La página oficial:**
- "AWS Product Lifecycle" se lanzó el 2025-05-20: https://aws.amazon.com/blogs/aws/introducing-aws-product-lifecycle-page-and-aws-service-availability-updates/
- Hoy la URL https://aws.amazon.com/products/lifecycle/ responde **301** a **"AWS Lifecycle Changes"**: https://docs.aws.amazon.com/general/latest/gr/service-lifecycle.html [oficial]

**Estados y siglas.** Las definiciones son de AWS. Las siglas LC-M, LC-S y LC-F son mías y se usan en las tablas de abajo:

| Sigla | Estado | Qué significa | Página |
|---|---|---|---|
| LC-M | **Maintenance** | Cerrado a clientes nuevos. Los clientes existentes siguen y AWS lo opera, pero sin funciones nuevas | https://docs.aws.amazon.com/general/latest/gr/maintenance_services.html |
| LC-S | **Sunset** | Tiene fecha de fin de soporte, normalmente a 12 meses. Hay que migrar | https://docs.aws.amazon.com/general/latest/gr/sunset_services.html |
| LC-F | **Full Shutdown** | Retirado | https://docs.aws.amazon.com/general/latest/gr/full_shutdown_services.html |

**Cuándo se actualizó:**
- La página no muestra una fecha "last updated".
- Su historial (https://docs.aws.amazon.com/general/latest/gr/lifecycle-doc-history.html) tiene una sola entrada, del 2026-03-23.
- El contenido más nuevo de las tablas es el lote del **2026-09-29**.

**Lo que la LC no cubre:**
- **No es exhaustiva para lo anterior a 2025.** No figuran, por ejemplo: Data Pipeline, Snowcone, Elastic Inference, Lex V1, CodeGuru Security, DeepRacer, CloudEndure Migration, Macie Classic, EC2-Classic y Honeycode. Esos casos están en la tabla 4.7.
- Los posts de lanzamiento mencionan un feed RSS de la LC, pero no encontré la URL. [no verificado]

### 4.2 Anuncios por lotes (What's New)

| Fecha | Título | URL | Contenido principal |
|---|---|---|---|
| 2025-05-20 | "AWS service changes" + lanzamiento de la Product Lifecycle page | https://aws.amazon.com/about-aws/whats-new/2025/05/aws-service-changes/ | Timestream LiveAnalytics cierra el 2025-06-20. Fin de soporte para Pinpoint, IQ, IoT Analytics, IoT Events, SimSpace Weaver, Panorama, Inspector Classic, Connect Voice ID y DMS Fleet Advisor |
| 2025-10-07 (la LC) / 2025-10-13 (What's New) | "AWS Service Availability Updates" | https://aws.amazon.com/about-aws/whats-new/2025/10/aws-service-availability/ | 19 servicios pasan a Maintenance desde el 2025-11-07 (entre ellos Migration Hub, ADS, CodeGuru Reviewer, Fraud Detector y Glacier vaults). Sunset: FinSpace, Lookout for Equipment, Greengrass v1, Proton |
| 2026-03-31 | "AWS Service Availability Updates" | https://aws.amazon.com/about-aws/whats-new/2026/03/aws-service-availability/ | Maintenance desde el 2026-04-30: App Runner, Audit Manager, ARC Readiness, Glue Ray, IoT FleetWise, SNS Message Data Protection y otros. CloudTrail Lake desde el 2026-05-31. Sunset: RDS Custom for Oracle, WorkMail, WorkSpaces Thin Client, Service Management Connector |
| 2026-06-30 | "AWS Service Availability Updates" | https://aws.amazon.com/about-aws/whats-new/2026/06/aws-service-availability/ | Maintenance desde el 2026-07-30: Bedrock Agents Classic, Kendra, Q Business, Simple AD, Cognito Sync, funciones de SageMaker AI, M2 self-managed y otros. Sunset: WorkSpaces PCoIP y Pools, AMS Advanced, re:Post Private, SageMaker Profiler |
| 2026-09-29 | "AWS Service Availability Updates" | https://aws.amazon.com/about-aws/whats-new/2026/09/aws-service-availability/ | Maintenance desde el 2026-10-29: Chime SDK SIP Media Application, WorkSpaces Secure Browser. Sunset: Managed Blockchain, DevOps Guru, Backint Agent for SAP ASE, Infrastructure Composer (consola). Retirado: Mechanical Turk |

**Notas sobre los lotes:**
- **Julio de 2024:** no hubo un post consolidado. Se publicaron avisos sueltos el 2024-07-25 y el 2024-07-29: Cloud9, CloudSearch, S3 Select, S3 Glacier Select, Forecast, CodeCommit (luego reabierto), Data Pipeline y CodeStar.
- **Frecuencia:** desde 2026 los lotes salen a fin de marzo, junio y septiembre. Por esa cadencia, el próximo probablemente salga **a fin de diciembre de 2026**. [no verificado: inferencia]

### 4.3 Los más peligrosos de recomendar por error (lista de bloqueo rápida)

| No recomendar | Estado | Recomendar en su lugar (según AWS) |
|---|---|---|
| AWS App Runner | Maintenance (2026-04-30) | **Amazon ECS Express Mode** |
| Amazon Kendra | Maintenance (2026-07-30) | **Bedrock Knowledge Bases** |
| Amazon Q Business | Maintenance (2026-07-30) | **Amazon Quick** |
| Bedrock Agents (Classic) | Maintenance (2026-07-30) | **Bedrock AgentCore** (Harness) |
| AWS Migration Hub (+ Strategy Recs, Orchestrator, Refactor Spaces), Application Discovery Service, .NET Porting Assistant y App2Container | Maintenance (2025-11-07) | **AWS Transform** |
| Snow Family (Snowball Edge, Snowcone, Snowmobile) | Cerrada o retirada | **DataSync**, **Data Transfer Terminal**; **Outposts** para edge |
| AWS App Mesh | **Retirado el 2026-09-30** | **ECS Service Connect** (ECS) / **VPC Lattice** (EKS) |
| CloudTrail Lake | Maintenance (2026-05-31) | CloudWatch (CloudTrail sigue con soporte completo) |
| AWS Audit Manager | Maintenance (2026-04-30) | AWS Config Conformance Packs |
| Systems Manager Incident Manager / Change Manager | Maintenance (2025-11-07) | SSM OpsCenter o ITSM de partners |
| Directory Service Simple AD | Maintenance (2026-07-30) | AWS Managed Microsoft AD |
| Timestream for LiveAnalytics | Maintenance (2025-06-20) | Timestream for InfluxDB |
| S3 Select / S3 Glacier Select / S3 Object Lambda | Maintenance | Athena u otras opciones; Lambda detrás de CloudFront o API Gateway |
| S3 Glacier "vaults" (API original) | Maintenance (2025-11 / 2025-12) | Clases de almacenamiento S3 Glacier |
| Amazon QLDB | **Retirado el 2025-07-31** | Aurora PostgreSQL |
| Amazon Pinpoint | **Retirado el 2026-10-30** | AWS End User Messaging, SES, Amazon Connect |
| AWS Proton | Retirado el 2026-10-07 | CloudFormation Git Sync, CodePipeline, GitHub Actions |
| Kinesis Data Analytics for SQL | Retirado (2026-01-27) | Managed Service for Apache Flink |
| AWS Cloud9 | Maintenance (2024-07-25) | IDE Toolkits / CloudShell |
| CloudSearch | Maintenance | OpenSearch Service |
| OpsWorks (todas las variantes) | Retirado en 2024 | EC2 o SSM (ojo: **SSM Application Manager también está en Maintenance**) |
| Infrastructure Composer (consola) | Sunset → **2026-12-07** | AWS Toolkit for VS Code |
| Q Developer IDE plugins | Sunset → 2027-04-30 | Kiro |
| AWS WAF Classic | Retirado el 2026-10-07 | AWS WAF |
| CloudEndure (Migration y DR) | Retirado | MGN (AWS Transform MGN) / Elastic Disaster Recovery |
| Classic Load Balancer | Vigente pero *previous generation* | ALB / NLB / GWLB |

**Lo contrario: servicios que siguen vigentes y conviene no descartar por error:**
- **AWS CodeCommit**: volvió a GA el 2025-11-24.
- **CodeGuru Profiler**: sigue vigente (CodeGuru Reviewer sí está en Maintenance).
- **Comprehend Medical**.
- **AWS Wickr**.
- **Bedrock**, **Knowledge Bases** y **Guardrails**: no los afecta el cierre de Agents Classic.

### 4.4 Tabla A: Maintenance (cerrado a clientes nuevos). Copia completa de LC-M, 56 filas

**Cómo leer las fechas:** la primera es el anuncio según la LC; la flecha marca el cierre efectivo a clientes nuevos.

**Etiqueta:** todas las filas son **[oficial]**. Si la fila no trae URL propia, la fuente es LC-M.

| Servicio/función | Fechas | Reemplazo según AWS | Fuente |
|---|---|---|---|
| AWS App Runner | 2026-03-31 → 2026-04-30 | Amazon ECS Express Mode | https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html |
| AWS Application Discovery Service | 2025-10-07 → 2025-11-07 | AWS Transform | https://docs.aws.amazon.com/application-discovery/latest/userguide/application-discovery-service-availability-change.html |
| Amazon ARC – Readiness Check | 2026-03-31 → 2026-04-30 | El resto de ARC sigue (Region switch, routing control, zonal shift) | https://docs.aws.amazon.com/r53recovery/latest/dg/arc-readiness-availability-change.html |
| AWS Audit Manager | 2026-03-31 → 2026-04-30 | AWS Config Conformance Packs | https://docs.aws.amazon.com/audit-manager/latest/userguide/audit-manager-availability-change.html |
| Amazon Bedrock Agents Classic | 2026-06-30 → 2026-07-30 | Amazon Bedrock AgentCore | https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html |
| Amazon Chime SDK SIP Media Application (PSTN Audio) | 2026-09-29 → 2026-10-29 | Amazon Connect | https://docs.aws.amazon.com/chime-sdk/latest/ag/sip-applications-maintenance-mode.html |
| Amazon Cloud Directory | 2025-10-07 → 2025-11-07; **fin de soporte 2027-07-24** | DynamoDB o Neptune | https://docs.aws.amazon.com/clouddirectory/latest/developerguide/cloud-directory-availability-change.html |
| AWS Cloud9 | 2024-07-25 | AWS IDE Toolkits o CloudShell | https://docs.aws.amazon.com/cloud9/latest/user-guide/welcome.html |
| Amazon CloudSearch | 2024-07-25 | Amazon OpenSearch Service | https://docs.aws.amazon.com/cloudsearch/latest/developerguide/what-is-cloudsearch.html |
| AWS CloudTrail Lake | 2026-03-31 → 2026-05-31 | CloudWatch | https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html |
| Amazon CodeCatalyst | 2025-11-07 (sin spaces nuevos) | Otros proveedores (AWS no nombra uno propio) | https://docs.aws.amazon.com/codecatalyst/latest/userguide/migration.html |
| Amazon CodeGuru Reviewer | 2025-10-07 → 2025-11-07 | Code review de Q Developer y code security de Inspector | https://docs.aws.amazon.com/codeguru/latest/reviewer-ug/codeguru-reviewer-availability-change.html |
| Amazon Cognito Sync | 2026-06-30 → 2026-07-30 | AWS AppSync o DynamoDB | https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sync-availability-change.html |
| Amazon Comprehend: Topic Modeling, Event Detection, Prompt Safety Classification | 2026-03-31 → 2026-04-30 | LLMs de Bedrock y Guardrails (el resto de Comprehend sigue) | https://docs.aws.amazon.com/comprehend/latest/dg/comprehend-availability-change.html |
| AWS Directory Service – Simple AD | 2026-06-30 → 2026-07-30 | AWS Managed Microsoft AD | https://docs.aws.amazon.com/directoryservice/latest/admin-guide/simple-ad-availability-change.html |
| Amazon Forecast | 2024-07-29 | SageMaker Canvas | https://docs.aws.amazon.com/forecast/latest/dg/what-is-forecast.html |
| Amazon Fraud Detector | 2025-10-07 → 2025-11-07 | SageMaker, AutoGluon o AWS WAF | https://docs.aws.amazon.com/frauddetector/latest/ug/frauddetector-availability-change.html |
| Amazon FSx File Gateway | 2024-10-28 | Acceso directo a FSx for Windows File Server | https://aws.amazon.com/blogs/storage/switch-your-file-share-access-from-amazon-fsx-file-gateway-to-amazon-fsx-for-windows-file-server/ |
| AWS Glue – Ray jobs | 2026-03-31 → 2026-04-30 | Amazon EKS | https://docs.aws.amazon.com/glue/latest/dg/awsglue-ray-jobs-availability-change.html |
| AWS HealthOmics variant/annotation store | 2025-11-07 | Opciones de migración en la guía | https://docs.aws.amazon.com/omics/latest/dev/variant-store-availability-change.html |
| AWS IoT Device Defender – Detect | 2026-06-30 → 2026-08-31 | (Audit sigue) | https://docs.aws.amazon.com/iot-device-defender/latest/devguide/dd-detect-availability-change.html |
| AWS IoT FleetWise | 2026-03-31 → 2026-04-30 | Guidance for Connected Mobility on AWS | https://docs.aws.amazon.com/iot-fleetwise/latest/developerguide/iotfleetwise-availability-change.html |
| AWS IoT SiteWise Data Processing Pack | 2025-10-07 → 2025-11-07 | Integraciones open source o de partners | https://docs.aws.amazon.com/iot-sitewise/latest/userguide/iotsitewise-dpp-availability-change.html |
| AWS IoT SiteWise Monitor | 2025-10-07 → 2025-11-07 | Plugin de SiteWise para Amazon Managed Grafana | https://docs.aws.amazon.com/iot-sitewise/latest/appguide/iotsitewise-monitor-availability-change.html |
| Amazon Kendra | 2026-06-30 → 2026-07-30 | Amazon Bedrock Knowledge Bases | https://docs.aws.amazon.com/kendra/latest/dg/kendra-availability-change.html |
| AWS Mainframe Modernization – Managed Runtime | 2025-11-07 | AWS Transform (o self-managed, que también está en Maintenance) | https://docs.aws.amazon.com/m2/latest/userguide/mainframe-modernization-availability-change.html |
| AWS Mainframe Modernization – Self-Managed (Rocket, Precisely, NTT DATA, mLogica, Stromasys) | 2026-06-30 → 2026-07-30 | Oferta directa del proveedor y AWS Transform | (misma) |
| Console – myApplications | 2026-06-30 → 2026-07-30 | AWS Resource Groups | https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/aws-myApplications-availability-change.html |
| AWS Migration Hub (Strategy Recs, Orchestrator, Journeys, EC2 Instance Recs; también Refactor Spaces) | 2025-11-07 | AWS Transform | https://docs.aws.amazon.com/migrationhub/latest/ug/migrationhub-availability-change.html |
| Amazon Monitron | 2024-10-31 | AWS Partners | https://aws.amazon.com/blogs/machine-learning/maintain-access-and-consider-alternatives-for-amazon-monitron/ |
| AWS .NET Modernization Tools (Porting Assistant, App2Container, Toolkit for .NET Refactoring, Microservice Extractor) | 2025-11-07 | AWS Transform | https://docs.aws.amazon.com/portingassistant/latest/userguide/what-is-porting-assistant.html |
| Amazon Q Business | 2026-06-30 → 2026-07-30 | Amazon Quick | https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/qbusiness-availability-change.html |
| Amazon Rekognition – Streaming Events y Batch Image Content Moderation | 2026-03-31 → 2026-04-30 | [no verificado] (los links de la LC redirigen a la raíz) | LC-M |
| AWS Resource Groups – Group Lifecycle Events | 2026-06-30 → 2026-07-30 | [no verificado] | LC-M |
| Amazon S3 Glacier Direct (vaults, API REST de 2012) | Anunciado 2025-10-07. Cierre: 2025-11-07 según el What's New; 2025-12-15 según la página de precios | Clases de almacenamiento S3 Glacier | https://docs.aws.amazon.com/amazonglacier/latest/dev/introduction.html |
| Amazon S3 Glacier Select | 2024-07-25 | Ver el blog "How to optimize querying your data in Amazon S3" | https://aws.amazon.com/blogs/storage/how-to-optimize-querying-your-data-in-amazon-s3/ |
| Amazon S3 Object Lambda | 2025-11-07 | Lambda vía CloudFront o API Gateway | https://docs.aws.amazon.com/AmazonS3/latest/userguide/amazons3-ol-change.html |
| Amazon S3 Select | 2024-07-25 | (mismo blog) | https://docs.aws.amazon.com/AmazonS3/latest/userguide/selecting-content-from-objects.html |
| SageMaker AI – A2I | 2026-06-30 → 2026-07-30 | [no verificado] | https://docs.aws.amazon.com/sagemaker/latest/dg/a2i-use-augmented-ai-a2i-human-review-loops.html |
| SageMaker AI – Clarify | 2026-06-30 → 2026-07-30 | Open source (SHAP), SageMaker MLflow, CloudWatch, Bedrock Evaluations | https://docs.aws.amazon.com/sagemaker/latest/dg/clarify-availability-change.html |
| SageMaker AI – Debugger | 2026-06-30 → 2026-07-30 | [no verificado] | LC-M |
| SageMaker AI – GeoSpatial | 2026-06-30 → 2026-07-30 | Exportar a S3 | https://docs.aws.amazon.com/sagemaker/latest/dg/geospatial.html |
| SageMaker AI – Ground Truth | 2026-06-30 → 2026-07-30 | [no verificado] | https://docs.aws.amazon.com/sagemaker/latest/dg/sms.html |
| SageMaker AI – Model Monitor | 2026-06-30 → 2026-07-30 | Monitoreo open source, QuickSight, CloudWatch | https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor-availability-change.html |
| SageMaker AI – Role Manager | 2026-06-30 → 2026-07-30 | IAM, Identity Center, IaC | https://docs.aws.amazon.com/sagemaker/latest/dg/role-manager-availability-change.html |
| SageMaker AI – Studio Lab | 2026-06-30 → 2026-07-30 | SageMaker Studio | https://docs.aws.amazon.com/sagemaker/latest/dg/studio-lab-availability-change.html |
| Service Catalog – AppRegistry | 2026-06-30 → 2026-07-30 | [no verificado] | https://docs.aws.amazon.com/servicecatalog/latest/arguide/app-registry-availability-change.html |
| Amazon SNS – Message Data Protection | 2026-03-31 → 2026-04-30 | Arquitectura basada en Lambda | https://docs.aws.amazon.com/sns/latest/dg/sns-message-data-protection-availability-change.html |
| Systems Manager – Application Manager | 2026-06-30 → 2026-07-30 | Console for SAP Applications, tagging, Resource Groups, Resource Explorer | https://docs.aws.amazon.com/systems-manager/latest/userguide/application-manager-availability-change.html |
| Systems Manager Change Manager | 2025-11-07 | ITSM de partners | https://docs.aws.amazon.com/systems-manager/latest/userguide/change-manager-availability-change.html |
| Systems Manager Incident Manager | 2025-11-07 | SSM OpsCenter; PagerDuty, Jira SM o ServiceNow | https://docs.aws.amazon.com/incident-manager/latest/userguide/migration-guides.html |
| AWS Thinkbox Deadline 10 | 2025-11-07 | AWS Deadline Cloud | https://aws.amazon.com/thinkbox-deadline/ |
| Amazon Timestream for LiveAnalytics | 2025-06-20 | Timestream for InfluxDB | https://docs.aws.amazon.com/timestream/latest/developerguide/AmazonTimestreamForLiveAnalytics-availability-change.html |
| AWS Usage Report | 2025-10-07 | Cost and Usage Reports o Data Exports | https://docs.aws.amazon.com/cur/latest/userguide/what-is-cur.html |
| WorkSpaces – PCoIP Web Access | 2025-11-07 | DCV o clientes nativos | https://docs.aws.amazon.com/workspaces/latest/userguide/amazon-workspaces-web-access.html |
| WorkSpaces Secure Browser | 2026-09-29 → 2026-10-29 | WorkSpaces Applications con imagen de Chrome | https://docs.aws.amazon.com/workspaces-web/latest/adminguide/workspaces-secure-browser-maintenance-mode.html |

### 4.5 Tabla B: Sunset (con fecha de fin de soporte). Copia completa de LC-S, 14 filas. Todas [oficial]

| Servicio/función | Anuncio → fin de soporte | Reemplazo según AWS | Fuente |
|---|---|---|---|
| AWS Backint Agent for SAP ASE | 2026-09-29 → 2027-09-29 | Backup nativo de ASE a S3, S3 File Gateway o terceros | https://docs.aws.amazon.com/sap/latest/sap-AnyDB/ase-backint-end-of-support.html |
| Amazon DevOps Guru | 2026-09-29 → 2027-09-29 (el What's New dice 09-30) | CloudWatch (anomalías) y AWS DevOps Agent | https://docs.aws.amazon.com/devops-guru/latest/userguide/devops-guru-end-of-support.html |
| **AWS Infrastructure Composer (consola)** | 2026-09-29 → **2026-12-07** | AWS Toolkit for VS Code | https://docs.aws.amazon.com/infrastructure-composer/latest/dg/composer-availability-change.html |
| Amazon Managed Blockchain (Access, Query, Fabric) | 2026-09-29 → 2027-09-29 | Nodos autogestionados o de terceros; Fabric en EC2 o EKS | https://docs.aws.amazon.com/managed-blockchain/latest/hyperledger-fabric-dev/managed-blockchain-end-of-support.html |
| AWS Managed Services (AMS) Advanced | 2026-06-30 → 2027-06-30 | AMS Accelerate, Support Unified Operations o partners | https://docs.aws.amazon.com/managedservices/latest/userguide/SunsetPlan.html |
| Amazon Q Developer IDE plugins | 2026-04-30 → 2027-04-30 | Kiro | https://aws.amazon.com/blogs/devops/amazon-q-developer-end-of-support-announcement/ |
| Amazon RDS Custom for Oracle | 2026-03-31 → 2027-03-31 | Oracle autogestionado en EC2 | https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/RDS-Custom-for-Oracle-end-of-support.html |
| AWS re:Post Private | 2026-06-30 → 2027-06-30 | Stack Overflow for Teams; AWS Builder Center | https://docs.aws.amazon.com/repostprivate/latest/userguide/repost-private-end-of-support.html |
| SageMaker AI – Profiler | 2026-06-30 → 2027-06-30 | Profiler de PyTorch o TensorFlow con TensorBoard, y CloudWatch | https://docs.aws.amazon.com/sagemaker/latest/dg/profiler-availability-change.html |
| AWS Service Management Connector | 2026-03-31 → 2027-03-31 | Partners o SDK; integraciones nativas de Security Hub CSPM | https://docs.aws.amazon.com/smc/latest/ag/smc-end-of-support.html |
| Amazon WorkMail | 2026-03-31 → 2027-03-31 | Correo de terceros | https://docs.aws.amazon.com/workmail/latest/adminguide/workmail-end-of-support.html |
| WorkSpaces – PCoIP | 2026-06-30 → 2027-06-30 | Amazon DCV | https://docs.aws.amazon.com/workspaces/latest/adminguide/workspaces-pcoip-end-of-support.html |
| WorkSpaces – Pools | 2026-06-30 → 2027-06-30 | WorkSpaces Applications | https://docs.aws.amazon.com/workspaces/latest/adminguide/wsp-pools-end-of-support.html |
| WorkSpaces Thin Client | 2026-03-31 → 2027-03-31 | Thin clients de partners | https://docs.aws.amazon.com/workspaces-thin-client/latest/ug/workspacesthinclient-end-of-support.html |

### 4.6 Tabla C: Full Shutdown (retirados). Copia completa de LC-F, 62 filas

**Cómo leer las fechas:** la fecha es el fin de soporte según LC-F.

**Etiquetas:** todas las filas son **[oficial]**.
- "LC-F" en la columna fuente: no hay página específica, porque muchas guías de servicio ya dan 404.
- "[no verificado]" en la columna reemplazo: AWS no nombra un reemplazo o no lo encontré.

| Servicio/función | Fin | Reemplazo | Fuente |
|---|---|---|---|
| **AWS App Mesh** | 2026-09-30 (cerrado a clientes nuevos desde 2024-09-24) | ECS Service Connect (ECS) / VPC Lattice (EKS) | https://aws.amazon.com/blogs/containers/migrating-from-aws-app-mesh-to-amazon-ecs-service-connect/ |
| ADS – Discovery Connector | 2025-11-17 | [no verificado] | LC-F |
| AWS Backup Storage Service | 2024-06-12 | [no verificado] | LC-F |
| AWS BugBust | 2025-08-13 | — | LC-F |
| Amazon Chime (la aplicación; el Chime SDK sigue) | 2026-02-20 | AWS Wickr o partners | https://aws.amazon.com/blogs/messaging-and-targeting/update-on-support-for-amazon-chime/ |
| Chime SDK – Carrier Voice Focus | 2026-06-30 | — | What's New 2026-06 |
| Chime SDK – Proxy Sessions | 2026-04-07 según LC (2026-03-31 según el What's New) | — | What's New 2026-03 |
| CloudEndure DR – GovCloud | 2025-10-01 según LC (2025-09-29 según la doc de CloudEndure) | AWS Elastic Disaster Recovery | https://docs.cloudendure.com/Content/FAQ/FAQ/CloudEndure_DR_EOL_FAQ.htm |
| Amazon CloudWatch Evidently | 2025-10-17 | Feature flags de AWS AppConfig | https://aws.amazon.com/blogs/mt/support-for-amazon-cloudwatch-evidently-ending-soon/ |
| AWS CodeStar | 2024-07-25 | [no verificado] | LC-F |
| Amazon Connect Voice ID | 2026-05-20 | Partners de Marketplace | https://docs.aws.amazon.com/connect/latest/adminguide/amazonconnect-voiceid-end-of-support.html |
| AWS DMS Fleet Advisor | 2026-05-20 | Migration Evaluator | https://docs.aws.amazon.com/dms/latest/userguide/dms_fleet.advisor-end-of-support.html |
| AWS DataSync Discovery | 2025-05-20 | [no verificado] | What's New 2025-05 |
| AWS DeepComposer | 2025-09-17 | — | LC-F |
| AWS DeepLens | 2024-01-31 | — | LC-F |
| Amazon Elastic Transcoder | 2025-11-13 | AWS Elemental MediaConvert | https://aws.amazon.com/blogs/media/support-for-amazon-elastic-transcoder-ending-soon/ |
| Elemental MediaLive y MediaPackage – regiones aisladas | 2026-06-30 | — | LC-F |
| AWS Elemental MediaStore | 2025-11-12 | S3, o MediaPackage para lo avanzado | https://aws.amazon.com/blogs/media/support-for-aws-elemental-mediastore-ending-soon/ |
| Amazon FinSpace | 2026-10-07 | kdb Insights autogestionado | https://docs.aws.amazon.com/finspace/latest/userguide/amazon-finspace-end-of-support.html |
| Amazon Inspector Classic | 2026-05-20 | Amazon Inspector (actual) | https://aws.amazon.com/inspector/faqs/ |
| AWS IoT 1-Click | 2025-01-29 | — | LC-F |
| **AWS IoT Analytics** | 2025-12-15 | Kinesis o Firehose, S3, Glue, Athena, QuickSight | https://docs.aws.amazon.com/iotanalytics/latest/userguide/mig-options.html (vista en búsqueda) |
| Fleet Hub for IoT Device Management | 2025-10-18 | — | LC-F |
| **AWS IoT Events** | 2026-05-20 | IoT Core, Kinesis, DynamoDB, EventBridge, alarmas de CloudWatch | https://docs.aws.amazon.com/iotevents/latest/developerguide/iotevents-end-of-support.html (vista en búsqueda) |
| AWS IoT Greengrass V1 | 2026-10-07 | Greengrass V2 | https://docs.aws.amazon.com/greengrass/v1/developerguide/what-is-gg.html |
| AWS IoT RoboRunner | 2024-03-14 | — | LC-F |
| AWS IoT Things Graph | 2022-11-09 | — | LC-F |
| AWS IQ | 2026-05-20 según LC (2026-05-28 según la doc) | [no verificado] | LC-F |
| **Kinesis Data Analytics for SQL** | Sin creaciones desde 2025-10-15; borrado desde 2026-01-27 | Managed Service for Apache Flink | https://docs.aws.amazon.com/kinesisanalytics/latest/dev/discontinuation.html |
| Lake Formation Governed Tables | 2024-12-31 | [no verificado] | LC-F |
| Lookout for Equipment | 2026-10-07 | Detección de anomalías de IoT SiteWise | https://aws.amazon.com/blogs/machine-learning/preserve-access-and-explore-alternatives-for-amazon-lookout-for-equipment/ |
| Lookout for Metrics | 2025-10-10 | Anomaly detection de OpenSearch, CloudWatch, Redshift ML, QuickSight, Glue DQ | https://aws.amazon.com/blogs/machine-learning/transitioning-off-amazon-lookout-for-metrics/ |
| Lookout for Vision | 2025-10-31 | SageMaker AI, partners o Bedrock | https://aws.amazon.com/blogs/machine-learning/exploring-alternatives-and-seamlessly-migrating-data-from-amazon-lookout-for-vision/ |
| Amazon Lumberyard | 2021-05-01 | [no verificado] | LC-F |
| M2 Application Testing | 2025-10-07 | — | What's New 2025-10 |
| Amazon Mechanical Turk (incluye el workforce MTurk de Ground Truth y A2I) | 2026-09-29 según LC (2026-09-30 según mturk.com) | AWS no nombra reemplazo | https://www.mturk.com/help |
| AWS Mobile Hub | 2021-10-31 | Probablemente Amplify [no verificado] | LC-F |
| AWS NICE EnginFrame | 2025-09-25 | [no verificado] | LC-F |
| Amazon Nimble Studio | 2024-06-30 | [no verificado] | LC-F |
| **AWS OpsWorks** (Chef Automate, Puppet Enterprise, Stacks: 4 filas) | 2024-05-01 según LC (Stacks: 2024-05-26 según la doc) | EC2 o SSM | https://aws.amazon.com/blogs/mt/seamlessly-off-board-from-aws-opsworks-stacks-by-detaching-resources/ |
| AWS Panorama | 2026-05-20 según LC (2026-05-31 según la doc) | Greengrass, EKS o ECS Anywhere, SSM | https://docs.aws.amazon.com/panorama/latest/dev/panorama-end-of-support.html (vista en búsqueda) |
| **Amazon Pinpoint** | **2026-10-30** | Connect (campañas, Customer Profiles), End User Messaging (SMS, voz, push), SES (email) | https://docs.aws.amazon.com/pinpoint/latest/userguide/migrate.html |
| AWS Private 5G | 2025-05-20 | — | What's New 2025-05 |
| **AWS Proton** | 2026-10-07 | CloudFormation Git Sync, Harmonix, CodePipeline con CodeBuild, GitHub Actions | https://docs.aws.amazon.com/proton/latest/userguide/proton-end-of-support.html |
| **Amazon QLDB** | 2025-07-31 | Aurora PostgreSQL | https://aws.amazon.com/jp/blogs/news/amazon-qldb-to-aurora-postgresql/ |
| Amazon RDS on VMware | 2022-05-01 | [no verificado] | LC-F |
| Rekognition Person Pathing | 2025-10-31 | — | LC-F |
| AWS RoboMaker | 2025-09-10 | Simulación en contenedores con AWS Batch | LC-F |
| SageMaker AI – Ground Truth Plus | 2026-06-30 | — | What's New 2026-06 |
| AWS Server Migration Service | 2023-04-01 | MGN (hoy AWS Transform MGN) | LC-F |
| AWS SimSpace Weaver | 2026-03-31 | [no verificado] | LC-F |
| AWS Snowball Edge (entrada ambigua; ver 4.7) | 2025-11-12 | DataSync, Data Transfer Terminal; Outposts | https://docs.aws.amazon.com/snowball/latest/developer-guide/snowball-edge-availability-change.html |
| AWS Snowblade | 2024-11-12 | — | LC-F |
| **AWS Snowmobile** | 2024-03-14 | DataSync o Data Transfer Terminal | LC-F |
| Amazon Sumerian | 2023-03-01 | — | LC-F |
| **AWS WAF Classic** | 2026-10-07 | AWS WAF | https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html |
| Amazon WorkDocs | 2025-04-25 | Sólo exportación | https://aws.amazon.com/blogs/business-productivity/how-to-migrate-content-from-amazon-workdocs/ |
| Amazon WorkLink | 2021-11-30 | [no verificado] | LC-F |
| WorkSpaces Application Manager | 2023-09-01 | [no verificado] | LC-F |

### 4.7 Tabla D: casos que no están en la LC o tienen matices

| Servicio/función | Estado actual | Fechas | Reemplazo | Fuente | Tag |
|---|---|---|---|---|---|
| **AWS CodeCommit** | **Reabierto: GA otra vez y acepta clientes nuevos** | Cerrado 2024-07-25; reabierto 2025-11-24 | — (vigente; también en el alcance de C03) | https://aws.amazon.com/blogs/devops/aws-codecommit-returns-to-general-availability/ · https://docs.aws.amazon.com/codecommit/latest/userguide/history.html | [oficial] |
| AWS Data Pipeline | Cerrado a clientes nuevos (no figura en la LC) | Banner sin fecha; 2024-07-25 según terceros | AWS Glue (la página /datapipeline/ redirige a /glue/) | https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/what-is-datapipeline.html | [oficial]; fecha [terceros] |
| Snowball Edge, generación actual (210 TB y 104 vCPU) | Cerrado a clientes nuevos | 2025-11-07 | DataSync, Data Transfer Terminal; Outposts | https://aws.amazon.com/blogs/storage/aws-snow-device-updates/ | [oficial] |
| Snowball Edge, generación anterior / **Snowcone** | Retirados | Sin pedidos desde 2024-11-12; soporte hasta 2025-11-12 | (ídem) | (blog de Snow device updates) | [oficial] |
| Amazon Elastic Inference | "No longer available" | Cerrado a clientes nuevos 2023-04-15; fecha de apagado final [no verificado] | Inferencia de SageMaker AI | https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_ElasticInferenceAccelerator.html | [oficial] |
| Amazon Honeycode | Retirado | 2024-02-29 | — | https://www.devclass.com/development/2023/08/30/muted-response-speaks-volumes-as-aws-scraps-low-code-honeycode/1631004 | [terceros] |
| AWS DeepRacer (consola) | Retirado | Student Portal 2025-09-15; servicio 2025-12-15 | "DeepRacer on AWS" (open source) | https://aws.amazon.com/deepracer/faqs/ | [oficial] |
| Amazon Lex V1 | Retirado | 2025-09-15 | Lex V2 | https://docs.aws.amazon.com/lexv2/latest/dg/migration.html | [oficial] |
| CodeGuru Security (preview) | Retirado | 2025-11-20 | Q Developer o Inspector code security | https://docs.aws.amazon.com/cli/latest/reference/codeguru-security/ | [oficial] |
| **CodeGuru Profiler** | **Vigente** | — | — | https://docs.aws.amazon.com/codeguru/latest/profiler-ug/what-is-codeguru-profiler.html | [oficial] |
| Macie Classic | Retirado | El historial de la doc ya lo da por descontinuado al 2022-05-20 | Amazon Macie | https://docs.aws.amazon.com/macie/latest/user/doc-history.html | [oficial] |
| Amazon SimpleDB | Legacy: no está en la LC y la página sigue activa | "Cerrado a clientes nuevos" [no verificado] | DynamoDB (según la FAQ) | https://aws.amazon.com/simpledb/faqs/ | [oficial] |
| CloudEndure Migration / CloudEndure DR | Retirados | DR comercial 2024-03-31; GovCloud 2025-09-29; China hasta 2026-08-29 | MGN / DRS | https://docs.cloudendure.com/Content/FAQ/FAQ/CloudEndure_DR_EOL_FAQ.htm | [oficial] |
| EC2-Classic | Retirado | Completado en 2023 | VPC | https://aws.amazon.com/blogs/aws/ec2-classic-is-retiring-heres-how-to-prepare/ | [oficial] |
| Classic Load Balancer | Vigente pero *previous generation* | — | ALB / NLB / GWLB | https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/introduction.html | [oficial] |
| AWS SDK for JavaScript v2 | Fin de soporte | 2025-09-08 | SDK v3 | https://aws.amazon.com/blogs/developer/announcing-end-of-support-for-aws-sdk-for-javascript-v2/ | [oficial] |
| Runtimes de Lambda | Deprecados: python3.8–3.10, nodejs16/18/20.x, dotnet6/8, ruby3.2, provided.al2, java8 y go1.x (AL1), entre otros. **Amazon Linux 2 llegó a fin de vida el 2026-06-30** | (ver la página) | Runtimes sobre AL2023 | https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html | [oficial] |
| Comprehend Medical, AWS Wickr, EMR, Private CA, ACM | **Vigentes** (no aparecen en la LC) | — | — | LC-M, LC-S, LC-F | [oficial] (por ausencia) |
| Workload Discovery on AWS (solución) | Archivada el 2026-08-14 | — | — | Ver `04-descubrimiento-y-diagramas.md` | (otro informe) |
| `aws-diagram-mcp-server` | Retirado de PyPI | — | — | Ver `04-descubrimiento-y-diagramas.md` | (otro informe) |

### 4.8 Discrepancias entre fuentes oficiales

Cuando las fuentes difieren, el agente debe citar la fecha más temprana.

- **DevOps Guru:** 2027-09-29 según LC-S; 09-30 según el What's New.
- **Panorama:** 05-20 según LC; 05-31 según su doc.
- **AWS IQ:** 05-20 según LC; 05-28 según su doc.
- **OpsWorks Stacks:** 2024-05-01 según LC; 05-26 según su doc.
- **MediaStore:** 11-12 según LC; 11-13 según su doc.
- **Evidently:** 10-17 según LC; 10-16 según su doc.
- **Chime SDK Proxy Sessions:** 04-07 según LC; 03-31 según el What's New.
- **Mechanical Turk:** 09-29 según LC; 09-30 según mturk.com.
- **CloudEndure DR GovCloud:** 10-01 según LC; 09-29 según su doc.
- **Glacier vaults:** 2025-11-07 según el What's New; 2025-12-15 según la página de precios.
- **Lote de octubre de 2025:** fechado 10-07 en la LC y 10-13 en el What's New.
- **"Snowball Edge" en LC-F (2025-11-12):** choca con el "closed to new customers" de la doc (2025-11-07). Lo más probable es que la fila de LC-F se refiera a la generación anterior.
- **Links rotos en LC-M:** Rekognition (dos funciones), SageMaker Debugger y Resource Groups GLE redirigen a la raíz de su guía.

## 5. Cómo mantener actualizado el corpus

### 5.1 Feeds y páginas de cambios (verificados el 2026-11-26)

| Fuente | URL | Qué trae / estado al capturar | Tag |
|---|---|---|---|
| **What's New (RSS)** | https://aws.amazon.com/about-aws/whats-new/recent/feed/ | 93 ítems; `lastBuildDate` del 26-Nov-2026. Trae cada lanzamiento, GA, renombre y lote de "Service Availability Updates" | [oficial] |
| AWS News Blog (RSS) | https://aws.amazon.com/blogs/aws/feed/ | 20 ítems; el último del 24-Nov-2026 | [oficial] |
| **AWS Architecture Blog (RSS)** | https://aws.amazon.com/blogs/architecture/feed/ · web: https://aws.amazon.com/blogs/architecture/ | 20 ítems; el último del 20-Nov-2026. Aquí sale el anuncio de cada cambio del Framework | [oficial] |
| RSS por guía de docs | Patrón `https://docs.aws.amazon.com/<ruta-guía>/<slug>.rss`. Probado y funcionando: https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentic-ai-lens.rss (`application/rss+xml`) | El patrón no sirve para todas las guías: para el Framework y la LC no encontré el nombre del .rss, aunque sus páginas dicen "subscribe to the RSS feed" | [oficial] (patrón parcial) |
| Release notes del Framework | https://docs.aws.amazon.com/wellarchitected/latest/framework/release-notes.md | Versión Markdown, directa para comparar diferencias | [oficial] |
| Release notes de WA Tool y WA Agent | https://docs.aws.amazon.com/wellarchitected/latest/userguide/release-notes.html | WA Agent en preview: puede cambiar seguido | [oficial] |
| Portada de WA (recuadro "What's new") | https://docs.aws.amazon.com/wellarchitected/ | Indica qué lenses se actualizaron y cuándo | [oficial] |
| `document-revisions` de cada lens | `https://docs.aws.amazon.com/wellarchitected/latest/<lens>/document-revisions.html` (algunas usan `document-history.html` o `release-notes.html`) | Fecha de la última revisión | [oficial] |
| LC: Maintenance, Sunset y Full Shutdown | URLs en §3.4 (agregar `.md` para comparar) | No tiene RSS conocido: detectar cambios por hash | [oficial] |
| Lotes de Service Availability | Patrón `https://aws.amazon.com/about-aws/whats-new/<AAAA>/<MM>/aws-service-availability/` | 2025-10, 2026-03, 2026-06 y 2026-09 existen. Próximo esperado: 2026-12 [no verificado] | [oficial] |
| Doc history de guías clave | SRA: …/security-reference-architecture/doc-history.html · Fault Isolation: …/aws-fault-isolation-boundaries/document-history.html · AgentCore: …/bedrock-agentcore/latest/devguide/doc-history.html · Bedrock: …/bedrock/latest/userguide/doc-history.html · Control Tower: …/controltower/latest/userguide/doc-history.html | Una fila por guía del corpus | [oficial] |
| Guía del examen SAP-C03 (in-scope services) | https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/sap-03-in-scope-services.html | Cambia poco, pero define el alcance | [oficial] |
| AWS Knowledge MCP Server | https://knowledge-mcp.global.api.aws | Consultas en vivo: `search_documentation` (incluye What's New y blogs), `read_documentation`, `get_regional_availability` | [oficial] |

### 5.2 Cadencia recomendada

Esto es propuesta propia, armada sobre las fuentes de arriba:

| Frecuencia | Qué revisar | Acción si cambia |
|---|---|---|
| **En cada diseño** (en tiempo de ejecución) | `get_regional_availability` para cada servicio o feature en las Regiones objetivo. Estado de cada servicio contra LC-M, LC-S y LC-F (§4). Bedrock model lifecycle si se elige un modelo. Runtimes de Lambda si hay Lambda | Bloquear la recomendación o proponer el reemplazo oficial |
| **Diario** | What's New RSS. Filtrar títulos y descripciones por: `availability`, `maintenance`, `end of support`, `no longer`, `sunset`, `renamed`, `rebrand`, `generally available`, `Well-Architected`, `Control Tower`, `Organizations`, `Bedrock`, `AgentCore`, `Transform` | Anotar en la cola de cambios del corpus |
| **Semanal** | Architecture Blog y News Blog RSS. Hash de las 3 páginas de la LC (versión `.md`). Release notes de WA Tool y WA Agent | Actualizar §4 y las filas afectadas |
| **Mensual** | Release notes del Framework (`.md`). Recuadro "What's new" de la portada de WA. `document-revisions` de los lenses prioritarios (GenAI, Agentic AI, SaaS, Serverless, Hybrid Networking, Migration, FSI). "Last updated" de las Decision Guides. Doc history de SRA, Control Tower, AgentCore y Fault Isolation | Refrescar la fecha y el resumen de la fila; marcar "revisado AAAA-MM-DD" |
| **Trimestral** (primera semana de abril, julio, octubre y enero) | Post "AWS Service Availability Updates" del trimestre (patrón de URL en 5.1) | Agregar las filas nuevas a las tablas 4.4 a 4.6 y revisar la lista de bloqueo 4.3 |
| **Después de re:Invent** (principios de diciembre; fecha exacta 2026 [no verificado]) | Revisión completa del corpus: es el pico anual de lanzamientos y renombres | Pasar de nuevo por todas las secciones |
| **Cuando cambie el examen** | Guía SAP-C03 (comparison e in-scope services) | Ajustar §2.0 y las prioridades |

### 5.3 Cómo debería guardar el corpus el agente

Recomendación de diseño. No está implementado.

1. **Un registro por documento** con estos campos: `id`, `titulo`, `url`, `url_md` (la URL con `.md`), `dominio_sap`, `tipo` (whitepaper / lens / guía / decision-guide / servicio-doc / lifecycle), `fecha_publicacion`, `fecha_ultima_revision`, `fecha_captura`, `hash_contenido`, `estado` (vigente / historical / redirige / maintenance / sunset / retirado), `reemplazo`, `tag` ([oficial] / [terceros] / [no verificado]).
2. **Ingesta en Markdown.** Bajar la versión `.md` de docs.aws.amazon.com, que no trae JavaScript ni navegación. Para blogs y What's New, extraer el `<article>`.
3. **Detección de cambios.**
   - Comparar `hash_contenido` en cada pasada programada.
   - Si cambió, re-resumir sólo esa fila y registrar la diferencia.
   - Si una URL redirige a otra guía, marcarla `redirige` y apuntar al destino. Así pasó con Hybrid Connectivity, PrivateLink, Advanced Multi-AZ, CAF for AI, el IR Guide y los pillar whitepapers.
4. **Regla de oro al responder.** Antes de recomendar un servicio, el agente:
   - (a) cruza el servicio con LC-M, LC-S y LC-F;
   - (b) comprueba la disponibilidad en la Region;
   - (c) cita la URL y la `fecha_ultima_revision` de la fuente.
   - Si la fuente tiene más de 24 meses (por ejemplo Serverless Lens 2022 o SaaS Lens 2023), lo dice y la contrasta con docs más recientes.
5. **Programación.** Las pasadas diarias, semanales y mensuales pueden correr como tarea programada de Claude Code (skill `schedule` o `loop`) que use WebFetch o el Knowledge MCP y escriba un diff en `research/`. Es una opción de implementación, no está verificada.

---

## 6. Lo que quedó sin verificar

**Well-Architected:**
- Si el lens por defecto de WA Tool ya usa el Framework 2026-11-16 o sigue en la v13. La página del Framework ofrece el contenido nuevo como *custom lens* JSON para importar.
- Que la nueva versión se llame "v14": la página no le pone número.
- Los alias exactos de los lenses del Lens Catalog para la API: se obtienen con `ListLenses`.
- La fecha de revisión del Life Sciences Lens: su página de revisiones no abrió. Uso la fecha de publicación, 2025-12-30.
- La discrepancia del HPC Lens: su página menciona el Lens Catalog, pero la tabla oficial del Catalog no lo incluye.
- Que las URL antiguas de Performance Efficiency y Sustainability redirijan: no lo probé. Las de Security, Reliability, Cost Optimization y Operational Excellence sí, según otro informe de este proyecto.

**Fuentes vivas:**
- La URL del RSS de la página AWS Lifecycle Changes y la del RSS del Framework. El patrón `<slug>.rss` funciona para el Agentic AI Lens, pero no lo encontré para esas dos.
- La raíz https://docs.aws.amazon.com/prescriptive-guidance/ devolvió 403 a curl; las guías individuales sí abren.

**Fechas y versiones de §2:**
- El número de versión de CAF ("3.0").
- El año de la versión v1.17.1 de LZA: 2026 es inferido.
- El día exacto del renombre a AWS Transform MGN (08-06-2026).
- Fechas que sólo vienen de búsqueda: Database Savings Plans (2025-12-02), GA del nuevo Security Hub (2025-12) y "How AWS Pricing Works" (2024-12-18).
- La fecha de la guía "Building multi-tenant architectures for agentic AI".
- La guía "Governing and architecting agentic AI": da 404 al pedirla directo.
- La fecha del blog "Deployment models for AWS Network Firewall".
- Muchas páginas de servicio no muestran fecha. Para ellas la referencia es la fecha de captura, 2026-11-26.

**Servicios deprecados (§4):**
- La fecha de apagado final de Elastic Inference.
- La fecha exacta de retiro de Macie Classic.
- La fecha de fin de CloudEndure Migration.
- Si SimpleDB está cerrado a clientes nuevos.
- La fecha oficial del cierre de Data Pipeline: 2024-07-25 viene de terceros.
- Honeycode: sólo hay fuentes de terceros.
- Reemplazos que AWS no nombra o que no encontré: AWS IQ, SimSpace Weaver, CodeStar, Governed Tables, Nimble Studio, EnginFrame, WorkLink, WAM, RDS on VMware, Lumberyard, Mobile Hub, Backup Storage Service, DataSync Discovery, Discovery Connector, A2I, Ground Truth, Debugger, Rekognition (2 funciones), Resource Groups GLE, AppRegistry e IoT Device Defender Detect.
- La fecha del próximo lote trimestral (fin de diciembre de 2026) es una inferencia por la cadencia.

**Datos tomados de otros informes del proyecto, sin re-verificar aquí:**
- La GA del AWS MCP Server el 2026-05-06.
- El retiro de `aws-diagram-mcp-server` de PyPI.
- El archivado de Workload Discovery on AWS el 2026-08-14.
