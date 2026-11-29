# Examen AWS Certified Solutions Architect – Professional (SAP-C03): base de conocimiento

- **Fecha de la investigación:** 2026-11-26.
- **Alcance:** guía oficial completa del examen SAP-C03, diferencias con SAP-C02, material oficial de preparación, material de terceros y blogs oficiales.
- **Marcas usadas en este documento:**
  - **[oficial]**: dato leído directamente en una página de AWS (docs.aws.amazon.com, aws.amazon.com, blog oficial de AWS Training and Certification).
  - **[terceros]**: dato de un proveedor externo (Tutorials Dojo, Udemy, CBT Nuggets, etc.).
  - **[no verificado]**: dato que no se pudo confirmar en fuente oficial, o que sólo aparece en un índice de búsqueda.
  - **[análisis propio]**: comparación hecha en esta investigación a partir de las guías oficiales; no es un texto de AWS.
- **Idioma:** la narrativa está en español; las citas de la guía se dejan en inglés, textuales.
- **Método:** las páginas oficiales se descargaron en HTML y en PDF y se extrajo el texto de forma programática, así que las citas textuales no son paráfrasis. El HTML y el PDF de la guía SAP-C03 coinciden.

---

## 1. Resumen ejecutivo

1. **SAP-C03 está vigente desde el 17-nov-2026.** El último día para rendir SAP-C02 fue el 16-nov-2026. La inscripción para SAP-C03 abrió el 27-oct-2026, junto con la guía completa y el Exam Prep Plan en Skill Builder. **[oficial]**
2. **Formato sin cambios respecto de SAP-C02:** 75 preguntas (65 puntuadas y 10 sin puntuar), 180 minutos, 300 USD, puntaje escalado de 100 a 1.000, aprobación con **750**, modelo compensatorio y sólo dos tipos de pregunta: *multiple choice* y *multiple response*. **[oficial]**
3. **Dominios y pesos oficiales de SAP-C03** **[oficial]**:

   | # | Dominio (nombre oficial en la guía) | Peso |
   |---|---|---|
   | 1 | Architecture Design and Implementation Built for the Cloud | **25%** |
   | 2 | Security, Compliance, and Governance | **25%** |
   | 3 | Cost-Optimized Architecture Design | **15%** |
   | 4 | Resilience, Migration, and Business Continuity | **15%** |
   | 5 | Operational Excellence and Automation | **20%** |

4. **La estructura cambia por completo.** SAP-C02 tenía 4 dominios organizados por *situación* (complejidad organizacional, soluciones nuevas, mejora continua, migración). SAP-C03 tiene 5 dominios organizados por *pilar o tema* (arquitectura cloud con IA, seguridad y gobierno, costos, resiliencia y migración, operación y automatización). **[oficial]**
5. **El formato de la guía también cambia.** SAP-C02 usaba listas de "Knowledge of:" y "Skills in:" por tarea. SAP-C03 **ya no usa ese formato**: cada tarea (21 en total) tiene habilidades numeradas "Skill X.Y.Z" (**115 skills** en total), casi siempre con ejemplos de servicios. **[oficial]**, conteo **[análisis propio]**.
6. **Lo nuevo:** IA generativa y agentes (Amazon Bedrock, Bedrock AgentCore, Knowledge Bases, RAG, Guardrails, AgentCore Identity, Bedrock Evaluations, SageMaker AI endpoints), controles de IA responsable con supervisión humana, criptografía post-cuántica (ML-DSA y ML-KEM en AWS KMS), ingeniería de resiliencia (Fault Injection Service, Resilience Hub, Application Recovery Controller), patrones cloud-native (VPC Lattice, ECS Service Connect, ejecución durable, multi-tenant, WebSocket), lakehouse (Apache Iceberg, Clean Rooms), DevSecOps y observabilidad (Synthetics, RUM, SLOs, Application Signals), IPv6/dual-stack y FinOps de IA. **[oficial]**
7. **Lo que sale:** las tareas "Application upgrade path", "Delegating to AWS" y "Migration-tool security"; categorías completas de servicios (IoT, End User Computing, Media); y servicios individuales como Amazon SES, AWS Amplify, AWS Batch, AWS App Runner, AWS Service Catalog, AWS Proton y AWS Wavelength. **[oficial]**
8. **Material de terceros:** sus datos tienen errores frecuentes. Varios repiten un puntaje de aprobación de **720**, que es el de los exámenes Associate, no el de SAP-C03 (750). El artículo "What's New" de Tutorials Dojo habla de un examen "beta" de 75 USD, cuando el examen salió directo en GA a 300 USD. **[análisis propio]**

---

## 2. Datos del examen [oficial]

### 2.1 Ficha técnica

| Dato | Valor | Fuente |
|---|---|---|
| Código | SAP-C03 | Guía oficial |
| Categoría | Professional | Página de la certificación |
| Duración | 180 minutos | Página de la certificación; blog del 01-sep-2026 |
| Número de preguntas | 75 en total: 65 puntuadas y 10 sin puntuar ("unscored"), no identificadas | Guía oficial (65 + 10); página de la certificación (75) |
| Tipos de pregunta | Multiple choice (1 correcta y 3 distractores) y multiple response (2 o más correctas entre 5 o más opciones) | Guía oficial |
| Puntaje | Escalado de 100 a 1.000; mínimo para aprobar **750**; resultado de aprobado o reprobado | Guía oficial |
| Modelo de puntuación | Compensatorio: no hay que aprobar cada sección, sólo el total | Guía oficial |
| Penalización por adivinar | No hay; las preguntas sin responder cuentan como incorrectas | Guía oficial |
| Costo | 300 USD (hay costos adicionales según moneda o impuestos; ver "Exam pricing") | Página de la certificación; blog del 01-sep-2026 |
| Modalidad | Centro de pruebas Pearson VUE o examen en línea supervisado | Página de la certificación |
| Idiomas | English, Japanese, Korean, Portuguese (Brazil), Simplified Chinese, Spanish (Latin America) | Página de la certificación |
| Vigencia de la certificación | 3 años; se renueva aprobando la versión vigente del examen | Página de la certificación |
| Descuento | 50% en el siguiente examen tras obtener una certificación AWS | Página de la certificación |
| Experiencia recomendada | 2 o más años usando AWS para diseñar e implementar soluciones cloud | Guía oficial |
| Fechas | Inscripción: 27-oct-2026; último día de SAP-C02: 16-nov-2026; GA de SAP-C03: 17-nov-2026 | Blogs oficiales del 01-sep-2026 y del 27-oct-2026 |
| Nombres cortos de servicios | El examen usa nombres cortos de algunos servicios; la lista está en el botón Help del examen | Página de la certificación |

Fuentes:
- Guía: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.html>
- PDF de la guía: <https://docs.aws.amazon.com/pdfs/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.pdf>
- Página de la certificación: <https://aws.amazon.com/certification/certified-solutions-architect-professional/>
- Blog del 01-sep-2026: <https://aws.amazon.com/blogs/training-and-certification/september-2026-new-offerings/>
- Blog del 27-oct-2026: <https://aws.amazon.com/blogs/training-and-certification/register-now-updated-developer-associate-and-solutions-architect-professional-exams/>

> **Nota sobre la duración y el precio:** la guía en docs.aws.amazon.com no informa ni la duración ni el precio. Esos dos datos salen de la página de la certificación y del blog oficial del 01-sep-2026, y las dos fuentes coinciden.

### 2.2 Textos de la guía (textuales)

**Introduction:**

> The AWS Certified Solutions Architect - Professional (SAP-C03) exam is intended for individuals who perform a solutions architect role. The exam validates a candidate's advanced technical skills and experience designing optimized AWS solutions that are based on the AWS Well-Architected Framework.
>
> The exam also validates a candidate's ability to complete the following tasks:
> - Design architectures built for the cloud with AI/ML integration.
> - Design security, compliance, and governance architectures.
> - Design cost-optimized architectures.
> - Design for resilience, migration, and business continuity.
> - Design for operational excellence and automation.

**Target candidate description:**

> The target candidate should have 2 or more years of experience using AWS services to design and implement cloud solutions. This candidate should have the ability to evaluate cloud application requirements and make architectural recommendations for deploying applications on AWS. This candidate should also be able to provide expert guidance about architectural design that extends across multiple applications and projects within a complex organization. These architectural designs include architectures built for the cloud, serverless architectures, and AI-integrated architectures in multi-account environments.

**Job tasks and knowledge that are out of scope for the target candidate:**

> The following list contains job tasks that the target candidate is not expected to be able to perform. The list also contains knowledge that the target candidate is not expected to have. This list is non-exhaustive. The following tasks and knowledge are out of scope for the exam:
> - In-depth knowledge of operating systems
> - AI/ML model training, fine-tuning, and data science workflows
> - Security incident forensics and detailed threat investigation
> - Application code development and debugging

**Response types:**

> The exam includes the following question types:
> - **Multiple choice:** Has one correct response and three incorrect responses (distractors).
> - **Multiple response:** Has two or more correct responses out of five or more response options. You must select all the correct responses to receive credit for the question.
>
> Unanswered questions are scored as incorrect. There is no penalty for guessing. The exam includes 65 questions that affect your score.

**Unscored content:**

> The exam includes 10 unscored questions that do not affect your score. AWS collects information about performance on these unscored questions to evaluate these questions for future use as scored questions. These unscored questions are not identified on the exam.

**Exam results:**

> The AWS Certified Solutions Architect - Professional (SAP-C03) exam has a pass or fail designation. The exam is scored against a minimum standard established by AWS professionals who follow certification industry best practices and guidelines.
>
> Your results for the exam are reported as a scaled score of 100–1,000. The minimum passing score is 750. Your score shows how you performed on the exam as a whole and whether you passed. Scaled scoring models help equate scores across multiple exam forms that might have slightly different difficulty levels.
>
> Your score report could contain a table of classifications of your performance at each section level. The exam uses a compensatory scoring model, which means that you do not need to achieve a passing score in each section. You need to pass only the overall exam.
>
> Each section of the exam has a specific weighting, so some sections have more questions than other sections have. The table of classifications contains general information that highlights your strengths and weaknesses. Use caution when you interpret section-level feedback.

**Content outline:**

> This exam guide includes weightings, content domains, and tasks for the exam. This guide does not provide a comprehensive list of the content on the exam. However, additional context for each task statement is available to help you prepare for the exam.

### 2.3 Observaciones sobre la guía [análisis propio]

- **No hay "Knowledge of" ni "Skills in".** El pedido original buscaba esas listas, pero la guía SAP-C03 no las tiene. Cada *task* tiene una lista de **"Skill X.Y.Z"** que reúne en una sola frase la habilidad y los servicios de ejemplo. La sección 3 las transcribe todas, textuales.
- **La lista de "technologies and concepts" que la guía anuncia no existe.** La guía dice: *"This exam guide also includes a list of technologies and concepts that might appear on the exam..."*. Sin embargo, ni el HTML ni el PDF de SAP-C03 tienen esa sección: el índice sólo trae los dominios, *In-Scope and Out-of-Scope Services and Features*, *Comparison of SAP-C02 and SAP-C03* y *Survey*. En SAP-C02 esa sección sí existía (ver 5.6).
- **Tampoco hay sección "Mentions of AWS Services on the Exam"**, que SAP-C02 sí tenía. La regla de los nombres cortos sigue vigente según la página de la certificación.
- **La frase "additional context for each task statement is available" no apunta a nada en la guía.** Se refiere, presumiblemente, a los cursos *Domain Review* de Skill Builder **[no verificado]**.
- **Conteo:** 5 dominios, 21 tareas y 115 skills. Por dominio: D1 34 skills, D2 24, D3 19, D4 17 y D5 21.

---

## 3. Dominios, tareas y skills completos de SAP-C03 [oficial]

Transcripción textual de la guía oficial: cada dominio con sus tareas y, bajo cada tarea, sus skills numerados.

### Content Domain 1: Architecture Design and Implementation Built for the Cloud (25% of scored content)

Fuente: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain1.html>

#### Task 1.1: Design architectures built for the cloud.

- Skill 1.1.1: Design event-driven architectures that use appropriate messaging patterns such as idempotency, ordering, and delivery guarantees (for example, by using Amazon EventBridge, Amazon SQS FIFO queues and standard queues, Amazon SNS, Amazon Kinesis with partition keys).
- Skill 1.1.2: Design stateless applications that use externalized state management (for example, by using Amazon DynamoDB, Amazon S3, Amazon ElastiCache).
- Skill 1.1.3: Design serverless data processing and analysis pipelines (for example, by using Amazon Kinesis Data Streams, AWS Glue, Amazon Athena, AWS Lambda).
- Skill 1.1.4: Design multi-step workflows that have durable execution patterns (for example, by using AWS Step Functions, durable Lambda functions).
- Skill 1.1.5: Implement cross-account and cross-Region event routing patterns that use event buses and event forwarding.
- Skill 1.1.6: Design container orchestration for microservices by using managed services (for example, Amazon EKS, Amazon ECS, AWS Fargate).
- Skill 1.1.7: Design service mesh architectures that facilitate microservice communication and observability (for example, by using Amazon VPC Lattice, Amazon ECS Service Connect).
- Skill 1.1.8: Manage container images by configuring security scans and lifecycle policies (for example, by using Amazon ECR).
- Skill 1.1.9: Design auto scaling patterns for serverless and containerized workloads (for example, by using Lambda concurrency, Horizontal Pod Autoscaler, Cluster Autoscaler, Amazon ECS service auto scaling, AWS Application Auto Scaling).
- Skill 1.1.10: Design ingress patterns and optimize resources for specific usage patterns (for example, Application Load Balancer, Network Load Balancer, AWS Load Balancer Controller, Amazon API Gateway).
- Skill 1.1.11: Design edge architectures to meet latency requirements (for example, by using Amazon CloudFront Functions, Lambda@Edge).
- Skill 1.1.12: Design architectures that support real-time data processing by using WebSocket and publish-subscribe patterns (for example, by using API Gateway WebSocket APIs).
- Skill 1.1.13: Design multi-tenant architectures that use tenant isolation patterns (for example, siloed or pooled resources, Amazon Cognito tenant context, row-level security, tenant-specific encryption).

#### Task 1.2: Integrate AI and ML services into architectures.

- Skill 1.2.1: Design generative AI integrations for applications, including for multi-account deployment patterns (for example, by using Amazon Bedrock).
- Skill 1.2.2: Design AI agent architectures that integrate with tools (for example, by using Amazon Bedrock AgentCore, Amazon Bedrock Knowledge Bases).
- Skill 1.2.3: Design ML inference architectures (for example, Amazon SageMaker AI endpoints).
- Skill 1.2.4: Design RAG architectures, including ingestion and retrieval strategies (for example, Amazon Bedrock knowledge bases that use vector stores).

#### Task 1.3: Design hybrid cloud integration patterns.

- Skill 1.3.1: Design hybrid connectivity that provides redundancy and failover capabilities (for example, by using AWS Direct Connect, AWS VPN, AWS Transit Gateway).
- Skill 1.3.2: Design data synchronization strategies for hybrid workloads (for example, by using AWS DataSync, AWS Storage Gateway, AWS Transfer Family).
- Skill 1.3.3: Design integration patterns to modernize legacy systems by using data transformations (for example, by using API Gateway, Lambda, Amazon MQ).
- Skill 1.3.4: Design DNS solutions for hybrid environments (for example, by using Amazon Route 53 Resolver endpoints, Route 53 private hosted zones, split-horizon DNS, conditional forwarding).
- Skill 1.3.5: Design hybrid compute patterns (for example, by using Amazon EKS Anywhere, Amazon ECS Anywhere, AWS Outposts, AWS Local Zones).

#### Task 1.4: Design network architectures.

- Skill 1.4.1: Design multi-VPC architectures that provide hybrid and multi-account connectivity (for example, VPC peering, AWS PrivateLink).
- Skill 1.4.2: Design VPC architectures by using subnet strategies, IP address management, and network segmentation (for example, by using Amazon VPC IP Address Manager [IPAM], public and private subnets).
- Skill 1.4.3: Design network security architectures that include traffic inspection, traffic filtering, and application layer protection (for example, by using AWS Network Firewall, AWS WAF, Gateway Load Balancers, security groups, network ACLs, VPC Flow Logs).
- Skill 1.4.4: Design IPv6 adoption and dual-stack migration strategies.
- Skill 1.4.5: Design global traffic routing strategies for multi-Region applications (for example, by using Route 53 routing policies, AWS Global Accelerator).

#### Task 1.5: Design data, storage, and database architectures.

- Skill 1.5.1: Design data lake and lakehouse architectures (for example, by using Amazon S3, AWS Lake Formation, Amazon Redshift Spectrum, Apache Iceberg).
- Skill 1.5.2: Design real-time and batch analytics pipelines (for example, by using Amazon EMR, Amazon Redshift, Amazon Managed Streaming for Apache Kafka [Amazon MSK], Amazon AppFlow).
- Skill 1.5.3: Select appropriate database services based on workload requirements such as access patterns, consistency needs, and scalability (for example, Amazon RDS, Amazon Aurora, Amazon DynamoDB, Amazon Redshift).
- Skill 1.5.4: Design database scaling solutions to provide high availability (for example, by using read replicas, Amazon Aurora Global Database, Amazon DynamoDB global tables, Amazon RDS Multi-AZ deployments).
- Skill 1.5.5: Design storage architectures based on access patterns and performance requirements (for example, by using Amazon S3, Amazon EBS, Amazon EFS, Amazon FSx).
- Skill 1.5.6: Design data caching strategies to optimize performance (for example, by using ElastiCache, DynamoDB Accelerator [DAX]).
- Skill 1.5.7: Design data cataloging and cross-account data sharing patterns (for example, AWS Glue Data Catalog, Lake Formation, AWS Clean Rooms).

### Content Domain 2: Security, Compliance, and Governance (25% of scored content)

Fuente: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain2.html>

#### Task 2.1: Design identity security architectures.

- Skill 2.1.1: Implement identity federation by using standard protocols (for example, AWS IAM Identity Center, SAML 2.0, OpenID Connect, System for Cross-domain Identity Management [SCIM]).
- Skill 2.1.2: Design application authentication and authorization solutions (for example, by using Amazon Cognito user pools, identity pools, OAuth 2.0, Amazon EKS Pod Identity).
- Skill 2.1.3: Design least-privilege access controls such as cross-account access and temporary credentials (for example, by using IAM roles, IAM policies, permissions boundaries, external IDs, session policies, attribute-based access control [ABAC]).
- Skill 2.1.4: Design data perimeter controls and external access validation solutions (for example, by using AWS Identity and Access Management Access Analyzer, VPC endpoint policies, AWS Verified Access).
- Skill 2.1.5: Design workload identities for hybrid and multi-cloud environments (for example, by using IAM Roles Anywhere).

#### Task 2.2: Design solutions to implement encryption and key management strategies.

- Skill 2.2.1: Implement encryption at rest by using customer managed keys and automatic key rotation (for example, by using AWS KMS).
- Skill 2.2.2: Implement encryption in transit by using certificate management (for example, TLS 1.3, AWS Certificate Manager [ACM], AWS Private CA).
- Skill 2.2.3: Implement dedicated hardware security modules to comply with regulations (for example, AWS CloudHSM).
- Skill 2.2.4: Design post-quantum cryptography strategies (for example, by using AWS KMS with Module-Lattice Digital Signature Algorithm [ML-DSA], Module-Lattice-Based Key-Encapsulation Mechanism [ML-KEM]).

#### Task 2.3: Design multi-account governance and compliance solutions.

- Skill 2.3.1: Design organizational structures that include features such as guardrails, landing zones, and automated account provisioning (for example, by using AWS Organizations, OUs, AWS Control Tower, AWS Control Tower Account Factory).
- Skill 2.3.2: Implement centralized logging and configuration management solutions, including solutions for AI model invocations and responses (for example, by using AWS CloudTrail organization trails, AWS Config aggregation, AWS GuardDuty, Amazon Security Lake, AWS Security Hub, Amazon CloudWatch Logs).
- Skill 2.3.3: Configure cross-account resource sharing (for example, AWS Resource Access Manager [AWS RAM], AWS Transit Gateway).
- Skill 2.3.4: Design policy enforcement by using SCPs and RCPs.
- Skill 2.3.5: Implement automated compliance monitoring (for example, by using AWS Config rules, AWS Security Hub CSPM).
- Skill 2.3.6: Configure automated vulnerability scanning and patch management (for example, by using Amazon Inspector, AWS Systems Manager Patch Manager).

#### Task 2.4: Design architectures to meet compliance requirements.

- Skill 2.4.1: Design architectures to meet data protection requirements (for example, by implementing encryption, access controls, audit logging).
- Skill 2.4.2: Design solutions to meet regulatory requirements such as data sovereignty controls.
- Skill 2.4.3: Implement audit trail management for regulated workloads, including for AI services.
- Skill 2.4.4: Design data residency controls such as AWS Region-specific deployments and transfer restrictions.
- Skill 2.4.5: Implement compliance evidence collection and reporting solutions (for example, by using AWS Artifact).
- Skill 2.4.6: Implement risk assessment solutions for cloud architectures such as threat modeling and mitigation strategies.

#### Task 2.5: Design security and responsible AI controls.

- Skill 2.5.1: Implement content filtering and compliance controls for generative AI services (for example, by using Amazon Bedrock Guardrails).
- Skill 2.5.2: Implement access controls for generative and agentic AI applications (for example, by using Amazon Bedrock AgentCore Identity).
- Skill 2.5.3: Design human oversight workflows that include approval mechanisms for AI operations (for example, by using AWS Step Functions).

### Content Domain 3: Cost-Optimized Architecture Design (15% of scored content)

Fuente: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain3.html>

#### Task 3.1: Design architectures based on AWS pricing models.

- Skill 3.1.1: Select appropriate purchase options based on usage patterns, including commitment-based and capacity-based options (for example, provisioned capacity, Reserved Instances, AWS Savings Plans, Spot Instances, On-Demand Instances).
- Skill 3.1.2: Design cost-optimized architectures to meet workload requirements (for example, by using Graviton-based instances, AWS Step Functions Standard Workflows or Express Workflows, AWS Lambda functions).
- Skill 3.1.3: Implement rightsizing and scaling strategies based on performance metrics (for example, by using AWS Compute Optimizer, scheduled scaling, target tracking policies, AWS Fargate Spot).
- Skill 3.1.4: Optimize costs for AI/ML workloads by selecting the appropriate service tier, implementing batching strategies, and designing caching patterns (for example, by using Amazon Bedrock, Amazon SageMaker AI).

#### Task 3.2: Optimize data transfer and network costs.

- Skill 3.2.1: Design content delivery architectures, origin selection strategies, caching strategies, and failover patterns (for example, by using Amazon CloudFront, Amazon CloudFront Origin Shield).
- Skill 3.2.2: Optimize data transfer costs by using strategies such as private connectivity, Regional traffic patterns, and inter-Availability Zone/inter-Region strategies (for example, by using VPC endpoints, NAT gateways, Availability Zone-aware architectures).
- Skill 3.2.3: Configure cost-aware, multi-Region data replication (for example, by using Amazon S3 Cross-Region Replication, Amazon DynamoDB global tables).
- Skill 3.2.4: Design cost-effective network architectures (for example, by using AWS Transit Gateway data processing charges, AWS PrivateLink pricing models).
- Skill 3.2.5: Optimize data transfer costs for AI/ML workloads by using strategies such as cross-Region inference routing.

#### Task 3.3: Design cost allocation and visibility solutions.

- Skill 3.3.1: Design tagging strategies for cost allocation (for example, by using tags for business units, projects, and environments).
- Skill 3.3.2: Configure cost reporting and analytics solutions that use detailed billing data (for example, by using AWS Cost Explorer, AWS Cost and Usage Reports).
- Skill 3.3.3: Implement policy-based tagging enforcement for cost allocation (for example, by using SCPs, AWS Config rules, tag policies).
- Skill 3.3.4: Implement chargeback and showback capabilities for cost allocation (for example, by using cost categories, split cost allocation, token usage monitoring for Amazon Bedrock).
- Skill 3.3.5: Configure cost monitoring and alerting solutions that include budget thresholds and anomaly detection (for example, by using AWS Budgets, AWS Cost Anomaly Detection).

#### Task 3.4: Optimize storage and database costs.

- Skill 3.4.1: Implement intelligent storage tiering and lifecycle policies (for example, by using Amazon S3 Intelligent-Tiering, S3 Lifecycle policies, S3 Glacier storage classes, Amazon EFS lifecycle policies).
- Skill 3.4.2: Optimize block storage costs by selecting appropriate volume types and provisioning appropriate input/output operations per second (IOPS) (for example, Amazon EBS gp3 volumes, EBS gp2 volumes, Provisioned IOPS).
- Skill 3.4.3: Optimize database costs by selecting appropriate capacity modes and reserved capacity (for example, DynamoDB capacity modes, Amazon RDS reserved DB instances, Amazon Aurora serverless, Aurora I/O-Optimized, Database Savings Plans).
- Skill 3.4.4: Implement backup and disaster recovery mechanisms that use cost-optimized retention policies (for example, by using AWS Backup, Amazon Data Lifecycle Manager).
- Skill 3.4.5: Design cost-effective observability solutions that include features such as log filtering, metric aggregation, and retention optimization.

### Content Domain 4: Resilience, Migration, and Business Continuity (15% of scored content)

Fuente: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain4.html>

#### Task 4.1: Design migration strategies by using AWS frameworks.

- Skill 4.1.1: Design discovery and portfolio assessment solutions to map dependencies and plan migration waves.
- Skill 4.1.2: Implement rehosting strategies (for example, by using AWS Transform MGN [previously known as AWS Application Migration Service], AWS Transform).
- Skill 4.1.3: Design database and data migration strategies (for example, by using AWS Database Migration Service, AWS DataSync).
- Skill 4.1.4: Design replatforming strategies that use managed services to reduce operational overhead (for example, Amazon RDS, Amazon Aurora, Amazon ECS, AWS Lambda).
- Skill 4.1.5: Implement refactor strategies such as microservices decomposition, serverless adoption, and incremental modernization patterns (for example, strangler fig pattern).
- Skill 4.1.6: Modernize legacy workloads, including mainframes, applications, and databases.

#### Task 4.2: Design disaster recovery architectures.

- Skill 4.2.1: Design disaster recovery solutions to meet business requirements (for example, RTO, RPO, costs).
- Skill 4.2.2: Configure continuous replication to recover quickly from incidents (for example, by using AWS Elastic Disaster Recovery).
- Skill 4.2.3: Establish disaster recovery assessment and recovery procedures (for example, by using AWS Resilience Hub, AWS Systems Manager runbooks).
- Skill 4.2.4: Implement multi-Region disaster recovery solutions that include features such as data replication and failover (for example, by using Amazon Route 53 health checks, AWS Global Accelerator, Amazon Application Recovery Controller).
- Skill 4.2.5: Establish disaster recovery testing and validation procedures (for example, by using AWS Resilience Hub).
- Skill 4.2.6: Implement multi-cluster container strategies to provide high availability and disaster recovery (for example, by using Amazon EKS, Amazon ECS).

#### Task 4.3: Design solutions to meet business continuity and resiliency requirements.

- Skill 4.3.1: Configure centralized backup governance and cross-account backup policies (for example, by using AWS Backup).
- Skill 4.3.2: Design failover tests and measure recovery times (for example, by using AWS Fault Injection Service, Amazon Route 53 health checks).
- Skill 4.3.3: Design technically resilient architectures that have features such as redundancy, fault tolerance, and self-healing capabilities.
- Skill 4.3.4: Protect data against ransomware and accidental deletion (for example, by using Amazon S3 Object Lock, Amazon EBS snapshot lock, AWS Backup Vault Lock).
- Skill 4.3.5: Implement chaos engineering with controlled failure scenarios (for example, by using AWS Fault Injection Service experiment templates, steady-state hypotheses).

### Content Domain 5: Operational Excellence and Automation (20% of scored content)

Fuente: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain5.html>

#### Task 5.1: Design infrastructure as code.

- Skill 5.1.1: Implement infrastructure as code by using declarative and imperative approaches (for example, AWS CloudFormation, AWS CDK).
- Skill 5.1.2: Design policy as code to perform proactive validation, enforcement, and drift remediation (for example, by using AWS CloudFormation Hooks, AWS CDK aspects, AWS Config rules, SCPs).
- Skill 5.1.3: Manage secrets in infrastructure code (for example, by using AWS Secrets Manager, AWS Systems Manager Parameter Store).
- Skill 5.1.4: Design multi-account and multi-Region infrastructure deployments (for example, by using CloudFormation StackSets).

#### Task 5.2: Design CI/CD and DevSecOps pipelines.

- Skill 5.2.1: Design CI/CD solutions to orchestrate automated build and deployment pipelines (for example, by using AWS CodePipeline, AWS CodeBuild, AWS CodeDeploy, AWS CodeCommit).
- Skill 5.2.2: Implement security scanning in pipelines to assess vulnerabilities and sign artifacts (for example, by using Amazon Inspector, Amazon ECR image scanning).
- Skill 5.2.3: Configure multi-account and multi-Region deployment pipelines that include features such as role delegation and artifact promotion (for example, by using CodePipeline cross-account deployments).
- Skill 5.2.4: Evaluate AI/ML applications and validate outputs (for example, by using Amazon Bedrock Evaluations).
- Skill 5.2.5: Implement deployment strategies that provide rollback capabilities (for example, blue/green, canary, rolling deployments).

#### Task 5.3: Design observability and monitoring solutions.

- Skill 5.3.1: Implement observability by collecting metrics, logs, and distributed tracing by using standardized instrumentation (for example, by using Amazon CloudWatch, AWS X-Ray, AWS Distro for OpenTelemetry).
- Skill 5.3.2: Implement monitoring for containerized applications (for example, by using Amazon ECS, Amazon EKS with Container Insights).
- Skill 5.3.3: Implement multi-account log aggregation with cross-account subscriptions and centralized archives (for example, by using Amazon CloudWatch Logs subscriptions, Amazon S3 archival storage tiers).
- Skill 5.3.4: Configure alerting solutions (for example, by using CloudWatch alarms, Amazon SNS, AWS Systems Manager).
- Skill 5.3.5: Monitor metrics for AI/ML workloads, including model performance, AI agent performance, inference latency, and model drift.
- Skill 5.3.6: Design monitoring solutions for the user experience by using strategies such as synthetic transactions and real user monitoring (for example, by using Amazon CloudWatch Synthetics, Amazon CloudWatch RUM).
- Skill 5.3.7: Design service-level objectives (SLOs) that have measurable indicators and alerts (for example, by using CloudWatch, CloudWatch Application Signals).

#### Task 5.4: Design operational automation and resilient systems.

- Skill 5.4.1: Implement health monitoring, capacity planning, and operational responses (for example, by using CloudWatch alarms, Amazon EventBridge, AWS Systems Manager, Service Quotas).
- Skill 5.4.2: Configure controlled remediation solutions that have safety constraints (for example, circuit breakers, rate limits, bulkhead patterns, retry patterns with exponential backoff).
- Skill 5.4.3: Configure auto scaling policies that are based on metrics and scheduled scaling policies (for example, target tracking scaling, predictive scaling for Auto Scaling groups).
- Skill 5.4.4: Design automated failure recovery solutions that use health checks and replacement strategies (for example, by using Auto Scaling health checks, Amazon ECS task replacement, AWS Lambda retry policies).
- Skill 5.4.5: Configure automated runbooks and incident response procedures for operational tasks such as patching, remediation, and scaling.

---

## 4. Servicios in-scope y out-of-scope de SAP-C03 [oficial]

Fuente: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/sap-03-in-scope-services.html>

### In-scope AWS services and features

> The following list contains AWS services and features that are in scope for the exam. This list is non-exhaustive and is subject to change. AWS offerings appear in categories that align with the offerings' primary functions:

**Analytics**

- Amazon AppFlow
- Amazon Athena
- Amazon EMR
- Amazon Kinesis Data Streams
- Amazon Managed Streaming for Apache Kafka (Amazon MSK)
- Amazon OpenSearch Service
- Amazon QuickSight
- Amazon Redshift
- AWS Clean Rooms
- AWS Glue
- AWS Lake Formation

**Application Integration**

- Amazon EventBridge
- Amazon MQ
- Amazon SNS
- Amazon SQS
- AWS Step Functions

**Cloud Financial Management**

- AWS Budgets
- AWS Cost and Usage Report
- AWS Cost Categories
- AWS Cost Explorer
- Reserved Instances
- Savings Plans

**Compute**

- Amazon EC2
- AWS Application Auto Scaling
- AWS Elastic Beanstalk
- AWS Fargate
- AWS Lambda
- AWS Local Zones
- AWS Outposts

**Containers**

- Amazon ECR
- Amazon ECS
- Amazon EKS

**Database**

- Amazon Aurora
- Amazon DocumentDB
- Amazon DynamoDB
- Amazon ElastiCache
- Amazon Keyspaces
- Amazon MemoryDB
- Amazon Neptune
- Amazon RDS
- Amazon Timestream

**Developer Tools**

- AWS CDK
- AWS CloudFormation
- AWS CodeBuild
- AWS CodeCommit
- AWS CodeDeploy
- AWS CodePipeline
- AWS Distro for OpenTelemetry
- AWS X-Ray

**Machine Learning and Artificial Intelligence**

- Amazon Bedrock
- Amazon SageMaker AI

**Management and Governance**

- Amazon CloudWatch
- AWS CloudTrail
- AWS Compute Optimizer
- AWS Config
- AWS Control Tower
- AWS Organizations
- AWS Resilience Hub
- AWS Resource Access Manager (AWS RAM)
- Service Quotas
- AWS Systems Manager

**Migration and Transfer**

- AWS Transform MGN (previously known as AWS Application Migration Service)
- AWS Data Transfer Terminal
- AWS DMS
- AWS DataSync
- AWS SCT
- AWS Storage Gateway
- AWS Transfer Family
- AWS Transform

**Networking and Content Delivery**

- Amazon API Gateway
- Amazon CloudFront
- Amazon Route 53
- Amazon VPC
- Amazon VPC Lattice
- AWS Cloud WAN
- AWS Direct Connect
- AWS Global Accelerator
- AWS Network Firewall
- AWS PrivateLink
- AWS Transit Gateway
- AWS VPN
- Elastic Load Balancing (ELB)

**Security, Identity, and Compliance**

- Amazon Cognito
- Amazon GuardDuty
- Amazon Inspector
- Amazon Security Lake
- Amazon Verified Permissions
- AWS Certificate Manager (ACM)
- AWS CloudHSM
- AWS Directory Service
- IAM
- AWS KMS
- AWS Secrets Manager
- AWS Security Hub
- AWS Shield
- AWS Verified Access
- AWS WAF

**Storage**

- Amazon Data Lifecycle Manager
- Amazon EBS
- Amazon EFS
- Amazon FSx
- Amazon S3
- AWS Backup
- AWS Elastic Disaster Recovery

**Testing and Resilience**

- AWS Fault Injection Service

### Out-of-scope AWS services and features

> The following list contains AWS services and features that are out of scope for the exam. This list is non-exhaustive and is subject to change. AWS offerings that are entirely unrelated to the target job roles for the exam are excluded from this list:

**Blockchain**

- Amazon Managed Blockchain (AMB)

**Compute**

- Amazon Lightsail

**Databases**

- Amazon RDS Custom for Oracle

**Frontend Web and Mobile Services**

- AWS Device Farm

**Game Tech**

- Amazon GameLift

**Machine Learning (ML) and Artificial Intelligence (AI)**

- Amazon Comprehend Medical
- Amazon Transcribe Medical
- AWS DeepComposer
- AWS DeepRacer

**Media**

- Amazon Interactive Video Service (Amazon IVS)
- AWS Elemental MediaConvert
- AWS Elemental MediaLive

**Quantum Technologies**

- Amazon Braket

**Satellite**

- AWS Ground Station

### 4.1 Observaciones sobre las listas [análisis propio]

- **Conteo:** 105 servicios o features in-scope en 14 categorías y 14 servicios out-of-scope en 9 categorías.
- **Servicios citados en los skills que no figuran en la lista in-scope.** La comparación oficial aclara que *"SAP-C03 lists parent service names with sub-features implicitly included"*, así que muchos se cubren por su servicio padre. Los casos que el agente debe tratar como **in-scope de facto**, porque aparecen textualmente en algún skill:
  - **AWS Artifact** (Skill 2.4.5). No tiene un servicio padre en la lista.
  - **AWS Private CA** (Skill 2.2.2). No tiene un servicio padre en la lista.
  - **Amazon Application Recovery Controller** (Skill 4.2.4). No tiene un servicio padre en la lista.
  - **AWS IAM Identity Center** (Skill 2.1.1) e **IAM Roles Anywhere** (Skill 2.1.5), presumiblemente bajo IAM.
  - **Amazon Bedrock AgentCore**, **AgentCore Identity**, **Bedrock Knowledge Bases**, **Bedrock Guardrails** y **Bedrock Evaluations**, bajo Amazon Bedrock.
  - **AWS Security Hub CSPM** (Skill 2.3.5), bajo Security Hub.
  - **Amazon EKS Anywhere** y **Amazon ECS Anywhere** (Skill 1.3.5), bajo EKS y ECS.
  - **Amazon Redshift Spectrum**, **AWS Glue Data Catalog**, **CloudFront Functions**, **Lambda@Edge**, **CloudFront Origin Shield**, **CloudWatch Synthetics**, **CloudWatch RUM**, **CloudWatch Application Signals**, **Container Insights**, **CloudFormation StackSets**, **CloudFormation Hooks**, **AWS CDK aspects**, **AWS Load Balancer Controller**, **Amazon EBS snapshot lock**, **S3 Object Lock**, **Backup Vault Lock**, **SCPs, RCPs y tag policies** (de Organizations) y **Database Savings Plans**.
- **Servicios de SAP-C02 que ya no están in-scope y que AWS tampoco nombra como removidos ni como out-of-scope.** Su estado es ambiguo: no aparecen en ninguna de las dos listas, ambas "non-exhaustive", ni en ningún skill de SAP-C03:
  - Amazon Data Firehose, Amazon Managed Service for Apache Flink, AWS AppSync, Amazon EKS Distro.
  - Amazon Managed Grafana, Amazon Managed Service for Prometheus, AWS Trusted Advisor, AWS Well-Architected Tool, AWS CLI, AWS Management Console.
  - AWS Application Discovery Service, AWS Migration Hub, AWS Snow Family.
  - AWS Audit Manager, Amazon Detective, AWS Firewall Manager, Amazon Macie.

  Recomendación para el agente: estos servicios pueden aparecer como **distractores** o en contexto, pero no conviene apoyar en ellos la respuesta correcta sin verificar.
- **Servicios que sólo cambiaron de categoría** entre SAP-C02 y SAP-C03:
  - Amazon AppFlow: de Application Integration a Analytics.
  - Amazon Redshift: de Database a Analytics.
  - Amazon API Gateway: de Frontend Web and Mobile a Networking.
  - AWS CloudFormation: de Management and Governance a Developer Tools.
  - AWS Network Firewall: de Security a Networking.
  - AWS RAM: de Security a Management and Governance.
  - AWS Storage Gateway: de Storage a Migration and Transfer.
- **Renombre:** "AWS Application Migration Service" (SAP-C02) pasa a ser "AWS Transform MGN (previously known as AWS Application Migration Service)". Además, "AWS Transform" es un servicio nuevo en la lista.

---

## 5. Diferencias entre SAP-C02 y SAP-C03

### 5.1 Pesos por dominio (tabla oficial) [oficial]

Fuente: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/sap-03-comparison.html>

> The following table shows the content domains and the percentage of scored questions in each content domain for the SAP-C02 exam (in use until November 16, 2026) and the SAP-C03 exam (in use beginning November 17, 2026).

| SAP-C02 Content Domain | SAP-C02 % | SAP-C03 Content Domain | SAP-C03 % |
|---|---|---|---|
| Domain 1: Design Solutions for Organizational Complexity | 26% | Domain 1: Architecture Design and Implementation Built for the Cloud | 25% |
| Domain 2: Design for New Solutions | 29% | Domain 2: Security, Compliance, and Governance | 25% |
| Domain 3: Continuous Improvement for Existing Solutions | 25% | Domain 3: Cost-Optimized Architecture Design | 15% |
| Domain 4: Accelerate Workload Migration and Modernization | 20% | Domain 4: Resilience, Migration, and Business Continuity | 15% |
| | | Domain 5: Operational Excellence and Automation | 20% |

> Los dominios no se corresponden uno a uno: la fila sólo alinea la numeración. El mapeo real de contenidos está en la sección "Recategorizations" (5.2).

### 5.2 Altas, bajas, recategorizaciones y cambios de servicios (texto oficial completo) [oficial]

#### Additions of content for SAP-C03

In Task 1.1 (Design architectures built for the cloud), the following content was added:

- Design serverless data processing and analysis pipelines (for example, by using Amazon Kinesis Data Streams, AWS Glue, Amazon Athena, AWS Lambda).
- Design multi-step workflows that have durable execution patterns (for example, by using AWS Step Functions, durable Lambda functions).
- Design service mesh architectures that facilitate microservice communication and observability (for example, by using Amazon VPC Lattice, Amazon ECS Service Connect).
- Manage container images by configuring security scans and lifecycle policies (for example, by using Amazon ECR).
- Design ingress patterns and optimize resources for specific usage patterns (for example, Application Load Balancer, Network Load Balancer, AWS Load Balancer Controller, Amazon API Gateway).
- Design architectures that support real-time data processing by using WebSocket and publish-subscribe patterns (for example, by using API Gateway WebSocket APIs).
- Design multi-tenant architectures that use tenant isolation patterns (for example, siloed or pooled resources, Amazon Cognito tenant context, row-level security, tenant-specific encryption).

In Task 1.2 (Integrate AI and ML services into architectures), the following content was added:

- Design generative AI integrations for applications, including for multi-account deployment patterns (for example, by using Amazon Bedrock).
- Design AI agent architectures that integrate with tools (for example, by using Amazon Bedrock AgentCore, Amazon Bedrock Knowledge Bases).
- Design ML inference architectures (for example, Amazon SageMaker AI endpoints).
- Design RAG architectures, including ingestion and retrieval strategies (for example, Amazon Bedrock knowledge bases that use vector stores).

In Task 1.3 (Design hybrid cloud integration patterns), the following content was added:

- Design hybrid compute patterns (for example, by using Amazon EKS Anywhere, Amazon ECS Anywhere, AWS Outposts, AWS Local Zones).

In Task 1.4 (Design network architectures), the following content was added:

- Design IPv6 adoption and dual-stack migration strategies.

In Task 1.5 (Design data, storage, and database architectures), the following content was added:

- Design data lake and lakehouse architectures (for example, by using Amazon S3, AWS Lake Formation, Amazon Redshift Spectrum, Apache Iceberg).
- Design real-time and batch analytics pipelines (for example, by using Amazon EMR, Amazon Redshift, Amazon Managed Streaming for Apache Kafka [Amazon MSK], Amazon AppFlow).
- Design data cataloging and cross-account data sharing patterns (for example, AWS Glue Data Catalog, Lake Formation, AWS Clean Rooms).

In Task 2.1 (Design identity security architectures), the following content was added:

- Design application authentication and authorization solutions (for example, by using Amazon Cognito user pools, identity pools, OAuth 2.0, Amazon EKS Pod Identity).
- Design workload identities for hybrid and multi-cloud environments (for example, by using IAM Roles Anywhere).

In Task 2.2 (Design solutions to implement encryption and key management strategies), the following content was added:

- Design post-quantum cryptography strategies (for example, by using AWS KMS with Module-Lattice Digital Signature Algorithm [ML-DSA], Module-Lattice-Based Key-Encapsulation Mechanism [ML-KEM]).

In Task 2.4 (Design architectures to meet compliance requirements), the following content was added:

- Design data residency controls such as Region-specific deployments and transfer restrictions.
- Implement compliance evidence collection and reporting solutions (for example, by using AWS Artifact).
- Implement risk assessment solutions for cloud architectures such as threat modeling and mitigation strategies.

In Task 2.5 (Design security and responsible AI controls), the following content was added:

- Implement content filtering and compliance controls for generative AI services (for example, by using Amazon Bedrock Guardrails).
- Implement access controls for generative and agentic AI applications (for example, by using Amazon Bedrock AgentCore Identity).
- Design human oversight workflows that include approval mechanisms for AI operations (for example, by using AWS Step Functions).

In Task 3.1 (Design architectures based on AWS pricing models), the following content was added:

- Optimize costs for AI/ML workloads by selecting the appropriate service tier, implementing batching strategies, and designing caching patterns (for example, by using Amazon Bedrock, Amazon SageMaker AI).

In Task 3.2 (Optimize data transfer and network costs), the following content was added:

- Optimize data transfer costs for AI/ML workloads by using strategies such as cross-Region inference routing.

In Task 3.4 (Optimize storage and database costs), the following content was added:

- Design cost-effective observability solutions that include features such as log filtering, metric aggregation, and retention optimization.

In Task 4.2 (Design disaster recovery architectures), the following content was added:

- Implement multi-cluster container strategies to provide high availability and disaster recovery (for example, by using Amazon EKS, Amazon ECS).

In Task 5.2 (Design CI/CD and DevSecOps pipelines), the following content was added:

- Implement security scanning in pipelines to assess vulnerabilities and sign artifacts (for example, by using Amazon Inspector, Amazon ECR image scanning).
- Configure multi-account and multi-Region deployment pipelines that include features such as role delegation and artifact promotion (for example, by using CodePipeline cross-account deployments).
- Evaluate AI/ML applications and validate outputs (for example, by using Amazon Bedrock Evaluations).

In Task 5.3 (Design observability and monitoring solutions), the following content was added:

- Implement monitoring for containerized applications (for example, by using Amazon ECS, Amazon EKS with Container Insights).
- Monitor metrics for AI/ML workloads, including model performance, AI agent performance, inference latency, and model drift.
- Design monitoring solutions for the user experience by using strategies such as synthetic transactions and real user monitoring (for example, by using Amazon CloudWatch Synthetics, Amazon CloudWatch RUM).

In Task 5.4 (Design operational automation and resilient systems), the following content was added:

- Configure controlled remediation solutions that have safety constraints (for example, circuit breakers, rate limits, bulkhead patterns, retry patterns with exponential backoff).
- Configure automated runbooks and incident response procedures for operational tasks such as patching, remediation, and scaling.

#### Deletions of content for SAP-C03

In C02 Content Domain 2, Task 1, the following content was removed:

- Application upgrade path
- Delegating to AWS

In C02 Content Domain 4, Task 2, the following content was removed:

- Migration-tool security

These concepts might still be implicit in other C03 skills. Being absent from the blueprint text does not mean that these concepts are fully out of scope for the exam.

#### Recategorizations of content for SAP-C03

SAP-C03 consolidated multiple granular skills from SAP-C02 into more comprehensive tasks in SAP-C03. These consolidations do not result in a decreased emphasis on essential skills. Rather, the exam has been reorganized to reduce repetition and ensure consistency in level of detail across all domains. The following list describes the before/after for these consolidations.

The following tasks from SAP-C02 have been consolidated into Task 1.1 for SAP-C03:

- Task 1.4: Cross-account and cross-Region event routing patterns
- Task 2.4:
  - Stateless applications with externalized state management
  - Auto scaling patterns for serverless and containerized workloads
- Task 3.3: Edge architectures for latency requirements
- Task 4.4:
  - Event-driven architectures (messaging patterns, idempotency, ordering)
  - Container orchestration for microservices

The following tasks from SAP-C02 have been consolidated into Task 1.3 for SAP-C03:

- Task 4.2: Data synchronization strategies for hybrid workloads
- Task 4.4: Integration patterns to modernize legacy systems

The following tasks from SAP-C02 have been consolidated into Task 1.4 for SAP-C03:

- Task 1.1: VPC architectures with subnet strategies and IP address management
- Task 1.2: Network security architectures (traffic inspection, filtering)

The following tasks from SAP-C02 have been consolidated into Task 1.5 for SAP-C03:

- Task 2.4: Database scaling solutions for high availability

The following tasks from SAP-C02 have been consolidated into Task 2.1 for SAP-C03:

- Task 1.2:
  - Identity federation using standard protocols
  - Least-privilege access controls (cross-account access, temporary credentials)
  - Data perimeter controls and external access validation

The following tasks from SAP-C02 have been consolidated into Task 2.2 for SAP-C03:

- Task 1.2: Dedicated hardware security modules for compliance

The following tasks from SAP-C02 have been consolidated into Task 2.3 for SAP-C03:

- Task 1.4:
  - Organizational structures with guardrails and landing zones
  - Centralized logging and configuration management
  - Policy enforcement using SCPs and RCPs
- Task 3.2: Automated compliance monitoring

The following tasks from SAP-C02 have been consolidated into Task 2.4 for SAP-C03:

- Task 3.2:
  - Solutions to meet regulatory requirements (data sovereignty)
  - Audit trail management for regulated workloads

The following tasks from SAP-C02 have been consolidated into Task 3.1 for SAP-C03:

- Task 2.5: Rightsizing and scaling strategies based on performance
- Task 2.6: Cost-optimized architectures for workload requirements (Graviton, Step Functions, Lambda)

The following tasks from SAP-C02 have been consolidated into Task 3.2 for SAP-C03:

- Task 2.6:
  - Data transfer cost optimization (private connectivity, Regional patterns)
  - Cost-aware multi-Region data replication
  - Cost-effective network architectures (AWS Transit Gateway, AWS PrivateLink pricing)
- Task 3.3: Content delivery architectures and caching strategies

The following tasks from SAP-C02 have been consolidated into Task 3.3 for SAP-C03:

- Task 1.5: Policy-based tagging enforcement for cost allocation
- Task 3.5:
  - Chargeback and showback capabilities
  - Cost monitoring and alerting solutions (budgets, anomaly detection)

The following tasks from SAP-C02 have been consolidated into Task 3.4 for SAP-C03:

- Task 1.3: Backup and disaster recovery with cost-optimized retention
- Task 2.6:
  - Database cost optimization (capacity modes, reserved capacity)
  - Intelligent storage tiering and lifecycle policies
- Task 3.5: Block storage cost optimization

The following tasks from SAP-C02 have been consolidated into Task 4.1 for SAP-C03:

- Task 4.2: Rehosting strategies
- Task 4.4:
  - Refactor strategies (microservices decomposition, serverless adoption)
  - Modernize legacy workloads (mainframes, applications, databases)

The following tasks from SAP-C02 have been consolidated into Task 4.2 for SAP-C03:

- Task 2.2:
  - Multi-Region disaster recovery solutions
  - Disaster recovery testing and validation procedures
- Task 3.1: Disaster recovery assessment and recovery procedures

The following tasks from SAP-C02 have been consolidated into Task 4.3 for SAP-C03:

- Task 1.4: Centralized backup governance and cross-account backup policies
- Task 3.1:
  - Failover tests and recovery time measurement (AWS Fault Injection Service, Amazon Route 53)
  - Chaos engineering with controlled failure scenarios
- Task 3.2: Data protection against ransomware and accidental deletion

The following tasks from SAP-C02 have been consolidated into Task 5.1 for SAP-C03:

- Task 1.4: Multi-account and multi-Region infrastructure deployments
- Task 2.1: Infrastructure as code (declarative and imperative approaches)
- Task 3.2:
  - Policy as code for validation, enforcement, and drift remediation
  - Secrets management in infrastructure code

The following tasks from SAP-C02 have been consolidated into Task 5.2 for SAP-C03:

- Task 2.1: CI/CD solutions for automated build and deployment pipelines

The following tasks from SAP-C02 have been consolidated into Task 5.3 for SAP-C03:

- Task 1.4: Multi-account log aggregation with cross-account subscriptions
- Task 3.1: Observability with metrics, logs, and distributed tracing
- Task 3.3: Service-level objectives (SLOs) with measurable indicators

The following tasks from SAP-C02 have been consolidated into Task 5.4 for SAP-C03:

- Task 2.4: Auto scaling policies (target tracking, predictive scaling)
- Task 3.1: Health monitoring, capacity planning, and operational responses

#### Changes to in-scope and out-of-scope services and features

##### Services added to the in-scope list

The following services are new to the SAP-C03 in-scope list (not present in SAP-C02):

- Amazon Bedrock
- Amazon Data Lifecycle Manager
- Amazon MemoryDB
- Amazon Security Lake
- Amazon Verified Permissions
- Amazon VPC Lattice
- AWS Application Auto Scaling
- AWS CDK
- AWS Clean Rooms
- AWS Cloud WAN
- AWS CodeCommit
- AWS Cost Categories
- AWS Data Transfer Terminal
- AWS Distro for OpenTelemetry
- AWS Fault Injection Service
- AWS Local Zones
- AWS Resilience Hub
- AWS Transform
- AWS Verified Access
- Reserved Instances

##### Services removed from the in-scope list

The following services were explicitly listed in SAP-C02 but are no longer present in the SAP-C03 in-scope list. SAP-C03 lists parent service names with sub-features implicitly included.

Entire categories removed:

- All AWS IoT services (AWS IoT Core, AWS IoT Device Defender, AWS IoT Device Management, AWS IoT Events, AWS IoT Greengrass, AWS IoT SiteWise, AWS IoT Things Graph, AWS IoT 1-Click)
- End User Computing (Amazon AppStream 2.0, Amazon WorkSpaces)
- Media Services (Amazon Elastic Transcoder, Amazon Kinesis Video Streams)

Individual services replaced:

- Individual AI/ML services were replaced by Amazon Bedrock and Amazon SageMaker AI as parent entries (Amazon Comprehend, Amazon Fraud Detector, Amazon Kendra, Amazon Lex, Amazon Personalize, Amazon Polly, Rekognition, Amazon Textract, Amazon Transcribe, Amazon Translate).

Individual services removed:

- Amazon CodeGuru
- Amazon Lightsail
- Amazon Managed Blockchain (AMB)
- Amazon Pinpoint
- Amazon SES
- AWS Amplify
- AWS App Runner
- AWS Batch
- AWS CodeArtifact
- AWS Data Exchange
- AWS Device Farm
- AWS Health Dashboard
- AWS License Manager
- AWS Proton
- AWS Service Catalog
- AWS Wavelength

##### Services added to the out-of-scope list

The following services are newly added as out-of-scope in SAP-C03:

- Amazon Braket
- Amazon Comprehend Medical
- Amazon Interactive Video Service (Amazon IVS)
- Amazon Lightsail
- Amazon RDS Custom for Oracle
- Amazon Transcribe Medical
- AWS DeepComposer
- AWS DeepRacer
- AWS Elemental MediaConvert
- AWS Elemental MediaLive
- AWS Ground Station

### 5.3 Resumen de cambios según el blog oficial [oficial]

Fuente: blog del 01-sep-2026, <https://aws.amazon.com/blogs/training-and-certification/september-2026-new-offerings/>, sección "What has changed in SAP-C03 and why". Cita textual:

> Key additions that align with how the architect role has broadened in practice:
> - GenAI and agentic AI (11 new skills): Designing generative AI integrations using Amazon Bedrock, AI agent architectures with Amazon Bedrock AgentCore, RAG architectures, Bedrock Guardrails for content filtering, and human-oversight workflows for AI operations
> - Resilience engineering: AWS Fault Injection Service, AWS Resilience Hub, AWS Application Recovery Controller, and automated runbooks via AWS Systems Manager
> - Cloud-native patterns (7 new skills): Serverless data pipelines, durable workflows with AWS Step Functions, service mesh with Amazon VPC Lattice and Amazon ECS Service Connect, container image security, multi-tenant architectures, and real-time data architectures
> - DevSecOps and observability (6 new skills): Pipeline vulnerability scanning, multi-account deployment pipelines, container monitoring, AI/ML metrics monitoring, and synthetic/real-user monitoring
> - Data and analytics (3 new skills): Data lakehouse architectures with AWS Lake Formation and Apache Iceberg, real-time and batch analytics pipelines, and cross-account data sharing via AWS Clean Rooms
> - Post-quantum cryptography: AWS KMS with ML-DSA and ML-KEM
>
> Existing task statements and skills have been updated to align with current industry practices, while retaining the core architectural competencies that the certification has always validated.

Y sobre el rol:

> The solutions architect role has expanded. Today's architects don't just design highly available, cost-efficient systems. They integrate generative AI and agentic architectures, implement post-quantum cryptography, design resilience-as-a-service patterns, and build DevSecOps automation into every layer of the stack.

### 5.4 Skills de IA en SAP-C03 [análisis propio sobre texto oficial]

El blog habla de "11 new skills" de GenAI y agentes. En la guía, los skills con contenido de IA o ML son 14:

| Skill | Tema |
|---|---|
| 1.2.1 | Integraciones de IA generativa, incluso multi-cuenta (Bedrock) |
| 1.2.2 | Arquitecturas de agentes con herramientas (Bedrock AgentCore, Knowledge Bases) |
| 1.2.3 | Arquitecturas de inferencia de ML (endpoints de SageMaker AI) |
| 1.2.4 | RAG: ingesta y recuperación (Knowledge Bases con vector stores) |
| 2.3.2 | Logging centralizado que incluye invocaciones y respuestas de modelos |
| 2.4.3 | Audit trail para cargas reguladas, incluidos servicios de IA |
| 2.5.1 | Filtrado de contenido y cumplimiento (Bedrock Guardrails) |
| 2.5.2 | Control de acceso de apps generativas y agénticas (AgentCore Identity) |
| 2.5.3 | Supervisión humana con aprobaciones (Step Functions) |
| 3.1.4 | Costos de IA y ML: nivel de servicio, batching y caching (Bedrock, SageMaker AI) |
| 3.2.5 | Costos de transferencia de IA y ML: cross-Region inference routing |
| 3.3.4 | Chargeback y showback, incluido el monitoreo de tokens de Bedrock |
| 5.2.4 | Evaluación de apps de IA y validación de salidas (Bedrock Evaluations) |
| 5.3.5 | Métricas de IA y ML: desempeño del modelo y del agente, latencia de inferencia, *model drift* |

Fuera de alcance, explícitamente: *"AI/ML model training, fine-tuning, and data science workflows"*. El examen evalúa **integrar, operar, asegurar y costear** IA, no entrenar modelos.

### 5.5 Otros cambios estructurales [análisis propio]

| Aspecto | SAP-C02 | SAP-C03 |
|---|---|---|
| Nº de dominios | 4 | 5 |
| Nº de tareas | 20 (5 + 6 + 5 + 4) | 21 (5 + 5 + 4 + 3 + 4) |
| Formato por tarea | "Knowledge of:" + "Skills in:" | "Skill X.Y.Z" con ejemplos de servicios |
| Out-of-scope del candidato | Frontend development for mobile apps; 12-factor app methodology; In-depth knowledge of operating systems | In-depth knowledge of operating systems; AI/ML model training, fine-tuning, and data science workflows; Security incident forensics and detailed threat investigation; Application code development and debugging |
| Sección "Technologies and Concepts" | Sí | No (la guía la anuncia, pero no existe) |
| Sección "Mentions of AWS Services" | Sí | No |
| Sección de comparación con la versión anterior | No | Sí |
| "Emerging Topics" (preguntas pretest sin puntaje) | Sí, con "Design security and responsible AI controls" | Ese bloque pasó a ser la Task 2.5, que sí puntúa |
| Tipos de pregunta | Multiple choice y multiple response | Los mismos |
| Preguntas, tiempo, puntaje y precio | 75 (65 + 10), 180 min, 750, 300 USD | Sin cambios |

**Sobre "Emerging Topics" de SAP-C02.** La versión final de la guía SAP-C02 que sigue en docs.aws.amazon.com agregó esta sección, con texto casi idéntico a la Task 2.5 de SAP-C03:

> In addition to questions based on the content outline of this guide, you might also encounter questions about emerging technologies and practices that are becoming increasingly relevant to the Solutions Architect - Professional role. These topics represent evolving areas of cloud architecture and might appear as pretest questions on your exam.
>
> Questions on these emerging topics are included to evaluate new content and will not affect your exam score. [...]
>
> **Design security and responsible AI controls**
> Skills in:
> - Implementing content filtering and regulatory compliance controls for generative AI services (for example, by using Amazon Bedrock Guardrails).
> - Implementing access controls for generative and agentic AI applications (for example, by using AgentCore Identity).
> - Designing human oversight workflows that include approval mechanisms for AI operations (for example, by using AWS Step Functions).

Fuente: <https://docs.aws.amazon.com/pdfs/aws-certification/latest/solutions-architect-professional-02/solutions-architect-professional-02.pdf>. La fecha en que se agregó esta sección no figura **[no verificado]**.

### 5.6 Referencia: estructura de SAP-C02 [oficial]

Fuente: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-02/solutions-architect-professional-02.html>. Sigue publicada al 2026-11-26.

- **Domain 1: Design Solutions for Organizational Complexity (26%)**
  - Task 1.1: Architect network connectivity strategies.
  - Task 1.2: Prescribe security controls.
  - Task 1.3: Design reliable and resilient architectures.
  - Task 1.4: Design a multi-account AWS environment.
  - Task 1.5: Determine cost optimization and visibility strategies.
- **Domain 2: Design for New Solutions (29%)**
  - Task 2.1: Design a deployment strategy to meet business requirements
  - Task 2.2: Design a solution to ensure business continuity
  - Task 2.3: Determine security controls based on requirements
  - Task 2.4: Design a strategy to meet reliability requirements
  - Task 2.5: Design a solution to meet performance objectives
  - Task 2.6: Determine a cost optimization strategy to meet solution goals and objectives
- **Domain 3: Continuous Improvement for Existing Solutions (25%)**
  - Task 3.1: Determine a strategy to improve overall operational excellence.
  - Task 3.2: Determine a strategy to improve security.
  - Task 3.3: Determine a strategy to improve performance.
  - Task 3.4: Determine a strategy to improve reliability.
  - Task 3.5: Identify opportunities for cost optimizations.
- **Domain 4: Accelerate Workload Migration and Modernization (20%)**
  - Task 4.1: Select existing workloads and processes for potential migration.
  - Task 4.2: Determine the optimal migration approach for existing workloads.
  - Task 4.3: Determine a new architecture for existing workloads.
  - Task 4.4: Determine opportunities for modernization and enhancements.

**"Technologies and Concepts" de SAP-C02 (textual):** Compute; Cost management; Database; Disaster recovery; High availability; Management and governance; Microservices and component decoupling; Migration and data transfer; Networking, connectivity, and content delivery; Security; Serverless design principles; Storage.

**Lista in-scope de SAP-C02, compacta (textual por categoría):**
- **Analytics:** Amazon Athena, AWS Data Exchange, Amazon Data Firehose, Amazon EMR, AWS Glue, Amazon Kinesis Data Streams, AWS Lake Formation, Amazon Managed Service for Apache Flink, Amazon MSK, Amazon OpenSearch Service, Amazon QuickSight.
- **Application Integration:** Amazon AppFlow, AWS AppSync, Amazon EventBridge, Amazon MQ, Amazon SNS, Amazon SQS, AWS Step Functions.
- **Blockchain:** Amazon Managed Blockchain.
- **Business Applications:** Amazon SES.
- **Cloud Financial Management:** AWS Budgets, AWS Cost and Usage Report, AWS Cost Explorer, Savings Plans.
- **Compute:** AWS App Runner, AWS Auto Scaling, AWS Batch, AWS Elastic Beanstalk, Amazon EC2, Amazon EC2 Auto Scaling, AWS Fargate, AWS Lambda, Amazon Lightsail, AWS Outposts, AWS Wavelength.
- **Containers:** Amazon ECR, Amazon ECS, Amazon ECS Anywhere, Amazon EKS, Amazon EKS Anywhere, Amazon EKS Distro.
- **Database:** Amazon Aurora, Amazon Aurora Serverless, Amazon DocumentDB, Amazon DynamoDB, Amazon ElastiCache, Amazon Keyspaces, Amazon Neptune, Amazon RDS, Amazon Redshift, Amazon Timestream.
- **Developer Tools:** AWS CodeArtifact, AWS CodeBuild, AWS CodeDeploy, Amazon CodeGuru, AWS CodePipeline, AWS X-Ray.
- **End User Computing:** Amazon AppStream 2.0, Amazon WorkSpaces.
- **Frontend Web and Mobile:** AWS Amplify, Amazon API Gateway, AWS Device Farm, Amazon Pinpoint.
- **IoT:** AWS IoT Core, AWS IoT Device Defender, AWS IoT Device Management, AWS IoT Events, AWS IoT Greengrass, AWS IoT SiteWise, AWS IoT Things Graph, AWS IoT 1-Click.
- **Machine Learning:** Amazon Comprehend, Amazon Fraud Detector, Amazon Kendra, Amazon Lex, Amazon Personalize, Amazon Polly, Amazon Rekognition, Amazon SageMaker AI, Amazon Textract, Amazon Transcribe, Amazon Translate.
- **Media Services:** Amazon Elastic Transcoder, Amazon Kinesis Video Streams.
- **Management and Governance:** AWS CloudFormation, AWS CloudTrail, Amazon CloudWatch, Amazon CloudWatch Logs, AWS CLI, AWS Compute Optimizer, AWS Config, AWS Control Tower, AWS Health Dashboard, AWS License Manager, Amazon Managed Grafana, Amazon Managed Service for Prometheus, AWS Management Console, AWS Organizations, AWS Proton, AWS Service Catalog, Service Quotas, AWS Systems Manager, AWS Trusted Advisor, AWS Well-Architected Tool.
- **Migration and Transfer:** AWS Application Discovery Service, AWS Application Migration Service, AWS DMS, AWS DataSync, AWS Migration Hub, AWS SCT, AWS Snow Family, AWS Transfer Family.
- **Networking and Content Delivery:** Amazon CloudFront, AWS Direct Connect, ELB, AWS Global Accelerator, AWS PrivateLink, Amazon Route 53, AWS Transit Gateway, Amazon VPC, AWS VPN.
- **Security, Identity, and Compliance:** AWS Artifact, AWS Audit Manager, ACM, AWS CloudHSM, Amazon Cognito, Amazon Detective, AWS Directory Service, AWS Firewall Manager, Amazon GuardDuty, AWS IAM Identity Center, IAM, Amazon Inspector, AWS KMS, Amazon Macie, AWS Network Firewall, AWS RAM, AWS Secrets Manager, AWS Security Hub, AWS STS, AWS Shield, AWS WAF.
- **Storage:** AWS Backup, Amazon EBS, AWS Elastic Disaster Recovery, Amazon EFS, Amazon FSx (for all types), Amazon S3, Amazon S3 Glacier, AWS Storage Gateway.
- **Out-of-scope de SAP-C02:** Amazon GameLift.

### 5.7 Inconsistencias entre fuentes oficiales [análisis propio]

| Tema | Fuente A | Fuente B | Qué manda |
|---|---|---|---|
| Nombre del Dominio 1 | Blog del 01-sep-2026: "Cloud-native architecture design and implementation" | Guía: "Architecture Design and Implementation Built for the Cloud" | La guía. El blog se publicó antes que la guía final. |
| Nombre de ARC | Blog: "AWS Application Recovery Controller" | Guía (Skill 4.2.4): "Amazon Application Recovery Controller" | La guía. |
| Texto de la Task 2.4 | Comparación: "Design data residency controls such as Region-specific deployments..." | Dominio 2 (Skill 2.4.4): "...such as AWS Region-specific deployments..." | Diferencia menor de redacción. |
| Recursos de SAP-C03 | Blog del 27-oct-2026: "AWS Certified Solutions Architect – Professional (DVA-C03) resources" | Los links apuntan a SAP-C03 | Errata del blog; los links son correctos. |
| "Technologies and concepts" | La guía SAP-C03 dice que incluye esa lista | La guía SAP-C03 no la tiene | No existe en SAP-C03. |

---

## 6. Material oficial de preparación [oficial]

### 6.1 Página de la certificación: plan de 3 pasos (textual)

Fuente: <https://aws.amazon.com/certification/certified-solutions-architect-professional/>

> Go from start to certified. Follow our Exam Prep Plan on AWS Skill Builder, our online learning center, so you can approach exam day with confidence.
>
> **1. Get to know the exam with exam-style questions** — Follow the Exam Prep plan. Review the exam guide. [...] Take the AWS Certification Official Practice Question Set to understand exam-style questions.
>
> **2. Refresh your AWS knowledge and skills** — Enroll in digital courses where you need to fill gaps in knowledge and skills, practice with AWS Builder Labs, AWS Cloud Quest, and AWS Jam.
>
> **3. Review and practice for your exam** — Review the scope of the exam. Explore each exam domain's topics and how they align to AWS services. Reinforce your knowledge and identify learning gaps with exam-style questions. Follow instructors as they walk through exam-style questions and provide test-taking strategies. Continue practicing with AWS SimuLearn.

Links oficiales de la página:
- **Exam Prep Plan (SAP-C03):** <https://skillbuilder.aws/category/exam-prep/solutions-architect-professional-SAP-C03>
- **Guía:** <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.html>
- **Nombres cortos de servicios:** <https://aws.amazon.com/certification/policies/general-information/#AWS_Service_Names>
- **Renovación de la certificación:** <https://www.aws.training/certification/recertification/>
- **Mapa de certificaciones (PDF):** <https://d1.awsstatic.com/onedam/marketing-channels/website/aws/en_US/certification/approved/pdfs/AWS_certification_paths.pdf>

### 6.2 Fecha de actualización a SAP-C03

El blog oficial del 27-oct-2026 confirma que ese día quedaron disponibles **la guía actualizada y el Exam Prep Plan de SAP-C03 en Skill Builder** **[oficial]**:

> Our updated exam guides and Exam Prep Plans in AWS Skill Builder are now available. The updated exam guides include a comparison between the previous and updated exam domains, as well as a list of added, removed, or recategorized content. Exam Prep Plans include a 4-step plan to help you get to know the exam, refresh AWS knowledge and skills, review what you've learned, and assess your readiness to take the exam.

Fuente: <https://aws.amazon.com/blogs/training-and-certification/register-now-updated-developer-associate-and-solutions-architect-professional-exams/>

### 6.3 Contenido del Exam Prep Plan SAP-C03 en Skill Builder [no verificado: datos del índice de búsqueda]

Skill Builder es una aplicación de una sola página: tanto WebFetch como curl devuelven sólo el título "AWS Skill Builder", sin contenido. Lo que sigue sale de los fragmentos que el buscador indexó de páginas oficiales de skillbuilder.aws. Es un dato oficial en origen, pero no se pudo leer directamente.

| Recurso | Etiqueta, duración y nivel (según el índice) | URL |
|---|---|---|
| Exam Prep Plan: AWS Certified Solutions Architect - Professional (SAP-C03 - English) | Plan de 4 pasos. La opción "comprehensive", que incluye todas las actividades de los pasos 1 a 4, figura como recomendada; también existe la opción "build your own". | <https://skillbuilder.aws/category/exam-prep/solutions-architect-professional-SAP-C03> |
| Official Practice Question Set: AWS Certified Solutions Architect - Professional (SAP-C03 - English) | NEW · 1h · Fundamental. En otros exámenes, AWS describe estos sets como de 20 preguntas. | En la página del plan |
| Exam Prep Overview: AWS Certified Solutions Architect - Professional (SAP-C03 - English) | UPDATED · 1h · Fundamental | En la página del plan |
| Domain 1 Review: AWS Certified Solutions Architect - Professional (SAP-C03 - English) | ~1h | <https://skillbuilder.aws/learn/ATFUV95HZW/domain-1-review-aws-certified-solutions-architect--professional-sapc03--english/8YWJEP2PWQ> |
| Domain 2–5 Review (SAP-C03) | Presumiblemente existen, siguiendo el patrón de otros exámenes, pero no se confirmaron | — |
| Exam Prep Summary: AWS Certified Solutions Architect - Professional (SAP-C03 - English) | NEW · 1h · Fundamental | En la página del plan |
| Paso 4: Official Practice Exam u Official Pretest | El plan dice que la disponibilidad varía según el examen. **No se encontró un Official Practice Exam específico de SAP-C03.** | — |

- **Exam Prep Enhanced Course:** para SAP-C02 existían un "Exam Prep Standard Course" y un "Exam Prep Enhanced Course" con laboratorios y práctica. Para SAP-C03, el formato visible es Overview, Domain Reviews y Summary; no se encontró un "Enhanced Course" con ese nombre **[no verificado]**.
- **SAP-C02:** el índice muestra el plan y el Official Practice Question Set de SAP-C02 como retirados o reemplazados por los de SAP-C03 **[no verificado]**.
- **AWS Builder Labs, AWS Jam, AWS Cloud Quest y AWS SimuLearn:** la página de la certificación los recomienda de forma genérica, en el paso 2. No se encontró una lista de labs o Jams específicos de SAP-C03 **[no verificado]**. El 30-sep-2026, AWS lanzó tres AWS Jam de IA agéntica. El único nombre confirmado es "AWS Jam – Spec Driven Development with Kiro"; según el resumen, los otros dos tratan el despliegue de agentes en runtimes gestionados y la orquestación multi-agente. Sirven para los skills 1.2.x y 2.5.x, aunque no están atados al examen. Fuente: índice del blog <https://aws.amazon.com/blogs/training-and-certification/>.
- **Microcredenciales relacionadas** (29-sep-2026): "AWS Securing Agent Identities Demonstrated" y "AWS Databases for [...]". Son relevantes para el Skill 2.5.2. Fuente: el mismo índice del blog **[oficial]**; el detalle no se leyó.

### 6.4 Whitepapers y FAQs que recomienda AWS

- **La guía SAP-C03 no lista whitepapers ni FAQs.** Tampoco lo hacía la versión final de SAP-C02. La única referencia normativa de la guía es el **AWS Well-Architected Framework**: *"designing optimized AWS solutions that are based on the AWS Well-Architected Framework"* **[oficial]**.
- La página de la certificación tampoco lista whitepapers: remite al Exam Prep Plan **[oficial]**.
- Si el Exam Prep Plan recomienda whitepapers concretos, no se pudo leer **[no verificado]**.
- Las listas de whitepapers que circulan (Well-Architected y sus pilares, *Disaster Recovery of Workloads on AWS*, *Cloud Adoption Framework*, *Navigating the Security Landscape of Generative AI*) son recomendaciones de **terceros** (Tutorials Dojo, ver 7.1), no de AWS.

---

## 7. Material de terceros [terceros]

> Ninguno de estos recursos es oficial. Los puntajes de aprobación, los dominios y las fechas que publican deben contrastarse con la sección 2. Hay errores ya detectados, señalados en cada caso.

### 7.1 Tutorials Dojo (Jon Bonso)

| Recurso | ¿Cubre SAP-C03? | Fecha | Notas | URL |
|---|---|---|---|---|
| Practice exams "AWS Certified Solutions Architect Professional Practice Exams 2026" | **Sí.** La página dice: *"This reviewer has been updated to the new SAP-C03 exam version"*. | Sin fecha en la página del producto; título "2026" | 6 sets en modo Timed y 6 en modo Review, un test aleatorio de 75 preguntas, y **pruebas por sección con los 5 dominios de SAP-C03**, lo que es un indicio fuerte de actualización real. Inconsistencia interna: la descripción dice "300 ... practice test questions ... 75 questions per set", pero lista 6 sets (450 preguntas), y el study path habla de "over 400 unique questions". Incluye flashcards "SAP-C03". | <https://portal.tutorialsdojo.com/courses/aws-certified-solutions-architect-professional-practice-exams/> |
| Study path "AWS Certified Solutions Architect Professional Exam – SAP-C03 Study Path" | Sí | Última actualización: **12-nov-2026** | Útil por sus escenarios por dominio, sus comparaciones de servicios y la lista de whitepapers. **Error:** dice "Passing score 720"; el oficial es **750**. | <https://tutorialsdojo.com/aws-certified-solutions-architect-professional-exam-sap-c03-study-path/> |
| Artículo "What's New with the AWS Certified Solutions Architect Professional (SAP-C03)?" | Sí, previo a la guía | Última actualización: **02-nov-2026** | Resume el blog oficial de septiembre. **Errores:** una tabla habla de "Beta Exam Begins November 17, 2026" y "Beta Price $75 USD", pero SAP-C03 salió directo en GA a 300 USD. Usa los nombres de dominio del blog, no los de la guía. | <https://tutorialsdojo.com/whats-new-with-the-aws-certified-solutions-architect-professional-sap-c03/> |
| Video course | El menú del sitio lo anuncia como "SAP-C03 Video Course" | **[no verificado]** | El link del study path aún apunta a una URL con "sap-c02-video-course". No se verificó si el contenido cubre los temas nuevos. | <https://portal.tutorialsdojo.com/courses/aws-certified-solutions-architect-professional-sap-c02-video-course/> |
| Study guide eBook (SA Pro) | **[no verificado]** | — | — | <https://portal.tutorialsdojo.com/product/tutorials-dojo-study-guide-ebook-aws-certified-solutions-architect-professional/> |
| Cheat sheets | Repositorio general de servicios AWS, no específico de un examen | — | El study path los recomienda para estudiar las comparaciones entre servicios. | <https://tutorialsdojo.com/aws-cheat-sheets/> |

### 7.2 Adrian Cantrill (learn.cantrill.io)

| Recurso | ¿Cubre SAP-C03? | Fecha | Notas | URL |
|---|---|---|---|---|
| AWS Certified Solutions Architect - Professional | **No a la fecha, según el temario público.** La página dice "confidently pass the AWS SAP-C02 exam" y tiene lecciones etiquetadas "[SAP-C02]". | Las etiquetas de actualización más recientes visibles son de nov-2025 ("[202511UPDATE]"). | En el temario público no aparecen Bedrock, AgentCore, VPC Lattice, FIS ni Resilience Hub. La FAQ dice: *"the course receives constant updates"*. Su reputación es de gran profundidad y labs extensos **[no verificado]**. | <https://learn.cantrill.io/p/aws-certified-solutions-architect-professional> |

### 7.3 Stephane Maarek (Udemy)

| Recurso | ¿Cubre SAP-C03? | Fecha | Notas | URL |
|---|---|---|---|---|
| Practice Exam AWS Certified Solutions Architect Professional (con Abhishek Singh) | **Sí.** Dice: *"SAP-C03 exams practice exams have been written from scratch"* y *"300 high-quality practice test questions written from scratch"*. | "Last updated **11/2026**" | El índice del buscador mostraba "2/2026", pero la página descargada el 26-nov-2026 dice 11/2026. | <https://www.udemy.com/course/practice-exam-aws-certified-solutions-architect-professional/> |
| Ultimate AWS Certified Solutions Architect Professional 2026 (curso en video) | **[no verificado]** | **[no verificado]** | Udemy devolvió 403 (Cloudflare). Una ficha de Udemy indexada aún lo describe para SAP-C02. | <https://www.udemy.com/course/aws-solutions-architect-professional/> |

### 7.4 Whizlabs

| Recurso | ¿Cubre SAP-C03? | Fecha | Notas | URL |
|---|---|---|---|---|
| AWS Certified Solutions Architect - Professional (SAP-C03) | Según el título indexado, sí | **[no verificado]** | La descarga directa devolvió 404 (posible bloqueo de bots). Según el índice: pesos 25/25/15/15/20, que son correctos; 250+ preguntas; 3 exámenes completos; 111 labs; más de 16 h de video. **Error:** "720/1000 passing mark"; el oficial es 750. | <https://www.whizlabs.com/aws-solutions-architect-professional/> |

### 7.5 Otros

| Proveedor | ¿Cubre SAP-C03? | Fecha | Notas | URL |
|---|---|---|---|---|
| CBT Nuggets (Scott Pletcher) | **Sí.** Título: "AWS Certified Solutions Architect - Professional (SAP-C03)". | Actualizado en nov-2026 | Unas 29 h, 28 skills y 220 videos. Incluye "AI-Powered Search and Agentic AI" y "Bedrock Model Evaluation and Optimization". | <https://www.cbtnuggets.com/it-training/aws/aws-certified-solutions-architect-professional-sap-c03> |
| Pluralsight / A Cloud Guru | No se encontró una versión SAP-C03; sólo cursos SAP-C02 | — | **[no verificado]** | <https://www.pluralsight.com/paths/aws-certified-solutions-architect-professional-sap-c02> |
| Digital Cloud Training (Neal Davis) | No se encontró un producto SAP-C03 | — | **[no verificado]** | <https://digitalcloud.training/> |
| Otros sets de práctica en Udemy con "SAP-C03" en el título | Varios | Oct–nov 2026 | Hay autores poco conocidos; algunos admiten que estimaron la distribución por dominios antes de que AWS publicara los pesos. Calidad no evaluada. | p. ej., <https://www.udemy.com/course/aws-sap-c03-practice-exams-solutions-architect-professional/> |

### 7.6 Reputación en la comunidad [terceros, no verificado]

No se hizo una revisión sistemática de foros como r/AWSCertifications. La percepción ampliamente repetida en la comunidad es la siguiente:
- **Tutorials Dojo** es el banco de práctica de referencia por sus explicaciones y su cercanía con el estilo real del examen.
- **Adrian Cantrill** es el curso más profundo y práctico, aunque largo.
- **Stephane Maarek** ofrece una cobertura concisa y orientada al examen.

Para SAP-C03, en particular, **a la fecha sólo Tutorials Dojo (práctica), Maarek (práctica) y CBT Nuggets (video) muestran señales verificables de actualización**. El curso de Cantrill aún figura como SAP-C02.

---

## 8. Blogs oficiales de AWS Training and Certification [oficial]

| Fecha | Título | Contenido relevante | URL |
|---|---|---|---|
| 01-sep-2026 | Certification updates from AWS Training and Certification: September 2026 | Anuncio de SAP-C03, DVA-C03 y MLA-C02. Para SAP-C03: fechas, rol objetivo, cambios con conteo de skills nuevos, 5 dominios, detalles de GA (180 min, 75 preguntas, 300 USD, todos los idiomas, Pearson VUE) y la recomendación de rendir SAP-C02 antes del 16-nov o esperar a SAP-C03. Los certificados SAP-C02 mantienen su vencimiento original. | <https://aws.amazon.com/blogs/training-and-certification/september-2026-new-offerings/> |
| 27-oct-2026 | Register now: Updated Developer Associate and Solutions Architect Professional exams | Abre la inscripción. Publica la guía actualizada, con la comparación entre versiones, y el Exam Prep Plan de 4 pasos en Skill Builder. | <https://aws.amazon.com/blogs/training-and-certification/register-now-updated-developer-associate-and-solutions-architect-professional-exams/> |
| 29-sep-2026 | Prove your agentic AI skills: Two new microcredentials now available | Microcredenciales "AWS Securing Agent Identities Demonstrated" y otra de bases de datos para agentes. Relacionado, no específico del examen. | Índice del blog: <https://aws.amazon.com/blogs/training-and-certification/> |
| 30-sep-2026 | Build, deploy, and harden AI agents: Three new AWS Jam experiences now available | Jams de IA agéntica. Relacionado, no específico del examen. | Índice del blog: <https://aws.amazon.com/blogs/training-and-certification/> |

Cita del blog del 01-sep-2026 sobre qué versión rendir:

> - Take SAP-C02 (by November 16, 2026) if you're already prepared and want to earn the certification now. Your credential remains active through its original expiration date.
> - Wait for SAP-C03 (registration opens October 27, 2026) if you want your certification to validate cloud-native, GenAI/agentic AI, and modern resilience engineering skills alongside traditional architecture competencies.

Las URL "october-2026-new-offerings" y "november-2026-new-offerings" devuelven 404: no hubo resúmenes mensuales de octubre ni de noviembre con ese patrón. Al 26-nov-2026, el índice del blog no muestra otras entradas sobre SAP-C03 posteriores al 27-oct.

---

## 9. Términos nuevos de la guía para investigar en los siguientes documentos

La guía los nombra, pero esta investigación no verificó su detalle técnico. Son candidatos para documentos posteriores de la base de conocimiento del agente.

| Término (textual de la guía) | Skill |
|---|---|
| durable Lambda functions | 1.1.4 |
| Amazon VPC Lattice, Amazon ECS Service Connect | 1.1.7 |
| Amazon Cognito tenant context; row-level security; tenant-specific encryption | 1.1.13 |
| Amazon Bedrock AgentCore; Bedrock Knowledge Bases (vector stores) | 1.2.2, 1.2.4 |
| Amazon EKS Anywhere, Amazon ECS Anywhere, AWS Local Zones | 1.3.5 |
| IPv6 adoption and dual-stack migration | 1.4.4 |
| Apache Iceberg (lakehouse), AWS Clean Rooms | 1.5.1, 1.5.7 |
| Amazon EKS Pod Identity | 2.1.2 |
| AWS Verified Access; IAM Access Analyzer; VPC endpoint policies (data perimeter) | 2.1.4 |
| IAM Roles Anywhere | 2.1.5 |
| TLS 1.3, AWS Private CA | 2.2.2 |
| AWS KMS con ML-DSA y ML-KEM (post-quantum) | 2.2.4 |
| RCPs (resource control policies) | 2.3.4 |
| AWS Security Hub CSPM; Amazon Security Lake | 2.3.2, 2.3.5 |
| Amazon Bedrock Guardrails; Bedrock AgentCore Identity | 2.5.1, 2.5.2 |
| Fargate Spot; Step Functions Standard vs Express | 3.1.2, 3.1.3 |
| Cross-Region inference routing | 3.2.5 |
| Split cost allocation; token usage monitoring for Amazon Bedrock | 3.3.4 |
| Aurora I/O-Optimized; Database Savings Plans | 3.4.3 |
| AWS Transform MGN; AWS Transform | 4.1.2 |
| AWS Resilience Hub; Amazon Application Recovery Controller | 4.2.3–4.2.5 |
| Amazon EBS snapshot lock; AWS Backup Vault Lock; S3 Object Lock | 4.3.4 |
| AWS Fault Injection Service (experiment templates, steady-state hypotheses) | 4.3.2, 4.3.5 |
| AWS CloudFormation Hooks; AWS CDK aspects | 5.1.2 |
| Firma de artefactos en pipelines; Amazon ECR image scanning | 5.2.2 |
| Amazon Bedrock Evaluations | 5.2.4 |
| CloudWatch Synthetics, CloudWatch RUM, CloudWatch Application Signals (SLOs) | 5.3.6, 5.3.7 |
| AWS Data Transfer Terminal | Lista in-scope |

---

## 10. Qué quedó sin verificar

1. **Contenido detallado del Exam Prep Plan SAP-C03 en Skill Builder.** El sitio es una aplicación de una sola página y no se pudo leer. Los títulos, etiquetas, duraciones y ratings provienen del índice de búsqueda.
2. **Si existe un Official Practice Exam o un Official Pretest de SAP-C03.** No se encontró.
3. **Si existen los cursos Domain 2 a 5 Review y algún "Exam Prep Enhanced Course" de SAP-C03.**
4. **Si el Exam Prep Plan recomienda whitepapers o FAQs específicos.**
5. **Labs o Jams de Builder Labs o AWS Jam específicos de SAP-C03.**
6. **Fecha en que la guía SAP-C02 incorporó la sección "Emerging Topics".**
7. **Curso en video de Maarek** (Udemy devolvió 403): versión y fecha.
8. **Whizlabs** (404 en la descarga directa): los datos salen sólo del índice de búsqueda.
9. **Curso en video y eBook de Tutorials Dojo:** si ya cubren los temas nuevos de SAP-C03.
10. **Pluralsight/A Cloud Guru y Digital Cloud Training:** no se encontró oferta SAP-C03, pero no se revisaron sus catálogos directamente.
11. **Reputación comunitaria** de cada proveedor: no se hizo una revisión sistemática de foros.
12. **Estado de los servicios ambiguos** (sección 4.1): Firehose, Flink, AppSync, Trusted Advisor, Macie, Detective, Firewall Manager, Audit Manager, Snow Family, Migration Hub, Application Discovery Service, Managed Grafana y Prometheus. AWS no los declara ni in-scope ni out-of-scope en SAP-C03.

---

## 11. Fuentes

### Oficiales (AWS)
- Guía SAP-C03, página principal: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.html>
- Guía SAP-C03, Dominio 1: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain1.html>
- Guía SAP-C03, Dominio 2: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain2.html>
- Guía SAP-C03, Dominio 3: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain3.html>
- Guía SAP-C03, Dominio 4: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain4.html>
- Guía SAP-C03, Dominio 5: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain5.html>
- Guía SAP-C03, servicios in-scope y out-of-scope: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/sap-03-in-scope-services.html>
- Guía SAP-C03, comparación con SAP-C02: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/sap-03-comparison.html>
- Guía SAP-C03 en PDF (47 páginas): <https://docs.aws.amazon.com/pdfs/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.pdf>
- Guía SAP-C03 en Markdown (enlace "View a markdown version of this page"): <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.md>
- Guía SAP-C02 en HTML: <https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-02/solutions-architect-professional-02.html>
- Guía SAP-C02 en PDF: <https://docs.aws.amazon.com/pdfs/aws-certification/latest/solutions-architect-professional-02/solutions-architect-professional-02.pdf>
- Página de la certificación: <https://aws.amazon.com/certification/certified-solutions-architect-professional/>
- Exam Prep Plan SAP-C03 en Skill Builder: <https://skillbuilder.aws/category/exam-prep/solutions-architect-professional-SAP-C03>
- Curso Domain 1 Review SAP-C03 en Skill Builder: <https://skillbuilder.aws/learn/ATFUV95HZW/domain-1-review-aws-certified-solutions-architect--professional-sapc03--english/8YWJEP2PWQ>
- Blog del 01-sep-2026: <https://aws.amazon.com/blogs/training-and-certification/september-2026-new-offerings/>
- Blog del 27-oct-2026: <https://aws.amazon.com/blogs/training-and-certification/register-now-updated-developer-associate-and-solutions-architect-professional-exams/>
- Índice del blog de Training and Certification: <https://aws.amazon.com/blogs/training-and-certification/>

### Terceros
- Tutorials Dojo, practice exams: <https://portal.tutorialsdojo.com/courses/aws-certified-solutions-architect-professional-practice-exams/>
- Tutorials Dojo, study path SAP-C03: <https://tutorialsdojo.com/aws-certified-solutions-architect-professional-exam-sap-c03-study-path/>
- Tutorials Dojo, "What's New" SAP-C03: <https://tutorialsdojo.com/whats-new-with-the-aws-certified-solutions-architect-professional-sap-c03/>
- Adrian Cantrill, SA Pro: <https://learn.cantrill.io/p/aws-certified-solutions-architect-professional>
- Maarek y Singh, practice exams en Udemy: <https://www.udemy.com/course/practice-exam-aws-certified-solutions-architect-professional/>
- Maarek, curso en Udemy (no accesible): <https://www.udemy.com/course/aws-solutions-architect-professional/>
- Whizlabs (sólo índice de búsqueda): <https://www.whizlabs.com/aws-solutions-architect-professional/>
- CBT Nuggets: <https://www.cbtnuggets.com/it-training/aws/aws-certified-solutions-architect-professional-sap-c03>
- Pluralsight, path SAP-C02: <https://www.pluralsight.com/paths/aws-certified-solutions-architect-professional-sap-c02>
