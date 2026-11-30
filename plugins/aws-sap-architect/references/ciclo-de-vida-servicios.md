# Ciclo de vida de servicios AWS

Propósito: impedir que el agente recomiende un servicio o feature cerrado, en retiro o retirado, y darle el reemplazo oficial.
Revisado: 2026-11-26 (investigación) · destilado 2026-11-29
Fuente: research/02-corpus-arquitectura-aws.md (§0, §3.4, §4)

## Regla

**Estado verificado al 2026-11-26; antes de recomendar un servicio de esta tabla o cualquiera en duda, re-verificar en vivo** (páginas LC de abajo, vía `aws___read_documentation` o agregando `.md` a la URL). Si las fuentes oficiales difieren en una fecha, citar la más temprana.

## Estados según AWS

| Estado | Qué significa | Página oficial (LC) |
|---|---|---|
| **Maintenance** | Cerrado a clientes nuevos. Los existentes siguen; AWS lo opera, pero sin funciones nuevas | LC-M: https://docs.aws.amazon.com/general/latest/gr/maintenance_services.html |
| **Sunset** | Fin de soporte anunciado, normalmente a 12 meses. Hay que migrar | LC-S: https://docs.aws.amazon.com/general/latest/gr/sunset_services.html |
| **Retirado** | Full Shutdown: ya no existe | LC-F: https://docs.aws.amazon.com/general/latest/gr/full_shutdown_services.html |
| **Reabierto** | No es un estado de AWS: servicio que estuvo cerrado y volvió a aceptar clientes nuevos | — |

- Índice "AWS Lifecycle Changes": https://docs.aws.amazon.com/general/latest/gr/service-lifecycle.html (la URL vieja https://aws.amazon.com/products/lifecycle/ responde 301 aquí; página lanzada el 2025-05-20).
- Historial: https://docs.aws.amazon.com/general/latest/gr/lifecycle-doc-history.html (una sola entrada, 2026-03-23). La página no muestra "last updated"; su contenido más nuevo es el lote del 2026-09-29.
- La LC **no es exhaustiva para lo anterior a 2025** (p. ej., Data Pipeline, Snowcone, Elastic Inference, Lex V1, EC2-Classic): esos casos están en la tabla con su fuente propia.
- Otras páginas de ciclo de vida que se consultan en cada diseño: runtimes de Lambda https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html · https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html; modelos de Bedrock (Active / Legacy / EOL) https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle.html · https://docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html.

## Cómo anuncia AWS los cambios

- Desde 2026 publica lotes trimestrales "AWS Service Availability Updates" a fin de marzo, junio y septiembre. En los lotes de 2026 el cierre efectivo cayó ~30 días después del anuncio (ver fechas de la tabla).
- Patrón de URL de los lotes: `https://aws.amazon.com/about-aws/whats-new/<AAAA>/<MM>/aws-service-availability/`. Próximo lote esperado a fin de diciembre de 2026 [no verificado: inferencia por cadencia].
- Patrón de URL del aviso de cada servicio: `https://docs.aws.amazon.com/<servicio>/latest/<guía>/<slug>-availability-change.html` (p. ej. `apprunner/latest/dg/apprunner-availability-change.html`). Variantes vistas: `*-end-of-support.html`, `*-maintenance-mode.html`, `*-availability-change.html` dentro de la guía del servicio.

| Lote (WN) | Título | URL | Contenido principal |
|---|---|---|---|
| WN 2025-05 (2025-05-20) | "AWS service changes" + lanzamiento de la Product Lifecycle page | https://aws.amazon.com/about-aws/whats-new/2025/05/aws-service-changes/ | Timestream LiveAnalytics cierra 2025-06-20; fin de soporte de Pinpoint, IQ, IoT Analytics, IoT Events, SimSpace Weaver, Panorama, Inspector Classic, Connect Voice ID, DMS Fleet Advisor |
| WN 2025-10 (LC: 2025-10-07; What's New: 2025-10-13) | "AWS Service Availability Updates" | https://aws.amazon.com/about-aws/whats-new/2025/10/aws-service-availability/ | 19 servicios a Maintenance desde 2025-11-07 (Migration Hub, ADS, CodeGuru Reviewer, Fraud Detector, Glacier vaults…). Sunset: FinSpace, Lookout for Equipment, Greengrass v1, Proton |
| WN 2026-03 (2026-03-31) | "AWS Service Availability Updates" | https://aws.amazon.com/about-aws/whats-new/2026/03/aws-service-availability/ | Maintenance desde 2026-04-30: App Runner, Audit Manager, ARC Readiness, Glue Ray, IoT FleetWise, SNS Message Data Protection…; CloudTrail Lake desde 2026-05-31. Sunset: RDS Custom for Oracle, WorkMail, WorkSpaces Thin Client, Service Management Connector |
| WN 2026-06 (2026-06-30) | "AWS Service Availability Updates" | https://aws.amazon.com/about-aws/whats-new/2026/06/aws-service-availability/ | Maintenance desde 2026-07-30: Bedrock Agents Classic, Kendra, Q Business, Simple AD, Cognito Sync, funciones de SageMaker AI, M2 self-managed… Sunset: WorkSpaces PCoIP y Pools, AMS Advanced, re:Post Private, SageMaker Profiler |
| WN 2026-09 (2026-09-29) | "AWS Service Availability Updates" | https://aws.amazon.com/about-aws/whats-new/2026/09/aws-service-availability/ | Maintenance desde 2026-10-29: Chime SDK SIP Media Application, WorkSpaces Secure Browser. Sunset: Managed Blockchain, DevOps Guru, Backint Agent for SAP ASE, Infrastructure Composer (consola). Retirado: Mechanical Turk |

Julio de 2024 no tuvo post consolidado: avisos sueltos (2024-07-25 y 2024-07-29) para Cloud9, CloudSearch, S3 Select, S3 Glacier Select, Forecast, CodeCommit (luego reabierto), Data Pipeline y CodeStar.

## Riesgo alto en diseños SAP-C03 (no recomendar → usar)

- App Runner → Amazon ECS Express Mode · Kendra → Bedrock Knowledge Bases · Q Business → Amazon Quick · Bedrock Agents Classic → Bedrock AgentCore (Harness).
- Migration Hub, Application Discovery Service, .NET Porting Assistant, App2Container → AWS Transform · Snow Family → DataSync / Data Transfer Terminal (Outposts para edge).
- App Mesh → ECS Service Connect (ECS) / VPC Lattice (EKS) · CloudTrail Lake → CloudWatch · Audit Manager → Config Conformance Packs.
- SSM Incident Manager / Change Manager → SSM OpsCenter o ITSM de partners · Simple AD → AWS Managed Microsoft AD · Timestream for LiveAnalytics → Timestream for InfluxDB.
- QLDB → Aurora PostgreSQL · Pinpoint → End User Messaging / SES / Connect · Proton → CloudFormation Git Sync / CodePipeline / GitHub Actions · WAF Classic → AWS WAF.
- Kinesis Data Analytics for SQL → Managed Service for Apache Flink · Cloud9 → IDE Toolkits / CloudShell · CloudSearch → OpenSearch Service · OpsWorks → EC2 o SSM.

## Tabla principal

Orden alfabético ignorando el prefijo "Amazon"/"AWS". Abreviaturas en la columna Fuente: `docs/…` = `https://docs.aws.amazon.com/…` · `blogs/…` = `https://aws.amazon.com/blogs/…` · `aws/…` = `https://aws.amazon.com/…` · `LC-M` / `LC-S` / `LC-F` = páginas de estado de arriba (sin página propia del servicio) · `WN AAAA-MM` = lote de What's New de ese mes (tabla de lotes). En Fecha, "A → B" = anuncio → cierre efectivo (Maintenance) o fin de soporte (Sunset); una sola fecha en Retirado = fin de soporte.

| Servicio | Estado | Fecha | Reemplazo oficial | Fuente (URL) |
|---|---|---|---|---|
| AWS App Mesh | Retirado | 2026-09-30 (cerrado a nuevos desde 2024-09-24) | ECS Service Connect (ECS) / VPC Lattice (EKS) | blogs/containers/migrating-from-aws-app-mesh-to-amazon-ecs-service-connect/ |
| AWS App Runner | Maintenance | 2026-03-31 → 2026-04-30 | Amazon ECS Express Mode | docs/apprunner/latest/dg/apprunner-availability-change.html |
| AWS Application Discovery Service | Maintenance | 2025-10-07 → 2025-11-07 | AWS Transform | docs/application-discovery/latest/userguide/application-discovery-service-availability-change.html |
| AWS Application Discovery Service – Discovery Connector | Retirado | 2025-11-17 | [no verificado] | LC-F |
| Amazon Application Recovery Controller (ARC) – Readiness Check | Maintenance | 2026-03-31 → 2026-04-30 | El resto de ARC sigue (Region switch, routing control, zonal shift) | docs/r53recovery/latest/dg/arc-readiness-availability-change.html |
| AWS Audit Manager | Maintenance | 2026-03-31 → 2026-04-30 | AWS Config Conformance Packs | docs/audit-manager/latest/userguide/audit-manager-availability-change.html |
| `aws-api-mcp-server` (awslabs, local) | Sunset (end of development; sin fecha) | — | AWS MCP Server | https://github.com/awslabs/mcp/blob/main/src/aws-api-mcp-server/MIGRATION.md |
| `aws-diagram-mcp-server` (awslabs) | Retirado (de PyPI) | — | — | research/04-descubrimiento-y-diagramas.md (otro informe; no re-verificado) |
| AWS Backint Agent for SAP ASE | Sunset | 2026-09-29 → 2027-09-29 | Backup nativo de ASE a S3, S3 File Gateway o terceros | docs/sap/latest/sap-AnyDB/ase-backint-end-of-support.html |
| AWS Backup Storage Service | Retirado | 2024-06-12 | [no verificado] | LC-F |
| Amazon Bedrock Agents Classic | Maintenance | 2026-06-30 → 2026-07-30 | Amazon Bedrock AgentCore (Harness) | docs/bedrock/latest/userguide/agents-classic-maintenance-mode.html |
| AWS BugBust | Retirado | 2025-08-13 | — | LC-F |
| Amazon Chime (aplicación; el Chime SDK sigue) | Retirado | 2026-02-20 | AWS Wickr o partners | blogs/messaging-and-targeting/update-on-support-for-amazon-chime/ |
| Amazon Chime SDK SIP Media Application (PSTN Audio) | Maintenance | 2026-09-29 → 2026-10-29 | Amazon Connect | docs/chime-sdk/latest/ag/sip-applications-maintenance-mode.html |
| Amazon Chime SDK – Carrier Voice Focus | Retirado | 2026-06-30 | — | WN 2026-06 |
| Amazon Chime SDK – Proxy Sessions | Retirado | 2026-04-07 (LC) / 2026-03-31 (What's New) | — | WN 2026-03 |
| Amazon Cloud Directory | Maintenance | 2025-10-07 → 2025-11-07; fin de soporte 2027-07-24 | DynamoDB o Neptune | docs/clouddirectory/latest/developerguide/cloud-directory-availability-change.html |
| AWS Cloud9 | Maintenance | 2024-07-25 | AWS IDE Toolkits o CloudShell | docs/cloud9/latest/user-guide/welcome.html |
| CloudEndure Disaster Recovery – GovCloud | Retirado | 2025-10-01 (LC) / 2025-09-29 (doc CloudEndure) | AWS Elastic Disaster Recovery | https://docs.cloudendure.com/Content/FAQ/FAQ/CloudEndure_DR_EOL_FAQ.htm |
| CloudEndure Migration / CloudEndure Disaster Recovery | Retirado | DR comercial 2024-03-31; GovCloud 2025-09-29; China hasta 2026-08-29; Migration [no verificado] | AWS Transform MGN / AWS Elastic Disaster Recovery | https://docs.cloudendure.com/Content/FAQ/FAQ/CloudEndure_DR_EOL_FAQ.htm |
| Amazon CloudSearch | Maintenance | 2024-07-25 | Amazon OpenSearch Service | docs/cloudsearch/latest/developerguide/what-is-cloudsearch.html |
| AWS CloudTrail Lake | Maintenance | 2026-03-31 → 2026-05-31 | CloudWatch (CloudTrail sigue con soporte completo) | docs/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html |
| Amazon CloudWatch Evidently | Retirado | 2025-10-17 (LC) / 2025-10-16 (doc) | Feature flags de AWS AppConfig | blogs/mt/support-for-amazon-cloudwatch-evidently-ending-soon/ |
| Amazon CodeCatalyst | Maintenance | 2025-11-07 (sin spaces nuevos) | Otros proveedores (AWS no nombra uno propio) | docs/codecatalyst/latest/userguide/migration.html |
| AWS CodeCommit | **Reabierto** | Cerrado 2024-07-25; GA otra vez 2025-11-24 | — (vigente; in-scope en SAP-C03) | blogs/devops/aws-codecommit-returns-to-general-availability/ · docs/codecommit/latest/userguide/history.html |
| Amazon CodeGuru Reviewer | Maintenance | 2025-10-07 → 2025-11-07 | Code review de Q Developer; code security de Inspector | docs/codeguru/latest/reviewer-ug/codeguru-reviewer-availability-change.html |
| Amazon CodeGuru Security (preview) | Retirado | 2025-11-20 | Q Developer o Inspector code security | docs/cli/latest/reference/codeguru-security/ |
| AWS CodeStar | Retirado | 2024-07-25 | [no verificado] | LC-F |
| Amazon Cognito Sync | Maintenance | 2026-06-30 → 2026-07-30 | AWS AppSync o DynamoDB | docs/cognito/latest/developerguide/cognito-sync-availability-change.html |
| Amazon Comprehend – Topic Modeling, Event Detection, Prompt Safety Classification | Maintenance | 2026-03-31 → 2026-04-30 | LLMs de Bedrock y Guardrails (el resto de Comprehend sigue) | docs/comprehend/latest/dg/comprehend-availability-change.html |
| Amazon Connect Voice ID | Retirado | 2026-05-20 | Partners de Marketplace | docs/connect/latest/adminguide/amazonconnect-voiceid-end-of-support.html |
| Console – myApplications | Maintenance | 2026-06-30 → 2026-07-30 | AWS Resource Groups | docs/awsconsolehelpdocs/latest/gsg/aws-myApplications-availability-change.html |
| AWS Data Pipeline | Maintenance (no figura en la LC) | Banner sin fecha; 2024-07-25 según terceros | AWS Glue (/datapipeline/ redirige a /glue/) | docs/datapipeline/latest/DeveloperGuide/what-is-datapipeline.html |
| AWS DataSync Discovery | Retirado | 2025-05-20 | [no verificado] | WN 2025-05 |
| AWS DeepComposer | Retirado | 2025-09-17 | — | LC-F |
| AWS DeepLens | Retirado | 2024-01-31 | — | LC-F |
| AWS DeepRacer (consola) | Retirado | Student Portal 2025-09-15; servicio 2025-12-15 | "DeepRacer on AWS" (open source) | aws/deepracer/faqs/ |
| Amazon DevOps Guru | Sunset | 2026-09-29 → 2027-09-29 (What's New: 09-30) | CloudWatch (anomalías) y AWS DevOps Agent | docs/devops-guru/latest/userguide/devops-guru-end-of-support.html |
| AWS Directory Service – Simple AD | Maintenance | 2026-06-30 → 2026-07-30 | AWS Managed Microsoft AD | docs/directoryservice/latest/admin-guide/simple-ad-availability-change.html |
| AWS DMS Fleet Advisor | Retirado | 2026-05-20 | Migration Evaluator | docs/dms/latest/userguide/dms_fleet.advisor-end-of-support.html |
| Amazon EC2-Classic | Retirado | Completado en 2023 | Amazon VPC | blogs/aws/ec2-classic-is-retiring-heres-how-to-prepare/ |
| Amazon Elastic Inference | Retirado ("no longer available") | Cerrado a nuevos 2023-04-15; apagado final [no verificado] | Inferencia de SageMaker AI | docs/AWSEC2/latest/APIReference/API_ElasticInferenceAccelerator.html |
| Amazon Elastic Transcoder | Retirado | 2025-11-13 | AWS Elemental MediaConvert | blogs/media/support-for-amazon-elastic-transcoder-ending-soon/ |
| AWS Elemental MediaLive y MediaPackage – regiones aisladas | Retirado | 2026-06-30 | — | LC-F |
| AWS Elemental MediaStore | Retirado | 2025-11-12 (LC) / 2025-11-13 (doc) | S3, o MediaPackage para lo avanzado | blogs/media/support-for-aws-elemental-mediastore-ending-soon/ |
| Amazon FinSpace | Retirado | 2026-10-07 | kdb Insights autogestionado | docs/finspace/latest/userguide/amazon-finspace-end-of-support.html |
| Amazon Forecast | Maintenance | 2024-07-29 | SageMaker Canvas | docs/forecast/latest/dg/what-is-forecast.html |
| Amazon Fraud Detector | Maintenance | 2025-10-07 → 2025-11-07 | SageMaker, AutoGluon o AWS WAF | docs/frauddetector/latest/ug/frauddetector-availability-change.html |
| Amazon FSx File Gateway | Maintenance | 2024-10-28 | Acceso directo a FSx for Windows File Server | blogs/storage/switch-your-file-share-access-from-amazon-fsx-file-gateway-to-amazon-fsx-for-windows-file-server/ |
| AWS Glue – Ray jobs | Maintenance | 2026-03-31 → 2026-04-30 | Amazon EKS | docs/glue/latest/dg/awsglue-ray-jobs-availability-change.html |
| AWS HealthOmics – variant/annotation store | Maintenance | 2025-11-07 | Opciones de migración en la guía | docs/omics/latest/dev/variant-store-availability-change.html |
| Amazon Honeycode | Retirado | 2024-02-29 [terceros] | — | https://www.devclass.com/development/2023/08/30/muted-response-speaks-volumes-as-aws-scraps-low-code-honeycode/1631004 [terceros] |
| AWS Infrastructure Composer (consola independiente) | Sunset | 2026-09-29 → **2026-12-07** | AWS Toolkit for VS Code | docs/infrastructure-composer/latest/dg/composer-availability-change.html |
| Amazon Inspector Classic | Retirado | 2026-05-20 | Amazon Inspector (actual) | aws/inspector/faqs/ |
| AWS IoT 1-Click | Retirado | 2025-01-29 | — | LC-F |
| AWS IoT Analytics | Retirado | 2025-12-15 | Kinesis o Firehose, S3, Glue, Athena, QuickSight | docs/iotanalytics/latest/userguide/mig-options.html (vista en búsqueda) |
| AWS IoT Device Defender – Detect | Maintenance | 2026-06-30 → 2026-08-31 | [no verificado] (Audit sigue) | docs/iot-device-defender/latest/devguide/dd-detect-availability-change.html |
| AWS IoT Device Management – Fleet Hub | Retirado | 2025-10-18 | — | LC-F |
| AWS IoT Events | Retirado | 2026-05-20 | IoT Core, Kinesis, DynamoDB, EventBridge, alarmas de CloudWatch | docs/iotevents/latest/developerguide/iotevents-end-of-support.html (vista en búsqueda) |
| AWS IoT FleetWise | Maintenance | 2026-03-31 → 2026-04-30 | Guidance for Connected Mobility on AWS | docs/iot-fleetwise/latest/developerguide/iotfleetwise-availability-change.html |
| AWS IoT Greengrass V1 | Retirado | 2026-10-07 | Greengrass V2 | docs/greengrass/v1/developerguide/what-is-gg.html |
| AWS IoT RoboRunner | Retirado | 2024-03-14 | — | LC-F |
| AWS IoT SiteWise Data Processing Pack | Maintenance | 2025-10-07 → 2025-11-07 | Integraciones open source o de partners | docs/iot-sitewise/latest/userguide/iotsitewise-dpp-availability-change.html |
| AWS IoT SiteWise Monitor | Maintenance | 2025-10-07 → 2025-11-07 | Plugin de SiteWise para Amazon Managed Grafana | docs/iot-sitewise/latest/appguide/iotsitewise-monitor-availability-change.html |
| AWS IoT Things Graph | Retirado | 2022-11-09 | — | LC-F |
| AWS IQ | Retirado | 2026-05-20 (LC) / 2026-05-28 (doc) | [no verificado] | LC-F |
| Amazon Kendra | Maintenance | 2026-06-30 → 2026-07-30 | Amazon Bedrock Knowledge Bases | docs/kendra/latest/dg/kendra-availability-change.html |
| Amazon Kinesis Data Analytics for SQL | Retirado | Sin creaciones desde 2025-10-15; borrado desde 2026-01-27 | Managed Service for Apache Flink | docs/kinesisanalytics/latest/dev/discontinuation.html |
| AWS Lake Formation – Governed Tables | Retirado | 2024-12-31 | [no verificado] | LC-F |
| AWS Lambda – runtimes deprecados (python3.8–3.10, nodejs16/18/20.x, dotnet6/8, ruby3.2, provided.al2, java8 y go1.x sobre AL1, entre otros) | Retirado (deprecados) | Amazon Linux 2: fin de vida 2026-06-30; el resto, ver la página | Runtimes sobre AL2023 | docs/lambda/latest/dg/runtime-support-policy.html |
| Amazon Lex V1 | Retirado | 2025-09-15 | Lex V2 | docs/lexv2/latest/dg/migration.html |
| Amazon Lookout for Equipment | Retirado | 2026-10-07 | Detección de anomalías de IoT SiteWise | blogs/machine-learning/preserve-access-and-explore-alternatives-for-amazon-lookout-for-equipment/ |
| Amazon Lookout for Metrics | Retirado | 2025-10-10 | Anomaly detection de OpenSearch, CloudWatch, Redshift ML, QuickSight, Glue DQ | blogs/machine-learning/transitioning-off-amazon-lookout-for-metrics/ |
| Amazon Lookout for Vision | Retirado | 2025-10-31 | SageMaker AI, partners o Bedrock | blogs/machine-learning/exploring-alternatives-and-seamlessly-migrating-data-from-amazon-lookout-for-vision/ |
| Amazon Lumberyard | Retirado | 2021-05-01 | [no verificado] | LC-F |
| Amazon Macie Classic | Retirado | Descontinuado ya al 2022-05-20 según el historial de la doc; fecha exacta [no verificado] | Amazon Macie | docs/macie/latest/user/doc-history.html |
| AWS Mainframe Modernization – Application Testing | Retirado | 2025-10-07 | — | WN 2025-10 |
| AWS Mainframe Modernization – Managed Runtime | Maintenance | 2025-11-07 | AWS Transform (self-managed también está en Maintenance) | docs/m2/latest/userguide/mainframe-modernization-availability-change.html |
| AWS Mainframe Modernization – Self-Managed (Rocket, Precisely, NTT DATA, mLogica, Stromasys) | Maintenance | 2026-06-30 → 2026-07-30 | Oferta directa del proveedor y AWS Transform | docs/m2/latest/userguide/mainframe-modernization-availability-change.html |
| Amazon Managed Blockchain (Access, Query, Fabric) | Sunset | 2026-09-29 → 2027-09-29 | Nodos autogestionados o de terceros; Fabric en EC2 o EKS | docs/managed-blockchain/latest/hyperledger-fabric-dev/managed-blockchain-end-of-support.html |
| AWS Managed Services (AMS) Advanced | Sunset | 2026-06-30 → 2027-06-30 | AMS Accelerate, Support Unified Operations o partners | docs/managedservices/latest/userguide/SunsetPlan.html |
| Amazon Mechanical Turk (incluye el workforce MTurk de Ground Truth y A2I) | Retirado | 2026-09-29 (LC) / 2026-09-30 (mturk.com) | AWS no nombra reemplazo | https://www.mturk.com/help |
| AWS Migration Hub (Strategy Recommendations, Orchestrator, Journeys, EC2 Instance Recommendations; también Refactor Spaces) | Maintenance | 2025-11-07 | AWS Transform | docs/migrationhub/latest/ug/migrationhub-availability-change.html |
| AWS Mobile Hub | Retirado | 2021-10-31 | Probablemente Amplify [no verificado] | LC-F |
| Amazon Monitron | Maintenance | 2024-10-31 | AWS Partners | blogs/machine-learning/maintain-access-and-consider-alternatives-for-amazon-monitron/ |
| AWS .NET Modernization Tools (Porting Assistant, App2Container, Toolkit for .NET Refactoring, Microservice Extractor) | Maintenance | 2025-11-07 | AWS Transform | docs/portingassistant/latest/userguide/what-is-porting-assistant.html |
| AWS NICE EnginFrame | Retirado | 2025-09-25 | [no verificado] | LC-F |
| Amazon Nimble Studio | Retirado | 2024-06-30 | [no verificado] | LC-F |
| AWS OpsWorks (Chef Automate, Puppet Enterprise, Stacks; 4 filas en LC-F) | Retirado | 2024-05-01 (LC); Stacks 2024-05-26 (doc) | EC2 o SSM (ojo: SSM Application Manager está en Maintenance) | blogs/mt/seamlessly-off-board-from-aws-opsworks-stacks-by-detaching-resources/ |
| AWS Panorama | Retirado | 2026-05-20 (LC) / 2026-05-31 (doc) | Greengrass, EKS o ECS Anywhere, SSM | docs/panorama/latest/dev/panorama-end-of-support.html (vista en búsqueda) |
| Amazon Pinpoint | Retirado | **2026-10-30** | Connect (campañas, Customer Profiles), End User Messaging (SMS, voz, push), SES (email) | docs/pinpoint/latest/userguide/migrate.html |
| AWS Private 5G | Retirado | 2025-05-20 | — | WN 2025-05 |
| AWS Proton | Retirado | 2026-10-07 | CloudFormation Git Sync, Harmonix, CodePipeline con CodeBuild, GitHub Actions | docs/proton/latest/userguide/proton-end-of-support.html |
| Amazon Q Business | Maintenance | 2026-06-30 → 2026-07-30 | Amazon Quick | docs/amazonq/latest/qbusiness-ug/qbusiness-availability-change.html |
| Amazon Q Developer – IDE plugins | Sunset | 2026-04-30 → 2027-04-30 | Kiro | blogs/devops/amazon-q-developer-end-of-support-announcement/ · docs/amazonq/latest/qdeveloper-ug/upgrade-to-kiro.html |
| Amazon QLDB | Retirado | 2025-07-31 | Aurora PostgreSQL | aws/jp/blogs/news/amazon-qldb-to-aurora-postgresql/ |
| Amazon RDS Custom for Oracle | Sunset | 2026-03-31 → 2027-03-31 | Oracle autogestionado en EC2 | docs/AmazonRDS/latest/UserGuide/RDS-Custom-for-Oracle-end-of-support.html |
| Amazon RDS on VMware | Retirado | 2022-05-01 | [no verificado] | LC-F |
| AWS re:Post Private | Sunset | 2026-06-30 → 2027-06-30 | Stack Overflow for Teams; AWS Builder Center | docs/repostprivate/latest/userguide/repost-private-end-of-support.html |
| Amazon Rekognition – Person Pathing | Retirado | 2025-10-31 | — | LC-F |
| Amazon Rekognition – Streaming Events y Batch Image Content Moderation | Maintenance | 2026-03-31 → 2026-04-30 | [no verificado] | LC-M (sus links redirigen a la raíz de la guía) |
| AWS Resource Groups – Group Lifecycle Events | Maintenance | 2026-06-30 → 2026-07-30 | [no verificado] | LC-M (link redirige a la raíz de la guía) |
| AWS RoboMaker | Retirado | 2025-09-10 | Simulación en contenedores con AWS Batch | LC-F |
| Amazon S3 Glacier Direct (vaults, API REST de 2012) | Maintenance | Anuncio 2025-10-07; cierre 2025-11-07 (What's New) o 2025-12-15 (página de precios) | Clases de almacenamiento S3 Glacier | docs/amazonglacier/latest/dev/introduction.html |
| Amazon S3 Glacier Select | Maintenance | 2024-07-25 | Athena u otras opciones (blog "How to optimize querying your data in Amazon S3") | blogs/storage/how-to-optimize-querying-your-data-in-amazon-s3/ |
| Amazon S3 Object Lambda | Maintenance | 2025-11-07 | Lambda detrás de CloudFront o API Gateway | docs/AmazonS3/latest/userguide/amazons3-ol-change.html |
| Amazon S3 Select | Maintenance | 2024-07-25 | Athena u otras opciones (mismo blog que S3 Glacier Select) | docs/AmazonS3/latest/userguide/selecting-content-from-objects.html |
| Amazon SageMaker AI – A2I | Maintenance | 2026-06-30 → 2026-07-30 | [no verificado] | docs/sagemaker/latest/dg/a2i-use-augmented-ai-a2i-human-review-loops.html |
| Amazon SageMaker AI – Clarify | Maintenance | 2026-06-30 → 2026-07-30 | Open source (SHAP), SageMaker MLflow, CloudWatch, Bedrock Evaluations | docs/sagemaker/latest/dg/clarify-availability-change.html |
| Amazon SageMaker AI – Debugger | Maintenance | 2026-06-30 → 2026-07-30 | [no verificado] | LC-M (link redirige a la raíz de la guía) |
| Amazon SageMaker AI – GeoSpatial | Maintenance | 2026-06-30 → 2026-07-30 | Exportar a S3 | docs/sagemaker/latest/dg/geospatial.html |
| Amazon SageMaker AI – Ground Truth | Maintenance | 2026-06-30 → 2026-07-30 | [no verificado] | docs/sagemaker/latest/dg/sms.html |
| Amazon SageMaker AI – Ground Truth Plus | Retirado | 2026-06-30 | — | WN 2026-06 |
| Amazon SageMaker AI – Model Monitor | Maintenance | 2026-06-30 → 2026-07-30 | Monitoreo open source, QuickSight, CloudWatch | docs/sagemaker/latest/dg/model-monitor-availability-change.html |
| Amazon SageMaker AI – Profiler | Sunset | 2026-06-30 → 2027-06-30 | Profiler de PyTorch o TensorFlow con TensorBoard, y CloudWatch | docs/sagemaker/latest/dg/profiler-availability-change.html |
| Amazon SageMaker AI – Role Manager | Maintenance | 2026-06-30 → 2026-07-30 | IAM, Identity Center, IaC | docs/sagemaker/latest/dg/role-manager-availability-change.html |
| Amazon SageMaker AI – Studio Lab | Maintenance | 2026-06-30 → 2026-07-30 | SageMaker Studio | docs/sagemaker/latest/dg/studio-lab-availability-change.html |
| AWS SDK for JavaScript v2 | Retirado (fin de soporte) | 2025-09-08 | AWS SDK for JavaScript v3 | blogs/developer/announcing-end-of-support-for-aws-sdk-for-javascript-v2/ |
| AWS Server Migration Service | Retirado | 2023-04-01 | AWS Transform MGN (ex Application Migration Service) | LC-F |
| AWS Service Catalog – AppRegistry | Maintenance | 2026-06-30 → 2026-07-30 | [no verificado] | docs/servicecatalog/latest/arguide/app-registry-availability-change.html |
| AWS Service Management Connector | Sunset | 2026-03-31 → 2027-03-31 | Partners o SDK; integraciones nativas de Security Hub CSPM | docs/smc/latest/ag/smc-end-of-support.html |
| Amazon SimpleDB | Maintenance [no verificado] | Legacy: no está en la LC; la página sigue activa | DynamoDB (según la FAQ) | aws/simpledb/faqs/ |
| AWS SimSpace Weaver | Retirado | 2026-03-31 | [no verificado] | LC-F |
| AWS Snowball Edge (fila de LC-F, ambigua: probablemente la generación anterior) | Retirado | 2025-11-12 | DataSync, Data Transfer Terminal; Outposts para edge | docs/snowball/latest/developer-guide/snowball-edge-availability-change.html |
| AWS Snowball Edge generación anterior y AWS Snowcone | Retirado | Sin pedidos desde 2024-11-12; soporte hasta 2025-11-12 | DataSync, Data Transfer Terminal; Outposts para edge | blogs/storage/aws-snow-device-updates/ |
| AWS Snowball Edge – generación actual (210 TB, 104 vCPU) | Maintenance | 2025-11-07 | DataSync, Data Transfer Terminal; Outposts para edge | blogs/storage/aws-snow-device-updates/ |
| AWS Snowblade | Retirado | 2024-11-12 | — | LC-F |
| AWS Snowmobile | Retirado | 2024-03-14 | DataSync o Data Transfer Terminal | LC-F |
| Amazon SNS – Message Data Protection | Maintenance | 2026-03-31 → 2026-04-30 | Arquitectura basada en Lambda | docs/sns/latest/dg/sns-message-data-protection-availability-change.html |
| Amazon Sumerian | Retirado | 2023-03-01 | — | LC-F |
| AWS Systems Manager – Application Manager | Maintenance | 2026-06-30 → 2026-07-30 | Console for SAP Applications, tagging, Resource Groups, Resource Explorer | docs/systems-manager/latest/userguide/application-manager-availability-change.html |
| AWS Systems Manager – Change Manager | Maintenance | 2025-11-07 | ITSM de partners | docs/systems-manager/latest/userguide/change-manager-availability-change.html |
| AWS Systems Manager – Incident Manager | Maintenance | 2025-11-07 | SSM OpsCenter; PagerDuty, Jira SM o ServiceNow | docs/incident-manager/latest/userguide/migration-guides.html |
| AWS Thinkbox Deadline 10 | Maintenance | 2025-11-07 | AWS Deadline Cloud | aws/thinkbox-deadline/ |
| Amazon Timestream for LiveAnalytics | Maintenance | 2025-06-20 | Timestream for InfluxDB | docs/timestream/latest/developerguide/AmazonTimestreamForLiveAnalytics-availability-change.html |
| AWS Usage Report | Maintenance | 2025-10-07 | Cost and Usage Reports o Data Exports | docs/cur/latest/userguide/what-is-cur.html |
| AWS WAF Classic | Retirado | 2026-10-07 | AWS WAF | docs/waf/latest/developerguide/classic-waf-chapter.html |
| Amazon WorkDocs | Retirado | 2025-04-25 | Sólo exportación | blogs/business-productivity/how-to-migrate-content-from-amazon-workdocs/ |
| Amazon WorkLink | Retirado | 2021-11-30 | [no verificado] | LC-F |
| Workload Discovery on AWS (solución) | Retirado (archivada) | 2026-08-14 | — | research/04-descubrimiento-y-diagramas.md (otro informe; no re-verificado) |
| Amazon WorkMail | Sunset | 2026-03-31 → 2027-03-31 | Correo de terceros | docs/workmail/latest/adminguide/workmail-end-of-support.html |
| Amazon WorkSpaces Application Manager (WAM) | Retirado | 2023-09-01 | [no verificado] | LC-F |
| Amazon WorkSpaces Secure Browser | Maintenance | 2026-09-29 → 2026-10-29 | WorkSpaces Applications con imagen de Chrome | docs/workspaces-web/latest/adminguide/workspaces-secure-browser-maintenance-mode.html |
| Amazon WorkSpaces Thin Client | Sunset | 2026-03-31 → 2027-03-31 | Thin clients de partners | docs/workspaces-thin-client/latest/ug/workspacesthinclient-end-of-support.html |
| Amazon WorkSpaces – PCoIP | Sunset | 2026-06-30 → 2027-06-30 | Amazon DCV | docs/workspaces/latest/adminguide/workspaces-pcoip-end-of-support.html |
| Amazon WorkSpaces – PCoIP Web Access | Maintenance | 2025-11-07 | DCV o clientes nativos | docs/workspaces/latest/userguide/amazon-workspaces-web-access.html |
| Amazon WorkSpaces – Pools | Sunset | 2026-06-30 → 2027-06-30 | WorkSpaces Applications | docs/workspaces/latest/adminguide/wsp-pools-end-of-support.html |

## Reabiertos / no descartar

Vigentes al 2026-11-26; no confundir con los cierres de la tabla:

- **AWS CodeCommit**: volvió a GA el 2025-11-24 y acepta clientes nuevos; está in-scope en SAP-C03 (Skill 5.2.1). https://aws.amazon.com/blogs/devops/aws-codecommit-returns-to-general-availability/
- **Amazon CodeGuru Profiler**: vigente (sólo CodeGuru Reviewer está en Maintenance). https://docs.aws.amazon.com/codeguru/latest/profiler-ug/what-is-codeguru-profiler.html
- **Amazon Bedrock, Knowledge Bases y Guardrails**: no los afecta el cierre de Bedrock Agents Classic.
- **Amazon Application Recovery Controller**: sólo Readiness Check está en Maintenance; Region switch, routing control, zonal shift y zonal autoshift siguen.
- **AWS CloudTrail**: soporte completo (sólo CloudTrail Lake está en Maintenance).
- **Amazon Comprehend**: sólo Topic Modeling, Event Detection y Prompt Safety Classification están en Maintenance.
- **Amazon Chime SDK**: sigue (se retiró la aplicación Chime y dos funciones del SDK).
- **AWS IoT Device Defender – Audit**: sigue (sólo Detect está en Maintenance).
- **Amazon Comprehend Medical, AWS Wickr, Amazon EMR, AWS Private CA, ACM**: vigentes (no aparecen en LC-M, LC-S ni LC-F).
- **Classic Load Balancer**: vigente pero *previous generation*; en diseños nuevos usar ALB / NLB / GWLB. https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/introduction.html

## Renombres (no son cierres)

- AWS Application Migration Service → **AWS Transform MGN** (2026-06; día exacto [no verificado]). Mismas APIs. https://aws.amazon.com/about-aws/whats-new/2026/06/aws-transform-mgn-rebrand/
- Security Hub anterior → **AWS Security Hub CSPM**; además existe un **AWS Security Hub** unificado nuevo (GA 2025-12 [no verificado: dato de búsqueda]).
- Route 53 Resolver → **Route 53 VPC Resolver** (la guía SAP-C03 aún dice "Route 53 Resolver endpoints").

## Sin verificar

- Fecha de apagado final de Amazon Elastic Inference.
- Fecha exacta de retiro de Macie Classic y de fin de CloudEndure Migration.
- Si Amazon SimpleDB está cerrado a clientes nuevos.
- Fecha oficial del cierre de AWS Data Pipeline (2024-07-25 viene de terceros); Honeycode sólo tiene fuentes de terceros.
- Reemplazos que AWS no nombra o que no se encontraron: AWS IQ, SimSpace Weaver, CodeStar, Lake Formation Governed Tables, Nimble Studio, NICE EnginFrame, WorkLink, WAM, RDS on VMware, Lumberyard, Mobile Hub, Backup Storage Service, DataSync Discovery, ADS Discovery Connector, SageMaker A2I, Ground Truth y Debugger, Rekognition (Streaming Events y Batch Image Content Moderation), Resource Groups Group Lifecycle Events, Service Catalog AppRegistry, IoT Device Defender Detect.
- Links de LC-M que redirigen a la raíz de su guía: Rekognition (dos funciones), SageMaker Debugger, Resource Groups GLE.
- Fila "Snowball Edge" de LC-F (2025-11-12): choca con el "closed to new customers" de la doc (2025-11-07); probablemente se refiere a la generación anterior.
- URL del feed RSS de la LC (los posts de lanzamiento lo mencionan; no se encontró). Detectar cambios por hash de la versión `.md` de las tres páginas.
- Fecha del próximo lote trimestral (fin de diciembre de 2026, por cadencia).
- Día exacto del renombre a AWS Transform MGN (2026-06-08).
- Datos tomados de otros informes del proyecto sin re-verificar: archivado de Workload Discovery on AWS (2026-08-14), retiro de `aws-diagram-mcp-server` de PyPI, GA del AWS MCP Server (2026-05-06).
