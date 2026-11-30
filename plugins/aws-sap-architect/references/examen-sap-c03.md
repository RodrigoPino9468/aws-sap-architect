# Examen SAP-C03: mapa de competencias

Propósito: checklist de cobertura SAP-C03 (dominios, tareas, skills y servicios) para diseñar y revisar arquitecturas.
Revisado: 2026-11-26 (investigación) · destilado 2026-11-29
Fuente: research/01-examen-sap-c03.md

## Cómo usarlo

- Diseño: recorrer las 21 tareas y marcar qué skills toca la solución. Las que no aplican se descartan con motivo; las que aplican y faltan, se agregan.
- Revisión: anclar cada hallazgo a un número `X.Y.Z`.
- Tareas, skills y listas de servicios son textuales de la guía oficial (inglés). La numeración `X.Y.Z` es la de "Skill X.Y.Z" en la guía.
- Estar in-scope no garantiza que un servicio o feature siga abierto a clientes nuevos: cruzar siempre con `ciclo-de-vida-servicios.md`.

## Datos del examen [oficial]

| Dato | Valor |
|---|---|
| Código y vigencia | SAP-C03, en uso desde 2026-11-17. SAP-C02 se usó hasta 2026-11-16. Inscripción y guía publicadas el 2026-10-27 |
| Preguntas | 75: 65 puntuadas + 10 sin puntuar (no identificadas) |
| Tipos | Multiple choice (1 correcta, 3 distractores) · Multiple response (2+ correctas entre 5+ opciones) |
| Duración / costo | 180 min · 300 USD |
| Puntaje | Escalado 100–1.000; aprueba con **750**; modelo compensatorio; sin penalización por adivinar |
| Modalidad / idiomas | Pearson VUE (centro o en línea supervisado) · English, Japanese, Korean, Portuguese (Brazil), Simplified Chinese, Spanish (Latin America) |
| Validez | 3 años |
| Candidato | 2+ años diseñando e implementando soluciones en AWS; multi-cuenta, serverless y arquitecturas con IA |
| Marco de referencia | AWS Well-Architected Framework. La guía no lista whitepapers ni FAQs |

Fuera de alcance para el candidato (textual):
- In-depth knowledge of operating systems
- AI/ML model training, fine-tuning, and data science workflows
- Security incident forensics and detailed threat investigation
- Application code development and debugging

## Dominios y pesos [oficial]

| # | Domain | Peso | Tareas | Skills |
|---|---|---|---|---|
| 1 | Architecture Design and Implementation Built for the Cloud | 25% | 5 | 34 |
| 2 | Security, Compliance, and Governance | 25% | 5 | 24 |
| 3 | Cost-Optimized Architecture Design | 15% | 4 | 19 |
| 4 | Resilience, Migration, and Business Continuity | 15% | 3 | 17 |
| 5 | Operational Excellence and Automation | 20% | 4 | 21 |
| | **Total** | 100% | **21** | **115** |

## Tareas y skills (textual)

### Domain 1: Architecture Design and Implementation Built for the Cloud (25%)

**Task 1.1: Design architectures built for the cloud.**
- 1.1.1 Design event-driven architectures that use appropriate messaging patterns such as idempotency, ordering, and delivery guarantees (for example, by using Amazon EventBridge, Amazon SQS FIFO queues and standard queues, Amazon SNS, Amazon Kinesis with partition keys).
- 1.1.2 Design stateless applications that use externalized state management (for example, by using Amazon DynamoDB, Amazon S3, Amazon ElastiCache).
- 1.1.3 Design serverless data processing and analysis pipelines (for example, by using Amazon Kinesis Data Streams, AWS Glue, Amazon Athena, AWS Lambda).
- 1.1.4 Design multi-step workflows that have durable execution patterns (for example, by using AWS Step Functions, durable Lambda functions).
- 1.1.5 Implement cross-account and cross-Region event routing patterns that use event buses and event forwarding.
- 1.1.6 Design container orchestration for microservices by using managed services (for example, Amazon EKS, Amazon ECS, AWS Fargate).
- 1.1.7 Design service mesh architectures that facilitate microservice communication and observability (for example, by using Amazon VPC Lattice, Amazon ECS Service Connect).
- 1.1.8 Manage container images by configuring security scans and lifecycle policies (for example, by using Amazon ECR).
- 1.1.9 Design auto scaling patterns for serverless and containerized workloads (for example, by using Lambda concurrency, Horizontal Pod Autoscaler, Cluster Autoscaler, Amazon ECS service auto scaling, AWS Application Auto Scaling).
- 1.1.10 Design ingress patterns and optimize resources for specific usage patterns (for example, Application Load Balancer, Network Load Balancer, AWS Load Balancer Controller, Amazon API Gateway).
- 1.1.11 Design edge architectures to meet latency requirements (for example, by using Amazon CloudFront Functions, Lambda@Edge).
- 1.1.12 Design architectures that support real-time data processing by using WebSocket and publish-subscribe patterns (for example, by using API Gateway WebSocket APIs).
- 1.1.13 Design multi-tenant architectures that use tenant isolation patterns (for example, siloed or pooled resources, Amazon Cognito tenant context, row-level security, tenant-specific encryption).

**Task 1.2: Integrate AI and ML services into architectures.**
- 1.2.1 Design generative AI integrations for applications, including for multi-account deployment patterns (for example, by using Amazon Bedrock).
- 1.2.2 Design AI agent architectures that integrate with tools (for example, by using Amazon Bedrock AgentCore, Amazon Bedrock Knowledge Bases).
- 1.2.3 Design ML inference architectures (for example, Amazon SageMaker AI endpoints).
- 1.2.4 Design RAG architectures, including ingestion and retrieval strategies (for example, Amazon Bedrock knowledge bases that use vector stores).

**Task 1.3: Design hybrid cloud integration patterns.**
- 1.3.1 Design hybrid connectivity that provides redundancy and failover capabilities (for example, by using AWS Direct Connect, AWS VPN, AWS Transit Gateway).
- 1.3.2 Design data synchronization strategies for hybrid workloads (for example, by using AWS DataSync, AWS Storage Gateway, AWS Transfer Family).
- 1.3.3 Design integration patterns to modernize legacy systems by using data transformations (for example, by using API Gateway, Lambda, Amazon MQ).
- 1.3.4 Design DNS solutions for hybrid environments (for example, by using Amazon Route 53 Resolver endpoints, Route 53 private hosted zones, split-horizon DNS, conditional forwarding).
- 1.3.5 Design hybrid compute patterns (for example, by using Amazon EKS Anywhere, Amazon ECS Anywhere, AWS Outposts, AWS Local Zones).

**Task 1.4: Design network architectures.**
- 1.4.1 Design multi-VPC architectures that provide hybrid and multi-account connectivity (for example, VPC peering, AWS PrivateLink).
- 1.4.2 Design VPC architectures by using subnet strategies, IP address management, and network segmentation (for example, by using Amazon VPC IP Address Manager [IPAM], public and private subnets).
- 1.4.3 Design network security architectures that include traffic inspection, traffic filtering, and application layer protection (for example, by using AWS Network Firewall, AWS WAF, Gateway Load Balancers, security groups, network ACLs, VPC Flow Logs).
- 1.4.4 Design IPv6 adoption and dual-stack migration strategies.
- 1.4.5 Design global traffic routing strategies for multi-Region applications (for example, by using Route 53 routing policies, AWS Global Accelerator).

**Task 1.5: Design data, storage, and database architectures.**
- 1.5.1 Design data lake and lakehouse architectures (for example, by using Amazon S3, AWS Lake Formation, Amazon Redshift Spectrum, Apache Iceberg).
- 1.5.2 Design real-time and batch analytics pipelines (for example, by using Amazon EMR, Amazon Redshift, Amazon Managed Streaming for Apache Kafka [Amazon MSK], Amazon AppFlow).
- 1.5.3 Select appropriate database services based on workload requirements such as access patterns, consistency needs, and scalability (for example, Amazon RDS, Amazon Aurora, Amazon DynamoDB, Amazon Redshift).
- 1.5.4 Design database scaling solutions to provide high availability (for example, by using read replicas, Amazon Aurora Global Database, Amazon DynamoDB global tables, Amazon RDS Multi-AZ deployments).
- 1.5.5 Design storage architectures based on access patterns and performance requirements (for example, by using Amazon S3, Amazon EBS, Amazon EFS, Amazon FSx).
- 1.5.6 Design data caching strategies to optimize performance (for example, by using ElastiCache, DynamoDB Accelerator [DAX]).
- 1.5.7 Design data cataloging and cross-account data sharing patterns (for example, AWS Glue Data Catalog, Lake Formation, AWS Clean Rooms).

### Domain 2: Security, Compliance, and Governance (25%)

**Task 2.1: Design identity security architectures.**
- 2.1.1 Implement identity federation by using standard protocols (for example, AWS IAM Identity Center, SAML 2.0, OpenID Connect, System for Cross-domain Identity Management [SCIM]).
- 2.1.2 Design application authentication and authorization solutions (for example, by using Amazon Cognito user pools, identity pools, OAuth 2.0, Amazon EKS Pod Identity).
- 2.1.3 Design least-privilege access controls such as cross-account access and temporary credentials (for example, by using IAM roles, IAM policies, permissions boundaries, external IDs, session policies, attribute-based access control [ABAC]).
- 2.1.4 Design data perimeter controls and external access validation solutions (for example, by using AWS Identity and Access Management Access Analyzer, VPC endpoint policies, AWS Verified Access).
- 2.1.5 Design workload identities for hybrid and multi-cloud environments (for example, by using IAM Roles Anywhere).

**Task 2.2: Design solutions to implement encryption and key management strategies.**
- 2.2.1 Implement encryption at rest by using customer managed keys and automatic key rotation (for example, by using AWS KMS).
- 2.2.2 Implement encryption in transit by using certificate management (for example, TLS 1.3, AWS Certificate Manager [ACM], AWS Private CA).
- 2.2.3 Implement dedicated hardware security modules to comply with regulations (for example, AWS CloudHSM).
- 2.2.4 Design post-quantum cryptography strategies (for example, by using AWS KMS with Module-Lattice Digital Signature Algorithm [ML-DSA], Module-Lattice-Based Key-Encapsulation Mechanism [ML-KEM]).

**Task 2.3: Design multi-account governance and compliance solutions.**
- 2.3.1 Design organizational structures that include features such as guardrails, landing zones, and automated account provisioning (for example, by using AWS Organizations, OUs, AWS Control Tower, AWS Control Tower Account Factory).
- 2.3.2 Implement centralized logging and configuration management solutions, including solutions for AI model invocations and responses (for example, by using AWS CloudTrail organization trails, AWS Config aggregation, AWS GuardDuty, Amazon Security Lake, AWS Security Hub, Amazon CloudWatch Logs).
- 2.3.3 Configure cross-account resource sharing (for example, AWS Resource Access Manager [AWS RAM], AWS Transit Gateway).
- 2.3.4 Design policy enforcement by using SCPs and RCPs.
- 2.3.5 Implement automated compliance monitoring (for example, by using AWS Config rules, AWS Security Hub CSPM).
- 2.3.6 Configure automated vulnerability scanning and patch management (for example, by using Amazon Inspector, AWS Systems Manager Patch Manager).

**Task 2.4: Design architectures to meet compliance requirements.**
- 2.4.1 Design architectures to meet data protection requirements (for example, by implementing encryption, access controls, audit logging).
- 2.4.2 Design solutions to meet regulatory requirements such as data sovereignty controls.
- 2.4.3 Implement audit trail management for regulated workloads, including for AI services.
- 2.4.4 Design data residency controls such as AWS Region-specific deployments and transfer restrictions.
- 2.4.5 Implement compliance evidence collection and reporting solutions (for example, by using AWS Artifact).
- 2.4.6 Implement risk assessment solutions for cloud architectures such as threat modeling and mitigation strategies.

**Task 2.5: Design security and responsible AI controls.**
- 2.5.1 Implement content filtering and compliance controls for generative AI services (for example, by using Amazon Bedrock Guardrails).
- 2.5.2 Implement access controls for generative and agentic AI applications (for example, by using Amazon Bedrock AgentCore Identity).
- 2.5.3 Design human oversight workflows that include approval mechanisms for AI operations (for example, by using AWS Step Functions).

### Domain 3: Cost-Optimized Architecture Design (15%)

**Task 3.1: Design architectures based on AWS pricing models.**
- 3.1.1 Select appropriate purchase options based on usage patterns, including commitment-based and capacity-based options (for example, provisioned capacity, Reserved Instances, AWS Savings Plans, Spot Instances, On-Demand Instances).
- 3.1.2 Design cost-optimized architectures to meet workload requirements (for example, by using Graviton-based instances, AWS Step Functions Standard Workflows or Express Workflows, AWS Lambda functions).
- 3.1.3 Implement rightsizing and scaling strategies based on performance metrics (for example, by using AWS Compute Optimizer, scheduled scaling, target tracking policies, AWS Fargate Spot).
- 3.1.4 Optimize costs for AI/ML workloads by selecting the appropriate service tier, implementing batching strategies, and designing caching patterns (for example, by using Amazon Bedrock, Amazon SageMaker AI).

**Task 3.2: Optimize data transfer and network costs.**
- 3.2.1 Design content delivery architectures, origin selection strategies, caching strategies, and failover patterns (for example, by using Amazon CloudFront, Amazon CloudFront Origin Shield).
- 3.2.2 Optimize data transfer costs by using strategies such as private connectivity, Regional traffic patterns, and inter-Availability Zone/inter-Region strategies (for example, by using VPC endpoints, NAT gateways, Availability Zone-aware architectures).
- 3.2.3 Configure cost-aware, multi-Region data replication (for example, by using Amazon S3 Cross-Region Replication, Amazon DynamoDB global tables).
- 3.2.4 Design cost-effective network architectures (for example, by using AWS Transit Gateway data processing charges, AWS PrivateLink pricing models).
- 3.2.5 Optimize data transfer costs for AI/ML workloads by using strategies such as cross-Region inference routing.

**Task 3.3: Design cost allocation and visibility solutions.**
- 3.3.1 Design tagging strategies for cost allocation (for example, by using tags for business units, projects, and environments).
- 3.3.2 Configure cost reporting and analytics solutions that use detailed billing data (for example, by using AWS Cost Explorer, AWS Cost and Usage Reports).
- 3.3.3 Implement policy-based tagging enforcement for cost allocation (for example, by using SCPs, AWS Config rules, tag policies).
- 3.3.4 Implement chargeback and showback capabilities for cost allocation (for example, by using cost categories, split cost allocation, token usage monitoring for Amazon Bedrock).
- 3.3.5 Configure cost monitoring and alerting solutions that include budget thresholds and anomaly detection (for example, by using AWS Budgets, AWS Cost Anomaly Detection).

**Task 3.4: Optimize storage and database costs.**
- 3.4.1 Implement intelligent storage tiering and lifecycle policies (for example, by using Amazon S3 Intelligent-Tiering, S3 Lifecycle policies, S3 Glacier storage classes, Amazon EFS lifecycle policies).
- 3.4.2 Optimize block storage costs by selecting appropriate volume types and provisioning appropriate input/output operations per second (IOPS) (for example, Amazon EBS gp3 volumes, EBS gp2 volumes, Provisioned IOPS).
- 3.4.3 Optimize database costs by selecting appropriate capacity modes and reserved capacity (for example, DynamoDB capacity modes, Amazon RDS reserved DB instances, Amazon Aurora serverless, Aurora I/O-Optimized, Database Savings Plans).
- 3.4.4 Implement backup and disaster recovery mechanisms that use cost-optimized retention policies (for example, by using AWS Backup, Amazon Data Lifecycle Manager).
- 3.4.5 Design cost-effective observability solutions that include features such as log filtering, metric aggregation, and retention optimization.

### Domain 4: Resilience, Migration, and Business Continuity (15%)

**Task 4.1: Design migration strategies by using AWS frameworks.**
- 4.1.1 Design discovery and portfolio assessment solutions to map dependencies and plan migration waves.
- 4.1.2 Implement rehosting strategies (for example, by using AWS Transform MGN [previously known as AWS Application Migration Service], AWS Transform).
- 4.1.3 Design database and data migration strategies (for example, by using AWS Database Migration Service, AWS DataSync).
- 4.1.4 Design replatforming strategies that use managed services to reduce operational overhead (for example, Amazon RDS, Amazon Aurora, Amazon ECS, AWS Lambda).
- 4.1.5 Implement refactor strategies such as microservices decomposition, serverless adoption, and incremental modernization patterns (for example, strangler fig pattern).
- 4.1.6 Modernize legacy workloads, including mainframes, applications, and databases.

**Task 4.2: Design disaster recovery architectures.**
- 4.2.1 Design disaster recovery solutions to meet business requirements (for example, RTO, RPO, costs).
- 4.2.2 Configure continuous replication to recover quickly from incidents (for example, by using AWS Elastic Disaster Recovery).
- 4.2.3 Establish disaster recovery assessment and recovery procedures (for example, by using AWS Resilience Hub, AWS Systems Manager runbooks).
- 4.2.4 Implement multi-Region disaster recovery solutions that include features such as data replication and failover (for example, by using Amazon Route 53 health checks, AWS Global Accelerator, Amazon Application Recovery Controller).
- 4.2.5 Establish disaster recovery testing and validation procedures (for example, by using AWS Resilience Hub).
- 4.2.6 Implement multi-cluster container strategies to provide high availability and disaster recovery (for example, by using Amazon EKS, Amazon ECS).

**Task 4.3: Design solutions to meet business continuity and resiliency requirements.**
- 4.3.1 Configure centralized backup governance and cross-account backup policies (for example, by using AWS Backup).
- 4.3.2 Design failover tests and measure recovery times (for example, by using AWS Fault Injection Service, Amazon Route 53 health checks).
- 4.3.3 Design technically resilient architectures that have features such as redundancy, fault tolerance, and self-healing capabilities.
- 4.3.4 Protect data against ransomware and accidental deletion (for example, by using Amazon S3 Object Lock, Amazon EBS snapshot lock, AWS Backup Vault Lock).
- 4.3.5 Implement chaos engineering with controlled failure scenarios (for example, by using AWS Fault Injection Service experiment templates, steady-state hypotheses).

### Domain 5: Operational Excellence and Automation (20%)

**Task 5.1: Design infrastructure as code.**
- 5.1.1 Implement infrastructure as code by using declarative and imperative approaches (for example, AWS CloudFormation, AWS CDK).
- 5.1.2 Design policy as code to perform proactive validation, enforcement, and drift remediation (for example, by using AWS CloudFormation Hooks, AWS CDK aspects, AWS Config rules, SCPs).
- 5.1.3 Manage secrets in infrastructure code (for example, by using AWS Secrets Manager, AWS Systems Manager Parameter Store).
- 5.1.4 Design multi-account and multi-Region infrastructure deployments (for example, by using CloudFormation StackSets).

**Task 5.2: Design CI/CD and DevSecOps pipelines.**
- 5.2.1 Design CI/CD solutions to orchestrate automated build and deployment pipelines (for example, by using AWS CodePipeline, AWS CodeBuild, AWS CodeDeploy, AWS CodeCommit).
- 5.2.2 Implement security scanning in pipelines to assess vulnerabilities and sign artifacts (for example, by using Amazon Inspector, Amazon ECR image scanning).
- 5.2.3 Configure multi-account and multi-Region deployment pipelines that include features such as role delegation and artifact promotion (for example, by using CodePipeline cross-account deployments).
- 5.2.4 Evaluate AI/ML applications and validate outputs (for example, by using Amazon Bedrock Evaluations).
- 5.2.5 Implement deployment strategies that provide rollback capabilities (for example, blue/green, canary, rolling deployments).

**Task 5.3: Design observability and monitoring solutions.**
- 5.3.1 Implement observability by collecting metrics, logs, and distributed tracing by using standardized instrumentation (for example, by using Amazon CloudWatch, AWS X-Ray, AWS Distro for OpenTelemetry).
- 5.3.2 Implement monitoring for containerized applications (for example, by using Amazon ECS, Amazon EKS with Container Insights).
- 5.3.3 Implement multi-account log aggregation with cross-account subscriptions and centralized archives (for example, by using Amazon CloudWatch Logs subscriptions, Amazon S3 archival storage tiers).
- 5.3.4 Configure alerting solutions (for example, by using CloudWatch alarms, Amazon SNS, AWS Systems Manager).
- 5.3.5 Monitor metrics for AI/ML workloads, including model performance, AI agent performance, inference latency, and model drift.
- 5.3.6 Design monitoring solutions for the user experience by using strategies such as synthetic transactions and real user monitoring (for example, by using Amazon CloudWatch Synthetics, Amazon CloudWatch RUM).
- 5.3.7 Design service-level objectives (SLOs) that have measurable indicators and alerts (for example, by using CloudWatch, CloudWatch Application Signals).

**Task 5.4: Design operational automation and resilient systems.**
- 5.4.1 Implement health monitoring, capacity planning, and operational responses (for example, by using CloudWatch alarms, Amazon EventBridge, AWS Systems Manager, Service Quotas).
- 5.4.2 Configure controlled remediation solutions that have safety constraints (for example, circuit breakers, rate limits, bulkhead patterns, retry patterns with exponential backoff).
- 5.4.3 Configure auto scaling policies that are based on metrics and scheduled scaling policies (for example, target tracking scaling, predictive scaling for Auto Scaling groups).
- 5.4.4 Design automated failure recovery solutions that use health checks and replacement strategies (for example, by using Auto Scaling health checks, Amazon ECS task replacement, AWS Lambda retry policies).
- 5.4.5 Configure automated runbooks and incident response procedures for operational tasks such as patching, remediation, and scaling.

### Índices rápidos [análisis propio sobre texto oficial]

- **Skills con IA/ML (14):** 1.2.1, 1.2.2, 1.2.3, 1.2.4, 2.3.2, 2.4.3, 2.5.1, 2.5.2, 2.5.3, 3.1.4, 3.2.5, 3.3.4, 5.2.4, 5.3.5. El examen evalúa integrar, operar, asegurar y costear IA; no entrenar modelos.
- **Skills nuevas respecto de SAP-C02 (37, según "Additions of content"):** 1.1.3, 1.1.4, 1.1.7, 1.1.8, 1.1.10, 1.1.12, 1.1.13 · 1.2.1–1.2.4 · 1.3.5 · 1.4.4 · 1.5.1, 1.5.2, 1.5.7 · 2.1.2, 2.1.5 · 2.2.4 · 2.4.4, 2.4.5, 2.4.6 · 2.5.1–2.5.3 · 3.1.4 · 3.2.5 · 3.4.5 · 4.2.6 · 5.2.2, 5.2.3, 5.2.4 · 5.3.2, 5.3.5, 5.3.6 · 5.4.2, 5.4.5.

## Servicios in-scope (textual) [oficial]

"This list is non-exhaustive and is subject to change." 105 entradas en 14 categorías.

- **Analytics:** Amazon AppFlow · Amazon Athena · Amazon EMR · Amazon Kinesis Data Streams · Amazon Managed Streaming for Apache Kafka (Amazon MSK) · Amazon OpenSearch Service · Amazon QuickSight · Amazon Redshift · AWS Clean Rooms · AWS Glue · AWS Lake Formation
- **Application Integration:** Amazon EventBridge · Amazon MQ · Amazon SNS · Amazon SQS · AWS Step Functions
- **Cloud Financial Management:** AWS Budgets · AWS Cost and Usage Report · AWS Cost Categories · AWS Cost Explorer · Reserved Instances · Savings Plans
- **Compute:** Amazon EC2 · AWS Application Auto Scaling · AWS Elastic Beanstalk · AWS Fargate · AWS Lambda · AWS Local Zones · AWS Outposts
- **Containers:** Amazon ECR · Amazon ECS · Amazon EKS
- **Database:** Amazon Aurora · Amazon DocumentDB · Amazon DynamoDB · Amazon ElastiCache · Amazon Keyspaces · Amazon MemoryDB · Amazon Neptune · Amazon RDS · Amazon Timestream
- **Developer Tools:** AWS CDK · AWS CloudFormation · AWS CodeBuild · AWS CodeCommit · AWS CodeDeploy · AWS CodePipeline · AWS Distro for OpenTelemetry · AWS X-Ray
- **Machine Learning and Artificial Intelligence:** Amazon Bedrock · Amazon SageMaker AI
- **Management and Governance:** Amazon CloudWatch · AWS CloudTrail · AWS Compute Optimizer · AWS Config · AWS Control Tower · AWS Organizations · AWS Resilience Hub · AWS Resource Access Manager (AWS RAM) · Service Quotas · AWS Systems Manager
- **Migration and Transfer:** AWS Transform MGN (previously known as AWS Application Migration Service) · AWS Data Transfer Terminal · AWS DMS · AWS DataSync · AWS SCT · AWS Storage Gateway · AWS Transfer Family · AWS Transform
- **Networking and Content Delivery:** Amazon API Gateway · Amazon CloudFront · Amazon Route 53 · Amazon VPC · Amazon VPC Lattice · AWS Cloud WAN · AWS Direct Connect · AWS Global Accelerator · AWS Network Firewall · AWS PrivateLink · AWS Transit Gateway · AWS VPN · Elastic Load Balancing (ELB)
- **Security, Identity, and Compliance:** Amazon Cognito · Amazon GuardDuty · Amazon Inspector · Amazon Security Lake · Amazon Verified Permissions · AWS Certificate Manager (ACM) · AWS CloudHSM · AWS Directory Service · IAM · AWS KMS · AWS Secrets Manager · AWS Security Hub · AWS Shield · AWS Verified Access · AWS WAF
- **Storage:** Amazon Data Lifecycle Manager · Amazon EBS · Amazon EFS · Amazon FSx · Amazon S3 · AWS Backup · AWS Elastic Disaster Recovery
- **Testing and Resilience:** AWS Fault Injection Service

## Servicios out-of-scope (textual) [oficial]

"This list is non-exhaustive and is subject to change." 14 entradas en 9 categorías.

- **Blockchain:** Amazon Managed Blockchain (AMB)
- **Compute:** Amazon Lightsail
- **Databases:** Amazon RDS Custom for Oracle
- **Frontend Web and Mobile Services:** AWS Device Farm
- **Game Tech:** Amazon GameLift
- **Machine Learning (ML) and Artificial Intelligence (AI):** Amazon Comprehend Medical · Amazon Transcribe Medical · AWS DeepComposer · AWS DeepRacer
- **Media:** Amazon Interactive Video Service (Amazon IVS) · AWS Elemental MediaConvert · AWS Elemental MediaLive
- **Quantum Technologies:** Amazon Braket
- **Satellite:** AWS Ground Station

## Alcance implícito y zonas grises [análisis propio]

La guía aclara: "SAP-C03 lists parent service names with sub-features implicitly included".

- **In-scope de facto** (nombrados en un skill, no en la lista):
  - Sin servicio padre en la lista: AWS Artifact (2.4.5), AWS Private CA (2.2.2), Amazon Application Recovery Controller (4.2.4).
  - Bajo IAM: AWS IAM Identity Center (2.1.1), IAM Roles Anywhere (2.1.5).
  - Bajo Amazon Bedrock: AgentCore, AgentCore Identity, Knowledge Bases, Guardrails, Evaluations.
  - Bajo su padre: Security Hub CSPM, EKS Anywhere, ECS Anywhere, Redshift Spectrum, Glue Data Catalog, CloudFront Functions, Lambda@Edge, CloudFront Origin Shield, CloudWatch Synthetics, CloudWatch RUM, CloudWatch Application Signals, Container Insights, CloudFormation StackSets, CloudFormation Hooks, CDK aspects, AWS Load Balancer Controller, EBS snapshot lock, S3 Object Lock, Backup Vault Lock, SCPs, RCPs, tag policies, Database Savings Plans.
- **Ambiguos** (estaban in-scope en C02; en C03 no figuran en ninguna lista ni skill): Amazon Data Firehose, Amazon Managed Service for Apache Flink, AWS AppSync, Amazon EKS Distro, Amazon Managed Grafana, Amazon Managed Service for Prometheus, AWS Trusted Advisor, AWS Well-Architected Tool, AWS CLI, AWS Management Console, AWS Application Discovery Service, AWS Migration Hub, AWS Snow Family, AWS Audit Manager, Amazon Detective, AWS Firewall Manager, Amazon Macie. Pueden ser contexto o distractores; no apoyar en ellos una recomendación sin verificar (varios están en Maintenance: ver `ciclo-de-vida-servicios.md`).

## Cambios clave vs SAP-C02 [oficial salvo marca]

| Aspecto | Entra en SAP-C03 | Sale (ya no figura en SAP-C03) |
|---|---|---|
| Estructura | 5 dominios por tema/pilar; 21 tareas (5+5+4+3+4); "Skill X.Y.Z" con ejemplos de servicios; sección de comparación con C02 | 4 dominios por situación (26/29/25/20%); 20 tareas; "Knowledge of" + "Skills in"; secciones "Technologies and Concepts" y "Mentions of AWS Services" |
| Temas | GenAI y agentes (Task 1.2, 2.5); post-quantum crypto (ML-DSA, ML-KEM en KMS); resilience engineering (FIS, Resilience Hub, ARC, runbooks de SSM); cloud-native (VPC Lattice, ECS Service Connect, durable execution, multi-tenant, WebSocket); lakehouse (Iceberg, Clean Rooms); DevSecOps y observabilidad (Synthetics, RUM, SLOs, Application Signals); IPv6/dual-stack; FinOps de IA | Contenido borrado: "Application upgrade path" y "Delegating to AWS" (C02 Domain 2, Task 1); "Migration-tool security" (C02 Domain 4, Task 2). AWS aclara: "might still be implicit in other C03 skills" |
| Servicios in-scope | Amazon Bedrock, Amazon Data Lifecycle Manager, Amazon MemoryDB, Amazon Security Lake, Amazon Verified Permissions, Amazon VPC Lattice, AWS Application Auto Scaling, AWS CDK, AWS Clean Rooms, AWS Cloud WAN, AWS CodeCommit, AWS Cost Categories, AWS Data Transfer Terminal, AWS Distro for OpenTelemetry, AWS Fault Injection Service, AWS Local Zones, AWS Resilience Hub, AWS Transform, AWS Verified Access, Reserved Instances | Categorías completas: AWS IoT (Core, Device Defender, Device Management, Events, Greengrass, SiteWise, Things Graph, 1-Click); End User Computing (AppStream 2.0, WorkSpaces); Media Services (Elastic Transcoder, Kinesis Video Streams). Individuales: Amazon CodeGuru, Amazon Lightsail, Amazon Managed Blockchain, Amazon Pinpoint, Amazon SES, AWS Amplify, AWS App Runner, AWS Batch, AWS CodeArtifact, AWS Data Exchange, AWS Device Farm, AWS Health Dashboard, AWS License Manager, AWS Proton, AWS Service Catalog, AWS Wavelength |
| IA/ML individuales | Amazon Bedrock y Amazon SageMaker AI como entradas padre | Comprehend, Fraud Detector, Kendra, Lex, Personalize, Polly, Rekognition, Textract, Transcribe, Translate como entradas propias |
| Out-of-scope (servicios) | Nuevos: Amazon Braket, Amazon Comprehend Medical, Amazon IVS, Amazon Lightsail, Amazon RDS Custom for Oracle, Amazon Transcribe Medical, AWS DeepComposer, AWS DeepRacer, AWS Elemental MediaConvert, AWS Elemental MediaLive, AWS Ground Station | — (Amazon GameLift ya estaba out-of-scope en C02) |
| Out-of-scope (candidato) | AI/ML model training, fine-tuning, and data science workflows; Security incident forensics and detailed threat investigation; Application code development and debugging | Frontend development for mobile apps; 12-factor app methodology |
| Responsible AI | Task 2.5 puntúa | Era "Emerging Topics" (pretest sin puntaje) al final de la guía C02 |
| Renombres | AWS Transform MGN (previously known as AWS Application Migration Service) | — |
| Sin cambios | 75 preguntas (65 + 10), 180 min, 750, 300 USD, mismos tipos de pregunta | — |

### De dónde viene cada tarea de C03 (recategorización oficial, resumida)

| C03 | Contenido consolidado desde tareas de C02 |
|---|---|
| 1.1 | 1.4 cross-account/cross-Region event routing · 2.4 stateless apps, auto scaling · 3.3 edge · 4.4 event-driven, container orchestration |
| 1.3 | 4.2 hybrid data sync · 4.4 legacy integration patterns |
| 1.4 | 1.1 VPC, subnets, IP management · 1.2 network security |
| 1.5 | 2.4 database scaling for HA |
| 2.1 | 1.2 federation, least privilege, data perimeter |
| 2.2 | 1.2 dedicated HSMs |
| 2.3 | 1.4 org structures/landing zones, centralized logging, SCPs and RCPs · 3.2 automated compliance monitoring |
| 2.4 | 3.2 regulatory requirements (data sovereignty), audit trail |
| 3.1 | 2.5 rightsizing and scaling · 2.6 cost-optimized architectures (Graviton, Step Functions, Lambda) |
| 3.2 | 2.6 data transfer cost, cost-aware multi-Region replication, network cost (TGW, PrivateLink) · 3.3 content delivery and caching |
| 3.3 | 1.5 tagging enforcement · 3.5 chargeback/showback, budgets and anomaly detection |
| 3.4 | 1.3 backup/DR with cost-optimized retention · 2.6 database cost, storage tiering · 3.5 block storage cost |
| 4.1 | 4.2 rehosting · 4.4 refactor, legacy modernization (mainframes, apps, DBs) |
| 4.2 | 2.2 multi-Region DR, DR testing · 3.1 DR assessment and procedures |
| 4.3 | 1.4 centralized backup governance · 3.1 failover tests (FIS, Route 53), chaos engineering · 3.2 ransomware/accidental deletion |
| 5.1 | 1.4 multi-account/multi-Region deployments · 2.1 IaC · 3.2 policy as code, secrets in IaC |
| 5.2 | 2.1 CI/CD pipelines |
| 5.3 | 1.4 multi-account log aggregation · 3.1 metrics/logs/tracing · 3.3 SLOs |
| 5.4 | 2.4 auto scaling policies · 3.1 health monitoring, capacity planning |

## Inconsistencias entre fuentes oficiales (manda la guía)

- Nombre del Domain 1: el blog del 01-sep-2026 dice "Cloud-native architecture design and implementation"; la guía dice "Architecture Design and Implementation Built for the Cloud".
- ARC: el blog dice "AWS Application Recovery Controller"; la guía (4.2.4) dice "Amazon Application Recovery Controller".
- La guía anuncia una lista de "technologies and concepts" que no existe en SAP-C03.

## Nombres de la guía frente a nombres vigentes

La guía usa algunos nombres que AWS cambió. En los entregables, usar el nombre vigente y, si ayuda, el de la guía entre paréntesis. Detalle y fuentes en `fuentes-autoritativas.md` y `ciclo-de-vida-servicios.md`.

| En la guía SAP-C03 | Nombre vigente o estado | Fuente |
|---|---|---|
| AWS Application Migration Service | AWS Transform MGN (desde junio de 2026) | research/02 §0 [oficial] |
| AWS Security Hub | Security Hub CSPM (el anterior) y un AWS Security Hub unificado nuevo (GA diciembre de 2025) | research/02 §0 [oficial] |
| Route 53 Resolver | Route 53 VPC Resolver | https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver.html |
| Cost and Usage Reports | El CUR anterior es *legacy*; lo vigente es AWS Data Exports (CUR 2.0 y FOCUS) | https://docs.aws.amazon.com/cur/latest/userguide/what-is-data-exports.html |
| Amazon Timestream | Timestream for LiveAnalytics está cerrado a clientes nuevos; ver `ciclo-de-vida-servicios.md` | research/02 §4 [oficial] |
| AWS SCT | DMS Schema Conversion lo reemplaza en la consola de DMS | https://docs.aws.amazon.com/dms/latest/userguide/CHAP_SchemaConversion.html |
| RCPs | La comparación oficial C02→C03 las ubica ya en la Task 1.4 de SAP-C02; no son un tema nuevo de C03 | research/01 [oficial] |

## Material de preparación

- Oficial: Exam Prep Plan SAP-C03 en Skill Builder: https://skillbuilder.aws/category/exam-prep/solutions-architect-professional-SAP-C03 (contenido detallado [no verificado]: la página no se pudo leer).
- Terceros con errores frecuentes (p. ej., puntaje 720, que es el de los Associate).
- La guía oficial manda.

## Fuentes [oficial]

- Guía (HTML): https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.html
- Guía (Markdown): https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.md
- Guía (PDF): https://docs.aws.amazon.com/pdfs/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.pdf
- Dominios 1–5: https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain1.html (idem `-domain2` … `-domain5`)
- In-scope / out-of-scope: https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/sap-03-in-scope-services.html
- Comparación C02 vs C03: https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/sap-03-comparison.html
- Página de la certificación: https://aws.amazon.com/certification/certified-solutions-architect-professional/
- Blog 01-sep-2026: https://aws.amazon.com/blogs/training-and-certification/september-2026-new-offerings/
- Blog 27-oct-2026: https://aws.amazon.com/blogs/training-and-certification/register-now-updated-developer-associate-and-solutions-architect-professional-exams/
- Guía SAP-C02 (referencia histórica): https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-02/solutions-architect-professional-02.html
