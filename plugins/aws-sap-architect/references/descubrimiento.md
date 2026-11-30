# Descubrimiento de infraestructura AWS en solo lectura

Propósito: procedimiento para inventariar una o varias cuentas AWS sin escribir nada y dejar un modelo JSON listo para diagramar.

- Revisado: 2026-11-26 (investigación) · destilado 2026-11-29
- Fuente: `research/04-descubrimiento-y-diagramas.md` §1 y §4 (hoy sin URLs nuevas). Operaciones y campos cotejados el 2026-11-29 con los modelos de servicio locales de AWS CLI v2.37.13, sin llamar a ninguna cuenta.

---

## 0. Reglas fijas

- **Nunca crear, modificar ni borrar nada en AWS.**
- **Ninguna lectura que cree recursos o cueste:** ni índices o vistas de Resource Explorer, ni `start-resource-scan` (IaC generator), ni Reachability Analyzer o Network Access Analyzer, ni Athena, ni activar Config o el SLR de Resource Explorer.
- Si una fuente requiere habilitarse o crear algo: **no disponible** en el informe de cobertura, y se sigue con otra.
- Solo el MCP de AWS que ya existe en la sesión (`call_aws` o `aws___run_script`). No instalar ni configurar nada.
- Nada sensible en salidas, modelo ni diagramas (§5).

---

## 1. Contrato del guardia

Un guardia bloquea lo que no cumpla esto. Todo comando de este archivo lo cumple.

### 1.1 `call_aws` (CLI)

- Forma: `aws [opciones globales] <servicio> <operación> [argumentos]`. `cli_command` puede ser una lista de hasta 20 comandos. Admite `--region *` (barrido de todas las regiones).
- Prefijos de operación permitidos: `describe-`, `get-`, `list-`, `search-`, `lookup-`, `batch-get-`, `head-`, `simulate-`, `validate-`, `estimate-`. Además, como excepciones explícitas: `aws s3 ls` **sin argumentos**, `configservice select-resource-config` / `select-aggregate-resource-config` (advanced query) y `resource-explorer-2 search`.
- Opciones globales permitidas antes del servicio: `--region`, `--profile`, `--output`, `--query`, `--no-paginate`, `--max-items`, `--page-size`, `--starting-token`, `--no-cli-pager`, `--color`.

**Rechazadas aunque tengan prefijo válido** (datos de negocio, secretos o credenciales): `s3api get-object*`, `select-object-content` · `secretsmanager get-secret-value`, `batch-get-secret-value` · `ssm get-parameter*` · `dynamodb get-item`, `batch-get-item`, `query`, `scan` · `logs get-log-events`, `filter-log-events`, `get-query-results`, `start-query` · `lambda get-function` (usar `get-function-configuration`) · `ec2 get-password-data`, `get-console-output`, `get-console-screenshot` · `ecr get-authorization-token`, `get-login-password` · `sts get-session-token`, `get-federation-token` · `kinesis get-records`, `get-shard-iterator` · `athena get-query-results` · `codecommit get-file`, `get-blob`, `get-folder` · `cognito-identity get-credentials-for-identity`, `get-open-id-token*` · `aws s3 ls <bucket>` y `s3api list-objects`, `list-objects-v2`, `list-object-versions` (claves de objetos) · `ec2 describe-instance-attribute --attribute userData` y `describe-launch-template-versions` (*user data*) · `codebuild batch-get-projects` (variables de entorno) · `cloudtrail lookup-events` (actividad de usuarios).

**Permitida por el guardia pero que el agente no usa:** `xray get-service-graph`, por costo **[no verificado]**; solo si el usuario lo pide.

**Efectos del contrato sobre el procedimiento de 04:**

| Fuente de 04 | Con el guardia |
|---|---|
| Config advanced query (`configservice select-resource-config`, `select-aggregate-resource-config`) | **Permitida**: es la fuente principal (§3.1) |
| Resource Explorer `search` | **Permitida**; corta en 1.000 resultados: para más, `list-resources` (§3.2) |
| Saltar de cuenta con `sts assume-role` | **Bloqueado**: solo perfiles y servidores existentes (§6) |

### 1.2 `aws___run_script` (Python con boto3 en un *sandbox* de AWS)

- `import` solo de: `boto3`, `botocore`, `json`, `datetime`, `collections`, `itertools`, `re`, `math`, `typing`.
- Clientes: `x = boto3.client('svc', ...)` o `session.client(...)`. Sobre ellos solo operaciones de lectura en *snake_case* con los mismos prefijos y exclusiones (`describe_instances`, `get_paginator('list_functions')`).
- Prohibido: `boto3.resource`, `get_waiter`, `exec`, `eval`, `open`, `getattr`, `__import__` y cualquier atributo que empiece con `_`.
- Sin hilos (no se pueden importar): un *script* por cuenta y región. No usar `client.meta`, `client.exceptions` ni `can_paginate`; capturar `botocore.exceptions.ClientError`.
- Varias cuentas: el proxy del AWS MCP Server (≥1.6.0) acepta varios perfiles e inyecta `aws_profile` en `run_script` (04 §1.2.8). Usar solo los perfiles que la herramienta declare.

Esqueleto válido (una región; red + Lambda sin variables de entorno):

```python
import json
import boto3
from botocore.config import Config
from botocore.exceptions import ClientError

REGION = 'us-east-1'
CFG = Config(retries={'max_attempts': 10, 'mode': 'adaptive'})
ec2 = boto3.client('ec2', region_name=REGION, config=CFG)
lam = boto3.client('lambda', region_name=REGION, config=CFG)
out = {'region': REGION, 'subnets': [], 'functions': [], 'errors': []}
try:
    for page in ec2.get_paginator('describe_subnets').paginate():
        for s in page['Subnets']:
            out['subnets'].append({'id': s['SubnetId'], 'vpc': s['VpcId'], 'azId': s.get('AvailabilityZoneId')})
except ClientError as e:
    out['errors'].append({'op': 'ec2:DescribeSubnets', 'code': e.response['Error']['Code']})
try:
    for page in lam.get_paginator('list_functions').paginate():
        for f in page['Functions']:
            vpc = f.get('VpcConfig') or {}
            # Environment se descarta: nunca se copia al resultado
            out['functions'].append({'arn': f['FunctionArn'], 'role': f.get('Role'),
                                     'subnets': vpc.get('SubnetIds', []), 'sgs': vpc.get('SecurityGroupIds', [])})
except ClientError as e:
    out['errors'].append({'op': 'lambda:ListFunctions', 'code': e.response['Error']['Code']})
print(json.dumps(out, default=str))
```

Cómo devuelve el resultado la herramienta (impresión o variable) depende de su descripción en la sesión **[no verificado]**.

---

## 2. Preflight

Objetivo: saber quién soy, dónde miro y qué fuentes hay **antes** de inventariar. Termina en el informe de cobertura (§2.4).

### 2.1 Identidad

```bash
aws sts get-caller-identity                     # Account, Arn, UserId
aws sts get-caller-identity --profile <perfil>  # una vez por perfil distinto
```

- Comparar `Account` con la cuenta esperada para el pedido. Si no coincide: **parar y avisar**.
- Organización: `aws organizations describe-organization` funciona desde una cuenta miembro. `list-accounts`, `list-roots`, `list-organizational-units-for-parent`, `list-delegated-administrators` y `list-aws-service-access-for-organization` solo en la cuenta de gestión o un administrador delegado; `AccessDenied` ahí se anota, no es error.

### 2.2 Regiones

```bash
aws account list-regions --region-opt-status-contains ENABLED ENABLED_BY_DEFAULT --query 'Regions[].RegionName'
aws ec2 describe-regions --query 'Regions[].RegionName'   # alternativa: sin --all-regions devuelve las habilitadas
aws ec2 describe-availability-zones --region <r> --query 'AvailabilityZones[].{name:ZoneName,id:ZoneId}'
```

- No asumir una lista fija de regiones.
- Barrido barato de "dónde hay algo": `aws ec2 describe-vpcs --region * --query 'Vpcs[].[VpcId,IsDefault]'`, igual con `lambda list-functions --query 'Functions[].FunctionArn'`, `rds describe-db-instances --query 'DBInstances[].DBInstanceArn'`.
- Usar el **AZ ID** (`use1-az1`), no el nombre: los nombres se asignan distinto en cada cuenta.

### 2.3 Qué fuentes existen

| Fuente | Comando de detección | Disponible si… (si no: "no disponible", sin crear nada) |
|---|---|---|
| Config *recorder* (por región) | `aws configservice describe-configuration-recorders`, `describe-configuration-recorder-status` | `recording=true`. Ver `recordingGroup.allSupported`, `resourceTypes`, `exclusionByResourceTypes` |
| Config *aggregator* | `aws configservice describe-configuration-aggregators`, `describe-configuration-aggregator-sources-status --configuration-aggregator-name <agg>` | Existe y sus fuentes no están en `FAILED` |
| Resource Explorer | `aws resource-explorer-2 list-indexes` (`Region`, `Type` `LOCAL`/`AGGREGATOR`), `list-views`, `get-default-view`, `get-view --view-arn <arn>` | Hay índice y vista en la región. Multicuenta solo si la vista ya existe |
| CloudFormation | `aws cloudformation list-stacks --stack-status-filter CREATE_COMPLETE UPDATE_COMPLETE UPDATE_ROLLBACK_COMPLETE IMPORT_COMPLETE` | Hay *stacks* |
| IaC generator | `aws cloudformation list-resource-scans` | Hay un *scan* hecho por una persona (expira a los 30 días). Nunca `start-resource-scan` |
| Network Manager | `aws networkmanager describe-global-networks --region us-west-2` | Hay red global. Es global y su *endpoint* está en `us-west-2` (`endpoints.json` de la CLI) |
| Application Signals | `aws application-signals list-services --start-time <t0> --end-time <t1>` | Devuelve servicios |
| IaC del repo | Glob/Grep: `**/*.tf`, `cdk.out/*.template.json`, `template.y*ml`, `AWSTemplateFormatVersion` | Hay archivos |

### 2.4 Informe de cobertura (plantilla, se entrega antes de dibujar)

```markdown
## Cobertura — <alias> (<cuenta>) · <fecha UTC> · perfil <perfil>
| Fuente | Estado | Alcance | Nota |
|---|---|---|---|
| Identidad | OK | <cuenta> / <rol> | coincide con lo esperado |
| Config recorder | parcial | us-east-1 sí; sa-east-1 no | allSupported=false |
| Config aggregator | no disponible | — | no existe; no se crea |
| Resource Explorer | parcial | índice LOCAL us-east-1 | sin SLR: resultados parciales |
| Describe/List | sin permiso | elbv2 describe-rules | AccessDenied |

**No visto:** … **Supuestos:** … **Aristas inferidas:** n **Redactado:** <campos>
```

Estados posibles: `OK`, `parcial`, `no disponible` (no existe o requiere crear algo), `sin permiso` (`AccessDenied`), `región deshabilitada`.

---

## 3. Orden de fuentes

| # | Fuente | Aporta | Cuándo |
|---|---|---|---|
| 1 | AWS Config advanced query (aggregator → local) | Inventario de lo que graba el *recorder* + `relationships` | Siempre que exista y grabe |
| 2 | Resource Explorer `search` / `list-resources` | Huecos de Config: tipos o regiones no grabados, recursos sin tags | Si ya hay índice y vista |
| 3 | `Describe*`/`List*`/`Get*` por servicio | Relaciones finas (§4) y todo lo anterior si no hay 1 ni 2 | Siempre, solo para tipos presentes |
| 4 | CloudFormation e IaC del repo | Agrupación lógica (app, componente) y relaciones declaradas | Siempre que haya |
| + | Tagging API, Cloud Control, Network Manager, Application Signals | Complementos (§3.5) | Según huecos |

### 3.1 AWS Config

**Primero, advanced query** (SQL `SELECT` sobre la configuración actual, sin costo adicional; [doc](https://docs.aws.amazon.com/config/latest/developerguide/querying-AWS-resources.html), [ejemplos de relaciones](https://docs.aws.amazon.com/config/latest/developerguide/examplerelationshipqueries.html)):

```bash
# Conteo por tipo en toda la organización (dimensiona y detecta huecos)
aws configservice select-aggregate-resource-config --configuration-aggregator-name <agg> \
    --expression "SELECT resourceType, COUNT(*) GROUP BY resourceType"
# Recursos relacionados con una VPC (subnets, route tables, IGW, SG...)
aws configservice select-aggregate-resource-config --configuration-aggregator-name <agg> \
    --expression "SELECT resourceId, resourceType, accountId, awsRegion WHERE relationships.resourceId = 'vpc-abcd1234'"
# Sin agregador: misma SQL en la cuenta y región actuales
aws configservice select-resource-config \
    --expression "SELECT resourceId, resourceType, availabilityZone WHERE resourceType = 'AWS::EC2::Subnet'"
```

Límites del SQL: sin `JOIN`, `FROM`, `AS`, `DISTINCT`, `HAVING`, `UNION` ni consultas de `NULL`; no desanida estructuras como tags; `SELECT *` solo trae propiedades escalares de primer nivel; comodines solo como sufijo y con 3 caracteres o más; no ve recursos borrados ni `ResourceNotRecorded`. Si una consulta falla o el tipo no es consultable, usa las operaciones de abajo.

**Complemento: operaciones por recurso.** Con agregador (`<agg>`):

```bash
aws configservice get-aggregate-discovered-resource-counts --configuration-aggregator-name <agg> --group-by-key RESOURCE_TYPE
#   también --group-by-key ACCOUNT_ID | AWS_REGION: dimensiona y detecta huecos
aws configservice list-aggregate-discovered-resources --configuration-aggregator-name <agg> \
    --resource-type AWS::EC2::Subnet --filters AccountId=<cuenta>,Region=<r>
aws configservice get-aggregate-resource-config --configuration-aggregator-name <agg> \
    --resource-identifier SourceAccountId=<cuenta>,SourceRegion=<r>,ResourceId=<id>,ResourceType=AWS::EC2::Subnet \
    --query 'ConfigurationItem.{id:resourceId,type:resourceType,az:availabilityZone,rel:relationships}'
```

Sin agregador (por cuenta y región):

```bash
aws configservice get-discovered-resource-counts
aws configservice list-discovered-resources --resource-type AWS::EC2::VPC
aws configservice get-resource-config-history --resource-type AWS::EC2::VPC --resource-id <id> --limit 1 \
    --query 'configurationItems[0].{id:resourceId,rel:relationships,az:availabilityZone}'
```

- `relationships` (`resourceType`, `resourceId`, `relationshipName`) solo viene en `ConfigurationItem` (`get-aggregate-resource-config`, `get-resource-config-history`): una llamada por recurso, así que reservarla a lo que `Describe*` no da. El resto sale de §4.
- `batch-get-resource-config` y `batch-get-aggregate-resource-config` devuelven `BaseConfigurationItem`: `configuration` en lote, **sin** `relationships`.
- Config solo ve lo que el *recorder* graba: ni borrados ni `ResourceNotRecorded`; no todos los tipos son consultables ([aws-config-resource-schema](https://github.com/awslabs/aws-config-resource-schema/tree/master/config/properties/resource-types)).
### 3.2 Resource Explorer (solo si ya hay índice y vista)

```bash
aws resource-explorer-2 search --region <región de la vista> --view-arn <arn> --query-string 'service:ec2'
#   search corta en 1.000 resultados; para inventarios completos, list-resources:
aws resource-explorer-2 list-resources --region <región de la vista> --view-arn <arn> --max-results 1000
aws resource-explorer-2 list-resources --region <r> --view-arn <arn> --filters FilterString='account:<cuenta>'
aws resource-explorer-2 list-resources --region <r> --view-arn <arn> --filters FilterString='tag:none'
aws resource-explorer-2 list-supported-resource-types
```

- Sin `--view-arn` usa la vista por defecto de la región; si no hay, error → "no disponible".
- Cada `Resource` trae `Arn`, `OwningAccountId`, `Region`, `ResourceType` (`ec2:instance`), `Service`, `CfnResourceType` y `Properties` (tags). Normalizar con `CfnResourceType` cuando venga; si no, conservar `ResourceType` y anotarlo.
- `MaxResults` 1–1.000, `NextToken` válido 24 h, cuota fija de **3 operaciones no-Search/s**. Eventualmente consistente y sin relaciones.
- Desde 2025-10-06 viene activado por defecto: con permisos de solo lectura da **resultados parciales** (lo etiquetado y lo creado sin tags tras el descubrimiento inmediato). Los resultados completos exigen crear el *service-linked role* en la primera búsqueda de la región, que es una escritura: el agente no lo hace y anota "parcial" ([doc](https://docs.aws.amazon.com/resource-explorer/latest/userguide/welcome.html)).
- Sintaxis de filtros más allá de `account:` y `tag:none` (por ejemplo `region:`, `resourcetype:`, `service:`) **[no verificado]**.

### 3.3 `Describe*`/`List*` por servicio

- Solo para los tipos que aparecieron en 1–2 (o todos los de §4 si no hay 1–2), siempre con `--query` que proyecte lo necesario.
- Listas de hasta 20 comandos por `call_aws`, o un `run_script` por cuenta y región con paginadores y reintentos `adaptive`.
- Servicios globales: IAM, Route 53 y CloudFront firman en `us-east-1`; Network Manager en `us-west-2`. WAF de CloudFront: `wafv2 list-web-acls --scope CLOUDFRONT --region us-east-1`.

### 3.4 CloudFormation e IaC del repo

```bash
aws cloudformation list-stack-resources --stack-name <s> \
    --query 'StackResourceSummaries[].{logical:LogicalResourceId,physical:PhysicalResourceId,type:ResourceType}'
aws cloudformation describe-stacks --stack-name <s> --query 'Stacks[0].{tags:Tags,params:Parameters[].ParameterKey}'
aws cloudformation get-template --stack-name <s> --template-stage Processed   # redactar antes de guardar
```

- Los *stacks* dan la agrupación lógica (app o componente C4) y relaciones declaradas (`Ref`, `GetAtt`, `DependsOn`).
- *Scan* existente del IaC generator: `list-resource-scan-resources --resource-scan-id <id>` y `list-resource-scan-related-resources --resource-scan-id <id> --resources …`. Si faltaron permisos al escanear, el *scan* excluyó recursos en silencio.
- IaC del repo: leer con Glob/Grep/Read `*.tf`, plantillas CFN/SAM y `cdk.out/*.template.json`. **No ejecutar** `terraform`, `cdk` ni `sam` (tocan *backends* o la cuenta).
- Un `terraform.tfstate` local trae secretos en claro: extraer solo tipo, ID, ARN y referencias.
- Cruce IaC ↔ cuenta: por ARN, ID físico o tag `aws:cloudformation:stack-name`. Lo declarado en IaC que no aparece en la cuenta → `status: "iac-only"`.

### 3.5 Complementos

| Fuente | Comando | Uso |
|---|---|---|
| Tagging API | `aws resourcegroupstaggingapi get-resources --resources-per-page 100` | Agrupar por `app`/`env` |
| Cloud Control | `aws cloudcontrol list-resources --type-name AWS::EC2::VPC` | Esquema único `AWS::Svc::Tipo`; `MaxResults` ≤100. Algunos tipos exigen el padre en `--resource-model` (Listener → `LoadBalancerArn`, EKS AddOn → `ClusterName`, WAFv2 WebACL → `Scope`). `get-resource` trae todo: redactar |
| Network Manager | `aws networkmanager get-network-resource-relationships --global-network-id <id> --region us-west-2` | Topología TGW/Cloud WAN multicuenta |
| Application Signals | `aws application-signals list-service-dependencies --start-time <t0> --end-time <t1> --key-attributes <…>` | Aristas `observed` |
| AppRegistry | `aws servicecatalog-appregistry list-applications`, `list-associated-resources --application <id>` | Pertenencia a aplicación (que myApplications use AppRegistry **[no verificado]**) |

---

## 4. Relaciones a extraer

Fuente de la tabla: 04 §1.4. Cada fila da la arista del modelo (§8) con `confidence: declared` salvo que se diga otra cosa.

### 4.1 Red

| Relación | Operación de lectura | Campos clave · nota |
|---|---|---|
| Cuenta → Región → VPC | `ec2 describe-vpcs` | `VpcId`, `CidrBlock`, `IsDefault`, `OwnerId` |
| VPC → Subnet → AZ | `ec2 describe-subnets` | `VpcId`, `AvailabilityZoneId`, `CidrBlock` |
| Subnet pública o privada | `ec2 describe-route-tables` | `Associations[].SubnetId`/`Main`; pública si `0.0.0.0/0` → `igw-*`. Sin asociación explícita = *main route table*. No clasificar por nombre ni `MapPublicIpOnLaunch` |
| Route table → destinos | `ec2 describe-route-tables`, `describe-nat-gateways`, `describe-internet-gateways`, `describe-egress-only-internet-gateways` | `Routes[]`: `GatewayId`, `NatGatewayId`, `TransitGatewayId`, `VpcPeeringConnectionId`, `NetworkInterfaceId`, `DestinationPrefixListId` |
| TGW ↔ VPC, VPN, DX, *peering* | `ec2 describe-transit-gateways`, `describe-transit-gateway-attachments`, `describe-transit-gateway-vpc-attachments`, `describe-transit-gateway-peering-attachments`, `describe-transit-gateway-route-tables`, `get-transit-gateway-route-table-associations`, `get-transit-gateway-route-table-propagations`, `search-transit-gateway-routes` | `ResourceType`, `ResourceId`, `ResourceOwnerId`, `SubnetIds`. `search-transit-gateway-routes` exige `--transit-gateway-route-table-id` y `--filters` (p. ej. `Name=state,Values=active`). El TGW suele estar en la cuenta de red, compartido por RAM |
| Compartido por RAM | `ram get-resource-shares --resource-owner SELF\|OTHER-ACCOUNTS`, `ram get-resource-share-associations --association-type RESOURCE\|PRINCIPAL` | Arista entre cuentas |
| VPC *peering* | `ec2 describe-vpc-peering-connections` | `RequesterVpcInfo`/`AccepterVpcInfo` (`OwnerId`, `Region`, `VpcId`) |
| Endpoints y PrivateLink | `ec2 describe-vpc-endpoints`; proveedor: `describe-vpc-endpoint-service-configurations`, `describe-vpc-endpoint-connections` | `VpcEndpointType`, `ServiceName`, `SubnetIds`, `RouteTableIds`. Interface en subnets; Gateway en route tables |
| Híbrido VPN | `ec2 describe-vpn-connections`, `describe-customer-gateways`, `describe-vpn-gateways` | `CustomerGatewayId`, `VpnGatewayId`, `TransitGatewayId`. **Excluir `CustomerGatewayConfiguration`** |
| Híbrido DX | `directconnect describe-connections`, `describe-virtual-interfaces`, `describe-direct-connect-gateways`, `describe-direct-connect-gateway-associations` | `virtualGatewayId`, `directConnectGatewayId`. **Excluir `authKey`** y `customerRouterConfig` |
| DNS | `route53 list-hosted-zones`, `list-resource-record-sets`, `get-hosted-zone` (VPC de zonas privadas), `list-health-checks`; `route53resolver list-resolver-endpoints`, `list-resolver-rules`, `list-resolver-rule-associations` | `AliasTarget.DNSName`, `Failover`, `Region`, `Weight`. Entrada del usuario y DR |
| ENI como pegamento | `ec2 describe-network-interfaces` | `InterfaceType`, `RequesterId`, `Description`, `Attachment`: qué servicio gestionado ocupa cada subnet |

### 4.2 Seguridad

| Relación | Operación | Campos clave · nota |
|---|---|---|
| SG → SG | `ec2 describe-security-group-rules`, `describe-security-group-references --group-id`, `describe-security-group-vpc-associations` | `GroupId`, `IsEgress`, `IpProtocol`, `FromPort`/`ToPort`, `ReferencedGroupInfo.GroupId`, `CidrIpv4`, `PrefixListId`. Arista "permite desde" con puerto |
| NACL | `ec2 describe-network-acls` | `Associations`, `Entries`. Solo vista de seguridad |
| WAF → recurso | `wafv2 list-web-acls --scope REGIONAL` (y `--scope CLOUDFRONT --region us-east-1`), `list-resources-for-web-acl --web-acl-arn`, `get-web-acl-for-resource --resource-arn` | `ResourceArns`; en CloudFront, `WebACLId` |
| Confianza IAM entre cuentas | `iam list-roles`, `iam get-role` | Principales de `AssumeRolePolicyDocument` |

### 4.3 Cómputo

| Relación | Operación | Campos clave · nota |
|---|---|---|
| ELB → listeners → reglas → TG → targets | `elbv2 describe-load-balancers`, `describe-listeners --load-balancer-arn`, `describe-rules --listener-arn`, `describe-target-groups`, `describe-target-health --target-group-arn`; clásicos: `elb describe-load-balancers` | `Scheme`, `Type`, `AvailabilityZones[].SubnetId`, `SecurityGroups`, `TargetType` (`instance`/`ip`/`lambda`/`alb`), `Target.Id` |
| ASG → instancias y TG | `autoscaling describe-auto-scaling-groups` | `VPCZoneIdentifier`, `TargetGroupARNs`, `Instances` |
| EC2 | `ec2 describe-instances` | `SubnetId`, `SecurityGroups`, `IamInstanceProfile`, `State` |
| ECS servicio → TG, subnets, SG | `ecs list-clusters`, `list-services --cluster`, `describe-services --cluster --services` | `loadBalancers`, `networkConfiguration.awsvpcConfiguration`, `serviceRegistries` |
| EKS → VPC y subnets | `eks list-clusters`, `describe-cluster --name`, `list-nodegroups`, `describe-nodegroup` | `resourcesVpcConfig`. El tráfico dentro del clúster no sale de las APIs de AWS |

### 4.4 Eventos e integración

| Relación | Operación | Campos clave · nota |
|---|---|---|
| Lambda ← fuentes *pull* | `lambda list-event-source-mappings` | `EventSourceArn`, `FunctionArn` (SQS, Kinesis, DynamoDB Streams, MSK, MQ) |
| Lambda ← invocadores *push* | `lambda get-policy --function-name` cruzado con `s3api get-bucket-notification-configuration --bucket`, `sns list-subscriptions`, `events list-rules` + `list-targets-by-rule --rule --event-bus-name`, API Gateway (§4.5) | La política dice quién **puede** invocar; la configuración del origen, quién **invoca** |
| Lambda → VPC | `lambda list-functions` | `VpcConfig.SubnetIds`, `VpcConfig.SecurityGroupIds` |
| Step Functions → tareas | `stepfunctions list-state-machines`, `describe-state-machine --state-machine-arn` | Solo los ARNs dentro de `definition` |
| Colas y DLQ | `sqs list-queues`, `get-queue-attributes --queue-url --attribute-names QueueArn RedrivePolicy` | `deadLetterTargetArn` |
| SNS | `sns list-topics`, `list-subscriptions-by-topic --topic-arn` | `Protocol`, `Endpoint` (solo si es ARN) |
| EventBridge Pipes | `pipes list-pipes`, `describe-pipe --name` | `Source`, `Target` |

### 4.5 Borde y APIs

| Relación | Operación | Campos clave · nota |
|---|---|---|
| CloudFront → origins | `cloudfront list-distributions`, `get-distribution-config --id` | `Origins.Items[].DomainName`, `VpcOriginConfig.VpcOriginId`, `OriginGroups` (*failover*), `CacheBehaviors`, `LambdaFunctionAssociations`, `FunctionAssociations`, `WebACLId` |
| API Gateway REST | `apigateway get-rest-apis`, `get-resources --rest-api-id --embed methods`, `get-integration`, `get-vpc-links` | `methodIntegration.uri`, `connectionId` |
| API Gateway HTTP/WebSocket | `apigatewayv2 get-apis`, `get-routes --api-id`, `get-integrations --api-id`, `get-vpc-links` | `IntegrationUri`, `ConnectionId` |

### 4.6 Datos y DR

| Relación | Operación | Campos clave · nota |
|---|---|---|
| RDS/Aurora → subnets, SG, réplicas | `rds describe-db-instances`, `describe-db-clusters`, `describe-db-subnet-groups`, `describe-global-clusters`, `describe-db-proxies` | `DBSubnetGroup`, `VpcSecurityGroups`, `ReadReplica*`, `MultiAZ`, `GlobalClusterMembers` |
| ElastiCache | `elasticache describe-replication-groups`, `describe-cache-clusters`, `describe-cache-subnet-groups` | Subnets, SG, réplicas |
| DynamoDB | `dynamodb list-tables`, `describe-table --table-name`, `describe-kinesis-streaming-destination` | `Replicas` (tablas globales), `LatestStreamArn` |
| S3 | `s3api list-buckets` (o `aws s3 ls`), `get-bucket-location`, `get-bucket-replication`, `get-bucket-notification-configuration`, `get-public-access-block` | Destinos de replicación (CRR) y de notificación |
| EFS | `efs describe-file-systems`, `describe-mount-targets --file-system-id` | `SubnetId`, `AvailabilityZoneId` |
| AWS Backup | `backup list-protected-resources`, `list-backup-plans`, `get-backup-plan --backup-plan-id` | `CopyActions[].DestinationBackupVaultArn` (copias entre regiones o cuentas) |

### 4.7 Lógica, ejecución y lo que las APIs no exponen

- Pertenencia a aplicación: *stacks* de CFN, tags `app`/`env`, AppRegistry. Sirve para agrupar y partir diagramas.
- Llamadas reales servicio → servicio: Application Signals (`list-service-dependencies`), Application Map, X-Ray (costo **[no verificado]**) → `confidence: observed`.
- Invisibles para las APIs: llamadas por SDK (Lambda → DynamoDB), *endpoints* en el código, DNS público, tráfico dentro de Kubernetes. Van como `confidence: inferred` con `evidence` (política IAM del rol, nombre de variable sin su valor, *trace*). Nunca se presentan como hechos.

---

## 5. Redacción: qué nunca sale

| Origen | Campo a excluir (con `--query` o al procesar) |
|---|---|
| Lambda (`list-functions`, `get-function-configuration`, Cloud Control `AWS::Lambda::Function`) | `Environment` |
| ECS `describe-task-definition` | `environment`, `secrets`, `repositoryCredentials` |
| EC2 | *user data* (no consultar) |
| VPN `describe-vpn-connections` | `CustomerGatewayConfiguration` |
| Direct Connect `describe-virtual-interfaces` | `authKey`, `customerRouterConfig` |
| CloudFront `get-distribution-config` | `Origins.Items[].CustomHeaders` |
| API Gateway `get-stages` · EventBridge `list-targets-by-rule` | `variables` · `Input`, `InputTransformer`, `HttpParameters` |
| Step Functions, plantillas CFN, `terraform.tfstate` | Literales y valores por defecto: quedarse con tipos, ARNs y referencias |
| RDS · SNS · Route 53 | `MasterUsername` · `Endpoint` de `email`/`sms` · valores TXT |
| Tags | Claves o valores con `password`, `secret`, `token`, `key`, correos o nombres de personas |

Regla general: se descarta antes de guardar todo campo llamado `Environment`, `Variables`, `Secret*`, `Password`, `Token`, `*Key` (salvo IDs de KMS), `Credentials`, `UserData`, `AuthKey` o `HeaderValue`. Lo omitido se lista en `meta.redactions` (nombre del campo, nunca el valor).

---

## 6. Varias cuentas con el acceso que ya existe

- Cuentas alcanzables = perfiles o servidores MCP que ya existen en la sesión. **No crear roles, StackSets ni *trusted access*; no registrar administradores delegados; no `assume-role`.**
- Por cada perfil: `aws sts get-caller-identity --profile <p>` y comparar con la cuenta esperada antes de cualquier otra llamada.
- Vista multicuenta sin saltar de cuenta, solo si ya existen: agregador de Config de la organización, vista de organización de Resource Explorer (compartida por RAM) y red global de Network Manager.
- Cuentas que aparecen en evidencias pero no son alcanzables (`ResourceOwnerId` de un *attachment*, *peering*, principales de RAM o de *trust policies*, buses de EventBridge de otra cuenta): crear un grupo `kind: account` con `props.access: "none"` y solo el ID; las aristas hacia ellas sí se dibujan.
- Las aristas entre cuentas (TGW, *peering*, PrivateLink, RAM, EventBridge) siempre van a la vista L0.

---

## 7. Límites y huecos por fuente

| Fuente | Límite o hueco |
|---|---|
| Config | Solo lo que graba el *recorder*; sin borrados; no todos los tipos consultables por advanced query; el SQL no hace JOIN ni desanida tags |
| Resource Explorer | Parcial sin SLR; `search` corta en 1.000 (usar `list-resources` para más); 3 no-Search/s; eventualmente consistente; sin relaciones |
| Tagging API | Solo recursos con tags (o que los tuvieron); por región; token de 15 min |
| Cloud Control | Solo tipos con *list handler*; algunos exigen padre; `list` trae propiedades parciales |
| CloudFormation / IaC generator | Solo lo desplegado con CFN; el *scan* excluye en silencio lo que no pudo leer |
| Network Manager | Solo TGW registrados en una red global; Route Analyzer solo mira tablas de TGW |
| `Describe*` | *Throttling* por servicio; permisos parciales (`ViewOnlyAccess` sin `elasticloadbalancing:DescribeRules`) |
| Application Signals / X-Ray | Solo lo instrumentado u observado en la ventana de tiempo |
| Todas | Llamadas SDK, código, DNS público, Kubernetes → aristas `inferred` |

Mitigación común: informe de cobertura y comparación cruzada de conteos entre fuentes.

---

## 8. Modelo intermedio JSON

Única fuente para todos los renderizadores (draw.io, Mermaid) y también para los diseños propios del agente (`meta.source: "designed"`, `status: "proposed"`). Tomado de 04 §4.2.

```json
{
  "meta": {
    "generatedAt": "2026-11-26T12:00:00Z",
    "source": "discovered",
    "accounts": ["111111111111"], "regions": ["us-east-1"],
    "sources": ["config-aggregator", "describe", "cloudformation"],
    "coverage": { "configRecorder": "all-types", "resourceExplorer": "org-view", "gaps": ["ap-south-1 sin Config"] },
    "redactions": ["lambda.environment", "tags:owner-email"]
  },
  "groups": [
    { "id": "acct-111", "kind": "account", "label": "prod-app", "parent": "org" },
    { "id": "use1", "kind": "region", "parent": "acct-111" },
    { "id": "vpc-0abc", "kind": "vpc", "parent": "use1", "props": { "cidr": "10.0.0.0/16" } },
    { "id": "use1-az1", "kind": "az", "parent": "vpc-0abc" },
    { "id": "subnet-01", "kind": "subnet", "visibility": "public", "parent": "use1-az1" }
  ],
  "nodes": [
    { "id": "arn:aws:elasticloadbalancing:...:loadbalancer/app/web/123",
      "type": "AWS::ElasticLoadBalancingV2::LoadBalancer", "icon": "mxgraph.aws4.application_load_balancer",
      "label": "ALB web", "group": "vpc-0abc", "spans": ["subnet-01", "subnet-02"],
      "tags": { "app": "web", "env": "prod" }, "status": "existing" }
  ],
  "edges": [
    { "id": "e1", "source": "cf-dist-1", "target": "alb-web", "kind": "routes", "label": "HTTPS 443",
      "evidence": "cloudfront:GetDistributionConfig Origins[0].DomainName", "confidence": "declared" },
    { "id": "e2", "source": "lambda-orders", "target": "ddb-orders", "kind": "writes",
      "evidence": "iam role policy dynamodb:PutItem", "confidence": "inferred" }
  ],
  "views": [
    { "id": "network-prod", "kind": "network", "include": { "accounts": ["111111111111"] }, "collapse": ["AWS::Lambda::Function"] }
  ]
}
```

### 8.1 Campos y reglas

| Elemento | Campo | Regla |
|---|---|---|
| `meta` | `generatedAt`, `source` (`discovered`\|`designed`), `accounts`, `regions`, `sources`, `coverage`, `redactions` | `coverage` resume el informe de §2.4 |
| `groups[]` | `id`, `kind`, `label`, `parent`, `visibility`, `props` | `kind`: `org`, `ou`, `account`, `region`, `vpc`, `az`, `subnet`, `security_group`, `asg`, `cluster`, `stack`, `app`, `onprem`, `external`. `visibility` solo en subnet (`public`\|`private`). AZ por **AZ ID** |
| `nodes[]` | `id`, `type`, `icon`, `label`, `group`, `spans`, `tags`, `status`, `props` | `id` = ARN o ID estable. `type` = tipo CFN (`AWS::EC2::VPC`). `icon` validado contra el catálogo de `diagramas-drawio.md`. `group` = un solo padre; `spans` si cruza subnets o AZ. `status`: `existing`, `proposed`, `stopped`, `iac-only`, `external`. `tags` ya filtrados (§5) |
| `edges[]` | `id`, `source`, `target`, `kind`, `label`, `evidence`, `confidence` | `evidence` obligatorio: operación + ruta del campo. `confidence`: `declared` (configuración), `observed` (*traces*, Application Map), `inferred` (IAM, nombres). `kind`: `routes`, `invokes`, `triggers`, `reads`, `writes`, `publishes`, `replicates`, `attaches`, `peers`, `allows`, `protects`, `assumes` |
| `views[]` | `id`, `kind`, `include`, `collapse` | Cada vista es una consulta sobre el modelo (§9), no un dibujo a mano |

Obligatorios: `meta` (`generatedAt`, `source`, `accounts`, `regions`, `coverage`); en grupos `id`, `kind`; en nodos `id`, `type`, `label`, `status`; en aristas `id`, `source`, `target`, `kind`, `evidence`, `confidence`; en vistas `id`, `kind` (`landscape`, `account`, `workload`, `network`, `security`, `data`, `dr`). `icon` cumple `^mxgraph\.aws4\.[a-z0-9_]+$`.

Validaciones antes de renderizar: todo `source`/`target`/`group`/`parent` existe; cada nodo tiene un solo camino de grupos; ningún valor redactado aparece en `props`, `tags` ni `label`; toda arista `inferred` tiene `evidence`.

---

## 9. Cuentas grandes

- **Nunca todo en un diagrama:** `views[]` con L0 organización, L1 cuenta y región, L2 *workload* o VPC, y vistas de red, seguridad, datos y DR. Unos 25–40 iconos por vista; por encima, partir o colapsar.
- **Colapsar:** recursos homogéneos en un nodo con contador (`"label": "Lambda × 37"`); *workloads* en una caja en L0/L1; subnets iguales por AZ en una fila.
- **Filtrar ruido** (se cuenta en el informe, no se dibuja): VPC y SG por defecto sin uso, ENI huérfanas, *log groups*, roles IAM y parámetros SSM (salvo vista de seguridad), recursos detenidos o vacíos.
- **Agrupar por**, en orden: *stack* de CFN o tag `app`; cuenta (OU); región; VPC.
- **Inventario eficiente:** preferir el agregador de Config (sin saltar de cuenta); contar primero (`get-aggregate-discovered-resource-counts`, barridos con `--region *`) y pedir detalle solo de lo presente; `--query`, `--max-items` + `--starting-token`; caché con fecha y re-ejecución incremental por `configurationItemCaptureTime`.

---

## 10. Errores frecuentes

| Error | Acción |
|---|---|
| `AccessDenied`, `UnauthorizedOperation` | Anotar `sin permiso` con la operación; seguir |
| `OptInRequired`, `UnrecognizedClientException` en una región | Región no habilitada: sacarla y anotar |
| `ThrottlingException`, `TooManyRequestsException`, `RequestLimitExceeded` | Reintento adaptativo; menos concurrencia |
| Config sin *recorder* o sin agregadores | "No disponible"; no activarlo |
| Resource Explorer sin índice o vista | "No disponible"; no crear |
| Rechazo del guardia | Usar la alternativa de §1.1; nunca reformular para esquivarlo |
| `sts get-caller-identity` con otra cuenta | Parar y avisar |
