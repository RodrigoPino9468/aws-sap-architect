# AWS Well-Architected: índice

Propósito: mapa de la estructura vigente del Framework, sus lenses, WA Tool, API y WA Agent, para saber dónde consultar.
Revisado: 2026-11-26 (investigación) · destilado 2026-11-29
Fuente: research/02-corpus-arquitectura-aws.md (§0, §1)

**Las best practices se consultan en vivo (`aws___search_documentation` / `aws___read_documentation`, o la URL + `.md`); este archivo es solo un índice.** Cualquier resumen de pilares anterior al 2026-11-16 está desactualizado.

## Estructura vigente (Framework 2026-11-16)

- Un solo documento ("Last updated: November 16, 2026") que reemplaza a los 6 *pillar whitepapers*. Las URL viejas `/<pilar>-pillar/` redirigen a `/wellarchitected/latest/framework/<pilar>.html`.
- **Cloud Foundations**: decisiones de cuenta y organización que heredan todos los workloads. 45 best practices en 7 capabilities: Multi-account environment · Identity and access management · Central observability management · Resource and inventory management · Security and compliance · Cloud financial management · Networking and connectivity. 33 vienen de los pilares; nuevas: monitoreo centralizado de eventos, registro auditable del inventario cloud, DNS centralizado.
- **Cloud Workloads**: los 6 pilares aplicados a cada workload. 216 best practices (antes 307), "with no loss of technical coverage".
- Retirados: best practices de estrategia de negocio, personas y procesos organizacionales (no verificables contra configuración ni telemetría). También se quitaron de las referencias los servicios cerrados a clientes nuevos o en fin de soporte.
- Nueva sección de conceptos y plantilla estándar para cada best practice.
- La versión no lleva número; llamarla "v14" es inferencia [no verificado].

| Ítem | URL |
|---|---|
| Framework (welcome) | https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html |
| Cloud Foundations | https://docs.aws.amazon.com/wellarchitected/latest/framework/cloud-foundations.html |
| Cloud Workloads | https://docs.aws.amazon.com/wellarchitected/latest/framework/workloads.html |
| Release notes (versión `.md` para diffs) | https://docs.aws.amazon.com/wellarchitected/latest/framework/release-notes.html · https://docs.aws.amazon.com/wellarchitected/latest/framework/release-notes.md |
| Blog del anuncio (2026-11-16) | https://aws.amazon.com/blogs/architecture/announcing-updates-to-the-aws-well-architected-framework-3/ |
| Portada de docs (recuadro "What's new", lenses por categoría) | https://docs.aws.amazon.com/wellarchitected/ |
| Página del programa | https://aws.amazon.com/architecture/well-architected/ |
| PDF | https://docs.aws.amazon.com/pdfs/wellarchitected/latest/framework/wellarchitected-framework.pdf |

### Pilares (Cloud Workloads)

| Pilar | URL vigente | Qué cambió el 2026-11-16 |
|---|---|---|
| Operational Excellence | https://docs.aws.amazon.com/wellarchitected/latest/framework/operational-excellence.html | Sigue el ciclo de operaciones; agrega rollouts de dependencias externas y uso de asistentes/agentes de IA con validación y dueño humano |
| Security | https://docs.aws.amazon.com/wellarchitected/latest/framework/security.html | Root, sign-in, guardrails, break-glass, logging central y *forensic readiness* pasan a Foundations; agrega permisos centralizados del workload, métricas de detección, *secure coding* |
| Reliability | https://docs.aws.amazon.com/wellarchitected/latest/framework/reliability.html | Subnets, hub-and-spoke y rangos sin solape pasan a Foundations; agrega *cyber resilience* de backups (ransomware) |
| Performance Efficiency | https://docs.aws.amazon.com/wellarchitected/latest/framework/performance-efficiency.html | Elección de arquitectura con KPIs; fusiona compute configuration con compute selection, y load testing con evaluación de rendimiento |
| Cost Optimization | https://docs.aws.amazon.com/wellarchitected/latest/framework/cost-optimization.html | Lo de nivel cuenta (estructura, atribución, billing, controles) pasa a Foundations; agrega GenAI para eficiencia operativa |
| Sustainability | https://docs.aws.amazon.com/wellarchitected/latest/framework/sustainability.html | Usar el método o modelo de ML menos intensivo que cumpla; usar datos de carbono (Sustainability Console/API, Data Exports) |

Redirección de las URL viejas probada para Security, Reliability, Cost Optimization y Operational Excellence; no probada para Performance Efficiency ni Sustainability.

### Versiones anteriores congeladas (para revisiones hechas con una versión vieja)

| Versión | Fecha | URL |
|---|---|---|
| v13 | 2024-11-06 | https://docs.aws.amazon.com/wellarchitected/2024-11-06/framework/welcome.html |
| v12 | 2024-06-27 | https://docs.aws.amazon.com/wellarchitected/2024-06-27/framework/welcome.html |
| v11 | 2023-10-03 | https://docs.aws.amazon.com/wellarchitected/2023-10-03/framework/welcome.html |
| v10 | 2023-04-10 | https://docs.aws.amazon.com/wellarchitected/2023-04-10/framework/welcome.html |
| v9 | 2022-03-31 | https://docs.aws.amazon.com/wellarchitected/2022-03-31/framework/welcome.html |

## Lenses oficiales vigentes (catálogo al 2026-11-26)

- Vigente = listado en https://docs.aws.amazon.com/wellarchitected/ (categorías AI, Industry, Technology, Operations and Migration, Data and Sovereignty).
- URL = `https://docs.aws.amazon.com/wellarchitected/latest/` + sufijo. Fecha = última revisión (página "Document revisions" / "Release notes" del lens).
- "WA Tool" = Sí si está en el Lens Catalog (incorporado en WA Tool); No = custom lens (JSON) o sólo documento. Fuente: https://docs.aws.amazon.com/wellarchitected/latest/userguide/lens-catalog.html
- ⚠️ = más de 24 meses sin revisión o anterior a cierres relevantes: contrastar servicios con `ciclo-de-vida-servicios.md`.

| Cat. | Lens | Sufijo URL | Última revisión | WA Tool |
|---|---|---|---|---|
| AI | Generative AI Lens | generative-ai-lens/generative-ai-lens.html | 2025-11-19 (agentic AI, 8 escenarios) | Sí |
| AI | Agentic AI Lens | agentic-ai-lens/agentic-ai-lens.html | 2026-06-10 (inicial) | No |
| AI | Responsible AI Lens | responsible-ai-lens/responsible-ai-lens.html | 2025-11-19 (inicial) | No |
| AI | Machine Learning Lens | machine-learning-lens/machine-learning-lens.html | 2025-11-19 (reescritura completa) | Sí |
| Industry | Financial Services Industry Lens | financial-services-industry-lens/financial-services-industry-lens.html | 2026-01-27 (GenAI en todos los pilares) | Sí |
| Industry | Games Industry Lens | games-industry-lens/games-industry-lens.html | 2025-12-09 | No |
| Industry | Government Lens | government-lens/government-lens.html | 2024-01-10 ⚠️ | Sí |
| Industry | Healthcare Industry Lens | healthcare-industry-lens/healthcare-industry-lens.html | 2022-11-17 ⚠️ (inicial, sin cambios) | Sí |
| Industry | Life Sciences Lens | life-sciences-lens/life-sciences-lens.html | 2025-12-30 (publicación; revisiones [no verificado]) | No |
| Industry | Telco Lens | telco-lens/telco-lens.html | 2026-11-11 (v1.1: EKS en lugar de Fargate y App Mesh) | No |
| Industry | Streaming Media Lens | streaming-media-lens/streaming-media-lens.html | 2026-09-11 (57 BPs, madurez de 5 niveles) | No |
| Industry | Video Streaming Advertising Lens | video-streaming-advertising-lens/video-streaming-advertising-lens.html | 2026-11-10 (agentic ads) | No |
| Industry | Supply Chain Lens | supply-chain-lens/supply-chain-lens.html | 2025-09-09 | No |
| Industry | Modern Industrial Data Technology Lens | modern-industrial-data-technology-lens/modern-industrial-data-technology-lens.html | 2025-10-30 | No |
| Industry | Connected Mobility Lens | connected-mobility-lens/connected-mobility-lens.html | 2024-01-03 ⚠️ | Sí |
| Technology | Serverless Applications Lens | serverless-applications-lens/welcome.html | 2022-07-14 ⚠️ | Sí |
| Technology | Container Build Lens | container-build-lens/container-build-lens.html | 2022-10-20 ⚠️ | Sí |
| Technology | Analytics Lens ("Data Analytics" en WA Tool) | analytics-lens/analytics-lens.html | 2023-12-22 ⚠️ | Sí |
| Technology | IoT Lens | iot-lens/iot-lens.html | 2025-07-02 ⚠️ (varios servicios IoT se retiraron después) | Sí |
| Technology | SaaS Lens | saas-lens/saas-lens.html | 2023-04-04 ⚠️ | Sí |
| Technology | High Performance Computing Lens | high-performance-computing-lens/high-performance-computing-lens.html | 2025-06-23 | No en la tabla del Catalog (la página del lens dice que sí) |
| Technology | Hybrid Networking Lens | hybrid-networking-lens/hybrid-networking-lens.html | 2026-02-02 (reemplaza en la práctica al whitepaper Hybrid Connectivity) | No |
| Technology | End User Computing Lens | end-user-computing-lens/end-user-computing-lens.html | 2025-09-18 | No |
| Technology | DevOps Guidance (guía; lens "DevOps" en WA Tool) | devops-guidance/devops-guidance.html | 2023-09-20 ⚠️ | Sí |
| Ops & Migration | SAP Lens | sap-lens/sap-lens.html | 2023-04-06 ⚠️ | Sí |
| Ops & Migration | Microsoft Workloads Lens | microsoft-workloads-lens/microsoft-workloads-lens.html | 2026-02-02 | No |
| Ops & Migration | Migration Lens | migration-lens/migration-lens.html | 2024-01-24 ⚠️ (anterior a AWS Transform) | Sí |
| Ops & Migration | Mergers and Acquisitions Lens | mergers-and-acquisitions-lens/mergers-and-acquisitions-lens.html | 2024-05-15 ⚠️ | Sí |
| Ops & Migration | Management and Governance Cloud Environment Guide (guía, no lens) | management-and-governance-guide/management-and-governance-cloud-environment-guide.html | 2022-11-17 ⚠️ | — |
| Data & Sovereignty | Digital Sovereignty Lens | digital-sovereignty-lens/digital-sovereignty-lens.html | 2026-09-15 (inicial) | No |
| Data & Sovereignty | Data Residency with Hybrid Cloud Services Lens | data-residency-hybrid-cloud-services-lens/data-residency-with-hybrid-cloud-services-lens.html | 2025-04-03 | No |
| Data & Sovereignty | Māori Data Lens | maori-data-lens/maori-lens.html | 2024-08-01 ⚠️ | No |

**Prioridad para SAP-C03:** Generative AI, Agentic AI y Responsible AI (Tasks 1.2, 2.5) · SaaS y Serverless (multi-tenant, event-driven) · Hybrid Networking (1.3, 1.4) · Migration y M&A (4.1, 2.3) · Financial Services y Digital Sovereignty (residencia de datos, 2.4) · Container Build y DevOps Guidance (5.1, 5.2).

**Nombres:** no hay "Agentic lens" aparte del Agentic AI Lens. "Data Analytics" = Analytics Lens. El FTR lens se quitó de WA Tool el 2022-12-14.

### Guías Well-Architected que no son lens

| Título | URL | Fecha |
|---|---|---|
| Reducing the Scope of Impact with Cell-Based Architecture | https://docs.aws.amazon.com/wellarchitected/latest/reducing-scope-of-impact-with-cell-based-architecture/reducing-scope-of-impact-with-cell-based-architecture.html | 2023-09-20 |
| Change Enablement in the Cloud | https://docs.aws.amazon.com/wellarchitected/latest/change-enablement-in-the-cloud/change-enablement-in-the-cloud.html | 2024-06-27 (ITIL 4) |
| Operational Readiness Reviews (ORR) | https://docs.aws.amazon.com/wellarchitected/latest/operational-readiness-reviews/wa-operational-readiness-reviews.html | 2022-07-14 |
| Disaster Recovery of Workloads on AWS | https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-workloads-on-aws.html | 2021-02-12 (rev. 2022-04-01) |

## AWS Well-Architected Tool

- User Guide: https://docs.aws.amazon.com/wellarchitected/latest/userguide/ · Release notes: https://docs.aws.amazon.com/wellarchitected/latest/userguide/release-notes.html
- Lenses: dos tipos, Lens Catalog (oficiales, sin instalación) y custom lenses (JSON propio, compartible y versionable). Límites: **5 lenses por vez, 20 por workload**. https://docs.aws.amazon.com/wellarchitected/latest/userguide/lenses.html · https://docs.aws.amazon.com/wellarchitected/latest/userguide/lenses-custom.html
- Lens Catalog (lista oficial): AWS Well-Architected Framework (por defecto), Connected Mobility, Container Build, Data Analytics, DevOps, Financial Services Industry, Generative AI, Government, Healthcare Industry, IoT, Mergers and Acquisitions, Machine Learning, Migration, SaaS, SAP, Serverless Applications.
- **Evaluar contra el Framework 2026-11-16:** importar con `ImportLens` los custom lenses JSON que ofrece la página del Framework:
  - Cloud Foundations: https://github.com/aws-samples/sample-well-architected-custom-lens/blob/main/well-architected-framework/cloud-foundations.json
  - Cloud Workloads: https://github.com/aws-samples/sample-well-architected-custom-lens/blob/main/well-architected-framework/well-architected-framework.json
  - Repo: https://github.com/aws-samples/sample-well-architected-custom-lens
- [no verificado] Si el lens por defecto "AWS Well-Architected Framework" de WA Tool ya trae la versión 2026-11-16 o sigue en la v13.
- Hitos: GA 2018-11-29 · Trusted Advisor y AppRegistry 2022-11-07 · Profiles 2023-06-13 · Review Templates 2023-10-03 · Lens Catalog 2023-11-26 · Jira connector 2024-04-16 · lenses nuevos 2024-03-26, 2024-06-27 y 2025-04-17 · sección WAFR 2025-10-13.
- Otras secciones del user guide: wa-framework-review.html · workloads.html · review-templates.html · tool-profiles.html · jira.html · milestones.html · sharing.html · eventbridge.html.

## AWS Well-Architected Agent (preview)

- Lanzado el **2026-10-01**. Doc: https://docs.aws.amazon.com/wellarchitected/latest/userguide/agent.html
- Analiza cuentas cada semana; recomendaciones por recurso, aplicación (beta) y arquitectura, con runbooks de SSM o IaC listos para desplegar, ordenadas por objetivos de negocio. Revisa IaC (CloudFormation y Terraform) bajo demanda.
- Un perfil cubre hasta 1000 cuentas y todas las Regiones comerciales. Se aloja en us-east-1, us-east-2 o us-west-2.
- **Requiere Support plan Business+ o superior** (Business+, Enterprise On-Ramp, Enterprise, Unified Operations).
- Acceso: consola, API `wellarchitected` o AWS MCP Server.
- Feature update 2026-11-16: integración con AWS Organizations (perfiles organizacionales, admin delegado, reportes por OU), compartir perfiles y recomendaciones, *basic profiles*, *on-demand refresh* (una vez cada 7 días).
- Está en preview: revisar las release notes antes de depender de un detalle.

## API de Well-Architected

- API Reference: https://docs.aws.amazon.com/wellarchitected/latest/APIReference/Welcome.html · Operaciones: https://docs.aws.amazon.com/wellarchitected/latest/APIReference/API_Operations.html
- CLI: `aws wellarchitected <comando>`. Servicio regional; los *shares* también.

| Grupo | Operaciones |
|---|---|
| Workloads | `CreateWorkload`, `GetWorkload`, `UpdateWorkload`, `ListWorkloads`, `DeleteWorkload`, `CreateWorkloadShare`, `ListWorkloadShares`, `UpdateWorkloadShare`, `DeleteWorkloadShare`, `UpdateShareInvitation`, `ListShareInvitations` |
| Revisión | `GetAnswer`, `ListAnswers`, `UpdateAnswer`, `GetLensReview`, `UpdateLensReview`, `ListLensReviews`, `ListLensReviewImprovements`, `GetLensReviewReport`, `UpgradeLensReview`, `GetConsolidatedReport` |
| Milestones | `CreateMilestone`, `GetMilestone`, `ListMilestones` |
| Lenses | `AssociateLenses`, `DisassociateLenses`, `ListLenses`, `GetLens`, `ImportLens`, `ExportLens`, `CreateLensVersion`, `GetLensVersionDifference`, `DeleteLens`, `CreateLensShare`, `ListLensShares`, `DeleteLensShare` |
| Profiles | `CreateProfile`, `GetProfile`, `UpdateProfile`, `ListProfiles`, `DeleteProfile`, `AssociateProfiles`, `DisassociateProfiles`, `GetProfileTemplate`, `UpgradeProfileVersion`, `CreateProfileShare`, `ListProfileShares`, `DeleteProfileShare`, `ListProfileNotifications` |
| Review templates | `CreateReviewTemplate`, `GetReviewTemplate`, `UpdateReviewTemplate`, `ListReviewTemplates`, `DeleteReviewTemplate`, `GetReviewTemplateAnswer`, `UpdateReviewTemplateAnswer`, `ListReviewTemplateAnswers`, `GetReviewTemplateLensReview`, `UpdateReviewTemplateLensReview`, `UpgradeReviewTemplateLensReview`, `CreateTemplateShare`, `ListTemplateShares`, `DeleteTemplateShare` |
| Trusted Advisor | `ListCheckSummaries`, `ListCheckDetails` |
| Configuración | `GetGlobalSettings`, `UpdateGlobalSettings`, `UpdateIntegration` (Jira), `ListNotifications`, `TagResource`, `UntagResource`, `ListTagsForResource` |
| WA Agent (preview) | `CreateAgentProfile`, `CreateAgentBasicProfile`, `CreateAgentOrganizationalProfile`, `Get/List/Update/DeleteAgentProfile`, `UpdateAgentOrganizationalProfile`, `StartAgentRecommendationGeneration`, `GetAgentRecommendationGeneration`, `ListAgentRecommendationGenerations`, `ListAgentRecommendations`, `ListAgentRecommendationItems`, `GetAgentRecommendation`, `UpdateAgentRecommendationStatus`, `PutAgentRecommendationFeedback`, `Create/Get/List/Update/DeleteAgentGoal`, `Create/Get/List/Update/DeleteAgentContext`, `Get/PutAgentPreferences`, `Get/Put/DeleteAgentProfilePolicy`, `Get/Put/DeleteAgentRecommendationPolicy`, `CreateAgentOrganizationalReport`, `GetAgentOrganizationalReport`, `GetAgentOrganizationalReportData`, `ListAgentOrganizationalReports`, `DeleteAgentOrganizationalReport`, `SendAgentOrganizationalReportDataToS3` |

Flujo para registrar un diseño (secuencia sugerida; nombres oficiales): 1) `ImportLens` de los JSON 2026-11-16 si se evalúa contra el Framework nuevo · 2) `CreateWorkload` (entorno, Regiones, cuentas, `Lenses`, dueño; opcional `ProfileArns` / `ReviewTemplateArns`) · 3) `ListAnswers` + `UpdateAnswer` · 4) `CreateMilestone` en cada entrega · 5) `GetLensReview`, `ListLensReviewImprovements`, `GetLensReviewReport` (PDF en base64) · 6) `GetConsolidatedReport` para el portafolio. Los alias exactos de los lenses del catálogo se obtienen con `ListLenses` [no verificado].

## Mantenerlo al día

- Mensual: release notes del Framework (`.md`), recuadro "What's new" de la portada, `document-revisions.html` de los lenses prioritarios (algunos usan `document-history.html` o `release-notes.html`).
- Semanal: release notes de WA Tool y WA Agent.
- RSS por guía: patrón `https://docs.aws.amazon.com/<ruta-guía>/<slug>.rss`, probado con https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentic-ai-lens.rss. Para el Framework no se encontró el nombre del `.rss` [no verificado].
- Los cambios del Framework se anuncian en el AWS Architecture Blog: https://aws.amazon.com/blogs/architecture/feed/
