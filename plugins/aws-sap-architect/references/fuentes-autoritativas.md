# Fuentes autoritativas AWS

Propósito: qué fuente manda, dónde está cada documento clave por dominio SAP-C03 y cómo mantener el corpus al día.
Revisado: 2026-11-26 (investigación) · destilado 2026-11-29
Fuente: research/02-corpus-arquitectura-aws.md (§2, §3, §5); nombres de herramientas MCP de research/03-herramientas-mcp-y-skills.md

Abreviaturas en las URL: `docs/…` = `https://docs.aws.amazon.com/…` · `aws/…` = `https://aws.amazon.com/…`. Fecha "—" = sin fecha visible (referencia: captura 2026-11-26).

## Jerarquía de fuentes (de mayor a menor confianza)

1. **Documentación oficial de AWS en vivo**: `aws___search_documentation` / `aws___read_documentation` (en el AWS Knowledge MCP Server: `search_documentation` / `read_documentation`) o la página de docs. Disponibilidad regional: `aws___get_regional_availability`. Confirmar los nombres exactos en la lista de herramientas de la sesión.
2. **Datos reales de la cuenta**: sólo si hay un MCP de AWS en la sesión, y sólo lecturas.
3. **Este corpus fechado** (`references/*.md`, revisado 2026-11-26): índice y punto de partida; no sustituye a (1).
4. **Terceros**, siempre marcados `[terceros]`. AWS re:Post (https://repost.aws/) se usa como señal, no como fuente primaria.
5. **Memoria del modelo**: nunca como fuente de cuotas, precios, disponibilidad regional ni estado de un servicio.

Reglas al citar:
- Cada recomendación lleva URL y fecha (última revisión, o "sin fecha visible; capturado 2026-11-26").
- Antes de recomendar un servicio: cruzarlo con `ciclo-de-vida-servicios.md` (y re-verificar en vivo), comprobar disponibilidad en las Regiones objetivo, citar URL y fecha.
- Fuente con más de 24 meses (p. ej., Serverless Lens 2022): decirlo y contrastar con docs recientes.

**Truco `.md`:** agregar `.md` a una URL de docs.aws.amazon.com devuelve la página en Markdown, sin JavaScript ni navegación (p. ej. `docs/general/latest/gr/service-lifecycle.md`).

## Portales

| Fuente | URL | Uso |
|---|---|---|
| AWS Architecture Center | aws/architecture/ | Arquitecturas de referencia y patrones |
| Reference Architecture Diagrams | docs/reference-architecture-diagrams/ | Diagramas por industria y tecnología |
| AWS Prescriptive Guidance | aws/prescriptive-guidance/ (la raíz en docs/ da 403; las guías individuales abren) | Estrategias, guías y patrones |
| AWS Whitepapers & Guides | aws/whitepapers/ | Índice; ojo con *historical* y redirecciones |
| AWS Solutions Library / Solutions Constructs | aws/solutions/ · docs/solutions/latest/constructs/welcome.html | Soluciones y "Guidance for …" con IaC; patrones CDK |
| AWS Decision Guides | docs/decision-guides/ | Elegir entre servicios (tabla abajo) |
| Amazon Builders' Library | https://builder.aws.com/learn/topics/builders-library | Static stability, timeouts, retries con backoff y jitter, shuffle sharding, cell-based (Skill 5.4.2) |
| AWS samples | https://github.com/aws-samples | Código de referencia (SRA, custom lenses) |

## Documentos por dominio

### Multi-cuenta y gobierno

| Documento | URL | Fecha | Para qué sirve |
|---|---|---|---|
| Organizing Your AWS Environment Using Multiple Accounts | docs/whitepapers/latest/organizing-your-aws-environment/organizing-your-aws-environment.html | 2025-04-30 | OUs base (Security, Infrastructure, Workloads, Sandbox, Policy Staging, Suspended…) |
| AWS Well-Architected Cloud Foundations | docs/wellarchitected/latest/framework/cloud-foundations.html | 2026-11-16 | 7 capabilities del landing zone; reemplaza en la práctica a "Establishing Your Cloud Foundation" |
| AWS Control Tower User Guide | docs/controltower/latest/userguide/what-is-control-tower.html | Doc al 2026-09-16 | Landing zone, controles preventivos/detectivos/proactivos, Account Factory, AFT |
| Control Tower landing zone v4.0 | docs/controltower/latest/userguide/landing-zone-v4-migration-guide.html | 2025-11-17 | Integraciones opcionales (Config, CloudTrail, Backup, Security Roles); ya no exige Security OU |
| Landing Zone Accelerator on AWS | docs/solutions/latest/landing-zone-accelerator-on-aws/solution-overview.html · https://github.com/awslabs/landing-zone-accelerator-on-aws/releases | v1.17.0 2026-10-28; v1.17.1 19-nov (año [no verificado]) | Landing zone regulada, configurada por archivos |
| AWS Security Reference Architecture (SRA) | docs/prescriptive-guidance/latest/security-reference-architecture/introduction.html · código: https://github.com/aws-samples/aws-security-reference-architecture-examples | Revisión mayor 2026-10-30 | Cuentas Security Tooling y Log Archive, delegated admins; prefiere CloudWatch Unified Data Store (Security Lake, secundario) |
| AWS SRA – AI security | docs/prescriptive-guidance/latest/security-reference-architecture-generative-ai/introduction.html | 2025-12-22; act. 2026-02-24 y 2026-11 | Controles para Bedrock, AgentCore y SageMaker |
| Organizations: tipos de policy | docs/organizations/latest/userguide/orgs_manage_policies.html | — | Autorización: SCP, RCP. Declarativas y de gestión: EC2 declarative, Backup, Tag, Chat apps, AI opt-out, Security Hub, Inspector, Bedrock (Guardrails), Upgrade rollout, S3, GuardDuty |
| SCPs / RCPs / Declarative policies | docs/organizations/latest/userguide/orgs_manage_policies_scps.html · …_rcps.html · …_declarative_policies.html | — | Permisos máximos de principals / de recursos (*data perimeter*) / configuración base persistente |
| Tag / Backup / Bedrock policies | docs/organizations/latest/userguide/orgs_manage_policies_tag-policies.html · …_backup.html · …_bedrock.html | — | Chargeback, backup central, Guardrails impuestos a la organización |
| IAM Identity Center User Guide | docs/singlesignon/latest/userguide/what-is.html | Multi-Region 2026-02-02; PrivateLink 2026-11-13 | Permission sets, ABAC, *trusted identity propagation* |
| Organizations best practices | docs/organizations/latest/userguide/orgs_best-practices.html | — | Gestión centralizada de *root access* |

### Redes

| Documento | URL | Fecha | Para qué sirve |
|---|---|---|---|
| Building a Scalable and Secure Multi-VPC AWS Network Infrastructure | docs/whitepapers/latest/building-scalable-secure-multi-vpc-network-infrastructure/welcome.html | 2024-04-17 | TGW, PrivateLink, egress e inspección centralizados, DNS híbrido, IPAM |
| Hybrid Networking Lens | docs/wellarchitected/latest/hybrid-networking-lens/hybrid-networking-lens.html | 2026-02-02 | Fuente híbrida vigente |
| Amazon Virtual Private Cloud Connectivity Options | docs/whitepapers/latest/aws-vpc-connectivity-options/welcome.html | 2023-04-05 | Catálogo VPN, DX, TGW, Cloud WAN |
| AWS PrivateLink | docs/vpc/latest/privatelink/what-is-privatelink.html | — | Resource endpoints y service-network endpoints (Lattice) |
| AWS Cloud WAN | docs/network-manager/latest/cloudwan/what-is-cloudwan.html | — | Core network con política declarativa, segments, network function groups |
| Amazon VPC Lattice | docs/vpc-lattice/latest/ug/what-is-vpc-lattice.html | Historial al 2026-11-19 | Servicio a servicio entre cuentas y VPCs; resource gateways; reemplaza App Mesh en EKS |
| Amazon VPC IPAM | docs/vpc/latest/ipam/what-it-is-ipam.html | — | Pools jerárquicos multi-cuenta y multi-Region |
| Transit Gateway design best practices | docs/vpc/latest/tgw/tgw-best-design-practices.html | — | /28 por attachment, un TGW por Region, ASN único |
| AWS Direct Connect Resiliency Recommendations | aws/directconnect/resiliency-recommendation/ | — | Modelos Maximum / High / Development |
| Route 53 VPC Resolver | docs/Route53/latest/DeveloperGuide/resolver.html | — | DNS híbrido: endpoints inbound/outbound, reglas compartidas por RAM |
| AWS Network Firewall: example architectures | docs/network-firewall/latest/developerguide/architectures.html | — | Inspección distribuida o centralizada (no sirve con VPC peering) |

### Seguridad

| Documento | URL | Fecha | Para qué sirve |
|---|---|---|---|
| Security (Framework) | docs/wellarchitected/latest/framework/security.html | 2026-11-16 | Pilar del workload; SRA en Multi-cuenta |
| AWS KMS best practices | docs/prescriptive-guidance/latest/aws-kms-best-practices/introduction.html | — | Key policies, multi-account, multi-Region keys, ABAC |
| Encryption best practices and features for AWS services | docs/prescriptive-guidance/latest/encryption-best-practices/aws-cryptography-services.html | — | Algoritmos, incluidos ML-KEM y ML-DSA |
| Post-Quantum Cryptography | aws/security/post-quantum-cryptography/ · aws/blogs/security/aws-post-quantum-cryptography-migration-plan/ | — | ML-DSA en KMS, ML-KEM en TLS (Skill 2.2.4) |
| AWS Security Incident Response | docs/security-ir/latest/userguide/what-is.html · guía técnica: docs/security-ir/latest/userguide/security-incident-response-guide.html | GA 2024-12-01; doc al 2026-11-17; NIST SP 800-61r3 desde 2025-08-07 | Servicio gestionado con agente de investigación; proceso de IR |
| AWS Security Hub (unificado, nuevo) | docs/securityhub/latest/userguide/what-is-securityhub-v2.html | GA 2025-12 | Correlación de GuardDuty, Inspector, Macie, CSPM y Access Analyzer; OCSF; *attack path* |
| AWS Security Hub CSPM (antes "Security Hub") | docs/securityhub/latest/userguide/what-is-securityhub.html | — | Estándares FSBP, CIS, PCI, NIST; ASFF |
| GuardDuty / Detective / Macie | docs/guardduty/latest/ug/what-is-guardduty.html · docs/detective/latest/userguide/what-is-detective.html · docs/macie/latest/user/what-is-macie.html | — | Detección, investigación, datos sensibles |
| Amazon Verified Permissions | docs/verifiedpermissions/latest/userguide/what-is-avp.html | — | Autorización con Cedar (nuevo en C03) |
| AWS Verified Access | docs/verified-access/latest/ug/what-is-verified-access.html | — | Zero-trust sin VPN (nuevo en C03) |
| Amazon Security Lake | docs/security-lake/latest/userguide/what-is-security-lake.html | — | Lago de seguridad en OCSF |
| AWS Best Practices for DDoS Resiliency | docs/whitepapers/latest/aws-best-practices-ddos-resiliency/ | Revisión mayor 2026-08 | Shield, WAF (AntiDDoS AMR, JA3 y JA4), CloudFront |

### Resiliencia y DR

| Documento | URL | Fecha | Para qué sirve |
|---|---|---|---|
| Disaster Recovery of Workloads on AWS: Recovery in the Cloud | docs/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-workloads-on-aws.html | 2021-02-12 (rev. 2022-04-01) | Backup/restore, pilot light, warm standby, multi-site; RTO/RPO; control vs data plane |
| Reliability (Framework) | docs/wellarchitected/latest/framework/reliability.html | 2026-11-16 | Incluye *cyber resilience* de backups |
| AWS Fault Isolation Boundaries | docs/whitepapers/latest/aws-fault-isolation-boundaries/abstract-and-introduction.html | 2026-10-29 | AZ, Region, partition, servicios globales, *static stability* |
| Static stability using Availability Zones | https://builder.aws.com/content/3K9SiqiJ369TGkkGzqPM95BuYWI/static-stability-using-availability-zones | 2019-12-05 | Capacidad pre-aprovisionada; recuperarse sin el control plane |
| AWS Resilience Hub (classic / next generation) | docs/resilience-hub/latest/userguide/what-is.html · docs/resilience-hub/latest/userguide/next-gen-what-is.html | Classic 2024-12-17; next-gen lanzado 2026-05-19, última entrada 2026-11-20 | Políticas RTO/RPO; next-gen: dependencias, modos de falla, pruebas sobre FIS, políticas de organización |
| Amazon Application Recovery Controller (ARC) | docs/r53recovery/latest/dg/what-is-route53-recovery.html · …/region-switch.html · …/arc-zonal-autoshift.html | Doc al 2026-11-18; Region switch desde 2025-08-01; zonal autoshift desde 2023-11-30 | Zonal shift, zonal autoshift, routing control, Region switch (Readiness Check en Maintenance) |
| AWS Elastic Disaster Recovery (DRS) | docs/drs/latest/userguide/what-is-drs.html | — | Replicación de bloques, RPO de segundos |
| AWS Backup: logically air-gapped vault | docs/aws-backup/latest/devguide/logicallyairgappedvault.html | — | Vault Lock compliance, compartible entre cuentas; ransomware |
| Resilience lifecycle framework | docs/prescriptive-guidance/latest/resilience-lifecycle-framework/introduction.html | — | 5 etapas: objetivos, diseño, evaluación y pruebas, operación, respuesta y aprendizaje |
| AWS Fault Injection Service | docs/fis/latest/userguide/what-is.html | — | Chaos engineering, escenarios de AZ y Region |

### Migración

| Documento | URL | Fecha | Para qué sirve |
|---|---|---|---|
| Migration strategies (7 Rs) | docs/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html | Guía 2022-02-28; menciona AWS Transform MGN | Retire, Retain, Rehost, Relocate, Repurchase, Replatform, Refactor |
| Migration Lens | docs/wellarchitected/latest/migration-lens/migration-lens.html | 2024-01-24 | Assess / mobilize / migrate & modernize (anterior a AWS Transform) |
| Migration Acceleration Program (MAP) | aws/migration-acceleration-program/ | — | Las mismas 3 fases, con financiamiento |
| AWS Transform | docs/transform/latest/userguide/what-is-service.html | Lanzado 2025-05 | Agentes para mainframe (z/OS, GS21), VMware/Hyper-V/bare metal a EC2, .NET a Linux, assessment; reemplaza a Migration Hub y ADS |
| AWS Transform MGN | docs/mgn/latest/ug/what-is-mgn.html · aws/about-aws/whats-new/2026/06/aws-transform-mgn-rebrand/ | Renombre 2026-06 | Rehost; mismas APIs que Application Migration Service |
| AWS DMS / Schema Conversion / Serverless | docs/dms/latest/userguide/Welcome.html · …/CHAP_SchemaConversion.html · …/CHAP_Serverless.html | — | Migración homogénea y heterogénea, CDC; conversión con GenAI (reemplaza a SCT en la consola); capacidad automática |
| An Overview of the AWS Cloud Adoption Framework | docs/whitepapers/latest/overview-aws-cloud-adoption-framework/welcome.html | 2021-11-22 | 6 perspectivas ("CAF 3.0" [no verificado]) |
| AWS DataSync | docs/datasync/latest/userguide/what-is-datasync.html | — | Transferencia en línea; reemplaza a Snow |
| AWS Data Transfer Terminal | docs/datatransferterminal/latest/userguide/what-is-dtt.html | — | Carga física en instalaciones de AWS; in-scope en C03 |
| AWS Transfer Family | docs/transfer/latest/userguide/what-is-aws-transfer-family.html | — | SFTP, FTPS y AS2 administrados |
| Migration Evaluator | aws/migration-evaluator/ | — | Caso de negocio y TCO; reemplaza a DMS Fleet Advisor |
| Optimization and Licensing Assessment (OLA) | aws/optimization-and-licensing-assessment/ | — | Licencias Microsoft, Oracle y VMware |

### Costos

| Documento | URL | Fecha | Para qué sirve |
|---|---|---|---|
| Cost Optimization (Framework) | docs/wellarchitected/latest/framework/cost-optimization.html | 2026-11-16 | Pilar del workload |
| Guidance for Cloud Financial Management on AWS | docs/solutions/cloud-financial-management-on-aws/ | — | Tagging, cost categories, CUR, Budgets, Anomaly Detection |
| Cloud Intelligence Dashboards (CUDOS, CID, KPI) | docs/guidance/latest/cloud-intelligence-dashboards/cudos-cid-kpi.html | CUDOS v5.10.0, 2026-10-23 | CUR 2.0 → Athena → QuickSight |
| Savings Plans User Guide | docs/savingsplans/latest/userguide/what-is-savings-plans.html | — | Compute, EC2 Instance, SageMaker AI, Database Savings Plans |
| Database Savings Plans (anuncio) | aws/about-aws/whats-new/2025/12/database-savings-plans-savings/ | 2025-12-02 [no verificado: sólo búsqueda]; ampliado 2026-03 | Skill 3.4.3 |
| Reserved Instances (EC2) | docs/AWSEC2/latest/UserGuide/ec2-reserved-instances.html | — | Nuevo en el alcance de C03 |
| AWS Compute Optimizer | docs/compute-optimizer/latest/ug/what-is-compute-optimizer.html | — | Rightsizing de EC2, ASG, EBS, Lambda, ECS/Fargate, RDS/Aurora, NAT GW, DynamoDB, ElastiCache… |
| Cost Optimization Hub | docs/cost-management/latest/userguide/cost-optimization-hub.html | — | Recomendaciones deduplicadas entre cuentas |
| AWS Billing Conductor | docs/billingconductor/latest/userguide/what-is-billingconductor.html | — | Facturación *pro forma* y chargeback |
| AWS Data Exports | docs/cur/latest/userguide/what-is-data-exports.html | — | CUR 2.0, FOCUS 1.2 y 1.0, COH, carbono; el CUR anterior es *legacy* |
| Split cost allocation data | docs/cur/latest/userguide/split-cost-allocation-data.html | — | Costos de ECS y EKS por tarea o pod |
| AWS Cost Categories | docs/awsaccountbilling/latest/aboutv2/manage-cost-categories.html | — | Showback y chargeback |
| Bedrock: cost allocation por IAM principal | docs/bedrock/latest/userguide/cost-mgmt-iam-principal-tracking.html | 2026 | Costo de tokens por equipo (Skill 3.3.4) |

### GenAI y agentes

| Documento | URL | Fecha | Para qué sirve |
|---|---|---|---|
| Amazon Bedrock User Guide | docs/bedrock/latest/userguide/what-is-bedrock.html | Historial al 2026-11-25 | Inferencia, cross-Region inference, cuotas |
| Bedrock inference service tiers | docs/bedrock/latest/userguide/service-tiers-inference.html | Priority y Flex 2025-11-18; Reserved 2025-11-26 | Costo de IA (Skill 3.1.4) |
| Amazon Bedrock AgentCore | docs/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html | GA 2025-10; Policy y Evaluations GA 2026-03; Harness GA 2026-06; Registry GA 2026-08; Payments preview desde 2026-05 | Harness, Runtime, Memory, Gateway (MCP), Identity, Code Interpreter, Browser, Observability, Evaluations, Policy (Cedar), Optimization, Registry, Payments |
| Knowledge Bases for Amazon Bedrock | docs/bedrock/latest/userguide/knowledge-base.html | Gestionadas con *agentic retrieval* desde 2026-03-02 | RAG (Skill 1.2.4); reemplaza a Kendra |
| Amazon Bedrock Guardrails | docs/bedrock/latest/userguide/guardrails.html | Compartibles en la organización desde 2025-11-21 | Skill 2.5.1; también Bedrock policy de Organizations |
| Amazon Bedrock Evaluations | docs/bedrock/latest/userguide/evaluation.html | — | Skill 5.2.4 |
| Bedrock model lifecycle | docs/bedrock/latest/userguide/model-lifecycle.html · …/model-lifecycle-legacy.html | — | Estados Active, Legacy, EOL |
| Prescriptive Guidance: agentic AI (índice, 9 guías) | aws/prescriptive-guidance/agentic-ai/ | — | Punto de entrada |
| Operationalizing agentic AI on AWS | docs/prescriptive-guidance/latest/strategy-operationalizing-agentic-ai/ | 2025-08-12 | Estrategia |
| Foundations of agentic AI on AWS | docs/prescriptive-guidance/latest/agentic-ai-foundations/introduction.html | 2025-07-14 | Conceptos |
| Agentic AI patterns and workflows on AWS | docs/prescriptive-guidance/latest/agentic-ai-patterns/introduction.html | 2025-07-14 | Patrones de orquestación |
| Agentic AI frameworks, protocols, and tools on AWS | docs/prescriptive-guidance/latest/agentic-ai-frameworks/frameworks.html | 2025-07-14 (Platforms 2026-01-16) | Strands, MCP, A2A |
| Building serverless architectures for agentic AI on AWS | docs/prescriptive-guidance/latest/agentic-ai-serverless/ | 2025-07-14 (AgentCore 2026-01-09) | Step Functions, EventBridge, Lambda |
| Security for agentic AI on AWS | docs/prescriptive-guidance/latest/agentic-ai-security/introduction.html | 2026-01-08 | Controles de seguridad |
| Economics for agentic AI on AWS | docs/prescriptive-guidance/latest/agentic-ai-economics/introduction.html | 2026-01-28 | Costos |
| Building multi-tenant architectures for agentic AI on AWS | docs/prescriptive-guidance/latest/agentic-ai-multitenant/introduction.html | [no verificado] | Multi-tenant |
| Generative AI / Agentic AI Security Scoping Matrix | aws/ai/generative-ai/security/scoping-matrix/ · aws/ai/security/agentic-ai-scoping-matrix/ | — | 5 scopes / 4 scopes de autonomía |
| Navigating the security landscape of generative AI | docs/whitepapers/latest/navigating-security-landscape-genai/navigating-security-landscape-genai.html | 2025-04-08 | Para CISOs |

Lenses Generative AI, Agentic AI y Responsible AI: ver `well-architected.md`.

### Operación

| Documento | URL | Fecha | Para qué sirve |
|---|---|---|---|
| Operational Excellence (Framework) | docs/wellarchitected/latest/framework/operational-excellence.html | 2026-11-16 | Ciclo de operaciones; agentes de IA con validación y dueño humano |
| Operational Readiness Reviews (ORR) | docs/wellarchitected/latest/operational-readiness-reviews/wa-operational-readiness-reviews.html | 2022-07-14 | Revisión de preparación operativa |
| Change Enablement in the Cloud | docs/wellarchitected/latest/change-enablement-in-the-cloud/change-enablement-in-the-cloud.html | 2024-06-27 | Gestión de cambios (ITIL 4) |
| Reducing the Scope of Impact with Cell-Based Architecture | docs/wellarchitected/latest/reducing-scope-of-impact-with-cell-based-architecture/reducing-scope-of-impact-with-cell-based-architecture.html | 2023-09-20 | Celdas para acotar el radio de impacto |
| DevOps Guidance | docs/wellarchitected/latest/devops-guidance/devops-guidance.html | 2023-09-20 | CI/CD y DevSecOps (Tasks 5.1, 5.2) |

Cuotas: ver "Disponibilidad regional, cuotas y precios". Runtimes de Lambda: ver `ciclo-de-vida-servicios.md`.

## No citar: whitepapers que redirigen, ya no existen o son históricos

| Documento | URL vieja | Qué pasa | Usar en su lugar |
|---|---|---|---|
| 6 *pillar whitepapers* | `docs/wellarchitected/latest/<pilar>-pillar/…` | Redirigen al Framework único (2026-11-16) | `docs/wellarchitected/latest/framework/<pilar>.html` |
| Hybrid Connectivity | docs/whitepapers/latest/hybrid-connectivity/hybrid-connectivity.html | Redirige a la Direct Connect User Guide | Hybrid Networking Lens + docs de Direct Connect |
| Securely Access Services Over AWS PrivateLink | docs/whitepapers/latest/aws-privatelink/aws-privatelink.html | Redirige | docs/vpc/latest/privatelink/what-is-privatelink.html |
| Hybrid Cloud DNS Options | — | Redirige | Route 53 VPC Resolver (tabla Redes) |
| Advanced Multi-AZ Resilience Patterns | docs/whitepapers/latest/advanced-multi-az-resilience-patterns/advanced-multi-az-resilience-patterns.html | Redirige a Framework/reliability | Reliability + ARC zonal shift |
| AWS Security Incident Response Guide (whitepaper) | — | Redirige a la User Guide del servicio | Guía técnica de Security Incident Response (tabla Seguridad) |
| AWS CAF for AI, ML, and Generative AI | docs/whitepapers/latest/aws-caf-for-ai/aws-caf-for-ai.html | Redirige al Machine Learning Lens | Machine Learning Lens |
| Establishing Your Cloud Foundation on AWS | docs/whitepapers/latest/establishing-your-cloud-foundation-on-aws/welcome.html | 2023-09-13, *historical reference only* | Cloud Foundations |
| How AWS Pricing Works | docs/whitepapers/latest/how-aws-pricing-works/ | *Historical* (2024-12-18 [no verificado]) | Sólo conceptos generales |
| Encryption best practices (welcome) | `docs/prescriptive-guidance/latest/encryption-best-practices/welcome.html` | 404 | `…/aws-cryptography-services.html` |
| Governing and architecting agentic AI (título aproximado) | docs/prescriptive-guidance/latest/govern-architect-agentic-ai/introduction.html | 404 al pedirla directo [no verificado] | Guías de agentic AI de la tabla GenAI |

## AWS Decision Guides ("Last updated")

Base: `docs/decision-guides/latest/decision-guides/` + sufijo. ⚠️ = anterior a cierres que la afectan: contrastar con `ciclo-de-vida-servicios.md`.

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
| Choosing AWS migration services and tools ⚠️ | migration-on-aws-how-to-choose.html | 2025-03 |
| Choosing an AWS networking and content delivery service | choosing-networking-and-content-delivery-service.html | 2025-03 |
| Choosing an AWS cryptography service | guide.html | 2025-01 |
| Choosing an AWS machine learning service ⚠️ | ml-guide.html | 2024-12 |
| Choosing an AWS IoT service ⚠️ | iot.html | 2024-12 |
| Amazon SQS, Amazon SNS, or Amazon EventBridge? | sns-or-sqs-or-eventbridge.html | 2024-09 |

## Disponibilidad regional, cuotas y precios

| Fuente | URL | Estado / fecha | Uso |
|---|---|---|---|
| **AWS Capabilities by Region** | https://builder.aws.com/build/capabilities · aws/blogs/aws/introducing-aws-capabilities-by-region-for-easier-regional-planning-and-faster-global-deployments/ | Lanzado 2025-11-06 | Compara Regiones en servicios, features, operaciones de API y recursos de CloudFormation. Estados: Available, Planning, Not Expanding o trimestre objetivo |
| AWS Services by Region | aws/about-aws/global-infrastructure/regional-product-services/ | "Updated daily" | Vista a nivel servicio; enlaza a Capabilities by Region |
| `get_regional_availability` / `list_regions` | AWS Knowledge MCP Server (`aws___` en el AWS MCP Server) | GA 2025-10-01 | Disponibilidad por servicio, feature, API del SDK y recurso de CloudFormation |
| Service endpoints and quotas | docs/general/latest/gr/aws-service-information.html | Vivo | Endpoints y cuotas por defecto |
| Service Quotas User Guide | docs/servicequotas/latest/userguide/intro.html | Vivo | Cuotas ajustables; plantillas por organización (Skill 5.4.1) |
| AWS Pricing Calculator | https://calculator.aws/ | Vivo | Estimaciones de costo |
| Price List API / cambios de precio | docs/awsaccountbilling/latest/aboutv2/price-changes.html | Vivo | Notificaciones de cambios de precio |
| Service FAQs | Patrón `aws/<servicio>/faqs/` (p. ej. aws/inspector/faqs/) | Patrón | Límites y matices; a veces la única fuente de un detalle |

## Acceso para agentes

| Fuente | URL | Estado | Uso |
|---|---|---|---|
| AWS Knowledge MCP Server | `https://knowledge-mcp.global.api.aws` · https://github.com/awslabs/mcp/tree/main/src/aws-knowledge-mcp-server | GA (aws/about-aws/whats-new/2025/10/aws-knowledge-mcp-server-generally-available/); sin cuenta AWS; con límite de tasa | `search_documentation`, `read_documentation`, `list_regions`, `get_regional_availability`, `retrieve_skill` |
| AWS MCP Server (administrado, IAM) | docs/agent-toolkit/latest/userguide/mcp-server.html | GA 2026-05-06 (dato de otro informe) | Mismas herramientas de docs con prefijo `aws___`, más ejecución de APIs (incluida `wellarchitected`) |
| `aws-api-mcp-server` (awslabs, local) | https://github.com/awslabs/mcp/blob/main/src/aws-api-mcp-server/MIGRATION.md | *End of development* | No usarlo en diseños nuevos; migrar al AWS MCP Server |

## Mantener el corpus al día

| Fuente | URL | Qué trae |
|---|---|---|
| What's New (RSS) | aws/about-aws/whats-new/recent/feed/ | Lanzamientos, GA, renombres, lotes "Service Availability Updates" |
| AWS News Blog / Architecture Blog (RSS) | aws/blogs/aws/feed/ · aws/blogs/architecture/feed/ | Lanzamientos destacados; cambios del Framework |
| RSS por guía de docs | Patrón `docs/<ruta-guía>/<slug>.rss` (probado: docs/wellarchitected/latest/agentic-ai-lens/agentic-ai-lens.rss) | No sirve para todas: Framework y LC sin `.rss` conocido [no verificado] |
| Release notes del Framework / WA Tool y WA Agent | docs/wellarchitected/latest/framework/release-notes.md · docs/wellarchitected/latest/userguide/release-notes.html | Diff en Markdown; WA Agent en preview cambia seguido |
| `document-revisions` de cada lens | `docs/wellarchitected/latest/<lens>/document-revisions.html` (o `document-history.html` / `release-notes.html`) | Última revisión |
| LC (Maintenance, Sunset, Full Shutdown) | Ver `ciclo-de-vida-servicios.md` | Sin RSS: detectar cambios por hash de la versión `.md` |
| Lotes de Service Availability | `aws/about-aws/whats-new/<AAAA>/<MM>/aws-service-availability/` | Trimestral; próximo esperado 2026-12 [no verificado] |
| Doc history de guías clave | docs/prescriptive-guidance/latest/security-reference-architecture/doc-history.html · docs/whitepapers/latest/aws-fault-isolation-boundaries/document-history.html · docs/bedrock-agentcore/latest/devguide/doc-history.html · docs/bedrock/latest/userguide/doc-history.html · docs/controltower/latest/userguide/doc-history.html | SRA, Fault Isolation, AgentCore, Bedrock, Control Tower |

Cadencia: **en cada diseño** disponibilidad regional, estado en la LC, lifecycle del modelo de Bedrock y runtimes de Lambda · **diario** What's New filtrado por `availability`, `maintenance`, `end of support`, `no longer`, `sunset`, `renamed`, `rebrand`, `generally available`, `Well-Architected`, `Bedrock`, `AgentCore`, `Transform` · **semanal** blogs, hash de la LC, release notes de WA Tool/Agent · **mensual** Framework, lenses prioritarios, Decision Guides, doc history · **trimestral** lote de Service Availability · **tras re:Invent** revisión completa.
