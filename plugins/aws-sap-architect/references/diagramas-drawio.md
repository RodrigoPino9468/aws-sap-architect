# Diagramas draw.io con iconos AWS

Propósito: generar archivos `.drawio` válidos, con grupos e iconos `mxgraph.aws4.*` exactos, a partir del modelo JSON de `descubrimiento.md`.

- Revisado: 2026-11-26 (investigación) · destilado 2026-11-29
- Fuente: `research/04-descubrimiento-y-diagramas.md` §2.3, §3 y §4 (+ URLs leídas hoy: skill `aws-architecture-diagram` de [awslabs/agent-plugins](https://github.com/awslabs/agent-plugins), rama `main`: [`SKILL.md`](https://raw.githubusercontent.com/awslabs/agent-plugins/main/plugins/deploy-on-aws/skills/aws-architecture-diagram/SKILL.md), los 13 `references/*.md`, `example-multi-region-active-active.drawio` y `scripts/lib/` `aws4-shapes.json`, `fix_icon_colors.py`, `fix_nesting.py`, `validate_drawio.py`; jgraph/drawio `Sidebar-AWS4.js` y `mxAWS4.js`). Licencias y atribución en §11.

Marcas: **[skill]** = copiado o resumido de la skill oficial · **[04]** = investigación · **[criterio propio]** = convención de este agente · **[no verificado]** = sin fuente confirmada.

---

## 0. Reglas duras [skill]

- XML **sin comprimir** ni base64, siempre envuelto en `<mxfile><diagram><mxGraphModel><root>`.
- Celdas `id="0"` (raíz) e `id="1"` (capa por defecto, `parent="0"`) siempre presentes. IDs únicos y descriptivos (`vpc-main`, `lambda-orders`, `edge-alb-ecs`), nunca `cell-47`.
- **Nunca inventar nombres de *shape***: solo los del catálogo (§3). Lo que no esté → icono genérico con etiqueta clara.
- `fontFamily=Helvetica;` en **todo** estilo con texto.
- Region con **`container=0`** (decorativa). Grupos reales (VPC, AZ, subnet, SG, ASG, Step Functions) con `container=1;pointerEvents=0;`.
- Aristas a iconos, no a grupos de infraestructura. Todo `source`/`target` debe existir.
- Sin `--` dentro de comentarios XML. Escapar `&amp;` `&lt;` `&gt;` `&quot;` en atributos.
- Sin atributo `background` en `mxGraphModel` (rompe el modo oscuro). `labelBackgroundColor=none` en etiquetas de aristas.
- Bloque de título en todo diagrama; leyenda con pasos numerados desde 7 servicios. Sin servicios transversales (IAM, CloudWatch, CloudTrail, KMS, S3 de logs) salvo que la vista los pida.

---

## 1. Esqueleto mínimo [skill]

```xml
<mxfile host="Electron" version="29.6.1">
  <diagram name="Page-1" id="diagram-1">
    <mxGraphModel dx="1200" dy="800" grid="0" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="0" pageScale="1" pageWidth="1100" pageHeight="850" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        <!-- grupos, iconos, aristas -->
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

- Varias vistas en un archivo: un `<diagram name="L1 red" id="…">` por vista, cada uno con su `root` y sus celdas 0 y 1 [criterio propio].
- Tamaño de página: 3–5 servicios 800×600; 6–12 → 1169×827; 13+ → 1600×1200; multirregión 2000×1000; VPC compleja 1400×1000 [skill].

---

## 2. Grupos: estilos exactos [skill]

Copiar tal cual en `style=` y añadir `fontFamily=Helvetica;` al final. El `value` es la etiqueta visible.

**AWS Cloud**
```
points=[[0,0],[0.25,0],[0.5,0],[0.75,0],[1,0],[1,0.25],[1,0.5],[1,0.75],[1,1],[0.75,1],[0.5,1],[0.25,1],[0,1],[0,0.75],[0,0.5],[0,0.25]];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=12;fontStyle=0;shape=mxgraph.aws4.group;grIcon=mxgraph.aws4.group_aws_cloud;strokeColor=#232F3E;fillColor=light-dark(#232F3E0D,#232F3E0D);fillStyle=auto;verticalAlign=top;align=left;spacingLeft=30;fontColor=#232F3E;dashed=0;container=1;pointerEvents=0;collapsible=0;recursiveResize=0
```

**AWS Account**
```
points=[[0,0],[0.25,0],[0.5,0],[0.75,0],[1,0],[1,0.25],[1,0.5],[1,0.75],[1,1],[0.75,1],[0.5,1],[0.25,1],[0,1],[0,0.75],[0,0.5],[0,0.25]];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=12;fontStyle=0;shape=mxgraph.aws4.group;grIcon=mxgraph.aws4.group_account;strokeColor=#CD2264;fillColor=none;verticalAlign=top;align=left;spacingLeft=30;fontColor=#CD2264;dashed=0;container=1;pointerEvents=0;collapsible=0;recursiveResize=0
```

**Region** (decorativa: `container=0`)
```
points=[[0,0],[0.25,0],[0.5,0],[0.75,0],[1,0],[1,0.25],[1,0.5],[1,0.75],[1,1],[0.75,1],[0.5,1],[0.25,1],[0,1],[0,0.75],[0,0.5],[0,0.25]];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=14;fontStyle=1;shape=mxgraph.aws4.group;grIcon=mxgraph.aws4.group_region;strokeColor=#00A4A6;fillColor=light-dark(#0C7B7D0D,#0C7B7D0D);fillStyle=auto;verticalAlign=top;align=left;spacingLeft=30;fontColor=#00A4A6;dashed=1;container=0;pointerEvents=0;collapsible=0;recursiveResize=0
```

**VPC**
```
points=[[0,0],[0.25,0],[0.5,0],[0.75,0],[1,0],[1,0.25],[1,0.5],[1,0.75],[1,1],[0.75,1],[0.5,1],[0.25,1],[0,1],[0,0.75],[0,0.5],[0,0.25]];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=12;fontStyle=0;shape=mxgraph.aws4.group;grIcon=mxgraph.aws4.group_vpc2;strokeColor=#8C4FFF;fillColor=light-dark(#8C4FFF0D,#8C4FFF0D);fillStyle=auto;verticalAlign=top;align=left;spacingLeft=30;fontColor=#8C4FFF;dashed=0;container=1;pointerEvents=0;collapsible=0;recursiveResize=0
```

**Availability Zone** (rectángulo plano, sin `grIcon`)
```
fillColor=none;strokeColor=#147EBA;dashed=1;verticalAlign=top;fontStyle=0;fontColor=#147EBA;whiteSpace=wrap;html=1;container=1;pointerEvents=0;collapsible=0;recursiveResize=0
```

**Public subnet** [draw.io `Sidebar-AWS4.js`]
```
points=[[0,0],[0.25,0],[0.5,0],[0.75,0],[1,0],[1,0.25],[1,0.5],[1,0.75],[1,1],[0.75,1],[0.5,1],[0.25,1],[0,1],[0,0.75],[0,0.5],[0,0.25]];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=12;fontStyle=0;container=1;pointerEvents=0;collapsible=0;recursiveResize=0;shape=mxgraph.aws4.group;grIcon=mxgraph.aws4.group_security_group;grStroke=0;strokeColor=#7AA116;fillColor=#F2F6E8;verticalAlign=top;align=left;spacingLeft=30;fontColor=#248814;dashed=0;
```

**Private subnet** [draw.io `Sidebar-AWS4.js`]
```
points=[[0,0],[0.25,0],[0.5,0],[0.75,0],[1,0],[1,0.25],[1,0.5],[1,0.75],[1,1],[0.75,1],[0.5,1],[0.25,1],[0,1],[0,0.75],[0,0.5],[0,0.25]];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=12;fontStyle=0;container=1;pointerEvents=0;collapsible=0;recursiveResize=0;shape=mxgraph.aws4.group;grIcon=mxgraph.aws4.group_security_group;grStroke=0;strokeColor=#00A4A6;fillColor=#E6F6F7;verticalAlign=top;align=left;spacingLeft=30;fontColor=#147EBA;dashed=0;
```

La skill usa para subnets `grIcon=mxgraph.aws4.group_public_subnet` / `group_private_subnet` (con `strokeColor=#248814` / `#147EBA` y relleno `light-dark(#2488140D,…)` / `light-dark(#147EBA0D,…)`). Esos dos `grIcon` **[no verificado]**: no están en `aws4-shapes.json` ni en `Sidebar-AWS4.js`, y `mxAWS4.js` no dibuja icono si no encuentra el *stencil* (queda solo el marco). Por eso se usan los de draw.io, que muestran el candado.

**Security group**
```
points=[[0,0],[0.25,0],[0.5,0],[0.75,0],[1,0],[1,0.25],[1,0.5],[1,0.75],[1,1],[0.75,1],[0.5,1],[0.25,1],[0,1],[0,0.75],[0,0.5],[0,0.25]];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=12;fontStyle=0;shape=mxgraph.aws4.group;grIcon=mxgraph.aws4.group_security_group;strokeColor=#DD3522;fillColor=none;verticalAlign=top;align=left;spacingLeft=30;fontColor=#DD3522;dashed=0;container=1;pointerEvents=0;collapsible=0;recursiveResize=0
```

**Auto Scaling group**
```
points=[[0,0],[0.25,0],[0.5,0],[0.75,0],[1,0],[1,0.25],[1,0.5],[1,0.75],[1,1],[0.75,1],[0.5,1],[0.25,1],[0,1],[0,0.75],[0,0.5],[0,0.25]];outlineConnect=0;gradientColor=none;html=1;whiteSpace=wrap;fontSize=12;fontStyle=0;shape=mxgraph.aws4.group;grIcon=mxgraph.aws4.group_auto_scaling_group;strokeColor=#ED7100;fillColor=none;verticalAlign=top;align=left;spacingLeft=30;fontColor=#ED7100;dashed=1;container=1;pointerEvents=0;collapsible=0;recursiveResize=0
```

**Step Functions workflow**: igual que Account con `grIcon=mxgraph.aws4.group_aws_step_functions_workflow` (`strokeColor=#CD2264`, `fontColor=#CD2264`).

**Grupo genérico / "Auxiliary Services"** (dashed, sin relleno) [skill]: `rounded=0;fillColor=none;dashed=1;verticalAlign=top`. Completar con `whiteSpace=wrap;html=1;align=left;spacingLeft=10;fontStyle=1;fontSize=12;strokeColor=#7D8998;fontColor=#7D8998;fontFamily=Helvetica;container=1;pointerEvents=0;collapsible=0;recursiveResize=0` (color `#7D8998` = "Generic" de aws-icons-for-plantuml [04]). Úsalo para clúster ECS/EKS, *stack*, app u OU, que no tienen grupo oficial [criterio propio].

**Corporate data center** [draw.io `Sidebar-AWS4.js`]: plantilla de Account con `grIcon=mxgraph.aws4.group_corporate_data_center;strokeColor=#7D8998;fillColor=none;fontColor=#5A6C86`. Con los mismos colores, `group_on_premise` es "Server contents". `group_ec2_instance_contents`, `group_spot_fleet` y `group_elastic_beanstalk` usan `strokeColor=#D86613;fontColor=#D86613`. En draw.io, "Security group" es un rectángulo sin icono (`fillColor=none;strokeColor=#DD3522;verticalAlign=top;fontStyle=0;fontColor=#DD3522;whiteSpace=wrap;html=1;`).

---

## 3. Iconos de servicio

### 3.1 Dos patrones de estilo [skill]

**Servicio principal** (`resourceIcon` + `resIcon`), 48×48 dentro de un contenedor de categoría de 120×120:
```
sketch=0;points=[[0,0,0],[0.25,0,0],[0.5,0,0],[0.75,0,0],[1,0,0],[0,1,0],[0.25,1,0],[0.5,1,0],[0.75,1,0],[1,1,0],[0,0.25,0],[0,0.5,0],[0,0.75,0],[1,0.25,0],[1,0.5,0],[1,0.75,0]];outlineConnect=0;fontColor=#232F3E;fillColor={COLOR};strokeColor=#ffffff;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;fontSize=10;fontStyle=0;aspect=fixed;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.{SHAPE};fontFamily=Helvetica;shadow=1;
```

**Sub-recurso** (`shape=` directo; ALB, NAT, IGW, tareas ECS…), 48×48, color del servicio padre:
```
sketch=0;outlineConnect=0;fontColor=#16191F;gradientColor=none;fillColor={COLOR};strokeColor=none;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;fontSize=12;fontStyle=0;aspect=fixed;pointerEvents=1;shape=mxgraph.aws4.{SHAPE};fontFamily=Helvetica;
```

**Contenedor de categoría** (`value` = rol, p. ej. "Compute"; nunca el nombre del servicio):
```
fillColor={TINT};strokeColor={STROKE};rounded=1;whiteSpace=wrap;html=1;verticalAlign=top;fontStyle=1;fontSize=12;fontColor={STROKE};fontFamily=Helvetica;container=1;collapsible=0;shadow=1;strokeWidth=1.5;
```
Icono en `x=36 y=30` del contenedor. `value` del icono: `Nombre&lt;div&gt;&lt;i&gt;rol&lt;/i&gt;&lt;/div&gt;`.

| Categoría | `{TINT}` | `{STROKE}` |
|---|---|---|
| Compute y Containers | `#FFF2E8` | `#ED7100` |
| Database | `#F5E6F7` | `#C925D1` |
| Analytics / Networking | `#EDE7F6` | `#8C4FFF` |
| Storage | `#E8F5E9` | `#3F8624` |
| App Integration / Management | `#FCE4EC` | `#E7157B` |
| AI/ML | `#E0F2F1` | `#01A88D` |
| Security | `#FFEBEE` | `#DD344C` |
| General / auxiliar | `#F5F5F5` | `#666666` |

**Actor externo** (usuarios, *on-premises*): contenedor `fillColor=#f5f5f5;strokeColor=light-dark(#666666,#D4D4D4);rounded=1;whiteSpace=wrap;html=1;verticalAlign=top;fontStyle=1;fontSize=12;fontColor=#333333;fontFamily=Helvetica;container=1;collapsible=0;shadow=1;strokeWidth=1;` (107×98) con icono `resIcon=mxgraph.aws4.users` y `fillColor=#232F3D`, `value=""`. Fuera de AWS Cloud (≥40 px), debajo del título (y ≥ 140). Las aristas salen del contenedor. Nunca `shape=actor` [skill].

### 3.2 Catálogo: tipo CFN → *shape*

Todos los nombres están en `aws4-shapes.json` de la skill (generado de `Sidebar-AWS4.js` y `aws4.xml` de draw.io v29.6.1). R = `resourceIcon`, S = sub-recurso.

| Servicio | Tipo CFN | Patrón | *Shape* | `{COLOR}` |
|---|---|---|---|---|
| Amazon EC2 | `AWS::EC2::Instance` | R | `ec2` | `#ED7100` |
| AWS Lambda | `AWS::Lambda::Function` | R | `lambda` | `#ED7100` |
| Amazon ECS | `AWS::ECS::Service` | R | `ecs` | `#ED7100` |
| Amazon EKS | `AWS::EKS::Cluster` | R | `eks` | `#ED7100` |
| Application Load Balancer | `AWS::ElasticLoadBalancingV2::LoadBalancer` (`Type=application`) | S | `application_load_balancer` | `#8C4FFF` |
| Network Load Balancer | idem (`Type=network`) | S | `network_load_balancer` | `#8C4FFF` |
| Amazon API Gateway | `AWS::ApiGateway::RestApi`, `AWS::ApiGatewayV2::Api` | R | `api_gateway` | `#8C4FFF` |
| Amazon CloudFront | `AWS::CloudFront::Distribution` | R | `cloudfront` | `#8C4FFF` |
| Amazon Route 53 | `AWS::Route53::HostedZone` | R | `route_53` | `#8C4FFF` |
| AWS Transit Gateway | `AWS::EC2::TransitGateway` | R | `transit_gateway` | `#8C4FFF` |
| AWS Site-to-Site VPN | `AWS::EC2::VPNConnection` | R | `site_to_site_vpn` | `#8C4FFF` |
| AWS Direct Connect | — | R | `direct_connect` | `#8C4FFF` |
| NAT gateway | `AWS::EC2::NatGateway` | S | `nat_gateway` | `#8C4FFF` |
| Internet gateway | `AWS::EC2::InternetGateway` | S | `internet_gateway` | `#8C4FFF` |
| VPC endpoints | `AWS::EC2::VPCEndpoint` | S | `endpoints` | `#8C4FFF` |
| Amazon S3 | `AWS::S3::Bucket` | R | `s3` | `#3F8624` |
| Amazon DynamoDB | `AWS::DynamoDB::Table` | R | `dynamodb` | `#C925D1` |
| Amazon RDS | `AWS::RDS::DBInstance` | R | `rds` | `#C925D1` |
| Amazon Aurora | `AWS::RDS::DBCluster` | R | `aurora` | `#C925D1` |
| Amazon ElastiCache | `AWS::ElastiCache::ReplicationGroup` | R | `elasticache` | `#C925D1` |
| Amazon SQS | `AWS::SQS::Queue` | R | `sqs` | `#E7157B` |
| Amazon SNS | `AWS::SNS::Topic` | R | `sns` | `#E7157B` |
| Amazon EventBridge | `AWS::Events::EventBus`, `AWS::Events::Rule` | R | `eventbridge` | `#E7157B` |
| AWS Step Functions | `AWS::StepFunctions::StateMachine` | R | `step_functions` | `#E7157B` |
| AWS WAF | `AWS::WAFv2::WebACL` | R | `waf` | `#DD344C` |

Otros nombres verificados en el registro:
- R: `fargate`, `ecr`, `kinesis_data_streams`, `cognito`, `key_management_service` (no `kms`), `secrets_manager`, `identity_and_access_management` (no `iam`), `cloudwatch_2`, `cloudtrail`, `config`, `organizations`, `elastic_file_system`, `backup`, `global_accelerator`, `vpc_lattice`, `cloud_wan`, `bedrock`, `bedrock_agentcore` (AgentCore: nunca `bedrock`), `elastic_load_balancing`.
- S: `route_table`, `transit_gateway_attachment`, `vpn_gateway`, `customer_gateway`, `vpn_connection`, `peering`, `elastic_network_interface`, `security_group`, `flow_logs`, `hosted_zone`, `lambda_function`, `ecs_service`, `ecs_task`, `rds_instance`, `aurora_instance`, `db_instance_read_replica`, `rds_multi_az`, `dynamodb_stream`, `bucket`, `eventbridge_custom_event_bus_resource`, `organizations_account`, `organizations_organizational_unit`, `users`, `corporate_data_center`, `traditional_server`, `internet`, `generic_database`, `generic_application`.
- No existen (no usar): `ebs`, `efs`, `msk`, `x_ray`, `sqs_queue`, `dynamodb_table`, `opensearch_service` (usar `elastic_block_store`, `elastic_file_system`, `managed_streaming_for_kafka`, `xray`, `elasticsearch_service`).

Colores: los de la tabla son los que fuerza la skill (`fix_icon_colors.py`). El registro de draw.io pone `api_gateway` en `#E7157B`, `elastic_load_balancing` en `#ED7100` y Developer Tools en `#C925D1`; la skill, los tres en `#8C4FFF`. Usar la tabla; fuera de ella, el `fillColor` de la categoría en `aws4-shapes.json`.

---

## 4. Anidamiento, `parent` y coordenadas

| Celda | `parent` | Coordenadas |
|---|---|---|
| Título, actores externos, leyenda | `1` | Absolutas |
| AWS Cloud | `1` | Absolutas |
| Account (solo vistas multicuenta) | AWS Cloud | Relativas al padre |
| Region | AWS Cloud o Account; **nunca contiene** | Relativas a su padre |
| VPC | AWS Cloud o Account (no la Region) | Relativas; dibujada dentro del rectángulo de la Region |
| AZ | VPC | Relativas |
| Subnet | AZ | Relativas |
| Contenedor de categoría | Subnet, o AWS Cloud si el servicio no vive en VPC | Relativas |
| Icono | Su contenedor de categoría | `x=36 y=30` |
| Arista | `1` | `source`/`target` por ID |
| Etiqueta de arista | La arista | `relative="1"` |

Reglas:
- Hijos con coordenadas **relativas al padre** [skill]. Una celda declarada antes que sus hijos y las aristas después de sus extremos [criterio propio].
- Dónde va cada cosa [skill]: ALB, NAT y bastión en subnet pública; EC2, ECS/Fargate, Lambda en VPC, RDS y ElastiCache en privada; TGW y VGW a nivel VPC (sobre su borde, no en subnet); Route 53, CloudFront, S3, IAM y CloudWatch fuera de la VPC; usuarios y *on-premises* fuera de AWS Cloud. Servicios globales fuera de la Region [04].
- Recurso que cruza subnets o AZ (`spans`): un solo icono en la primera subnet, con las demás en la etiqueta en cursiva [criterio propio]. SG y ASG se dibujan como grupos que abarcan a sus miembros [04].
- Vista de una sola cuenta: sin grupo Account; alias e ID en la etiqueta de AWS Cloud, para no sumar un nivel de anidamiento [criterio propio].
- Grilla de 10 px. 180 px horizontal / 120 px vertical entre contenedores de 120×120; con 13+ servicios, 220 / 160. Padding de grupo 30 px; hijos desde x ≥ 20, y ≥ 40. ~20 px de etiqueta bajo cada icono de 48 [skill].
- Tamaños típicos [skill]: VPC 800–1200 × 500–800; AZ 380–580 × 420–720; subnet 350–550 × 400–700; Region 900–1400 × 600–900; AWS Cloud 1000–1500 × 700–1000.

Ejemplo de red (L2, una cuenta, 2 AZ). `@VPC`, `@AZ`, etc. se reemplazan por el estilo completo de §2; `@CAT(tint,stroke)`, `@RES(shape,color)` y `@SUB(shape,color)` por los de §3.1; `@EDGE`, `@FLOW` y `@LABEL` por los de §5 [criterio propio sobre estilos de la skill]:

```xml
<mxCell id="users" value="Usuarios" style="@USERS" vertex="1" parent="1"><mxGeometry x="40" y="160" width="107" height="98" as="geometry"/></mxCell>
<mxCell id="users-icon" value="" style="@RES(users,#232F3D)" vertex="1" parent="users"><mxGeometry x="30" y="30" width="48" height="48" as="geometry"/></mxCell>
<mxCell id="aws-cloud" value="AWS Cloud · prod-app (111111111111)" style="@AWS_CLOUD" vertex="1" parent="1"><mxGeometry x="200" y="140" width="1000" height="660" as="geometry"/></mxCell>
<mxCell id="region-use1" value="us-east-1" style="@REGION" vertex="1" parent="aws-cloud"><mxGeometry x="20" y="40" width="960" height="600" as="geometry"/></mxCell>
<mxCell id="vpc-main" value="VPC 10.0.0.0/16" style="@VPC" vertex="1" parent="aws-cloud"><mxGeometry x="40" y="90" width="920" height="530" as="geometry"/></mxCell>
<mxCell id="az-1" value="use1-az1" style="@AZ" vertex="1" parent="vpc-main"><mxGeometry x="20" y="40" width="430" height="470" as="geometry"/></mxCell>
<mxCell id="az-2" value="use1-az2" style="@AZ" vertex="1" parent="vpc-main"><mxGeometry x="470" y="40" width="430" height="470" as="geometry"/></mxCell>
<mxCell id="pub-1" value="Public subnet 10.0.0.0/24" style="@PUB" vertex="1" parent="az-1"><mxGeometry x="15" y="30" width="400" height="170" as="geometry"/></mxCell>
<mxCell id="priv-1" value="Private subnet 10.0.10.0/24" style="@PRIV" vertex="1" parent="az-1"><mxGeometry x="15" y="220" width="400" height="230" as="geometry"/></mxCell>
<mxCell id="pub-2" value="Public subnet 10.0.1.0/24" style="@PUB" vertex="1" parent="az-2"><mxGeometry x="15" y="30" width="400" height="170" as="geometry"/></mxCell>
<mxCell id="priv-2" value="Private subnet 10.0.11.0/24" style="@PRIV" vertex="1" parent="az-2"><mxGeometry x="15" y="220" width="400" height="230" as="geometry"/></mxCell>
<mxCell id="cat-alb" value="Load balancing" style="@CAT(#EDE7F6,#8C4FFF)" vertex="1" parent="pub-1"><mxGeometry x="30" y="35" width="120" height="120" as="geometry"/></mxCell>
<mxCell id="alb-web" value="ALB web&lt;div&gt;&lt;i&gt;az1 + az2&lt;/i&gt;&lt;/div&gt;" style="@SUB(application_load_balancer,#8C4FFF)" vertex="1" parent="cat-alb"><mxGeometry x="36" y="30" width="48" height="48" as="geometry"/></mxCell>
<mxCell id="cat-ecs-1" value="Compute" style="@CAT(#FFF2E8,#ED7100)" vertex="1" parent="priv-1"><mxGeometry x="30" y="50" width="120" height="120" as="geometry"/></mxCell>
<mxCell id="ecs-1" value="ECS orders" style="@RES(ecs,#ED7100)" vertex="1" parent="cat-ecs-1"><mxGeometry x="36" y="30" width="48" height="48" as="geometry"/></mxCell>
<mxCell id="cat-rds-1" value="Database" style="@CAT(#F5E6F7,#C925D1)" vertex="1" parent="priv-1"><mxGeometry x="240" y="50" width="120" height="120" as="geometry"/></mxCell>
<mxCell id="rds-1" value="RDS primary" style="@RES(rds,#C925D1)" vertex="1" parent="cat-rds-1"><mxGeometry x="36" y="30" width="48" height="48" as="geometry"/></mxCell>
<mxCell id="cat-ecs-2" value="Compute" style="@CAT(#FFF2E8,#ED7100)" vertex="1" parent="priv-2"><mxGeometry x="30" y="50" width="120" height="120" as="geometry"/></mxCell>
<mxCell id="ecs-2" value="ECS orders" style="@RES(ecs,#ED7100)" vertex="1" parent="cat-ecs-2"><mxGeometry x="36" y="30" width="48" height="48" as="geometry"/></mxCell>
<mxCell id="cat-rds-2" value="Database" style="@CAT(#F5E6F7,#C925D1)" vertex="1" parent="priv-2"><mxGeometry x="240" y="50" width="120" height="120" as="geometry"/></mxCell>
<mxCell id="rds-2" value="RDS standby" style="@RES(rds,#C925D1)" vertex="1" parent="cat-rds-2"><mxGeometry x="36" y="30" width="48" height="48" as="geometry"/></mxCell>
<mxCell id="e-users-alb" style="@EDGE" edge="1" parent="1" source="users" target="alb-web"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e-users-alb-l" value="HTTPS 443" style="@LABEL" connectable="0" vertex="1" parent="e-users-alb"><mxGeometry relative="1" x="-0.3" y="-15" as="geometry"><mxPoint as="offset"/></mxGeometry></mxCell>
<mxCell id="e-alb-ecs1" style="@EDGE" edge="1" parent="1" source="alb-web" target="ecs-1"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e-alb-ecs2" style="@EDGE" edge="1" parent="1" source="alb-web" target="ecs-2"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e-ecs1-rds1" style="@EDGE" edge="1" parent="1" source="ecs-1" target="rds-1"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e-rds-sync" style="@FLOW" edge="1" parent="1" source="rds-1" target="rds-2"><mxGeometry relative="1" as="geometry"/></mxCell>
```

La regla de la skill dice "aristas a iconos"; su propio ejemplo multirregión las conecta al contenedor de categoría de 120×120. Ambas cosas se ven bien; elegir una y no mezclar.

---

## 5. Aristas

Estilos [skill]:

| Uso | `style` |
|---|---|
| `@EDGE` directo | `edgeStyle=orthogonalEdgeStyle;html=1;endArrow=block;elbow=vertical;startArrow=none;endFill=1;strokeColor=#545B64;rounded=0` |
| Bidireccional | `edgeStyle=orthogonalEdgeStyle;html=1;endArrow=block;elbow=vertical;startArrow=block;startFill=1;endFill=1;strokeColor=#545B64;rounded=0` |
| Asíncrono u opcional | `edgeStyle=orthogonalEdgeStyle;html=1;endArrow=block;elbow=vertical;startArrow=none;endFill=1;strokeColor=#545B64;rounded=0;dashed=1` |
| `@FLOW` flujo de datos | `edgeStyle=orthogonalEdgeStyle;html=1;endArrow=open;elbow=vertical;startArrow=none;endFill=0;strokeColor=#545B64;rounded=0` |
| `@LABEL` etiqueta | `edgeLabel;html=1;align=center;verticalAlign=middle;resizable=0;points=[];fontSize=11;fontFamily=Helvetica;labelBackgroundColor=none;` |

Añadir `fontFamily=Helvetica;` a las aristas. Etiqueta: celda hija con `connectable="0"`, `vertex="1"`, `parent=<id arista>`, geometría `relative="1"`; `x` de −1 (origen) a 1 (destino), `y` desplaza en perpendicular.

Confianza del modelo → estilo [criterio propio, sobre 04 §4.2]:

| `confidence` | Estilo | Etiqueta |
|---|---|---|
| `declared` | Directo o el que pida `kind` | Protocolo/puerto |
| `observed` | Directo | Sufijo "(obs.)" |
| `inferred` | `dashed=1;dashPattern=1 4;strokeColor=#7D8998` (punteada gris) | Sufijo "(inferida)" |

`kind` → estilo: `routes`/`invokes`/`reads`/`writes` directo; `publishes`/`triggers` asíncrono; `replicates` `@FLOW` (bidireccional si es activo-activo). Las discontinuas quedan para asíncrono y *failover* (la skill limita los puntos de decisión a 1–2, con `fontStyle=2` y `[condición]`).

Ruteo [skill]: `orthogonalEdgeStyle`; en conexiones adyacentes dejar que draw.io rutee; varias salidas de un mismo icono por lados o puntos distintos (`exitX`/`exitY`, `entryX`/`entryY` en 0–1); ≥20 px rectos junto a cada punta; *waypoints* para rodear contenedores:
```xml
<mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="300" y="150"/><mxPoint x="300" y="250"/></Array></mxGeometry>
```
Las aristas no cruzan contenedores de servicio; en pasillos paralelos, separar 20 px.

---

## 6. Vistas recomendadas [04 §3.4, §4.4]

| Vista | Contenido | Agrupación y layout |
|---|---|---|
| L0 organización | OUs, cuentas, red compartida (TGW, Cloud WAN), híbrido, flujos entre cuentas. Sin recursos sueltos | Account por cuenta; aristas entre cuentas **siempre** |
| L1 cuenta/región | VPC, *workloads* colapsados (una caja por app o *stack*), servicios gestionados principales | Una Region por columna |
| L2 *workload* | Flujo de petición con pasos numerados (Route 53 → CloudFront → WAF → ALB → ECS → RDS), AZ y subnets que importan | De arriba abajo (escalonado) o izquierda a derecha (*pipeline*) |
| Red | Subnets por AZ en grilla, route tables, IGW, NAT, VPCE, TGW, DNS | VPC > AZ > subnet |
| Seguridad | Referencias SG → SG, WAF, KMS, confianza IAM entre cuentas | Grupos SG; IAM permitido |
| Datos y eventos | Colas, *streams*, EventBridge, DLQ, *triggers* de Lambda | Izquierda a derecha; asíncrono en discontinua |
| DR | Región primaria y secundaria lado a lado, replicación (S3 CRR, Aurora Global, tablas globales, Backup entre regiones), *failover* de Route 53 | RTO/RPO en la leyenda |

- **Límite: ~25–40 iconos por diagrama.** Por encima, partir o colapsar ("Lambda × 37"). Un nivel por diagrama; no mezclar L0 con L2.
- Servicios transversales (CloudWatch, CloudTrail, X-Ray, IAM) solo en un grupo "Auxiliary Services" discontinuo, sin aristas ni pasos [skill]. Una vista por audiencia [04].

---

## 7. Título, metadatos y leyenda

**Bloque de título** [skill]: grupo `title-group` (`style="group;fontFamily=Helvetica;"`, `connectable="0"`, `parent="1"`, x=50 y=30, ancho = diagrama) con: título `text;html=1;…;fontSize=30;fontStyle=1;fontFamily=Helvetica;` (alto 42), subtítulo `fontSize=16` en y=40, y separador `line;strokeWidth=2;html=1;strokeColor=#FF9900;fontFamily=Helvetica;` en y=70.

**Metadatos** [criterio propio], bajo el título (y≈115) o al pie de la leyenda:
```xml
<mxCell id="meta" value="&lt;b&gt;Cuenta:&lt;/b&gt; prod-app (111111111111) · &lt;b&gt;Región:&lt;/b&gt; us-east-1 · &lt;b&gt;Inventario:&lt;/b&gt; 2026-11-29 UTC · &lt;b&gt;Fuente:&lt;/b&gt; Config aggregator + Describe* · &lt;b&gt;Cobertura:&lt;/b&gt; parcial · &lt;b&gt;Aristas inferidas:&lt;/b&gt; 3" style="text;html=1;align=left;verticalAlign=top;whiteSpace=wrap;fontSize=11;fontFamily=Helvetica;fontColor=#545B64;" vertex="1" parent="1"><mxGeometry x="50" y="112" width="1150" height="20" as="geometry"/></mxCell>
```
Incluir siempre: alias e ID de cuenta, regiones, fecha UTC del inventario, fuentes usadas, nivel de cobertura y conteo de aristas `inferred`. En diseños propios: "Propuesta, no desplegada".

**Leyenda de pasos** [skill], desde 7 servicios o con varias ramas:
- *Badges* en el diagrama: 28×28, `rounded=1;whiteSpace=wrap;html=1;fillColor=#007CBD;strokeColor=default;fontColor=#FFFFFF;fontStyle=1;fontSize=16;fontFamily=Helvetica;shadow=1;glass=0;strokeWidth=2;align=center;verticalAlign=middle;labelBackgroundColor=none;`, junto al **origen** de la flecha, 20 px arriba o a la izquierda, ≥10 px de holgura.
- Panel lateral derecho en `x = borde derecho + 40`, `y = 30`, ~650 px de ancho, `shape=mxgraph.basic.rect;fillColor=light-dark(#EDF3FF,#305363);strokeColor=#6c8ebf;`, alto igual al diagrama. Cada paso: *badge* 40×38 (`fontSize=22`) y texto de 14 px en x=52 con `color: light-dark(rgb(0,0,0), rgb(255,255,255))`.
- Caja "Line Styles" (`fillColor=light-dark(#F5F5F5,#29393B)`): explicar cada estilo usado. Agregar siempre la punteada gris = `inferred` y "(obs.)" = `observed` [criterio propio].

---

## 8. Exportación (opcional, la hace el usuario)

El agente entrega el `.drawio` y, si se pide imagen, **le da al usuario** el comando; no instala draw.io. draw.io Desktop v32.7.4 es la última versión vista el 2026-11-26 [04].

| SO | Ejecutable |
|---|---|
| Windows | `drawio` si está en el PATH (`where drawio`); si no, `"C:\Program Files\draw.io\draw.io.exe"` |
| macOS | `/Applications/draw.io.app/Contents/MacOS/draw.io` |
| Linux | `drawio` (snap, apt o flatpak) |

```bash
drawio -x -f png -e -b 10 -o docs/red-prod.drawio.png docs/red-prod.drawio
# PowerShell: & "C:\Program Files\draw.io\draw.io.exe" -x -f png -e -b 10 -o docs\red-prod.drawio.png docs\red-prod.drawio
```

- Flags [skill]: `-x` exportar, `-f png|svg|pdf`, `-e` incrusta el XML (la imagen sigue editable), `-b 10` borde, `-o` salida, `-t` fondo transparente (PNG), `-s` escala, `--width`/`--height`, `-a` todas las páginas (PDF), `-p` página (base 0).
- Nombre con doble extensión: `x.drawio.png`. A diferencia de la skill, **conservar el `.drawio`** junto a la imagen [04 §3.3].
- Convención de AWS Networking Best Practices [04 §3.3]: PNG de ≤1.200 px de ancho (`--width 1200`), legible a 700 px y de menos de 500 KB.
- Si hay PNG, el agente puede leer la imagen para revisarla.

---

## 9. Alternativa Mermaid (Markdown) [04 §2.4]

`flowchart` con `subgraph`: se ve en GitHub, GitLab y casi todo visor; sin iconos AWS.

```mermaid
flowchart LR
  users([Usuarios]) -->|HTTPS 443| alb
  subgraph acct["AWS · prod-app (111111111111)"]
    subgraph use1["us-east-1"]
      subgraph vpc["VPC 10.0.0.0/16"]
        subgraph pub1["use1-az1 · pública"]
          alb[ALB web]
        end
        subgraph priv1["use1-az1 · privada"]
          ecs1[ECS orders]
          rds1[(RDS primary)]
        end
      end
      ddb[(DynamoDB orders)]
    end
  end
  alb --> ecs1 -->|TCP 5432| rds1
  ecs1 -. "inferida (IAM)" .-> ddb
```

`architecture-beta` (desde v11.1.0; vigente `mermaid@12.3.0`): `group` anidable con `in`, `service`, `junction`, aristas por lado (`T`, `B`, `L`, `R`). Iconos por defecto: `cloud`, `database`, `disk`, `internet`, `server`.

```mermaid
architecture-beta
  group vpc(cloud)[VPC 10.0.0.0/16]
  group priv(cloud)[Private subnet] in vpc
  service alb(internet)[ALB web] in vpc
  service ecs(server)[ECS orders] in priv
  service rds(database)[RDS primary] in priv
  alb:R -- L:ecs
  ecs:R -- L:rds
```

Limitaciones de `architecture-beta`: sigue en *beta* (la sintaxis puede cambiar); **las aristas no llevan etiqueta**; no se conectan grupos directamente; solapes de layout conocidos (issue #6120); GitHub y GitLab no renderizan *packs* de iconos propios (los de Iconify como `logos:aws-lambda` o `aws-icons-mermaid.json` de aws-icons-for-plantuml v23.1 requieren `registerIconPacks`) ([issue #6109](https://github.com/mermaid-js/mermaid/issues/6109)). Para entregables con aspecto AWS oficial, usar draw.io.

---

## 10. Checklist de calidad

**Estructura**
- [ ] El XML parsea; `mxfile > diagram > mxGraphModel > root`; celdas `0` y `1`; IDs únicos y descriptivos.
- [ ] Sin contenido comprimido, sin `--` en comentarios, entidades escapadas, sin `background` en `mxGraphModel`.
- [ ] Todo `parent`, `source` y `target` existe; los padres van antes que sus hijos.
- [ ] Cada `resIcon=`/`shape=mxgraph.aws4.*` está en el catálogo de §3.2 (`aws4-shapes.json`). Cada `grIcon` es uno de: `group_aws_cloud`, `group_aws_cloud_alt`, `group_account`, `group_region`, `group_vpc2`, `group_security_group`, `group_auto_scaling_group`, `group_aws_step_functions_workflow`, `group_corporate_data_center`, `group_on_premise`, `group_ec2_instance_contents`, `group_spot_fleet`, `group_elastic_beanstalk`, `group_iot_greengrass`, `group_iot_greengrass_deployment`. Nada inventado.
- [ ] Region con `container=0`; VPC, AZ, subnet, SG y ASG con `container=1;pointerEvents=0`.
- [ ] `fontFamily=Helvetica` en todo; `labelBackgroundColor=none` en etiquetas de aristas.

**Layout**
- [ ] Coordenadas en múltiplos de 10; cada hijo dentro de los límites de su padre; sin solapes de iconos, etiquetas ni *badges*.
- [ ] Ubicación correcta (ALB y NAT en pública; cómputo y datos en privada; globales fuera de la Region; actores fuera de AWS Cloud).
- [ ] Aristas sin atravesar contenedores; salidas distintas cuando un icono tiene varias.
- [ ] ≤ 25–40 iconos y un solo nivel (L0, L1 o L2).

**Contenido**
- [ ] Título, subtítulo y metadatos (cuenta, región, fecha, fuente, cobertura).
- [ ] Leyenda con estilos de línea, incluida la de `inferred`; pasos numerados desde 7 servicios.
- [ ] Toda arista del diagrama existe en el modelo con `evidence`; las `inferred` se ven punteadas.
- [ ] Ningún secreto ni dato personal en etiquetas (variables de entorno, tags sensibles, correos, valores TXT).
- [ ] Recursos detenidos o filtrados contados en el informe, no dibujados.

---

## 11. Atribución y licencia

Partes de §0–§5, §7 y §8 (estilos de grupos, de iconos y de aristas; esqueleto XML; colores de categoría; plantillas de título, leyenda y *badges*; reglas de layout; flags del CLI; nombres de *shapes*) se copiaron o tradujeron y resumieron de:

- Repositorio: [awslabs/agent-plugins](https://github.com/awslabs/agent-plugins), rama `main` leída el 2026-11-29. Último *commit* que toca la carpeta de la skill: `d8952ba74ecc23f3739b70b73e41a1dba69a17b2` (2026-04-16).
- Rutas: `plugins/deploy-on-aws/skills/aws-architecture-diagram/SKILL.md`, `…/references/*.md` y `plugins/deploy-on-aws/scripts/lib/{aws4-shapes.json,fix_icon_colors.py}`.
- Licencia: **Apache License 2.0** ([LICENSE](https://github.com/awslabs/agent-plugins/blob/main/LICENSE), [texto](https://www.apache.org/licenses/LICENSE-2.0)).
- NOTICE del repositorio: "Agent Plugins for AWS — Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved."
- Cambios respecto del original: traducción al español, condensación, contradicciones señaladas (colores, aristas a icono o a contenedor) y agregados propios marcados **[criterio propio]** (anidamiento por vista, estilos por `confidence`, bloque de metadatos, ejemplo de red, conservar el `.drawio` al exportar).
- `aws4-shapes.json` declara venir de `Sidebar-AWS4.js` y `aws4.xml` de jgraph/drawio (draw.io v29.6.1, 2026-03-06).
- Estilos de subnets y de los grupos "Corporate data center", "Server contents", EC2/Spot/Beanstalk y Security group: [jgraph/drawio `Sidebar-AWS4.js`](https://github.com/jgraph/drawio/blob/dev/src/main/webapp/js/diagramly/sidebar/Sidebar-AWS4.js) (rama `dev`, último *commit* del archivo `f3abfe0f082c`, 2026-09-08) y comportamiento de `grIcon` en [`mxAWS4.js`](https://github.com/jgraph/drawio/blob/dev/src/main/webapp/shapes/mxAWS4.js), leídos el 2026-11-29. Licencia de jgraph/drawio: Apache-2.0.
- Los iconos de AWS se rigen por sus propios términos: [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/) (CC-BY-ND 2.0 según aws-icons-for-plantuml) [04 §3.1]. No cambiar sus colores ni modificarlos.
