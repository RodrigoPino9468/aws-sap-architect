# Patrones de arquitectura y reglas de decisión AWS (nivel SAP-C03)

**Propósito:** reglas "Si → opción porque…" por dominio, con alternativa descartada, anti-patrones, skills SAP-C03, fuentes y datos a verificar en vivo.
**Revisado:** 2026-11-29
**Fuentes:** research/02, research/01 y URLs oficiales citadas

---

## 0. Uso de este archivo

- **Formato:** `ID | Si (requisito) | → Elegir | Porque | Descartada: trade-off`. El ID (`R<dominio>.<n>`) sirve para citar la regla en un diseño o una revisión.
- **Etiquetas:** sin etiqueta = confirmado en fuente oficial (research/02 o URL citada, leída el 2026-11-26 o el 2026-11-29). `[no verificado]` = sin confirmar en fuente oficial: no apoyar sólo en eso una decisión crítica.
- **Regla transversal, antes de recomendar un servicio:**
  1. Cruzarlo con Maintenance / Sunset / Full Shutdown (research/02 §4; https://docs.aws.amazon.com/general/latest/gr/service-lifecycle.html y sus subpáginas).
  2. Confirmar la Region: AWS Capabilities by Region (https://builder.aws.com/build/capabilities) o `get_regional_availability` del AWS Knowledge MCP.
  3. Cuotas, precios y límites: siempre de la doc vigente (Service Quotas, General Reference, páginas de precios, Pricing Calculator). Este archivo no los fija.
  4. Fuente de más de 24 meses (p. ej. Serverless Lens 2022, SaaS Lens 2023, Migration Lens 2024): decirlo y contrastar con docs recientes.
- **Servicios cerrados o retirados:** aparecen sólo como "no usar → reemplazo". Lista completa con fechas: research/02 §4.3–4.7. No descartar por error: CodeCommit (GA otra vez desde 2025-11-24), Bedrock, Knowledge Bases, Guardrails.

---

## 1. Organización multi-cuenta y gobierno

### 1.1 Reglas de decisión

| ID | Si | → Elegir | Porque | Descartada: trade-off |
|---|---|---|---|---|
| R1.1 | Entorno nuevo con varios workloads o equipos | Organizations con OUs base: **Security** (Log Archive, Security Tooling), **Infrastructure** (Network, Shared Services), **Workloads** (prod / non-prod), **Sandbox**; procedurales (**Policy Staging**, **Suspended**, **Exceptions**, **Transitional**) y avanzadas (**Deployments**, **Business Continuity**, **Individual Business Users**) sólo si hacen falta | Estructura recomendada por *Organizing Your AWS Environment*; la cuenta es el límite de aislamiento de seguridad, cuotas y facturación | OUs calcadas del organigrama: cambian con cada reorganización [no verificado: frase textual del whitepaper] |
| R1.2 | Separar entornos y workloads | Una cuenta por workload y entorno | Acota el radio de impacto y permite SCP/RCP por OU | Una cuenta con VPCs o tags por workload: IAM complejo, cuotas compartidas |
| R1.3 | Proteger la management account | Sin workloads; administración de servicios delegada a cuentas miembro | SCP y RCP **no afectan** a la management account (sí a los delegated administrators) | Operar desde la management account: fuera de todo guardrail |
| R1.4 | Landing zone gestionada con controles preventivos, detectivos y proactivos, y Account Factory | **Control Tower** | Landing zone **v4.0** (2025-11-17): integraciones opcionales (Config, CloudTrail, Backup, Security Roles), sin estructura de OUs obligatoria, admite un entorno sólo de controles | Landing zone propia en IaC: cada control y cada cuenta se mantienen a mano |
| R1.5 | Sector regulado con varios marcos de cumplimiento | **Landing Zone Accelerator sobre Control Tower** | AWS recomienda Control Tower como base y LZA para extenderla por archivos de configuración (TGW, Network Firewall, Config, Security Hub); soporta GovCloud | Sólo Control Tower: menos cobertura regulatoria. LZA no da cumplimiento por sí sola |
| R1.6 | Limitar a los **principals** de la org (Regiones, no salir de la org, no apagar CloudTrail) | **SCP** | Máximo de permisos de usuarios y roles de cuentas miembro, incluido su root | RCP: actúa sobre recursos |
| R1.7 | Impedir que identidades **externas** accedan a recursos de la org, o exigir HTTPS | **RCP** (servicios soportados, p. ej. S3, STS, KMS, SQS, Secrets Manager, DynamoDB, ECR, Bedrock AgentCore) | Aplica a todo principal que accede a recursos de cuentas miembro, externos y root incluidos | SCP: no aplica a principals de otras orgs. Bucket policy por bucket: no se impone ni escala |
| R1.8 | Configuración base de un servicio que persista aunque salgan APIs nuevas y alcance a service-linked roles (bloquear acceso público a VPC, Allowed AMIs) | **Declarative policy** (EC2) | Se impone en el control plane del servicio; rige a service-linked roles; al desacoplarla el atributo vuelve al estado previo | SCP de deny: no cubre service-linked roles y hay que actualizarla con cada API |
| R1.9 | Backups, tags, opt-out de IA, Guardrails o activación de Security Hub / GuardDuty / Inspector / S3 en toda la org | Políticas de gestión de Organizations (Backup, Tag, AI opt-out, **Bedrock**, Security Hub, Security Hub CSPM, Inspector, GuardDuty, S3, Upgrade rollout) | Se heredan por OU y llegan solas a cuentas nuevas | Configuración cuenta por cuenta: deriva |
| R1.10 | Acceso humano a muchas cuentas | **IAM Identity Center** con IdP externo (SAML 2.0 + SCIM), permission sets, ABAC, admin delegado; root de miembros gestionado centralmente | Credenciales temporales y alta/baja en un punto. Multi-Region desde 2026-02-02 | Usuarios IAM con access keys por cuenta |
| R1.11 | Workloads fuera de AWS que llaman APIs de AWS | **IAM Roles Anywhere** (X.509) | Credenciales temporales | Access keys estáticas en servidores |
| R1.12 | Perímetro de datos | **Identidad:** RCP + VPC endpoint policies con `aws:PrincipalOrgID` (y `aws:PrincipalIsAWSService`). **Recurso:** SCP + endpoint policies con `aws:ResourceOrgID`. **Red:** SCP con `aws:SourceIp` / `aws:SourceVpc` / `aws:ViaAWSService`; RCP como defensa en profundidad | Mapeo oficial de *Building a Data Perimeter on AWS* | Sólo bucket policies o sólo SCP: quedan abiertas dos dimensiones |
| R1.13 | Logs y configuración centrales | Organization trail → **Log Archive** (S3 con Object Lock, WORM); análisis en **CloudWatch Unified Data Store** en Security Tooling (primaria del SRA 2026); **Security Lake** como alternativa (OCSF, suscriptores); Config aggregator | SRA 2026 prefiere CloudWatch | Logs en la cuenta del workload: el atacante los borra. CloudTrail Lake: Maintenance → CloudWatch |

### 1.2 Anti-patrones

- Workloads en la management account esperando que las SCP los protejan.
- SCP o RCP en la raíz sin probar en Policy Staging; quitar `FullAWSAccess` sin reemplazo (fallan todas las acciones de los miembros).
- SCP para frenar a externos que leen un bucket (es RCP). Error típico de examen: confundir el sujeto de cada política.
- Creer que SCP, RCP o declarative policies **otorgan** permisos: sólo limitan.
- Limitar service-linked roles con SCP o RCP (no los afectan); esperar que una RCP alcance AWS managed keys de KMS (no aplica).
- Endpoint policy que compara `aws:ResourceOrgID` con el org ID del llamante en vez del ID propio escrito (un externo pasa con su propia org).
- Audit Manager (→ Config Conformance Packs) o Simple AD (→ AWS Managed Microsoft AD) en diseños nuevos.

### 1.3 Skills SAP-C03

`Skill 2.1.1`, `2.1.3`, `2.1.4`, `2.1.5`, `2.3.1`, `2.3.2`, `2.3.3`, `2.3.4`, `2.3.5`, `2.4.2`, `2.4.4`, `3.3.3`, `5.1.2`.

### 1.4 Fuentes

- Organizing Your AWS Environment (2025-04-30): https://docs.aws.amazon.com/whitepapers/latest/organizing-your-aws-environment/organizing-your-aws-environment.html · OUs: …/recommended-ous-and-accounts.html
- WA Cloud Foundations (2026-11-16): https://docs.aws.amazon.com/wellarchitected/latest/framework/cloud-foundations.html
- Control Tower LZ v4.0: https://docs.aws.amazon.com/controltower/latest/userguide/landing-zone-v4-migration-guide.html · LZA: https://docs.aws.amazon.com/solutions/latest/landing-zone-accelerator-on-aws/solution-overview.html
- Base `https://docs.aws.amazon.com/organizations/latest/userguide/`: `orgs_manage_policies_scps.html` · `orgs_manage_policies_rcps.html` · `orgs_manage_policies_declarative_policies.html` · `orgs_manage_policies.html` · `orgs_best-practices.html`
- Identity Center: https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html
- Data perimeter: https://docs.aws.amazon.com/whitepapers/latest/building-a-data-perimeter-on-aws/perimeter-overview.html
- SRA (2026-10-30): https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture/introduction.html

### 1.5 Verificar en vivo

Tamaño y cantidad de SCP/RCP por destino; servicios que soportan RCP; atributos de declarative policies; versión vigente de la LZ de Control Tower y de LZA; Regiones de Identity Center; cuotas de Organizations.

---

## 2. Redes

### 2.1 Reglas de decisión

| ID | Si | → Elegir | Porque | Descartada: trade-off |
|---|---|---|---|---|
| R2.1 | Plan de direcciones multi-cuenta y multi-Region | **VPC IPAM** con pools jerárquicos (global → Region → entorno), desde la cuenta Network, compartido por RAM; CIDRs sin solapamiento | Sin solapamientos se puede rutear por TGW, peering e híbrido | Planilla manual: solapamientos que obligan a NAT o rediseño |
| R2.2 | VPC conectada a TGW | Subredes por capa en varias AZ y una subred pequeña dedicada por AZ para el attachment (la doc da `/28` de ejemplo), NACL abierta | Best practice de TGW | Attachment en subredes de workload: rutas y NACL mezcladas |
| R2.3 | Pocas VPCs, punto a punto | **VPC peering** | Simple, sin componente intermedio | No escala (malla n²), no transitivo, sin CIDR solapados y **Network Firewall no inspecciona peering** |
| R2.4 | Muchas VPCs y cuentas en 1–pocas Regiones, ruteo transitivo, híbrido central | **Transit Gateway** hub-and-spoke: uno por Region, ASN único, peering inter-Region, compartido por RAM, pocas route tables | Transitivo y segmentado; HA por diseño (no hace falta un segundo TGW para HA) | Cloud WAN: complejidad extra para 1–2 Regiones |
| R2.5 | Red global en muchas Regiones y sitios, segmentación como política | **Cloud WAN** (core network policy JSON, segments, network function groups) | Malla automática entre core network edges; segmentos tipo VRF globales; inserción de firewall por política | TGW con peering manual: rutas a sincronizar Region por Region. Ojo: home Region de datos de uso = US West (Oregon) |
| R2.6 | Exponer **un servicio** a otras cuentas o VPCs, unidireccional, CIDR solapados o SaaS | **PrivateLink** (endpoint service tras NLB; resource endpoints) | Sin ruteo entre redes | Peering o TGW: exponen la red completa y exigen CIDR únicos |
| R2.7 | Servicio a servicio (HTTP/gRPC/TCP) entre muchas cuentas con autorización IAM, o mesh en EKS | **VPC Lattice** (service network, auth policies, resource gateway/configuration para RDS, IP o dominio) | CIDR solapados, auth por servicio y por service network, afinidad de AZ y **sin cargo inter-AZ**; on-prem vía VPC endpoint de tipo service network. Reemplaza a App Mesh en EKS | TGW + NLB por servicio: sin autorización por request. Sólo ECS: **Service Connect** (cross-account con namespaces de Cloud Map compartidos por RAM, misma Region) |
| R2.8 | Egress a internet de muchas VPCs con inspección | VPC de egress central (NAT GW + IGW) tras TGW con Network Firewall | Un punto de control, menos NAT GW | NAT por VPC: sin inspección central. Egress central con firewall en TGW paga **doble** procesamiento de TGW |
| R2.9 | Inspección este-oeste o de egress con TGW | **Network Firewall con attachment nativo a TGW** (tipo routed) | AWS gestiona la VPC del firewall; appliance mode siempre activo; rutas estáticas en TGW | Inspection VPC propia: appliance mode a mano. **No** sirve con Cloud WAN (allí: network function groups) ni con firewall NAT/Proxy; no recomendado para ingress central |
| R2.10 | Firewalls de terceros en línea | **Gateway Load Balancer** + endpoints GWLB | Inserción transparente y escalable | Appliances tras NLB/ALB: rompen transparencia y simetría |
| R2.11 | S3 o DynamoDB desde VPC | **Gateway endpoint** (route table, misma Region) | Sin cargo; saca el tráfico del NAT GW | NAT GW: procesamiento por GB. Desde on-prem u otra VPC: interface endpoint |
| R2.12 | Muchas VPCs usan las mismas APIs de AWS | Interface endpoints centrales en una VPC compartida + private hosted zones asociadas a los spokes | Menos endpoints por pagar (whitepaper multi-VPC) | Endpoint por VPC: costo multiplicado |
| R2.13 | Híbrido para producción crítica | **DX Maximum Resiliency** (conexiones separadas en dispositivos separados en más de una ubicación) o **High** (una conexión en cada una de varias ubicaciones); BGP activo/activo | Resiste falla de dispositivo, fibra y ubicación | Una sola ubicación (aun con dos conexiones): sólo no críticos |
| R2.14 | Respaldo de DX | Site-to-Site VPN terminando en TGW | Recomendación oficial para críticos | AWS **no** la recomienda como backup de DX de más de 1 Gbps |
| R2.15 | Muchas VPCs sobre DX, cifrado | DX gateway + transit VIF → TGW; MACsec (puertos compatibles) o IPsec sobre DX | Una conexión lógica a muchas VPCs; DX no cifra por defecto | Private VIF por VPC: no escala |
| R2.16 | DNS híbrido | **Route 53 VPC Resolver** (antes "Route 53 Resolver"): inbound endpoints (on-prem → AWS), outbound + forwarding rules (AWS → on-prem) en la cuenta Network, reglas por RAM; private hosted zones cross-account; DNS Firewall | Resolución condicional sin DNS propio. Split-horizon: zona pública y privada con el mismo nombre | DNS en EC2: HA y escalado propios |
| R2.17 | IPv6 | Dual-stack primero; subredes IPv6-only con NAT64 + DNS64 para llegar a IPv4; egress-only IGW; pools IPv6 en IPAM (Amazon-owned, BYOIP o privados ULA/GUA) | Toda IPv4 pública se cobra; IPv6 evita NAT de salida | Sólo IPv4: costo de IPv4 y NAT. SG y NACL necesitan reglas IPv6 propias |
| R2.18 | Ruteo global multi-Region | Route 53 (latency, geolocation, geoproximity, weighted, failover); **Global Accelerator** (IPs anycast estáticas, TCP/UDP, failover sin TTL de DNS); **CloudFront** (HTTP con caché) | Cada uno cubre una capa | Sólo DNS: el failover depende del caché de los clientes |

### 2.2 Anti-patrones

- CIDRs solapados; malla de peering a escala; esperar inspección de Network Firewall en peering.
- Inspection VPC tras TGW sin appliance mode: ruteo asimétrico.
- Un NAT GW para una app multi-AZ (dependencia de AZ y cargos inter-AZ); S3 por NAT GW.
- DX de producción en una ubicación, o VPN como backup de DX grande.
- App Mesh (retirado) → VPC Lattice / ECS Service Connect.
- Error típico de examen: PrivateLink cuando se pide ruteo bidireccional entre redes, o TGW cuando hay CIDR solapados y se expone un solo servicio.

### 2.3 Skills SAP-C03

`Skill 1.1.7`, `1.3.1`, `1.3.4`, `1.4.1`, `1.4.2`, `1.4.3`, `1.4.4`, `1.4.5`, `2.3.3`, `3.2.2`, `3.2.4`.

### 2.4 Fuentes

- Multi-VPC (2024-04-17): https://docs.aws.amazon.com/whitepapers/latest/building-scalable-secure-multi-vpc-network-infrastructure/welcome.html · Connectivity Options (2023-04-05): https://docs.aws.amazon.com/whitepapers/latest/aws-vpc-connectivity-options/welcome.html
- Hybrid Networking Lens (2026-02-02): https://docs.aws.amazon.com/wellarchitected/latest/hybrid-networking-lens/hybrid-networking-lens.html
- TGW: https://docs.aws.amazon.com/vpc/latest/tgw/tgw-best-design-practices.html · …/tgw-nf-fw.html
- Cloud WAN: https://docs.aws.amazon.com/network-manager/latest/cloudwan/what-is-cloudwan.html · Lattice: https://docs.aws.amazon.com/vpc-lattice/latest/ug/what-is-vpc-lattice.html · PrivateLink: https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html
- IPAM: https://docs.aws.amazon.com/vpc/latest/ipam/what-it-is-ipam.html · IP e IPv6 en VPC: https://docs.aws.amazon.com/vpc/latest/userguide/vpc-ip-addressing.html
- Network Firewall: https://docs.aws.amazon.com/network-firewall/latest/developerguide/architectures.html · blog TGW attachment: https://aws.amazon.com/blogs/networking-and-content-delivery/deployment-models-for-aws-network-firewall-transit-gateway-attachment-and-multiple-vpc-endpoints/
- DX resiliency: https://aws.amazon.com/directconnect/resiliency-recommendation/ · VPC Resolver: https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver.html

### 2.5 Verificar en vivo

Cuotas de TGW, Cloud WAN y Lattice (attachments, rutas, ancho de banda); precios por hora y por GB de TGW, Cloud WAN, PrivateLink, NAT GW, Lattice e IPv4; velocidades de puerto DX y MACsec por ubicación; Regiones de Cloud WAN y del attachment nativo de Network Firewall; servicios con soporte IPv6-only.

---

## 3. Seguridad

### 3.1 Reglas de decisión

| ID | Si | → Elegir | Porque | Descartada: trade-off |
|---|---|---|---|---|
| R3.1 | Ubicar servicios de seguridad | Patrón **SRA**: Security Tooling = delegated admin de GuardDuty, Security Hub, Security Hub CSPM, Inspector, Macie, Detective, Access Analyzer, Firewall Manager; Log Archive = archivo inmutable; Network = inspección y DNS | Separa detección de operación y saca la administración de la management account | Todo en la management account |
| R3.2 | Detección en toda la org | GuardDuty (amenazas), Inspector (vulnerabilidades EC2, ECR, Lambda), Macie (datos sensibles en S3), con auto-enable | Cobertura automática de cuentas nuevas | Herramientas por cuenta: huecos |
| R3.3 | Priorizar riesgos | **Security Hub** unificado (GA 2025-12 [no verificado: fecha]; exposure findings, attack path graph, OCSF, unused access) + **Security Hub CSPM** para estándares (FSBP, CIS, PCI, NIST) | Correlaciona CSPM, GuardDuty, Inspector, Macie y Access Analyzer | Sólo CSPM: hallazgos sin correlación |
| R3.4 | Respuesta a incidentes | EventBridge → SSM Automation o Lambda; **AWS Security Incident Response** | Runbooks probados y respuesta gestionada | Respuesta manual por consola |
| R3.5 | Control de la llave, uso cross-account o auditoría por llave | **KMS customer managed key** con rotación automática; key policy que separa administradores de usuarios; `kms:ViaService`, encryption context | Control y trazabilidad | AWS managed key: no se comparte entre cuentas ni se controla su policy; las RCP no la alcanzan |
| R3.6 | Descifrar en otra Region sin re-cifrar | **KMS multi-Region keys** | Mismo material en varias Regiones | Usarlas por defecto: amplía el alcance de la llave |
| R3.7 | HSM dedicado exigido, o llave fuera de AWS | **CloudHSM** (o KMS custom key store sobre CloudHSM); **external key store (XKS)** si la llave no puede entrar a AWS | HSM single-tenant / soberanía | KMS estándar: HSM multi-tenant. XKS depende de la disponibilidad y latencia del gestor externo |
| R3.8 | Riesgo *harvest-now-decrypt-later* en tránsito | TLS híbrido **ML-KEM**: endpoints de KMS, ACM y Secrets Manager (2025-04-07, no-FIPS); SDKs y clientes al día; políticas TLS PQ en recursos propios (balanceadores, CloudFront) | AWS prioriza la confidencialidad de endpoints públicos | Esperar: el tráfico capturado hoy queda expuesto |
| R3.9 | Firmas de larga vida (firmware, código, raíces de confianza) | **KMS ML-DSA** (GA 2025-06-13; `ML_DSA_44/65/87`, `SIGN_VERIFY`, `ML_DSA_SHAKE_256`); restringir con `kms:KeySpec` | APIs `Sign`/`Verify` existentes | ECDSA/RSA: vulnerables a futuro. ML-DSA: firmas mucho más grandes |
| R3.10 | Plan PQC | Inventario → endpoints públicos → raíces de confianza → autenticidad. Datos en reposo con llaves simétricas de KMS: no re-cifrar (AWS los considera resistentes) | Orden del plan de AWS | Empezar por autenticación o re-cifrar todo |
| R3.11 | Certificados TLS | ACM públicos (ALB, CloudFront, API Gateway); **Private CA** para mTLS y PKI privada; políticas TLS 1.3 | Renovación gestionada | Certificados importados: renovación manual |
| R3.12 | Protección de borde web | **CloudFront + WAF** (managed rules, rate-based, Bot Control, `AWSManagedRulesAntiDDoSRuleSet` contra floods L7) + Shield Standard (incluido, L3/L4) | Capa L7 configurable más DDoS de red incluido | Sólo Shield: no inspecciona HTTP |
| R3.13 | App crítica que necesita equipo DDoS 24/7, protección de costos y diagnóstico | **Shield Advanced** (con web ACL para mitigación L7 automática) | DDoS Response Team y cost protection | Shield Standard: sin DRT |
| R3.14 | WAF y Shield Advanced impuestos en toda la org | **AWS Network Security Manager**: *"the service that is replacing AWS Firewall Manager"*; son servicios separados con precios distintos y Firewall Manager sigue operando ([doc](https://docs.aws.amazon.com/network-security-manager/latest/devguide/firewall-manager.html)). GA en us-east-1 desde 2026-09 ([What's New](https://aws.amazon.com/about-aws/whats-new/2026/09/network-security-manager-us-east-va/)): **verificar disponibilidad en las regiones objetivo**; si no está, Firewall Manager | Políticas centrales | Web ACL por cuenta: deriva |
| R3.15 | Origen tras CloudFront | S3 con Origin Access Control; ALB como VPC origin o restringido al managed prefix list de CloudFront | Nadie salta el WAF del borde | ALB abierto: bypass. WAF Classic: retirado → AWS WAF |
| R3.16 | Secretos | **Secrets Manager** (rotación, réplica multi-Region, cross-account con resource policy + CMK); Parameter Store para configuración | Rotación gestionada | Parameter Store para credenciales que rotan |
| R3.17 | Apps internas sin VPN / autorización fina en la app | **Verified Access** (identidad + postura por request) / **Verified Permissions** (Cedar) | Zero-trust por app / políticas externalizadas | Client VPN: acceso de red amplio. Permisos en código: difíciles de auditar |
| R3.18 | Evidencia de cumplimiento | AWS Artifact + Config Conformance Packs + estándares de Security Hub CSPM | Audit Manager está en Maintenance | Audit Manager |

### 3.2 Anti-patrones

- Compartir datos cifrados con AWS managed keys entre cuentas (imposible).
- Logs de auditoría en la cuenta del workload, sin Object Lock.
- Posponer TLS PQ o re-cifrar datos en reposo por PQC.
- Security Lake como opción por defecto (el SRA 2026 la deja secundaria frente a CloudWatch).
- Error típico de examen: Shield Advanced para SQLi/XSS (es WAF) o WAF para floods SYN/UDP (es Shield).

### 3.3 Skills SAP-C03

`Skill 1.1.11`, `1.4.3`, `2.1.2`, `2.1.4`, `2.2.1`, `2.2.2`, `2.2.3`, `2.2.4`, `2.3.2`, `2.3.5`, `2.3.6`, `2.4.1`, `2.4.3`, `2.4.5`, `2.4.6`.

### 3.4 Fuentes

- SRA y su historial: https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture/introduction.html · …/doc-history.html
- KMS best practices: https://docs.aws.amazon.com/prescriptive-guidance/latest/aws-kms-best-practices/introduction.html · Encryption: https://docs.aws.amazon.com/prescriptive-guidance/latest/encryption-best-practices/aws-cryptography-services.html
- PQC: https://aws.amazon.com/security/post-quantum-cryptography/ · plan: https://aws.amazon.com/blogs/security/aws-post-quantum-cryptography-migration-plan/ · ML-DSA (2025-06): https://aws.amazon.com/about-aws/whats-new/2025/06/aws-kms-post-quantum-ml-dsa-digital-signatures/
- Security Hub: https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub-v2.html · CSPM: …/what-is-securityhub.html · Security IR: https://docs.aws.amazon.com/security-ir/latest/userguide/what-is.html
- WAF or Shield? (2026-11-23): https://docs.aws.amazon.com/decision-guides/latest/decision-guides/waf-or-shield.html · DDoS (rev. 2026-08): https://docs.aws.amazon.com/whitepapers/latest/aws-best-practices-ddos-resiliency/
- Verified Access: https://docs.aws.amazon.com/verified-access/latest/ug/what-is-verified-access.html · Verified Permissions: https://docs.aws.amazon.com/verifiedpermissions/latest/userguide/what-is-avp.html
- CloudWatch unified data: https://aws.amazon.com/cloudwatch/features/unified-data-and-telemetry/ · Security Lake: https://docs.aws.amazon.com/security-lake/latest/userguide/what-is-security-lake.html

### 3.5 Verificar en vivo

Cuotas de request de KMS; endpoints y Regiones con ML-KEM y ML-DSA; políticas TLS PQ de ELB y CloudFront; WCU y precios de WAF; precio de Shield Advanced; disponibilidad de Network Security Manager; planes de GuardDuty e Inspector por Region.

---

## 4. Resiliencia y DR

### 4.1 Las 4 estrategias

Costo y complejidad crecen hacia abajo; RTO/RPO bajan. Órdenes de magnitud de la Figura 6 del whitepaper: horas / decenas de minutos / minutos / casi tiempo real [no verificado en texto: sale de la figura].

| Estrategia | Región de DR | Cuándo |
|---|---|---|
| Backup & restore | Backups (copia cross-Region y cross-account); infraestructura recreada con IaC | Pérdida o corrupción de datos; desastre = pérdida de un data center en workload multi-AZ bien arquitecturado |
| Pilot light | Datos replicados en vivo e infraestructura core; servidores de app apagados (mejor: no desplegados, listos en IaC) | Desastre de Region o regulación con presupuesto bajo (DRS usa este modelo) |
| Warm standby | Copia reducida pero **funcional**: atiende de inmediato, sólo falta escalar | RTO menor; permite pruebas continuas |
| Multi-site active/active (o hot standby) | Entorno completo en varias Regiones | RTO casi cero; la corrupción igual exige backups (RPO > 0) |

### 4.2 Reglas de decisión

| ID | Si | → Elegir | Porque | Descartada: trade-off |
|---|---|---|---|---|
| R4.1 | Elegir estrategia | La más barata que cumpla RTO, RPO y regulación | Cada salto multiplica costo y complejidad | Multi-site para RTO de horas |
| R4.2 | Pilot light vs warm standby | Pilot light no procesa sin acción previa (encender, desplegar, escalar); warm standby atiende ya, a capacidad reducida | Distinción textual del whitepaper | — |
| R4.3 | Ejecutar un failover | Sólo **data plane**: health checks de Route 53, **ARC routing controls** (con safety rules) | Los data planes tienen metas de disponibilidad más altas | Cambiar pesos de Route 53 o traffic dials de Global Accelerator: control plane |
| R4.4 | El standby debe aguantar el pico sin depender de nada | **Hot standby** (capacidad completa pre-aprovisionada) | Estáticamente estable | Escalar con Auto Scaling en el evento: depende del control plane de EC2 |
| R4.5 | Sobrevivir a la pérdida de una AZ | **Static stability**: capacidad pre-aprovisionada en las AZ restantes | Recuperación sin control plane | Reemplazar instancias en el evento |
| R4.6 | Recuperación que toca servicios globales | Nada del control plane ni de la consola de servicios globales (IAM, Organizations, Route 53, CloudFront, Shield Advanced en us-east-1; ARC, Global Accelerator, Network Manager en us-west-2); roles y registros creados antes; endpoints regionales de STS | *Fault Isolation Boundaries* (2026-10-29). Route 53 tiene control plane de standby en us-west-2 para registros públicos (desde 2025-12) | Crear roles, registros DNS o buckets durante el evento |
| R4.7 | Falla parcial o gris en una AZ | **ARC zonal shift** (manual, temporal, expiración extensible de hasta tres días) o **zonal autoshift** (AWS mueve el tráfico según su telemetría) | Aísla la AZ sin redeploy | Esperar a que AWS resuelva |
| R4.8 | Failover multi-Region orquestado y multi-cuenta | **ARC Region switch** (planes) | Coordina bases, cómputo y DNS de forma observable | Runbooks manuales. ARC Readiness Check: Maintenance |
| R4.9 | Validar RTO/RPO y descubrir dependencias | **Resilience Hub** (classic: políticas RTO/RPO; next-gen 2026-05: descubrimiento de dependencias, modos de falla con GenAI, pruebas por fault boundary) | Evaluación continua | Revisión manual puntual |
| R4.10 | Probar fallas | **FIS**: experiment templates con hipótesis de estado estable y stop conditions (alarmas) | Chaos engineering seguro | Descubrir la falla en un incidente real |
| R4.11 | Ransomware y borrado | AWS Backup con **Vault Lock** (compliance), **logically air-gapped vault**, copia cross-account y cross-Region, backup policies de Organizations, restore testing; **S3 Object Lock**; **EBS snapshot lock** | Copias inmutables fuera de la cuenta comprometida | Réplica continua sola: replica la corrupción |
| R4.12 | Servidores (EC2, on-prem u otra nube) con RPO de segundos | **Elastic Disaster Recovery** | Replicación continua por bloques | Backups periódicos. CloudEndure DR: retirado |
| R4.13 | Multi-AZ vs multi-Region | Multi-AZ por defecto; multi-Region sólo si RTO/RPO, alcance del desastre o regulación lo exigen; celdas para acotar el radio de impacto | Multi-Region duplica costo y operación | Multi-Region "por si acaso" |
| R4.14 | Escrituras activo/activo | *Write global* (Aurora Global Database, write forwarding), *write local* (DynamoDB global tables, last writer wins) o *write partitioned* (por clave) | Patrones del whitepaper | Escribir en todas partes sin estrategia de conflictos |
| R4.15 | Contenedores con HA y DR | Clusters EKS o servicios ECS por Region (celdas), despliegue idéntico por pipeline o GitOps, ruteo con Route 53 o Global Accelerator | Aislamiento por cluster | Un cluster único: un dominio de falla |

### 4.3 Replicación por servicio

| Servicio | HA en la Region | Cross-Region |
|---|---|---|
| S3 | Multi-AZ (salvo One Zone) | CRR (RTC), bidireccional; Multi-Region Access Points con failover controls de data plane |
| EBS | Una AZ | Copia de snapshots; Data Lifecycle Manager |
| EFS | Regional | EFS replication |
| RDS | Multi-AZ | Read replica (promoción de minutos con reinicio) |
| Aurora | Almacenamiento multi-AZ | **Global Database**: lag típico menor a un segundo; promoción en menos de un minuto |
| DynamoDB | Regional; PITR | **Global tables** multi-activo; modo de consistencia fuerte multi-Region [no verificado] |
| ElastiCache / DocumentDB | Multi-AZ | Global Datastore / global clusters |
| EC2 / servidores | ASG multi-AZ | DRS; AMIs copiadas |

### 4.4 Anti-patrones

- Auto Scaling, creación de recursos o consolas globales en la ruta de recuperación.
- Backups sólo en la misma cuenta y Region; réplica sin puntos en el tiempo.
- DR sin pruebas.
- Error típico de examen: confundir RTO (tiempo) con RPO (pérdida de datos), o pilot light con warm standby.

### 4.5 Skills SAP-C03

`Skill 1.5.4`, `3.2.3`, `3.4.4`, `4.2.1`, `4.2.2`, `4.2.3`, `4.2.4`, `4.2.5`, `4.2.6`, `4.3.1`, `4.3.2`, `4.3.3`, `4.3.4`, `4.3.5`, `5.4.4`.

### 4.6 Fuentes

- DR (2021-02-12, rev. 2022-04-01): https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html
- Fault Isolation Boundaries (2026-10-29): https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/abstract-and-introduction.html · …/static-stability.html · …/global-services.html
- Builders' Library, static stability: https://builder.aws.com/content/3K9SiqiJ369TGkkGzqPM95BuYWI/static-stability-using-availability-zones
- ARC: https://docs.aws.amazon.com/r53recovery/latest/dg/what-is-route53-recovery.html · …/region-switch.html · …/arc-readiness-availability-change.html
- Resilience Hub: https://docs.aws.amazon.com/resilience-hub/latest/userguide/what-is.html · …/next-gen-what-is.html · FIS: https://docs.aws.amazon.com/fis/latest/userguide/what-is.html
- Air-gapped vault: https://docs.aws.amazon.com/aws-backup/latest/devguide/logicallyairgappedvault.html · DRS: https://docs.aws.amazon.com/drs/latest/userguide/what-is-drs.html
- Cell-based (2023-09-20): https://docs.aws.amazon.com/wellarchitected/latest/reducing-scope-of-impact-with-cell-based-architecture/reducing-scope-of-impact-with-cell-based-architecture.html · Reliability (2026-11-16): https://docs.aws.amazon.com/wellarchitected/latest/framework/reliability.html

### 4.7 Verificar en vivo

Lags, RPO publicados y número de Regiones secundarias por servicio; recursos soportados por zonal shift/autoshift y Region switch; acciones de FIS; disponibilidad de Resilience Hub next-gen; recursos de AWS Backup, Vault Lock y air-gapped vault por Region; cuotas en la Region de DR.

---

## 5. Migración

### 5.1 Reglas de decisión

| ID | Si | → Elegir | Porque | Descartada: trade-off |
|---|---|---|---|---|
| R5.1 | Descubrimiento, dependencias y plan por olas | **AWS Transform** (discovery, planificación con grupos y olas, landing zone, red, rehost) | Reemplaza a Migration Hub y ADS (Maintenance desde 2025-11-07); sin cargo adicional | Migration Hub / ADS |
| R5.2 | Caso de negocio o licencias | Migration Evaluator (TCO); Optimization and Licensing Assessment | Base cuantitativa | DMS Fleet Advisor: retirado |
| R5.3 | Migración grande | Rehost, replatform, relocate y retire; modernizar **después** | La guía de large migrations desaconseja refactor masivo durante la migración | Refactor de todo: lo más complejo y costoso |
| R5.4 | App sin uso / con residencia, dependencia o mainframe sin evaluar / reemplazable por SaaS | **Retire** / **Retain** por ahora / **Repurchase** | Casos de uso oficiales | Migrar todo: se paga por apps muertas |
| R5.5 | Servidores físicos, virtuales u otra nube sin cambios | **AWS Transform MGN** (replicación, pruebas, cutover; APIs de Application Migration Service); VMware / Hyper-V / bare metal a EC2 por el flujo agéntico de AWS Transform | Migración masiva con poco downtime | SMS y CloudEndure: retirados. VM Import/Export: imágenes sueltas |
| R5.6 | Gestionado con cambios menores | **Replatform** (SQL Server → RDS, VMs → contenedores, Windows → Linux, Graviton) | Menos operación sin reescribir | Rehost: sin ahorro operativo |
| R5.7 | Monolito que frena el negocio | **Refactor** incremental con strangler fig (API Gateway, ALB o CloudFront enrutan al servicio nuevo) | Menos riesgo que un big bang | Refactor Spaces: Maintenance |
| R5.8 | Mainframe (z/OS, GS21) / .NET Framework a Linux | **AWS Transform** (agentes de mainframe y .NET) | Reemplazo oficial | M2 runtimes, Porting Assistant, App2Container: Maintenance |
| R5.9 | Base homogénea, poco downtime | Herramientas nativas o **DMS** full load + CDC; **DMS Serverless** | CDC sincroniza hasta el cutover | Dump/restore: downtime largo |
| R5.10 | Base heterogénea | **DMS Schema Conversion** (consola, GenAI) o SCT + DMS | DMS no convierte esquema ni código | Sólo DMS |
| R5.11 | Archivos en línea | **DataSync** (NFS, SMB, HDFS, objetos → S3, EFS, FSx), mejor sobre DX | Transferencia verificada | Scripts propios |
| R5.12 | Acceso híbrido continuo / socios por SFTP, FTPS o AS2 | **Storage Gateway** / **Transfer Family** | Caché local / protocolos gestionados | DataSync mueve, no sirve. SFTP en EC2 |
| R5.13 | Mucho volumen sin ancho de banda | **Data Transfer Terminal** | Snow Family cerrada | Snowball / Snowmobile (edge: Outposts) |
| R5.14 | Plan de olas | Agrupar por dependencia (lo conversador junto), olas piloto primero, landing zone antes de la ola 1, runbooks de cutover y rollback; MAP: assess / mobilize / migrate & modernize | Menos latencia híbrida y riesgo | Migrar por servidor sin mapa de dependencias |

### 5.2 Anti-patrones

- Migration Hub, ADS, Snowball, SMS o CloudEndure.
- Lift-and-shift sin rightsizing posterior (Compute Optimizer).
- Mover la app y dejar on-prem la base con la que conversa.
- Error típico de examen: refactor para "migrar rápido cientos de servidores" (es rehost con MGN).

### 5.3 Skills SAP-C03

`Skill 1.3.2`, `1.3.3`, `4.1.1`, `4.1.2`, `4.1.3`, `4.1.4`, `4.1.5`, `4.1.6`.

### 5.4 Fuentes

- 7 Rs: https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html (aún cita Porting Assistant y App2Container: hoy → AWS Transform)
- Migration Lens (2024-01-24, anterior a AWS Transform): https://docs.aws.amazon.com/wellarchitected/latest/migration-lens/migration-lens.html
- AWS Transform: https://docs.aws.amazon.com/transform/latest/userguide/what-is-service.html · MGN: https://docs.aws.amazon.com/mgn/latest/ug/what-is-mgn.html · Migration Hub: https://docs.aws.amazon.com/migrationhub/latest/ug/migrationhub-availability-change.html
- DMS: https://docs.aws.amazon.com/dms/latest/userguide/Welcome.html · …/CHAP_SchemaConversion.html · …/CHAP_Serverless.html
- DataSync: https://docs.aws.amazon.com/datasync/latest/userguide/what-is-datasync.html · DTT: https://docs.aws.amazon.com/datatransferterminal/latest/userguide/what-is-dtt.html · Transfer Family: https://docs.aws.amazon.com/transfer/latest/userguide/what-is-aws-transfer-family.html
- Migration Evaluator: https://aws.amazon.com/migration-evaluator/ · OLA: https://aws.amazon.com/optimization-and-licensing-assessment/ · MAP: https://aws.amazon.com/migration-acceleration-program/

### 5.5 Verificar en vivo

Plataformas origen y Regiones de AWS Transform y MGN; sistemas operativos de MGN; motores y versiones de DMS y Schema Conversion; ubicaciones de Data Transfer Terminal; rendimiento de DataSync.

---

## 6. Cómputo, aplicaciones e integración

### 6.1 Reglas de decisión

| ID | Si | → Elegir | Porque | Descartada: trade-off |
|---|---|---|---|---|
| R6.1 | Orquestador AWS-native con menos operación | **ECS** | Sin control plane de Kubernetes; blue/green, linear y canary nativos | EKS: más flexibilidad, más operación |
| R6.2 | API y ecosistema Kubernetes, portabilidad | **EKS** (con **Auto Mode** para no gestionar nodos) | Estándar abierto; Auto Mode gestiona cómputo, almacenamiento y red con Karpenter | EKS en Fargate: la Decision Guide recomienda Auto Mode para bajo overhead |
| R6.3 | Cómputo para ECS | **Fargate** (serverless, ENI por tarea; sin GPU, tarea acotada) / **ECS Managed Instances** (GPU, familias específicas; AWS gestiona las EC2) / EC2 propias | Cuánto del cómputo gestiona AWS | EC2 propias sin necesidad: operación total |
| R6.4 | Web app o API desde una imagen, sin gestionar infraestructura | **ECS Express Mode** (servicio Fargate + ALB HTTPS + autoscaling + monitoreo; sin cargo propio) | Reemplazo oficial de App Runner | App Runner: cerrado desde 2026-04-30. Express Mode exige imagen: agregar build a ECR si se desplegaba desde código |
| R6.5 | Evento corto, tráfico en picos | **Lambda** | Escala por request; tope de 15 minutos por invocación | Fargate: procesos largos, tráfico estable, puertos propios |
| R6.6 | Flujo multi-paso en código con esperas largas y callbacks (aprobación humana) | **Lambda durable functions** (checkpoint/replay; hasta un año en invocación asíncrona) | Durabilidad sin orquestador aparte | Step Functions: si se quiere flujo visual, integraciones directas o auditoría por estado |
| R6.7 | Orquestación auditable y larga / muchos flujos cortos de alto volumen | **Step Functions Standard** / **Express** | Standard: historial completo, exactly-once; Express: menor costo por ejecución [verificar semántica y duraciones en vivo] | Express para esperas largas; Standard a gran volumen |
| R6.8 | Buffer entre productor y consumidor que hace polling | **SQS**: standard (orden best-effort, al menos una vez → consumidores idempotentes), FIFO (orden por message group + deduplicación), fair queues contra noisy neighbors multi-tenant | Absorbe picos; DLQ y redrive | SNS solo: no retiene para consumidores lentos |
| R6.9 | Fan-out push a muchos suscriptores | **SNS** (+ SQS por suscriptor, filtros; FIFO si hay orden) | Push con filtrado | Polling desde cada consumidor |
| R6.10 | Ruteo por contenido entre servicios, SaaS y cuentas | **EventBridge** (reglas, archivo y replay, destinos cross-account, Pipes con filtro y enriquecimiento, Scheduler) | Desacople por contenido | SNS: filtrado más limitado |
| R6.11 | Eventos cross-account y cross-Region | Bus central en cuenta hub con resource policy (`aws:PrincipalOrgID`), reglas que reenvían a buses de otras cuentas o Regiones | Event forwarding gobernado | Llamadas directas entre cuentas |
| R6.12 | Streaming con orden por clave, replay y consumidores independientes | **Kinesis Data Streams** (orden por shard/partition key) o **MSK** (Kafka; Express brokers, Serverless) | Retención y relectura | SQS: borra al procesar, sin replay |
| R6.13 | App heredada con JMS, AMQP, MQTT, STOMP u OpenWire | **Amazon MQ** | Migra sin reescribir el cliente | SQS/SNS: cambiar código |
| R6.14 | Ingress HTTP con path/host, OIDC, gRPC, WAF | **ALB** (en EKS vía AWS Load Balancer Controller) | Capa 7 | NLB: sin L7. Classic LB: generación previa |
| R6.15 | TCP/UDP/TLS, IP estática, rendimiento extremo, proveedor PrivateLink | **NLB** | Capa 4 | ALB: sin IP estática ni endpoint service |
| R6.16 | API con API keys, planes de uso, validación, caché o API privada / proxy simple con JWT / tiempo real bidireccional | **API Gateway REST** / **HTTP API** / **WebSocket API** | Gestión de API según necesidad | ALB directo: sin cuotas por cliente ni validación |
| R6.17 | Lógica en el borde | **CloudFront Functions** (ligera: headers, redirects); **Lambda@Edge** (red, eventos de origen, cuerpo) | La más ligera que alcance | Lambda@Edge para todo: latencia y costo |
| R6.18 | Multi-tenant | **Silo** (cuenta o stack por tenant), **pool** (tenant context en claims de Cognito, row-level security, ABAC con session tags, llave KMS por tenant) o **bridge**; estado fuera del cómputo (DynamoDB, ElastiCache, S3) | Aislamiento vs costo por tier | Pool sin contexto de tenant en cada capa: fuga. Sesión en memoria local |
| R6.19 | Autoscaling | Lambda reserved/provisioned concurrency; ECS service auto scaling; EKS HPA + Karpenter o Cluster Autoscaler; Application Auto Scaling; predictive scaling en ASG | Mecanismo nativo por servicio | Escalar a mano |
| R6.20 | Cómputo híbrido | ECS Anywhere / EKS Hybrid Nodes (control plane en AWS); EKS Anywhere (control plane propio); **Outposts** (hardware AWS on-prem); **Local Zones** (latencia cerca de una metrópoli) | Según dónde viven control plane y hardware | Todo en la Region: latencia o residencia |
| R6.21 | Imágenes de contenedor | **ECR**: escaneo (enhanced con Inspector), lifecycle policies, Archive storage class, replicación cross-Region/cross-account | Seguridad y costo | Registro propio |

### 6.2 Anti-patrones

- Lambda para procesos largos o carga estable alta; cadenas síncronas de Lambdas.
- Asumir exactly-once u orden en SQS standard; colas y suscripciones sin DLQ.
- App Runner (→ ECS Express Mode) o App Mesh (→ Service Connect / Lattice).
- Error típico de examen: NLB cuando se pide ruteo por path, o ALB cuando se pide IP estática o PrivateLink; AppSync como respuesta de examen (estado ambiguo en C03, research/01 §4.1).

### 6.3 Skills SAP-C03

`Skill 1.1.1` a `1.1.13`, `1.3.3`, `1.3.5`, `2.1.2`, `3.1.2`, `5.4.3`, `5.4.4`.

### 6.4 Fuentes

- Containers (2026-11-11): https://docs.aws.amazon.com/decision-guides/latest/decision-guides/choosing-aws-container-service.html · ECS Express Mode: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-overview.html · App Runner: https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html · Service Connect cross-account: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect-shared-namespaces.html
- Application integration (2026-11-24): https://docs.aws.amazon.com/decision-guides/latest/decision-guides/application-integration-on-aws-how-to-choose.html · SQS/SNS/EventBridge (2024-09): …/sns-or-sqs-or-eventbridge.html · Fargate or Lambda (2026-08): …/fargate-or-lambda.html
- Lambda durable functions: https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html
- Step Functions workflow types: https://docs.aws.amazon.com/step-functions/latest/dg/choosing-workflow-type.html [no verificado: URL no abierta]
- SaaS Lens (2023-04-04): https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/saas-lens.html

### 6.5 Verificar en vivo

Límites de Lambda (memoria, payload, concurrencia); tamaño de tarea Fargate; timeouts y payloads de API Gateway; tamaño de mensaje SQS/SNS/EventBridge; retención de SQS y Kinesis; duraciones de Step Functions; Regiones de ECS Express Mode y Managed Instances.

---

## 7. Datos y analítica

### 7.1 Reglas de decisión

| ID | Si | → Elegir | Porque | Descartada: trade-off |
|---|---|---|---|---|
| R7.1 | Relacional, joins, ACID, motor conocido | **RDS** (Multi-AZ) o **Aurora** (almacenamiento multi-AZ, Global Database, Serverless v2, I/O-Optimized si el I/O pesa) | SQL completo | DynamoDB: obliga a modelar por patrón de acceso |
| R7.2 | Clave-valor a escala, latencia estable, patrones conocidos | **DynamoDB** (on-demand si es impredecible; provisioned + auto scaling si es predecible); **DAX** para lectura en microsegundos | Serverless y horizontal | RDS: escala vertical |
| R7.3 | SQL distribuido activo-activo multi-Region | Aurora DSQL | Escrituras en varias Regiones | Fuera de la lista in-scope de C03 |
| R7.4 | Caché / base primaria en memoria y durable | **ElastiCache** (Valkey, Redis OSS, Memcached; lazy loading o write-through) / **MemoryDB** | Latencia / durabilidad multi-AZ | ElastiCache como fuente de verdad |
| R7.5 | Documentos MongoDB / grafos / Cassandra / series temporales / búsqueda | **DocumentDB** / **Neptune** / **Keyspaces** / **Timestream for InfluxDB** / **OpenSearch** | Motor de propósito específico | Timestream LiveAnalytics y CloudSearch: Maintenance. QLDB: retirado → Aurora PostgreSQL |
| R7.6 | Data warehouse | **Redshift** (Serverless o provisionado); **Redshift Spectrum** sobre S3 | Columnar y MPP | Athena sola: mejor para ad hoc |
| R7.7 | Vector store para RAG | Según la Decision Guide (2026-10): RAG gestionado (Bedrock KB), búsqueda (OpenSearch Serverless), operacional (Aurora PostgreSQL pgvector), memoria (MemoryDB / ElastiCache), bajo costo (S3 Vectors [no verificado]) | Reusar la base que ya opera el equipo si cumple | Base vectorial nueva sin necesidad |
| R7.8 | Almacenamiento por patrón | S3 (objetos); **EBS** (bloque en una AZ; gp3 con IOPS y throughput independientes; io2 para IOPS altas); **EFS** (NFS compartido, lifecycle a IA/Archive); **FSx** (Windows SMB/AD, Lustre HPC con S3, NetApp ONTAP multiprotocolo, OpenZFS) | Cada uno cubre un protocolo | EBS como filesystem compartido |
| R7.9 | Lakehouse en S3 | **Apache Iceberg**; **S3 Tables** (table buckets con compactación, snapshots y borrado de huérfanos automáticos; namespace `s3tables`; integración con Glue Data Catalog) | Mantenimiento gestionado y más TPS | Iceberg en bucket general: mantenimiento manual |
| R7.10 | Gobierno del lake | **Glue Data Catalog** + **Lake Formation** (columna, fila, celda; LF-Tags; cross-account vía RAM); motores Athena, Spectrum, EMR | Un plano de permisos para todos los motores | Bucket policies por consumidor |
| R7.11 | Colaborar con terceros sin entregar datos crudos | **Clean Rooms** (reglas de análisis, privacidad diferencial, cómputo criptográfico [no verificado: detalle de features]) | Cada parte conserva sus datos | Copiar datos al socio |
| R7.12 | Streaming de punta a punta | **KDS** o **MSK** → **Managed Service for Apache Flink** o Lambda → **Data Firehose** a S3, Redshift, OpenSearch o tablas Iceberg | Pipeline gestionado | Kinesis Data Analytics for SQL: retirado |
| R7.13 | ETL batch | **Glue** (Spark serverless); **EMR** / EMR Serverless; **AppFlow** (SaaS → AWS) | Control vs operación | Glue Ray: Maintenance. Data Pipeline: cerrado → Glue |
| R7.14 | Pipeline serverless | KDS → Lambda/Firehose → S3 (Iceberg) → Glue Data Catalog → Athena | Sin servidores en ningún tramo | Clúster permanente para cargas esporádicas |
| R7.15 | BI | Amazon Quick (ex QuickSight, con SPICE) | Nombre actual en la doc de S3 Tables | — |

### 7.2 Anti-patrones

- DynamoDB con scans ad hoc; RDS como key-value sin límite.
- Lake con muchos archivos chicos sin compactación.
- S3 Select / Glacier Select (Maintenance) → Athena.
- Error típico de examen: DAX para RDS (DAX es sólo DynamoDB), o ElastiCache como base durable.

### 7.3 Skills SAP-C03

`Skill 1.1.2`, `1.1.3`, `1.2.4`, `1.5.1`, `1.5.2`, `1.5.3`, `1.5.4`, `1.5.5`, `1.5.6`, `1.5.7`, `3.4.1`, `3.4.2`, `3.4.3`.

### 7.4 Fuentes

- Decision Guides, base `https://docs.aws.amazon.com/decision-guides/latest/decision-guides/`: `databases-on-aws-how-to-choose.html` (2026-11) · `choosing-aws-storage-service.html` (2026-11) · `analytics-on-aws-how-to-choose.html` (2026-11) · `vector-database-guide.html` (2026-10)
- S3 Tables: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables.html · Lake Formation: https://docs.aws.amazon.com/lake-formation/latest/dg/what-is-lake-formation.html
- Clean Rooms: https://docs.aws.amazon.com/clean-rooms/latest/userguide/what-is.html [no verificado: URL no abierta]
- Analytics Lens (2023-12-22): https://docs.aws.amazon.com/wellarchitected/latest/analytics-lens/analytics-lens.html

### 7.5 Verificar en vivo

Versiones de motores; límites de DynamoDB, Aurora y Serverless v2; cuotas y Regiones de S3 Tables; soporte de Lake Formation por motor; features de Clean Rooms; vector stores soportados por Knowledge Bases.

---

## 8. GenAI y agentes

### 8.1 Reglas de decisión

| ID | Si | → Elegir | Porque | Descartada: trade-off |
|---|---|---|---|---|
| R8.1 | Consumir o adaptar foundation models por API | **Bedrock** (Converse API para cambiar de modelo con menos código) | Sin infraestructura de inferencia | SageMaker AI: más control y operación |
| R8.2 | Modelo o contenedor de inferencia propio | **SageMaker AI endpoints**: real-time (latencia baja estable), serverless (intermitente, arranque en frío), asíncrono (payload grande, proceso largo), batch transform (offline) | Control de runtime y hardware | Entrenamiento y fine-tuning: fuera del alcance de C03 |
| R8.3 | RAG sobre documentos propios | **Bedrock Knowledge Bases** (ingesta gestionada, chunking según estructura, filtros de metadatos, reranking; agentic retrieval desde 2026-03-02) | RAG gestionado de punta a punta | Kendra: Maintenance → KB. RAG artesanal: más piezas |
| R8.4 | Agente con herramientas en producción | **AgentCore**: **Harness** (loop gestionado en una llamada) o **Runtime** (código propio, cualquier framework y modelo, MCP y A2A); **Gateway** (APIs y Lambda → herramientas MCP); **Memory**; **Identity**; **Policy** (reglas deterministas compatibles con Cedar en cada tool call); **Observability** (OTEL); **Evaluations**; **Registry** | Plataforma modular e independiente del framework | Bedrock Agents Classic: Maintenance desde 2026-07-30 → Harness |
| R8.5 | Quién usa el agente y con qué credenciales llama a terceros | **AgentCore Identity** (Cognito, Okta, Entra ID) + rol IAM de mínimo privilegio por agente + **Policy** en Gateway | Autorización determinista fuera del LLM | Autorización en el prompt: inyección |
| R8.6 | Filtrar contenido, PII, temas prohibidos | **Bedrock Guardrails** en entrada y salida; impuesto con la **Bedrock policy** de Organizations; compartible entre cuentas (desde 2025-11-21) | Control central homogéneo | Filtros por app: inconsistentes |
| R8.7 | Acción de alto impacto o irreversible | Aprobación humana: **Step Functions** con callback de task token, o callbacks de Lambda durable functions; autonomía clasificada con la Agentic AI Security Scoping Matrix | Supervisión humana (Skill 2.5.3) | Agente sin punto de aprobación |
| R8.8 | Tier de inferencia | **Reserved** (capacidad reservada 1 o 3 meses; desborda a Standard), **Priority** (menor latencia con sobreprecio, sin reserva), **Standard** (por defecto), **Flex** (descuento, más latencia: evaluaciones, resúmenes, flujos agénticos de fondo); batch inference para lotes | Costo vs latencia por carga | Todo en Standard |
| R8.9 | Bajar costo de tokens | Prompt caching; modelo más chico validado con Evaluations; Flex y batch para lo no interactivo | Skill 3.1.4 | Modelo grande para todo |
| R8.10 | Cross-Region inference con residencia | Inference profile **geográfico** (US, EU, APAC); SCP que permita todas sus Regiones destino | Procesa dentro de la geografía | **Global**: cualquier Region comercial y menor precio, incumple residencia; SCP debe permitir `aws:RequestedRegion` = `unspecified`. Inference profiles sin Provisioned Throughput |
| R8.11 | Auditoría de IA | **Model invocation logging** (se activa explícitamente) a CloudWatch Logs/S3 centrales; CloudTrail registra la Region real (`additionalEventData.inferenceRegion`) | Skills 2.3.2 y 2.4.3 | Sin evidencia de prompts y respuestas |
| R8.12 | IA en multi-cuenta | Cuentas de IA por workload o plataforma compartida en su OU; SCP que limitan modelos y Regiones; Bedrock policy; SRA for AI | Aislamiento y gobierno | Una cuenta para todos: sin aislamiento ni chargeback |
| R8.13 | Chargeback de tokens | Cost allocation por IAM principal; application inference profiles con tags | Skill 3.3.4 | Prorrateo manual |
| R8.14 | Ciclo de vida de modelos | Revisar estado (Active / Legacy / EOL); ID de modelo en configuración; validar el reemplazo con **Bedrock Evaluations** | Los modelos se retiran con fecha | Modelo fijo en código |
| R8.15 | Calidad y deriva | Bedrock y AgentCore Evaluations; métricas de CloudWatch (latencia, tokens, errores) | Model Monitor y Clarify: Maintenance | Model Monitor en diseños nuevos |

### 8.2 Anti-patrones

- Kendra (→ KB), Q Business (→ Amazon Quick) o Agents Classic (→ AgentCore).
- El LLM como único control de autorización; un rol IAM compartido por todos los agentes.
- Global CRIS con obligación de residencia; SCP de Regiones que bloquean sin querer los destinos de CRIS.
- Fine-tuning cuando RAG alcanza.
- Error típico de examen: Guardrails para control de acceso (es AgentCore Identity / IAM) o IAM para filtrar contenido (es Guardrails).

### 8.3 Skills SAP-C03

`Skill 1.2.1`, `1.2.2`, `1.2.3`, `1.2.4`, `2.3.2`, `2.4.3`, `2.5.1`, `2.5.2`, `2.5.3`, `3.1.4`, `3.2.5`, `3.3.4`, `5.2.4`, `5.3.5`.

### 8.4 Fuentes

- Base `https://docs.aws.amazon.com/bedrock/latest/userguide/`: `what-is-bedrock.html` · `service-tiers-inference.html` · `cross-region-inference.html` · `knowledge-base.html` · `guardrails.html` · `evaluation.html` · `model-lifecycle.html` · `cost-mgmt-iam-principal-tracking.html` · `agents-classic-maintenance-mode.html` · `model-invocation-logging.html` [no verificado: URL no abierta]
- AgentCore: https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html
- Bedrock or SageMaker (2026-07): https://docs.aws.amazon.com/decision-guides/latest/decision-guides/bedrock-or-sagemaker.html · GenAI (2026-11): …/genai-guide.html
- Lenses GenAI (2025-11-19), Agentic AI (2026-06-10), Responsible AI (2025-11-19): https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/generative-ai-lens.html · …/agentic-ai-lens/agentic-ai-lens.html · …/responsible-ai-lens/responsible-ai-lens.html
- SRA for AI: https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture-generative-ai/introduction.html · Scoping Matrix: https://aws.amazon.com/ai/security/agentic-ai-scoping-matrix/
- Bedrock policy: https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_bedrock.html · Agentic serverless: https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-serverless/

### 8.5 Verificar en vivo

Modelos por Region y su lifecycle; tiers por modelo; cuotas TPM/RPM; precios y descuentos (Flex, batch, CRIS global); GA o preview de cada componente de AgentCore por Region (Payments en preview); vector stores de Knowledge Bases.

---

## 9. Costos

### 9.1 Reglas de decisión

| ID | Si | → Elegir | Porque | Descartada: trade-off |
|---|---|---|---|---|
| R9.1 | Base estable que puede cambiar de familia, Region o servicio (EC2, Fargate, Lambda) | **Compute Savings Plans** | La más flexible | EC2 Instance SP: más descuento, atada a familia y Region |
| R9.2 | Base estable en familia y Region fijas | **EC2 Instance Savings Plans** o Reserved Instances | Máximo descuento por compromiso | Compute SP: menos descuento |
| R9.3 | **Capacidad garantizada** | On-Demand Capacity Reservations (con SP para el precio) | Los SP no reservan capacidad | SP solo |
| R9.4 | Bases de datos estables | **Database Savings Plans** (Aurora, RDS, DynamoDB, ElastiCache, DocumentDB, Timestream, Neptune, Keyspaces, DMS, OpenSearch; generaciones recientes y serverless; sin atarse a motor, familia, tamaño, AZ ni Region). SageMaker AI: su SP; Bedrock: Reserved tier | Permite modernizar (RDS for Oracle → Aurora PostgreSQL, RDS → DynamoDB) sin perder el descuento | RDS Reserved Instances: atadas a la instancia |
| R9.5 | Carga tolerante a interrupción | **Spot** (diversificar tipos); Fargate Spot | Mayor descuento | Spot con estado no interrumpible |
| R9.6 | Antes de comprometer | Rightsizing con **Compute Optimizer** + **Cost Optimization Hub**; Graviton; apagar non-prod con scheduled scaling | Se compromete sobre la base correcta | SP/RI sobre recursos sobredimensionados |
| R9.7 | Asignación de costos | Tags (unidad, proyecto, entorno, centro de costo) activados como cost allocation tags; impuestos con **tag policies** + SCP (deny sin tag) + Config rules | Skills 3.3.1 y 3.3.3 | Tags opcionales |
| R9.8 | Showback / chargeback | **Cost Categories**; **split cost allocation data** (ECS/EKS por tarea o pod); **Billing Conductor** (pro forma) | Reparto por reglas | Planillas manuales |
| R9.9 | Analítica de costos | **Data Exports** (CUR 2.0, FOCUS) → Athena → Amazon Quick (CUDOS, CID, KPI) | CUR anterior es legacy | Cost Explorer solo |
| R9.10 | Alertas | **Budgets** (con acciones) + **Cost Anomaly Detection** | Detección temprana | Revisar la factura a fin de mes |
| R9.11 | VPC → S3/DynamoDB | Gateway endpoints | Sin cargo; evita procesamiento del NAT GW | NAT GW |
| R9.12 | Tráfico entre AZ | Arquitectura AZ-aware (servicios conversadores en la misma AZ); Service Connect con ruteo por zona; VPC Lattice (sin cargo inter-AZ) | Inter-AZ se cobra | Ignorar réplicas y microservicios cruzando AZ |
| R9.13 | Mucho volumen entre dos VPCs | VPC peering para ese par | TGW cobra procesamiento por GB | Todo por TGW; egress central con firewall en TGW paga doble |
| R9.14 | Contenido a internet | **CloudFront** con **Origin Shield** | Menos tráfico y pedidos al origen | Servir todo desde el origen |
| R9.15 | Replicación multi-Region | Sólo lo necesario (filtros de CRR, tablas puntuales) | Inter-Region se cobra | Replicar todo por defecto |
| R9.16 | Almacenamiento | **S3 Intelligent-Tiering** (acceso incierto); **Lifecycle** a Glacier (patrón conocido; ojo con duración mínima y recuperación); EFS lifecycle; **gp3** en vez de gp2; **Data Lifecycle Manager**; retención de AWS Backup | Pago según acceso | Glacier para objetos chicos de acceso frecuente |
| R9.17 | Capacidad de bases | DynamoDB on-demand (impredecible) vs provisioned + auto scaling (predecible); Aurora Serverless v2 (variable); Aurora I/O-Optimized (I/O intensivo) | Modelo de cobro según patrón | Provisioned fijo para picos |
| R9.18 | Observabilidad y red baratas | Filtrar logs en origen, retención por grupo, clase Infrequent Access, métricas agregadas (EMF), muestreo de trazas; Step Functions Express para alto volumen; liberar IPv4 públicas sin uso | Skills 3.1.2 y 3.4.5 | Todo en DEBUG con retención infinita |

### 9.2 Anti-patrones

- SP/RI antes del rightsizing; EC2 Instance SP para cargas que irán a Fargate o Lambda.
- S3 por NAT GW; hairpin por TGW; recursos sin tags.
- Error típico de examen: RI/SP cuando se pide **garantía de capacidad** (es Capacity Reservation), o Spot para una base con estado.

### 9.3 Skills SAP-C03

`Skill 3.1.1` a `3.1.4`, `3.2.1` a `3.2.5`, `3.3.1` a `3.3.5`, `3.4.1` a `3.4.5`.

### 9.4 Fuentes

- Cost Optimization (2026-11-16): https://docs.aws.amazon.com/wellarchitected/latest/framework/cost-optimization.html
- Savings Plans: https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html · …/plan-types.html · RI: https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-reserved-instances.html
- Decision Guides: EC2 purchasing (2026-06) https://docs.aws.amazon.com/decision-guides/latest/decision-guides/ec2-purchasing-options-aws-how-to-choose.html · cost management (2025-03) …/cost-management-on-aws-how-to-choose.html
- Compute Optimizer: https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html · COH: https://docs.aws.amazon.com/cost-management/latest/userguide/cost-optimization-hub.html
- Data Exports: https://docs.aws.amazon.com/cur/latest/userguide/what-is-data-exports.html · …/split-cost-allocation-data.html · Cost Categories: https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-cost-categories.html · Billing Conductor: https://docs.aws.amazon.com/billingconductor/latest/userguide/what-is-billingconductor.html
- CUDOS (v5.10.0, 2026-10-23): https://docs.aws.amazon.com/guidance/latest/cloud-intelligence-dashboards/cudos-cid-kpi.html

### 9.5 Verificar en vivo

**Todo precio, porcentaje de descuento y tarifa de transferencia** (Pricing Calculator y páginas de precios); servicios elegibles por tipo de Savings Plan; precios de CloudWatch; duraciones mínimas y cargos de recuperación de clases S3.

---

## 10. Excelencia operacional

### 10.1 Reglas de decisión

| ID | Si | → Elegir | Porque | Descartada: trade-off |
|---|---|---|---|---|
| R10.1 | IaC | **CloudFormation** (declarativo) o **CDK** (lenguajes que sintetizan CloudFormation; constructs y aspects) | Despliegue repetible y revisable | Consola: drift sin trazabilidad. Infrastructure Composer (consola): Sunset → AWS Toolkit for VS Code |
| R10.2 | Misma base en muchas cuentas y Regiones | **StackSets** service-managed, auto-deployment por OU, admin delegado en la cuenta Deployments | Las cuentas nuevas reciben la base solas | Un pipeline por cuenta |
| R10.3 | Policy as code | Preventivo (SCP, RCP, declarative) + proactivo (**CloudFormation Hooks**, controles proactivos de Control Tower, **CDK aspects**) + detectivo (**Config rules**, conformance packs) + remediación (Config + SSM Automation) | Capas complementarias | Sólo detectivo: el recurso malo ya existe |
| R10.4 | Secretos en IaC | Referencias dinámicas a **Secrets Manager** / Parameter Store | Nada en texto plano | Parámetros en texto plano |
| R10.5 | CI/CD | **CodePipeline** + **CodeBuild** + **CodeDeploy** (CodeCommit disponible) o repositorio externo conectado | Pipeline gestionado | Proton: retirado → CodePipeline / Git Sync |
| R10.6 | Pipelines multi-cuenta | Pipeline en cuenta de tooling/Deployments; roles de despliegue en cada destino; bucket de artefactos con CMK compartida; **build once, deploy many** | Delegación de roles y promoción de artefactos (Skill 5.2.3) | Reconstruir por entorno; access keys de admin en el pipeline |
| R10.7 | Seguridad en el pipeline | **Inspector** (imágenes ECR y paquetes), escaneo de ECR, firma de artefactos (AWS Signer) | Bloquea vulnerabilidades antes de producción | Escanear sólo en runtime |
| R10.8 | Despliegue con rollback | **Blue/green** (rollback inmediato, doble capacidad); **canary / linear** (CodeDeploy para Lambda y ECS; ECS nativo con bake time y rollback por alarmas); **rolling** (menos capacidad, rollback lento); feature flags con **AppConfig** | Acota el radio de impacto del cambio | All-at-once sin alarmas. Evidently: retirado → AppConfig |
| R10.9 | Telemetría | **ADOT** (OpenTelemetry) → CloudWatch y **X-Ray**; **Application Signals** (mapa de servicios, latencia y disponibilidad por operación); **Container Insights** (ECS, EKS) | Instrumentación neutral al proveedor | SDK propietario por servicio |
| R10.10 | Experiencia de usuario | **Synthetics** (canaries proactivos de recorridos y APIs) + **RUM** (rendimiento y errores reales del cliente) | Uno anticipa, el otro mide lo real | Sólo uno |
| R10.11 | SLOs | SLO de Application Signals por operación crítica, SLI de latencia o disponibilidad (o cualquier métrica o expresión de CloudWatch), error budget y alarmas | Mide contra objetivos | Alarmas de CPU sin relación con el usuario |
| R10.12 | Observabilidad multi-cuenta | Cross-account observability (cuenta de monitoreo); centralización de logs de CloudWatch a una cuenta destino; subscription filters → Firehose → S3 con clases de archivo | Skill 5.3.3 | Entrar cuenta por cuenta |
| R10.13 | Operación automatizada | EventBridge → **SSM Automation**; **Patch Manager**; alarmas sobre Service Quotas; incidentes en OpsCenter o ITSM de partners | Respuesta repetible | Incident/Change Manager: Maintenance. DevOps Guru: Sunset → CloudWatch / AWS DevOps Agent |
| R10.14 | Remediación y recuperación | Backoff exponencial con jitter, circuit breakers, bulkheads, rate limits (throttling de API Gateway), idempotencia; Lambda con reintentos, destinations y DLQ; health checks de ASG con ELB; reemplazo de tareas ECS | Autosanación sin amplificar la falla | Reintentos inmediatos sin límite |
| R10.15 | Revisión Well-Architected | WA Tool con los custom lenses del Framework 2026-11-16 (Cloud Foundations y Cloud Workloads); WA Agent (preview) exige plan Business+ o superior | El lens por defecto podría seguir en v13 [no verificado] | Revisar contra pilares viejos |

### 10.2 Anti-patrones

- Cambios por consola en producción; plantillas con secretos.
- Pipeline con access keys de larga vida en destinos; artefacto reconstruido por entorno.
- Despliegues sin alarmas de rollback; OpsWorks (→ EC2 / SSM) en diseños nuevos.
- Error típico de examen: Config rules para *prevenir* (son detectivas; prevenir es SCP o Hooks), o X-Ray para métricas de infraestructura.

### 10.3 Skills SAP-C03

`Skill 3.4.5`, `5.1.1` a `5.1.4`, `5.2.1`, `5.2.2`, `5.2.3`, `5.2.5`, `5.3.1`, `5.3.2`, `5.3.3`, `5.3.4`, `5.3.6`, `5.3.7`, `5.4.1` a `5.4.5`.

### 10.4 Fuentes

- Operational Excellence (2026-11-16): https://docs.aws.amazon.com/wellarchitected/latest/framework/operational-excellence.html · DevOps Guidance (2023-09-20): https://docs.aws.amazon.com/wellarchitected/latest/devops-guidance/devops-guidance.html
- Monitoring (2026-11): https://docs.aws.amazon.com/decision-guides/latest/decision-guides/monitoring-on-aws-how-to-choose.html · CloudTrail or CloudWatch? …/cloudtrail-or-cloudwatch.html
- SLOs: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-ServiceLevelObjectives.html · ECS deployments: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/blue-green-deployment-implementation.html · StackSets: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/what-is-cfnstacksets.html
- Builders' Library (timeouts, retries, jitter): https://builder.aws.com/learn/topics/builders-library
- ORR (2022-07-14): https://docs.aws.amazon.com/wellarchitected/latest/operational-readiness-reviews/wa-operational-readiness-reviews.html · Change Enablement (2024-06-27): https://docs.aws.amazon.com/wellarchitected/latest/change-enablement-in-the-cloud/change-enablement-in-the-cloud.html
- WA Agent: https://docs.aws.amazon.com/wellarchitected/latest/userguide/agent.html · release notes: …/release-notes.html

### 10.5 Verificar en vivo

Cuotas de StackSets y CodePipeline; runtimes de Synthetics; lenguajes y plataformas de Application Signals y ADOT; precios de CloudWatch (logs, métricas, Synthetics, RUM); estado y requisitos del WA Agent.
