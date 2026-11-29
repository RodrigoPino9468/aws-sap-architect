# 04 — Descubrimiento de infraestructura AWS y generación de diagramas

Investigación para el agente arquitecto AWS (nivel SAP-C03) que se conectará en modo solo lectura a cuentas con infraestructura existente y la convertirá en diagramas de arquitectura, además de diagramar sus propios diseños.

- **Fecha de la investigación:** 2026-11-26. Todas las páginas se consultaron ese día salvo que se indique otra fecha.
- **Alcance:** no se instaló nada ni se llamó a ninguna cuenta AWS. Todo sale de documentación, repositorios y APIs públicas de GitHub, PyPI y npm.

**Marcas usadas**

| Marca | Significado |
|---|---|
| **[oficial AWS]** | Documentación, blog, página de producto o repositorio de AWS / AWS Labs |
| **[terceros]** | Fabricante de la herramienta, comunidad, blogs o agregadores |
| **[no verificado]** | Dato plausible que no se pudo confirmar en una fuente durante esta sesión |
| **[criterio propio]** | Recomendación de diseño de esta investigación; no es un dato con fuente |

---

## 0. Resumen ejecutivo

1. **Cambios importantes en 2026 que invalidan el conocimiento previo:**
   - `awslabs.aws-diagram-mcp-server` está **deprecado y retirado (yanked) de PyPI** desde el 2026-04-29. Su reemplazo oficial es la skill **`aws-architecture-diagram`** del plugin `deploy-on-aws` (awslabs/agent-plugins), que genera **draw.io XML con iconos AWS4**, no PNG con `diagrams`. **[oficial AWS]** ([PyPI](https://pypi.org/project/awslabs.aws-diagram-mcp-server/), [repo](https://github.com/awslabs/agent-plugins))
   - **Workload Discovery on AWS fue discontinuada**. El repositorio se archivó el 2026-08-14. AWS recomienda **CloudWatch Application Map** y **AWS DevOps Agent**. **[oficial AWS]** ([repo](https://github.com/aws-solutions/workload-discovery-on-aws))
   - La **consola independiente de AWS Infrastructure Composer deja de existir el 2026-12-07**. Sigue disponible en el AWS Toolkit para VS Code y como editor embebido en otras consolas. **[oficial AWS]** ([doc](https://docs.aws.amazon.com/infrastructure-composer/latest/dg/what-is-composer.html))
   - El **AWS API MCP Server** (el `call_aws` local) tiene sucesor: el **AWS MCP Server** gestionado (GA 2026-05-06) dentro del **Agent Toolkit for AWS**. **[oficial AWS]** ([What's New](https://aws.amazon.com/about-aws/whats-new/2026/05/aws-mcp-server/), [migración](https://github.com/awslabs/mcp/blob/main/src/aws-api-mcp-server/MIGRATION.md))
   - **Resource Explorer viene activado por defecto desde el 2025-10-06**. **[oficial AWS]** ([doc](https://docs.aws.amazon.com/resource-explorer/latest/userguide/welcome.html))
   - **Cloudockit anuncia fin de vida**: ya no vende ni ofrece pruebas. **Lucidscale pasó a ser el "Cloud Accelerator"**, un complemento de Lucid Enterprise. **[terceros]**
2. **Inventario recomendado:** el **agregador de AWS Config** de la organización con *advanced queries* (sin costo extra; trae `relationships`) como fuente principal donde Config esté grabando. **Resource Explorer** con vista multicuenta para cubrir lo que Config no graba. Llamadas `Describe*/List*/Get*` por servicio para las relaciones finas. Las pilas de CloudFormation y el estado de Terraform se usan como agrupación lógica.
3. **Diagramas recomendados:** un **modelo intermedio JSON propio** (nodos, grupos, aristas con evidencia). Tres salidas: **draw.io XML** con formas `mxgraph.aws4.*` como entregable editable y profesional (export PNG/SVG con el CLI de draw.io Desktop), **`diagrams` + Graphviz** para vistas grandes con auto-layout, y **Mermaid** para documentación en Markdown. **[criterio propio]**

---

## 1. Descubrimiento e inventario de infraestructura

### 1.1 Comparativa rápida de fuentes

| Fuente | Qué cubre | Relaciones | Multicuenta / multirregión | Costo | Lectura pura |
|---|---|---|---|---|---|
| **AWS Config, advanced query + agregador** | Configuración actual (CI) de los tipos que el *recorder* graba | **Sí**: campo `relationships` en los CI, consultable con `relationships.resourceId` | Agregador por organización o por lista de cuentas, en varias regiones | Query y agregador **sin costo extra**. Se paga la grabación de CI: $0.003 continuo, $0.012 periódico | Sí (si Config ya está activo) |
| **Resource Explorer** | Búsqueda de recursos por nombre, tags e ID; cientos de tipos | No | Índice agregador multirregión y vista multicuenta de la organización | Gratis | Sí (con matices de primer uso, ver 1.2.2) |
| **Resource Groups Tagging API** | Solo recursos **etiquetados o que alguna vez lo estuvieron** | No | Por cuenta y región | Gratis **[no verificado]** | Sí |
| **Cloud Control API `list-resources`** | Cualquier tipo de CloudFormation con *list handler*; propiedades parciales o completas | Indirectas (propiedades con ARN o ID de otros recursos) | Por cuenta y región | Sin cargo para tipos nativos de AWS | Sí |
| **CloudFormation (stacks) e IaC generator** | Stacks: agrupación lógica y plantilla. IaC generator: escanea recursos no gestionados y arma plantillas | `list-resource-scan-related-resources` | Por cuenta y región | **[no verificado]** | Stacks: sí. **El escaneo NO es lectura pura** (crea un *scan*) |
| **Network Manager (TGW / Cloud WAN)** | Topología de la red global: TGW, attachments, VPN, sitios | **Sí**: `GetNetworkResourceRelationships` | Global, multicuenta vía Organizations | **[no verificado]** | Sí (si la red global ya existe) |
| **Reachability Analyzer** | Ruta entre un origen y un destino concretos | Camino salto a salto | Multicuenta con administrador delegado | **$0.10 por análisis** | **No**: crea *paths* y análisis |
| **Network Access Analyzer** | Hallazgos de acceso según un *scope* | Caminos que violan el *scope* | Por cuenta | **$0.002 por ENI analizada** | **No**: crea *scopes* y análisis |
| **AWS DevOps Agent, topología** | Grafo de recursos y relaciones: CFN, Resource Explorer, CI/CD, observabilidad | Sí; exporta PNG, **JSON y Mermaid** | Cuentas primaria y secundarias | $0.0083 por agente-segundo **[terceros, coincide con la página oficial]** | Lo opera AWS; requiere crear un Agent Space |
| **CloudWatch Application Map** | Topología de servicios observados (Application Signals) | Dependencias en tiempo de ejecución | Vistas *cross-account* desde nov 2025 | Sin cargo adicional donde existe Application Signals | Sí |

Fuentes de la tabla: [Config advanced query](https://docs.aws.amazon.com/config/latest/developerguide/querying-AWS-resources.html), [Config aggregator](https://docs.aws.amazon.com/config/latest/developerguide/aggregate-data.html), [Config pricing](https://aws.amazon.com/config/pricing/), [Resource Explorer](https://docs.aws.amazon.com/resource-explorer/latest/userguide/welcome.html), [Tagging API GetResources](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/API_GetResources.html), [Cloud Control list](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-list.html), [Cloud Control pricing](https://aws.amazon.com/cloudcontrolapi/pricing), [IaC generator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/generate-IaC.html), [Network Manager APIs](https://aws.amazon.com/about-aws/whats-new/2021/11/aws-transit-gateway-network-manager-new-apis-network-route-analysis-global-network), [VPC pricing, pestaña Network Analysis](https://aws.amazon.com/vpc/pricing/), [DevOps Agent topology](https://docs.aws.amazon.com/devopsagent/latest/userguide/about-aws-devops-agent-what-is-a-devops-agent-topology.html), [DevOps Agent pricing](https://aws.amazon.com/devops-agent/pricing), [Application Map GA](https://aws.amazon.com/about-aws/whats-new/2025/10/application-map-generally-available-amazon-cloudwatch), [Application Map, descubrimiento sin instrumentar](https://aws.amazon.com/about-aws/whats-new/2025/11/amazon-cloudwatch-application-map-un-instrumented-discovery). Todo **[oficial AWS]** salvo lo marcado.

### 1.2 Detalle por fuente

#### 1.2.1 AWS Config: advanced queries y agregadores **[oficial AWS]**

- **Qué es.** Un subconjunto de SQL `SELECT` sobre la configuración actual (CI) de los recursos, en una cuenta y región o a través de un agregador multicuenta y multirregión. Soporta `COUNT`, `SUM`, `AVG`, `MIN` y `MAX`. ([doc](https://docs.aws.amazon.com/config/latest/developerguide/querying-AWS-resources.html))
- **Relaciones.** Se pueden consultar con `relationships.resourceId`. Ejemplos oficiales: ENI, instancias, NACL y route tables de una subnet; IGW, NACL, SG y subnets de una VPC; route tables asociadas a un VGW. ([ejemplos](https://docs.aws.amazon.com/config/latest/developerguide/examplerelationshipqueries.html))
  ```sql
  SELECT resourceId, resourceType WHERE relationships.resourceId = 'vpc-abcd1234'
    AND resourceType IN ('AWS::EC2::Subnet','AWS::EC2::RouteTable','AWS::EC2::InternetGateway')
  ```
- **Limitaciones** ([doc](https://docs.aws.amazon.com/config/latest/developerguide/querying-AWS-resources.html)):
  - No acepta `JOIN`, `FROM`, `AS`, `DISTINCT`, `HAVING`, `UNION` ni consultas de `NULL`. No permite desanidar estructuras como los tags.
  - `SELECT *` devuelve solo las propiedades escalares de primer nivel.
  - Los comodines solo funcionan como sufijo y con al menos 3 caracteres.
  - **No consulta recursos borrados** ni CIs con estado `ResourceNotRecorded`: solo ve lo que el *recorder* graba.
  - **No todos los tipos que soporta Config son consultables**, y algunos campos no admiten búsqueda. La lista está en [aws-config-resource-schema](https://github.com/awslabs/aws-config-resource-schema/tree/master/config/properties/resource-types).
- **Cobertura.** Config agrega tipos cada mes: +77 en [oct 2026](https://aws.amazon.com/about-aws/whats-new/2026/10/aws-config-new-resource-types), +60 en [sep 2026](https://aws.amazon.com/about-aws/whats-new/2026/09/aws-config-new-resource-types/), +15 en ago 2026, +30 en feb y mar 2026, entre otros. Si el *recorder* graba "todos los tipos", los nuevos se incluyen solos. La lista vigente está en [Supported Resource Types](https://docs.aws.amazon.com/config/latest/developerguide/resource-config-reference.html).
- **Agregadores.**
  - Tipos: cuentas individuales (requiere autorización en cada fuente) u organización completa (no requiere autorización).
  - Son una **vista de solo lectura** que replica datos al account agregador.
  - **"Using aggregators does not incur any additional costs."** ([doc](https://docs.aws.amazon.com/config/latest/developerguide/aggregate-data.html))
  - Existen *service-linked aggregators*, cuyo alcance lo define otro servicio.
- **Costo de las queries.** Gratis desde el lanzamiento ([2019](https://aws.amazon.com/about-aws/whats-new/2019/03/now-you-can-query-based-on-resource-configuration-properties-in-aws-config), [multicuenta 2020](https://aws.amazon.com/about-aws/whats-new/2020/03/introducing-aws-config-multi-account-multi-region-support-for-advanced-query)). Se paga la grabación: **$0.003 por CI continuo y $0.012 por CI periódico (diario)**. ([pricing](https://aws.amazon.com/config/pricing/))
- **Permisos.** `config:SelectResourceConfig` y `config:SelectAggregateResourceConfig`, más `config:BatchGet*` y `config:Get*` para el CI completo con `relationships`. Todos vienen en **`SecurityAudit` v95** (editada el 2026-11-13). ([policy](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/SecurityAudit.html))
- **Riesgo operativo.** Si Config no está activo o no graba ciertos tipos o regiones, el agente **no debe activarlo**: genera costo y es un cambio. Debe detectarlo y reportarlo. **[criterio propio]**

#### 1.2.2 AWS Resource Explorer **[oficial AWS]**

- **Activado por defecto desde el 2025-10-06.** Con permisos `AWSResourceExplorerReadOnlyAccess` entrega **resultados parciales**: todo lo etiquetado y los recursos sin tags creados después del lanzamiento del descubrimiento inmediato. Los **resultados completos** requieren crear el *service-linked role* (`iam:CreateServiceLinkedRole`) en la primera búsqueda de la región. Eso **es una escritura** y el agente debe pedirla explícitamente. ([doc](https://docs.aws.amazon.com/resource-explorer/latest/userguide/welcome.html), [What's New](https://aws.amazon.com/about-aws/whats-new/2025/10/aws-immediate-resource-discovery-within-region))
- **Multirregión.** Un índice agregador en una región elegida, opcional, con un clic o con la API `CreateResourceExplorerSetup`.
- **Multicuenta** ([doc](https://docs.aws.amazon.com/resource-explorer/latest/userguide/manage-service-multi-account.html)):
  - Requiere *trusted access* en Organizations y **un solo administrador delegado**.
  - Hay que crear índices en cada cuenta con Quick Setup o StackSets (Quick Setup no crea índices en la cuenta de gestión) y una vista de organización u OU en la región agregadora, compartida por RAM.
  - Desde ago 2025 una vista se puede limitar con el filtro `account:`. ([What's New](https://aws.amazon.com/about-aws/whats-new/2025/08/aws-resource-explorer-filtering-multiple-values))
  - Si se quita o cambia el administrador delegado, se borran las vistas multicuenta.
- **Límites** ([cuotas](https://docs.aws.amazon.com/resource-explorer/latest/userguide/quotas.html), [ListResources](https://docs.aws.amazon.com/resource-explorer/latest/apireference/API_ListResources.html)):
  - `Search` devuelve **solo los primeros 1.000 resultados** y no cuenta más allá de 1.000. Para inventario completo hay que usar **`ListResources`**, paginado con `MaxResults` de 1 a 1.000 y `NextToken`, que vale 24 h.
  - Cuotas fijas: **5 Search/s** y **3 operaciones no-Search/s**, sin aumento. 10 vistas por región.
  - Es **eventualmente consistente**.
- **Sin relaciones.** Devuelve metadatos (ARN, tipo, región, cuenta, tags). Para relaciones hay que cruzar con Config o con `Describe*`.
- **Costo.** Gratis. Solo cuestan los datos extra de otros servicios, como Config, si se activan.
- **Tipos soportados.** +120 en ago 2025 ([What's New](https://aws.amazon.com/de/about-aws/whats-new/2025/08/aws-resource-explorer-120-resource-types)). La lista vigente sale de `ListSupportedResourceTypes`.

#### 1.2.3 Resource Groups Tagging API **[oficial AWS]**

- `GetResources` **devuelve solo recursos etiquetados o que alguna vez lo estuvieron**. Para recursos sin tags, AWS remite a Resource Explorer con `tag:none`. ([doc](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/API_GetResources.html))
- Funciona por región. `ResourcesPerPage` va de 1 a 100 y el `PaginationToken` **expira a los 15 minutos**.
- Uso típico: agrupar por tags de aplicación, entorno o dueño para partir diagramas. `tag:GetResources` viene en `SecurityAudit`.

#### 1.2.4 Cloud Control API (`list-resources`) **[oficial AWS]**

- Lista **todos** los recursos de un tipo en una cuenta y región, se hayan creado o no con Cloud Control. Devuelve el identificador primario y **parte o todas** las propiedades. Por ejemplo, Kinesis Stream solo trae `Name`; para el estado completo hay que llamar `get-resource`. ([doc](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-list.html))
- **Hay tipos que exigen el padre en `ResourceModel`**, entre otros:
  - `AWS::ElasticLoadBalancingV2::Listener` requiere `LoadBalancerArn`, y `ListenerRule` requiere `ListenerArn`.
  - `AWS::EKS::AddOn` y `FargateProfile` requieren `ClusterName`.
  - `AWS::WAFv2::WebACL` requiere `Scope`, y `AWS::RDS::DBProxyTargetGroup` requiere `DBProxyName`.
  - `AWS::ECS::TaskSet` requiere `Cluster`, `Service` e `ID`.
- Solo sirven los tipos con *list handler*. La tabla oficial marca qué operaciones soporta cada tipo. ([supported resources](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/supported-resources.html))
- `MaxResults` llega a 100. **Sin cargo para tipos nativos de AWS**; los tipos de terceros se cobran por operación de *handler*. ([pricing](https://aws.amazon.com/cloudcontrolapi/pricing))
- Permisos: las acciones IAM de Cloud Control usan el prefijo `cloudformation:` (`cloudformation:ListResources`, `cloudformation:GetResource`) **[no verificado]**, más los permisos de lectura del servicio subyacente.
- Ventaja para el agente: **un solo esquema** (el de CloudFormation, `AWS::Servicio::Tipo`) para normalizar el modelo. **[criterio propio]**

#### 1.2.5 CloudFormation e IaC existente como fuente

- **Stacks** (`ListStacks`, `ListStackResources`, `GetTemplate`). Dan la **agrupación lógica**: la aplicación o el componente del modelo C4. Las relaciones declaradas (`Ref`, `GetAtt`, `DependsOn`) se pueden leer de la plantilla. Permisos en `SecurityAudit`: `cloudformation:DescribeStack*`, `ListStack*` y `GetTemplate`. **[oficial AWS]**
- **IaC generator** ([doc](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/generate-IaC.html)) **[oficial AWS]**:
  - Escanea la región: hasta 100.000 recursos por escaneo; 10 escaneos al día si hay menos de 10.000 recursos y 1 al día si hay más. El escaneo expira a los 30 días.
  - Lista recursos y **recursos relacionados** (`list-resource-scan-related-resources`) y genera plantillas de hasta 500 recursos, convertibles a CDK con `cdk migrate`.
  - Solo cubre tipos soportados por Cloud Control.
  - **Si faltan permisos, el escaneo no falla: excluye esos recursos en silencio.** Hay que tenerlo en cuenta al validar la completitud.
  - `StartResourceScan` **es una operación de escritura** sobre CloudFormation y no entra en "solo lectura" estricto.
- **Terraform.** `terraform graph` emite **DOT**. Por defecto muestra solo el orden de dependencias de los bloques `resource` y `data`; `-type=plan|plan-refresh-only|plan-destroy|apply` da grafos más detallados. ([doc](https://developer.hashicorp.com/terraform/cli/commands/graph)) **[terceros: HashiCorp]**. Para diagramas, el estado (`terraform show -json`) es mejor fuente que el grafo de dependencias. **[criterio propio]**
- **CDK.** `cdk-dia` dibuja la infraestructura de una app CDK desde `cdk synth`. Necesita Graphviz y tiene una salida HTML interactiva experimental (Cytoscape). Último push: 2026-09-27. ([repo](https://github.com/pistazie/cdk-dia)) **[terceros]**

#### 1.2.6 Topología de red: Network Manager, Reachability Analyzer, Network Access Analyzer

- **AWS Network Manager** (TGW Network Manager y Cloud WAN) **[oficial AWS]**:
  - APIs de visibilidad: `GetNetworkResources`, `GetNetworkResourceRelationships`, `GetNetworkRoutes`, `GetNetworkResourceCounts` y `GetNetworkTelemetry`. ([What's New](https://aws.amazon.com/about-aws/whats-new/2021/11/aws-transit-gateway-network-manager-new-apis-network-route-analysis-global-network))
  - La consola tiene vista de topología, mapa geográfico y "Topology tree".
  - **Route Analyzer** solo analiza tablas de rutas de TGW, no las de VPC ni los CGW. Los TGW deben estar registrados en la red global. ([doc](https://docs.aws.amazon.com/vpc/latest/tgw/route-analyzer.html))
  - Permite visualizar TGW de toda la organización. ([blog](https://aws.amazon.com/blogs/networking-and-content-delivery/how-to-use-aws-network-manager-to-visualize-transit-gateways-across-all-accounts-in-the-aws-organization))
  - Costo de Network Manager para TGW: **[no verificado]**; no aparece en la página de precios de VPC.
- **Reachability Analyzer** **[oficial AWS]**:
  - **$0.10 por análisis.** ([pricing](https://aws.amazon.com/vpc/pricing/))
  - Análisis multicuenta desde un administrador delegado, sin cargo adicional por la parte multicuenta. ([doc](https://docs.aws.amazon.com/vpc/latest/reachability/multi-account.html), [Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-ra.html))
  - Sirve para **validar** un camino concreto (por ejemplo, ¿llega el ALB al RDS?), no para inventariar.
- **Network Access Analyzer** **[oficial AWS]**: **$0.002 por ENI analizada**. Sirve para la vista de seguridad (caminos de Internet a datos y similares). ([pricing](https://aws.amazon.com/vpc/pricing/))
- Ambos analizadores **crean recursos** (*paths*, *scopes*, *analyses*) y cuestan dinero. El agente debe tratarlos como "acciones con costo" que requieren aprobación. **[criterio propio]**

#### 1.2.7 Fuentes "de aplicación" de AWS

- **AWS DevOps Agent** (GA el [2026-03-31](https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available)) **[oficial AWS]**:
  - Arma la topología con stacks de CloudFormation y, para lo no desplegado con CFN, con **recursos etiquetados vía Resource Explorer**. Suma datos de CI/CD y observabilidad.
  - Tiene vistas *System*, *Container*, *Components* y *All Resources* (análogas a C4).
  - **Exporta PNG, JSON y Mermaid.** ([doc](https://docs.aws.amazon.com/devopsagent/latest/userguide/about-aws-devops-agent-what-is-a-devops-agent-topology.html))
  - Útil como **segunda opinión** o semilla del modelo, pero cobra **$0.0083 por agente-segundo** y requiere crear un Agent Space.
- **CloudWatch Application Map** (GA oct 2025) **[oficial AWS]**: topología de dependencias en tiempo de ejecución. Desde nov 2025 descubre servicios no instrumentados y tiene vistas *cross-account*. Es la única fuente que muestra llamadas reales entre servicios (por ejemplo, Lambda → DynamoDB por SDK). ([GA](https://aws.amazon.com/about-aws/whats-new/2025/10/application-map-generally-available-amazon-cloudwatch), [nov 2025](https://aws.amazon.com/about-aws/whats-new/2025/11/amazon-cloudwatch-application-map-un-instrumented-discovery))

#### 1.2.8 Acceso del agente: AWS MCP Server (Agent Toolkit) **[oficial AWS]**

- **AWS MCP Server** gestionado (GA 2026-05-06, sin costo adicional) ([What's New](https://aws.amazon.com/about-aws/whats-new/2026/05/aws-mcp-server/), [tools](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/understanding-mcp-server-tools.html)):
  - Tools: `aws___run_script` (Python en *sandbox* con acceso a la API de AWS, ideal para inventario con paginación y paralelismo), `aws___get_tasks`, `aws___search_documentation`, `aws___read_documentation`, `aws___retrieve_skill` y `aws___get_regional_availability`, entre otros.
  - Endpoint remoto `https://aws-mcp.us-east-1.api.aws/mcp` a través de `mcp-proxy-for-aws`. ([repo toolkit](https://github.com/aws/agent-toolkit-for-aws))
- **Multiperfil** ([doc](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/multi-account-access.html)):
  - El proxy (≥1.6.0; la última es 1.6.3) acepta `--profile a b c` o `AWS_MCP_PROXY_PROFILES` e inyecta `aws_profile` en `run_script`.
  - Solo admite los perfiles declarados al arrancar. Requiere SigV4; no funciona con OAuth.
- **Solo lectura**: por IAM, con las claves de contexto `aws:ViaAWSMCPService` y `aws:CalledViaAWSMCP`, o con el flag `--read-only` del proxy. ([blog seguridad](https://aws.amazon.com/blogs/security/understanding-iam-for-managed-aws-mcp-servers), [migración](https://github.com/awslabs/mcp/blob/main/src/aws-api-mcp-server/MIGRATION.md))
  - Hay contradicción entre páginas sobre las *condition keys*; conviene verificar en la [referencia de autorización](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awsmcpserver.html) antes de depender de ellas. **[no verificado]**
- La guía de migración menciona `aws___call_aws`, pero la página vigente de tools solo lista `run_script`. **[no verificado]** Hay que comprobar qué tools expone el servidor al momento de construir el agente.

### 1.3 Cómo recorrer una AWS Organization

**Patrón recomendado** **[criterio propio, apoyado en las fuentes citadas]**:

1. **Identidad base.** Usar un perfil SSO (Identity Center) en una cuenta de herramientas, de seguridad o el administrador delegado. **No usar `OrganizationAccountAccessRole`**: Organizations lo crea con **permisos administrativos completos** en las cuentas creadas desde la organización (no en las invitadas). ([doc](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_access-cross-account-role.html)) **[oficial AWS]**
2. **Rol de inventario en cada cuenta.** Desplegarlo con **StackSets con permisos *service-managed*** y *auto-deployment*, para que las cuentas nuevas lo reciban solas. El alcance de *auto-deployment* es por StackSet completo. ([doc](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-manage-auto-deployment.html)) **[oficial AWS]** Desplegarlo es un cambio que hace el humano una sola vez; el agente no lo hace.
3. **Permisos del rol:**
   - **`ViewOnlyAccess` (v49) + `SecurityAudit` (v95) + una política inline mínima.**
   - **Evitar `ReadOnlyAccess`**: incluye lectura de **datos**, por ejemplo `dynamodb:Get*`, `dynamodb:Query`, `dynamodb:Scan` y `logs:Get*`. ([ReadOnlyAccess v192](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/ReadOnlyAccess.html)) **[oficial AWS]**
   - `ViewOnlyAccess` cubre `ec2:DescribeSecurityGroupRules`, `DescribeTransitGatewayAttachments`, `elasticloadbalancing:DescribeTargetHealth`, `lambda:List*`, `cloudfront:List*`, `route53:Get*/List*`, `wafv2:List*` y `events:ListTargetsByRule`. **Le falta**, entre otros, `elasticloadbalancing:DescribeRules`. ([ViewOnlyAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/ViewOnlyAccess.html))
   - `SecurityAudit` lo complementa con `config:Select*`, `cloudfront:Get*`, `elasticloadbalancing:Describe*`, `s3:GetBucket*` (incluye notificaciones de bucket), `lambda:GetFunctionConfiguration`, `lambda:GetPolicy`, `states:DescribeStateMachine`, `cloudformation:GetTemplate` y `tag:GetResources`. **No incluye `s3:GetObject`**, solo ACL y tagging de objetos. ([SecurityAudit](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/SecurityAudit.html)) **[oficial AWS, verificado sobre el JSON publicado el 2026-11-13]**
   - Inline a agregar: `resource-explorer-2:Search`, `resource-explorer-2:ListResources`, `networkmanager:Get*`/`List*`/`Describe*` (`SecurityAudit` solo trae `DescribeGlobalNetworks`), `cloudformation:ListResources`/`GetResource` (Cloud Control) y `account:ListRegions`. **[criterio propio]**
   - **Ojo:** `lambda:GetFunctionConfiguration` devuelve **variables de entorno**, que pueden contener secretos. El agente debe **redactarlas** antes de guardar el modelo. **[criterio propio]**
4. **Regiones.** Enumerar las regiones habilitadas por cuenta (`account:ListRegions`, `ec2:DescribeRegions`) y no asumir una lista fija.
5. **Orden de consulta:**
   1. Agregador de Config de la organización (una llamada SQL por tipo de recurso).
   2. Vista multicuenta de Resource Explorer para cubrir huecos.
   3. *Assume role* por cuenta y región para los `Describe*` de relaciones, en paralelo con *backoff*, respetando las cuotas (por ejemplo, 5 Search/s en Resource Explorer).
6. **Verificación de identidad.** Antes de leer, correr `sts get-caller-identity` por perfil y comparar contra la lista de cuentas esperadas; abortar si no coincide. **[criterio propio]**

### 1.4 Relaciones a extraer para un diagrama fiel

Nombres de API tomados de las referencias oficiales de cada servicio. La existencia de muchas acciones se verificó en el JSON de `ViewOnlyAccess` y `SecurityAudit`; las demás se tomaron de las referencias sin verificarlas una por una en esta sesión. Referencias base: [EC2 API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/), [ELBv2 API](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/), [Lambda API](https://docs.aws.amazon.com/lambda/latest/api/), [CloudFront API](https://docs.aws.amazon.com/cloudfront/latest/APIReference/), [Route 53 API](https://docs.aws.amazon.com/Route53/latest/APIReference/). **[oficial AWS]**

| Vista | Relación | Fuente / API | Nota para el diagrama |
|---|---|---|---|
| Red | Cuenta → Región → VPC | `ec2:DescribeVpcs` por región; Config `AWS::EC2::VPC` | Grupo "AWS Account" > "Region" > "VPC" |
| Red | VPC → Subnet → AZ | `ec2:DescribeSubnets` (`AvailabilityZoneId`) | **Usar el AZ ID** (`use1-az1`), no el nombre: los nombres se mapean al azar por cuenta. ([doc](https://docs.aws.amazon.com/ram/latest/userguide/working-with-az-ids.html)) **[oficial AWS]** |
| Red | Subnet pública o privada | `ec2:DescribeRouteTables` (asociaciones + ruta `0.0.0.0/0` → `igw-*`); si no hay asociación explícita, la *main route table* | La clasificación sale de las rutas, no del nombre ni de `MapPublicIpOnLaunch` **[criterio propio]** |
| Red | Route tables → destinos (IGW, NAT, TGW, PCX, VPCE, VGW, ENI) | `DescribeRouteTables`, `DescribeNatGateways`, `DescribeInternetGateways` | Las flechas de egreso salen de aquí |
| Red | TGW ↔ VPC, VPN, DX, *peering*, *connect* | `DescribeTransitGateways`, `DescribeTransitGatewayAttachments`, `DescribeTransitGatewayVpcAttachments` (subnets), `GetTransitGatewayRouteTableAssociations` y `Propagations`, `SearchTransitGatewayRoutes`; Network Manager `GetNetworkResourceRelationships` | El TGW suele vivir en la cuenta de red y compartirse por RAM (`ram:GetResourceShareAssociations`) |
| Red | VPC *peering* | `DescribeVpcPeeringConnections` (cuenta y región de *requester* y *accepter*) | Arista entre cuentas o regiones |
| Red | VPC endpoints y PrivateLink | `DescribeVpcEndpoints` (tipo, subnets, route tables, servicio); `DescribeVpcEndpointServiceConfigurations` y `Connections` del lado proveedor | Interface en subnets; Gateway (S3/DynamoDB) en route tables |
| Red | Híbrido | `DescribeVpnConnections`, `DescribeCustomerGateways`, `DescribeVpnGateways`; `directconnect:Describe*` | Grupo "Corporate data center" |
| Red | DNS | `route53:ListResourceRecordSets` (alias → CloudFront, ELB, S3, API GW; políticas *failover*, latencia y peso); `GetHostedZone` (VPC de zonas privadas); `route53resolver:List*` | Entrada del usuario y DR |
| Red | ENI como "pegamento" | `ec2:DescribeNetworkInterfaces` (`InterfaceType`, `RequesterId`, `Description`, `Attachment`, `Groups`) | Sirve para descubrir qué servicio gestionado (Lambda en VPC, RDS, ELB, VPCE, NAT) ocupa cada subnet **[criterio propio]** |
| Seguridad | SG → SG (referencias) | `DescribeSecurityGroupRules` (`ReferencedGroupInfo`), `DescribeSecurityGroupReferences`, `DescribeSecurityGroupVpcAssociations` | Aristas "permite tráfico desde" con puerto y protocolo |
| Seguridad | NACL | `DescribeNetworkAcls` | Solo en la vista de seguridad |
| Seguridad | WAF → recurso protegido | `wafv2:ListResourcesForWebACL` y `GetWebACLForResource`; `WebACLId` en CloudFront | Icono WAF delante de CF, ALB o API GW |
| Seguridad | Confianza IAM entre cuentas | `iam:List*` y `GetRole` (*trust policy*) | Vista de seguridad, no de red |
| Cómputo | ELB → listeners → reglas → target groups → targets | `elbv2:DescribeLoadBalancers` (esquema, subnets), `DescribeListeners`, `DescribeRules`, `DescribeTargetGroups`, `DescribeTargetHealth` | Targets de tipo instance, ip, lambda o alb |
| Cómputo | ASG → instancias y TG | `autoscaling:DescribeAutoScalingGroups` (`VPCZoneIdentifier`, `TargetGroupARNs`) | Grupo "Auto Scaling group" que cruza AZ |
| Cómputo | ECS servicio → TG, subnets, SG | `ecs:DescribeServices` (`loadBalancers`, `awsvpcConfiguration`, `serviceRegistries`) | |
| Cómputo | EKS → VPC y subnets | `eks:DescribeCluster` (`resourcesVpcConfig`), nodegroups | El tráfico dentro del clúster (Ingress → ALB) requiere la API de Kubernetes: queda fuera de las APIs de AWS **[criterio propio]** |
| Eventos | Lambda ← fuentes *pull* | `lambda:ListEventSourceMappings` (SQS, Kinesis, DynamoDB Streams, MSK, MQ) | Flecha fuente → Lambda |
| Eventos | Lambda ← invocadores *push* | `lambda:GetPolicy` (S3, SNS, EventBridge, API GW, ELB) cruzado con `s3:GetBucketNotificationConfiguration`, `sns:ListSubscriptions`, `events:ListTargetsByRule`, API GW `GET .../integrations` | La política de recursos dice quién **puede** invocar; la configuración del origen dice quién **invoca** |
| Eventos | Step Functions → tareas | `states:DescribeStateMachine` (definición) | Contiene ARNs de las tareas |
| Eventos | Colas y DLQ | `sqs:GetQueueAttributes` (`RedrivePolicy`) | |
| Borde | CloudFront → origins | `cloudfront:ListDistributions` y `GetDistributionConfig` (Origins, OriginGroups para *failover*, CacheBehaviors, Lambda@Edge y Functions, WebACL) | Origen S3, ALB, *custom* o VPC origin |
| Datos | RDS, Aurora, ElastiCache → subnets y SG; réplicas | `rds:Describe*` (`DBSubnetGroup`, `VpcSecurityGroups`, réplicas, *global clusters*) | DR: réplicas entre regiones |
| Datos / DR | Replicación | S3 `GetBucketReplication`, tablas globales de DynamoDB, Aurora Global, AWS Backup (`ListProtectedResources`) | Vista DR |
| Lógica | Pertenencia a aplicación | Stacks de CFN, tags (`app`, `env`) y myApplications | Para agrupar y partir diagramas |
| Ejecución | Llamadas reales servicio → servicio | CloudWatch Application Map, X-Ray, Application Signals | Única forma de ver dependencias por SDK; marcar como `observed` |

**Relaciones que las APIs no exponen** **[criterio propio]**: llamadas por SDK, por ejemplo Lambda → DynamoDB (solo se infieren desde la política IAM del rol, las variables de entorno o los traces); *endpoints* escritos en el código; dependencias por DNS público; tráfico dentro de Kubernetes. El modelo debe marcar estas aristas como `inferred` con nivel de confianza y evidencia.

---

## 2. Generación de diagramas

### 2.1 `awslabs/aws-diagram-mcp-server`: **deprecado**, no usar **[oficial AWS]**

- **Estado:**
  - Versión final **1.0.23** (2026-03-09). **Todas las versiones de 0.8.x a 1.0.23 están *yanked*** desde el 2026-04-29, con el motivo "superseded".
  - Aviso en PyPI: *"This server is deprecated and will no longer receive updates. Please use the diagram agent skill in the deploy-on-aws plugin instead."*
  - La página de docs de awslabs.github.io devuelve 404. ([PyPI](https://pypi.org/project/awslabs.aws-diagram-mcp-server/), [Docker Hub](https://hub.docker.com/mcp/server/aws-diagram/overview))
- **Qué hacía (referencia histórica):**
  - Tools `generate_diagram` (código Python con el DSL de `diagrams` → PNG), `get_diagram_examples` y `list_icons`, todas marcadas `[DEPRECATED]`.
  - Requería Python ≥3.12 y **Graphviz instalado aparte**. Escaneaba el código por seguridad antes de ejecutarlo.
- **Reemplazo: skill `aws-architecture-diagram`** en `awslabs/agent-plugins/plugins/deploy-on-aws/skills/aws-architecture-diagram` (agregada en abril 2026, PR #103) ([SKILL.md](https://raw.githubusercontent.com/awslabs/agent-plugins/main/plugins/deploy-on-aws/skills/aws-architecture-diagram/SKILL.md), [artículo Classmethod 2026-04-16](https://dev.classmethod.jp/articles/claude-code-awslabs-aws-architecture-diagram/)):
  - **Salida:** `.drawio` sin comprimir, con iconos `mxgraph.aws4.*` y estilo de "reference architecture" (bloque de título, *badges* de pasos numerados `#007CBD` y leyenda lateral con 7 o más servicios). Se guarda en `./docs/`.
  - **Modos:** (A) análisis de código CloudFormation, CDK o Terraform; (B) *brainstorming* con 3–5 preguntas. **No consulta cuentas en vivo.**
  - **Validación:** un *hook* PostToolUse valida la estructura XML, los nombres de *shapes* y los IDs de los destinos de las aristas, y obliga a reescribir si algo falla. Hay *scripts* que corrigen *badges* solapados.
  - **Reglas clave:**
    - Nunca inventar nombres de *shape*; usar solo los del catálogo `references/aws4-shapes-services.md`.
    - `fontFamily=Helvetica`.
    - Nada de XML comprimido o en base64.
    - Anidar contenedores solo para límites reales (VPC, subnets, AZ, SG). **Region con `container=0`**, solo decorativa, para no romper el *routing* de aristas.
  - **Export:** draw.io Desktop CLI `drawio -x -f png|svg|pdf -e -b 10 -o salida entrada.drawio`. En Windows: `"C:\Program Files\draw.io\draw.io.exe"` si no está en el PATH. ([cli-export.md](https://raw.githubusercontent.com/awslabs/agent-plugins/main/plugins/deploy-on-aws/skills/aws-architecture-diagram/references/cli-export.md))
  - **Instalación:** `/plugin marketplace add awslabs/agent-plugins` y luego `/plugin install deploy-on-aws@agent-plugins-for-aws`. Requiere Claude Code ≥2.1.29. ([repo](https://github.com/awslabs/agent-plugins))
  - El **Agent Toolkit for AWS** (plugin `aws-core`) es el sucesor oficial de los MCP y plugins de AWS Labs, pero **no tiene una skill de diagramas** en su árbol actual. El repo de AWS Labs "sigue funcionando y aceptando contribuciones". ([toolkit](https://github.com/aws/agent-toolkit-for-aws), [plugins](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/plugins.html))
- **Implicancia para el agente.** La skill oficial resuelve bien el **render** a draw.io pero **no el descubrimiento**. El agente puede reutilizar sus referencias (catálogo de *shapes*, `group-styles.md`, reglas de layout y validación) y alimentarlas con el modelo JSON que sale del inventario. **[criterio propio]**

### 2.2 Librería `diagrams` (mingrammer) **[terceros]**

- **Versión actual: 0.25.1** (PyPI, 2025-11-22). Es un parche de 0.25.0 por logos faltantes. Requiere `python ~=3.9` y `graphviz` (paquete Python) `>=0.13.2,<0.21.0`. El repositorio sigue activo (último push 2026-11-02, ~42,8k estrellas, licencia MIT). ([PyPI JSON](https://pypi.org/pypi/diagrams/json), [release](https://github.com/mingrammer/diagrams/releases/tag/v0.25.1))
- **Cobertura AWS:**
  - 26 módulos `diagrams.aws.*` con unos 800 nodos (conteo aproximado).
  - Incluye `ml.Bedrock`, `compute.AppRunner` y `network.VerifiedAccess`. **No aparece AgentCore** y la doc no indica de qué versión del paquete oficial salen los iconos. ([doc nodos AWS](https://diagrams.mingrammer.com/docs/nodes/aws))
  - Hay nodos `VPC`, `PublicSubnet` y `PrivateSubnet`, pero **no hay grupos oficiales de AWS**: se usa `Cluster` genérico, con estilo propio vía `graph_attr`.
- **Requisito en Windows:** el binario **Graphviz** (`dot`) en el PATH. La versión estable es **16.1.2**; se instala con `winget install graphviz` o `choco install graphviz` (también hay EXE y ZIP de 32 y 64 bits). ([graphviz.org](https://graphviz.org/download/)) **[terceros]** Que el instalador no agregue `dot` al PATH por defecto **[no verificado]**: el agente debe comprobar `dot -V` antes de usarlo.
- **Pros:** auto-layout (Graphviz); diagramas como código, *diff-ables*; PNG, SVG, PDF y DOT.
- **Contras:**
  - La salida **no es editable** en draw.io.
  - Los clústeres anidados con muchas aristas cruzadas quedan feos.
  - Los iconos van atrasados respecto de los paquetes trimestrales de AWS (sin release desde nov 2025).
  - Ejecutar código Python generado por el LLM es un riesgo: correrlo en un *venv* aislado. **[criterio propio]**

### 2.3 draw.io / diagrams.net

- **Librerías AWS:**
  - draw.io trae la librería `aws4` (parámetro `libs=aws4`) y, desde 2025, una librería **"AWS 2025"** en la categoría Networking.
  - En dic 2024 actualizó las librerías principales de AWS, y en sep 2025 agregó relleno multicolor (AWS 3D).
  - No se encontró una nota que diga qué paquete trimestral de AWS refleja hoy `aws4` **[no verificado]**.
  - ([doc AWS diagrams](https://www.drawio.com/docs/diagram-types/aws-diagrams/), [blog shape libraries](https://www.drawio.com/blog/shape-library-updates/), [blog colores](https://www.drawio.com/blog/shape-library-colour-updates)) **[terceros]**
- **Generar XML programáticamente.** El formato es `mxfile > diagram > mxGraphModel > root > mxCell` (vértices con `style`, aristas con `source` y `target`, contenedores con `container=1` y coordenadas relativas al padre).
  - Estilos de servicio: `shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.<servicio>`.
  - Estilos de grupo: `shape=mxgraph.aws4.group;grIcon=mxgraph.aws4.group_<tipo>`.
  - Fuente de los estilos de grupo: [group-styles.md](https://raw.githubusercontent.com/awslabs/agent-plugins/main/plugins/deploy-on-aws/skills/aws-architecture-diagram/references/group-styles.md) **[oficial AWS, AWS Labs]**.
  - **No hay auto-layout al generar XML**: el generador calcula las coordenadas, o se usa la importación CSV o Mermaid de draw.io. **[criterio propio]**
- **MCP oficial de draw.io (jgraph/drawio-mcp)** **[terceros]** ([README](https://raw.githubusercontent.com/jgraph/drawio-mcp/main/README.md), [repo](https://github.com/jgraph/drawio-mcp)):
  - Repo creado el 2026-02-02; Apache-2.0; muy activo (push 2026-11-26).
  - **Servidor hospedado** `https://mcp.draw.io/mcp`: tools `create_diagram`, `search_shapes` (más de 10.000 *shapes*, incluidas las de AWS, con el estilo exacto), `get_drawio_reference` y `create_semantic_diagram`. Acepta Mermaid, PlantUML y CSV. **El diagrama pasa por los servidores de draw.io**, salvo que se autoaloje (Docker o Node).
  - **Tool server local** `npx @drawio/mcp` (**v1.13.1** en npm): `open_drawio_xml` y `get_drawio_reference`.
  - **Plugin para Claude Code** (`/plugin marketplace add jgraph/drawio-mcp`, luego `/plugin install drawio@drawio`). Escribe `.drawio` locales y exporta con draw.io Desktop.
  - **Privacidad:** `search_shapes` consulta `icons.diagrams.net` salvo que se defina `DRAWIO_ICON_SERVICE_URL=off`. Para infraestructura de clientes conviene el modo local o autoalojado. **[criterio propio]**
- **`aws-samples/sample-drawio-mcp`**: **alfa**, de AWS Samples. Es una librería JSAPI para mxGraph más un servidor MCP local, sin telemetría. No descubre cuentas. ([sitio](https://aws-samples.github.io/sample-drawio-mcp/)) **[oficial AWS, sample sin soporte]**
- **draw.io Desktop:** última versión **v32.7.4** (2026-11-17). Su CLI (`-x -f png|svg|pdf -e`) exporta PNG o SVG con el XML **embebido**, de modo que el PNG sigue siendo editable. ([releases](https://github.com/jgraph/drawio-desktop/releases)) **[terceros]**

### 2.4 Mermaid **[terceros]**

- **Versión:** `mermaid@12.3.0` (2026-11-03). La rama 12.x salió el 2026-09-10. ([releases](https://github.com/mermaid-js/mermaid/releases), [npm](https://registry.npmjs.org/mermaid/latest))
- **`architecture-beta`** (desde v11.1.0; `align` desde v11.16, `randomize` desde v11.14) ([doc](https://mermaid.js.org/syntax/architecture.html)):
  - Elementos: `group` (anidables con `in`), `service`, `junction` y aristas por lado (T, B, L, R).
  - Iconos por defecto: `cloud`, `database`, `disk`, `internet` y `server`.
  - Iconos de Iconify (más de 200.000), por ejemplo `logos:aws-lambda`, o *packs* propios registrados con `registerIconPacks`.
  - **Limitaciones:**
    - Sigue en *beta* y la sintaxis puede cambiar.
    - **Las aristas no llevan etiqueta.**
    - No se pueden conectar grupos directamente.
    - Hay solapamientos de layout conocidos (issue #6120).
    - **GitHub y GitLab no renderizan *packs* de iconos personalizados** porque requieren registrarlos con JavaScript ([issue #6109](https://github.com/mermaid-js/mermaid/issues/6109), comunidad).
- **Iconos AWS para Mermaid:** `aws-icons-for-plantuml` publica un *pack* experimental `dist/aws-icons-mermaid.json` en formato Iconify, actualizado en la release v23.1. ([release](https://github.com/awslabs/aws-icons-for-plantuml/releases/tag/v23.1)) **[oficial AWS, AWS Labs]**
- **Para documentación portable**, `flowchart` con `subgraph` (Cuenta > Región > VPC > Subnet) renderiza en todos lados, pero sin iconos AWS. AWS DevOps Agent exporta su topología en Mermaid. **[criterio propio]**

### 2.5 PlantUML con AWS Icons for PlantUML **[oficial AWS, AWS Labs]**

- **Versión vigente: v23.1** (2026-09-01). Está reconstruida sobre el paquete oficial **AWS Architecture Icons Release 23 (2026-04-28)** y trae un cambio que rompe compatibilidad (`QuickSuite` pasó a `Quick`). ([release](https://github.com/awslabs/aws-icons-for-plantuml/releases/tag/v23.1), [repo](https://github.com/awslabs/aws-icons-for-plantuml))
- **Uso:** `!define AWSPuml https://raw.githubusercontent.com/awslabs/aws-icons-for-plantuml/v23.1/dist` y `!include AWSPuml/AWSCommon.puml`. Se recomienda fijar la *tag*.
- **Grupos con los colores oficiales:** `AWSCloudGroup`, `AWSAccountGroup`, `RegionGroup`, `VPCGroup`, `AvailabilityZoneGroup`, `PublicSubnetGroup`, `PrivateSubnetGroup`, `SecurityGroupGroup`, `AutoScalingGroupGroup`, `CorporateDataCenterGroup`, `EC2InstanceContentsGroup`, `SpotFleetGroup`, `StepFunctionsWorkflowGroup`, `Generic*Group` y otros (ver 3.2).
- **Combina bien con C4-PlantUML.** Tiene temas experimentales para Mermaid y Structurizr.
- **Limitaciones:** no se pueden solapar grupos; el modo oscuro es experimental; requiere el *runtime* de PlantUML (Java) **[no verificado en esta sesión]**.
- **Licencia:** iconos **CC-BY-ND 2.0**, código MIT.

### 2.6 Otros "diagramas como código" (mención breve)

- **LikeC4** (v1.61.1, 2026-11-23): modelo C4 con iconos `aws:` incluidos (de aws-icons.com), además de `gcp:`, `azure:` y `tech:`. ([doc](https://likec4.dev/dsl/styling/#icons), [releases](https://github.com/likec4/likec4/releases)) **[terceros]** Interesante para vistas C4 sobre AWS. El origen de sus iconos AWS no es el paquete oficial directo **[no verificado]**.

### 2.7 Herramientas comerciales y SaaS

| Herramienta | Qué hace | Costo aproximado | Estado | Marca |
|---|---|---|---|---|
| **Cloudcraft (Datadog)** | Diagramas en vivo de AWS, Azure, GCP, OCI y vSphere; multicuenta y multirregión; capas de costo, seguridad y monitoreo; export SVG, PDF y **draw.io** (puede usar *shapes* AWS antiguas) | **$0 con cualquier suscripción de Datadog**; las capas extra (Logs, Cloud Cost, etc.) se pagan aparte. Existe "Cloudcraft (Standalone)" | Activo; usa las integraciones de solo lectura de Datadog (recomienda `SecurityAudit`) | **[terceros]** [pricing](https://www.cloudcraft.co/pricing), [Datadog docs](https://docs.datadoghq.com/cloudcraft/getting-started/create-your-first-cloudcraft-diagram/), [draw.io](https://www.drawio.com/docs/integrations/drawio-aws-cloudcraft/) |
| **Hava.io** | Diagramas autogenerados con sincronización diaria e historial de versiones; API; SaaS o autoalojado | Professional **$59/mes** (3 *sources*, 1 usuario); Teams **$249/mes** (10 *sources*); *source* extra $15/mes; Enterprise a medida; −20 % anual; prueba de 2 semanas sin exportación | Activo; también en AWS Marketplace | **[terceros]** [pricing](https://www.hava.io/pricing) |
| **Lucid Cloud Accelerator (ex Lucidscale)** | Importa AWS, Azure y GCP (incluida una organización AWS completa) y genera diagramas filtrables | Complemento de **Lucid Enterprise**, precio por ventas; terceros citan ~US$2.000 por *creator* al año **[no verificado]** | Lucidscale se integró al Cloud Accelerator (anuncio del 2025-04-03) | **[terceros]** [Lucid](https://lucid.co/lucidscale), [ayuda](https://help.lucid.co/hc/en-us/articles/4404376738196), [precios de terceros](https://www.saasworthy.com/product/lucidscale/pricing) |
| **Holori** | Diagrama de la infraestructura existente con sincronización diaria; enfoque FinOps | Gratis hasta ~$3K/mes de gasto cloud (diagramas mensuales); Pro ~$49/mes; Business ~$199–200/mes; planes según gasto cloud **[terceros, cifras no confirmadas en el sitio oficial, que no respondió]** | Activo; un usuario reportó que no exporta a draw.io | **[terceros]** [pricing](https://holori.com/pricing/), [G2](https://www.g2.com/products/holori/pricing) |
| **Cloudockit** | Diagramas Visio, draw.io, Lucid y PDF, y documentación Word, Excel y JSON; SaaS, Desktop (Windows) o contenedor | Sin precio público | **"Cloudockit is reaching end of life"**: ya no vende ni da pruebas | **[terceros]** [sitio](https://www.cloudockit.com/) |

### 2.8 Open source de ingeniería inversa

| Herramienta | Estado al 2026-11-26 | Qué aporta | Marca |
|---|---|---|---|
| **Workload Discovery on AWS** | **Discontinuada**. Repo **archivado el 2026-08-14**. Última versión v2.3.26. Recomienda CloudWatch Application Map y AWS DevOps Agent | Ya no es opción | **[oficial AWS]** [repo](https://github.com/aws-solutions/workload-discovery-on-aws) |
| **cloudmapper** (duo-labs) | No archivado, pero **último push 2024-07-15**. El README dice que la visualización de red (`prepare` y `webserver`) **ya no se mantiene** | Solo de referencia histórica | **[terceros]** [repo](https://github.com/duo-labs/cloudmapper) |
| **inframap** (cycloidio) | **v0.8.1 (2026-04-23)**, activo | DOT desde tfstate (v3 y v4) o HCL; agrupa por VPC y región solo en AWS (en progreso); sin conexiones IAM | **[terceros]** [repo](https://github.com/cycloidio/inframap), [release](https://github.com/cycloidio/inframap/releases) |
| **former2** | Activo (push 2026-07-07), MIT | Desde el navegador genera CloudFormation, Terraform, CDK, Pulumi y Troposphere, y un **diagrama con draw.io embebido**. Usa *access keys* en el navegador más una extensión por CORS; hay un CLI limitado | **[terceros]** [repo](https://github.com/iann0036/former2) |
| **Steampipe + Powerpipe** | Steampipe **v2.5.3 (2026-11-24)**, AGPL-3.0 | Consultas SQL sobre las APIs de AWS; el mod *AWS Insights* trae **grafos de relaciones**. Sirve como motor de inventario alternativo | **[terceros]** [releases](https://github.com/turbot/steampipe/releases), [blog AWS sobre relationship graphs](https://aws.amazon.com/blogs/opensource/using-the-new-relationship-graph-capabilities-in-open-source-steampipe-on-aws) |
| **Cartography** (CNCF) | **0.145.0 (2026-11-19)** | Grafo de activos y relaciones en Neo4j (incluye IAM). Útil para la vista de seguridad | **[terceros]** [releases](https://github.com/cartography-cncf/cartography/releases) |
| **AWS Infrastructure Composer** | **La consola independiente termina el 2026-12-07**. Sigue en el Toolkit de VS Code y como editor embebido en las consolas de CloudFormation y Lambda | Visualiza y edita plantillas CFN y SAM (cualquier recurso CFN). No descubre recursos sueltos de la cuenta | **[oficial AWS]** [doc](https://docs.aws.amazon.com/infrastructure-composer/latest/dg/what-is-composer.html) |
| **cdk-dia** | Push 2026-09-27 | PNG con Graphviz, o HTML Cytoscape (experimental), desde `cdk synth` | **[terceros]** [repo](https://github.com/pistazie/cdk-dia) |
| **terraform graph** | Parte de Terraform | DOT de dependencias, no de topología | **[terceros]** [doc](https://developer.hashicorp.com/terraform/cli/commands/graph) |

---

## 3. Iconos y convenciones oficiales

### 3.1 AWS Architecture Icons **[oficial AWS]**

- **Página oficial:** https://aws.amazon.com/architecture/icons/
  - **Último paquete publicado: archivos fechados el 2026-07-31** (*Icon package* y *Microsoft PPTx toolkits*), es decir, la release del Q3 2026.
  - **Calendario:** Q1 a fines de enero, Q2 a fines de abril y Q3 a fines de julio. **No hay release en Q4.**
  - La release anterior, **23 (2026-04-28)**, es la que usa aws-icons-for-plantuml v23.1.
- **Uso:** AWS permite a clientes y partners usar los *toolkits* para diagramas de arquitectura, *whitepapers*, presentaciones, *data sheets* y pósters. Advierte que **algunas librerías de terceros traen sets heredados** y que hay que confirmar que se usan los iconos actuales. La página **no publica reglas detalladas** (recortar, rotar, etc.); esas guías vienen dentro del deck PPTX.
- **Guía del deck (según copias de versiones 2023/2024)** **[terceros, no verificado contra el paquete 07312026]**: usar un grupo genérico si ningún grupo predefinido sirve; no armar grupos con iconos no aprobados; no redimensionar los iconos de grupo. ([copia del deck 2024](https://www.slideshare.net/slideshow/awsarchitectureiconsdeckfordarkbg02062024pptx/266328392))
- **Licencia de los iconos** (según la redistribución de AWS Labs): **CC-BY-ND 2.0**, es decir, sin derivados ni modificación. ([aws-icons-for-plantuml](https://github.com/awslabs/aws-icons-for-plantuml)) **[oficial AWS, AWS Labs]**

### 3.2 Grupos y anidamiento

**Grupos y estilos** (colores tomados de `aws-icons-for-plantuml` [Groups/all.puml](https://raw.githubusercontent.com/awslabs/aws-icons-for-plantuml/main/dist/Groups/all.puml) y de la skill oficial de draw.io [group-styles.md](https://raw.githubusercontent.com/awslabs/agent-plugins/main/plugins/deploy-on-aws/skills/aws-architecture-diagram/references/group-styles.md); ambos son de AWS Labs y salen del paquete oficial) **[oficial AWS, AWS Labs]**:

| Grupo | Borde (PlantUML) | Línea | draw.io `grIcon` | Notas |
|---|---|---|---|---|
| AWS Cloud | `$AWS_FG_COLOR` / #232F3E | sólida | `group_aws_cloud` | Contenedor exterior |
| AWS Account | #E7157B (PlantUML) / #CD2264 (draw.io) | sólida | `group_account` | Clave en multicuenta |
| Region | #00A4A6 | **punteada / discontinua** | `group_region` | En draw.io, **`container=0`** (decorativa) |
| VPC | #8C4FFF | sólida | `group_vpc2` | |
| Availability Zone | #00A4A6 (PlantUML) / #147EBA (draw.io) | **discontinua** | (rectángulo plano en draw.io) | |
| Public subnet | #7AA116 / #248814 | sólida | `group_public_subnet` | Verde |
| Private subnet | #00A4A6 / #147EBA | sólida | `group_private_subnet` | Azul o turquesa |
| Security group | #DD344C / #DD3522 | sólida | `group_security_group` | Rojo |
| Auto Scaling group | #ED7100 | **discontinua** | `group_auto_scaling_group` | Cruza AZ |
| Corporate data center | #7D8998 | sólida | — | On-premises |
| Server contents, EC2 instance contents, Spot Fleet, Elastic Beanstalk container, Step Functions workflow, IoT Greengrass | varios | sólida | — | Casos específicos |
| Generic (y variantes de color) | #7D8998, etc. | discontinua o sólida | — | Para lo que no tenga grupo oficial |

**Anidamiento recomendado:** AWS Cloud > (AWS Account) > Region > VPC > Availability Zone > Subnet (pública o privada) > recursos.
- Los **Security groups** y **Auto Scaling groups** se dibujan sobre o a través de las AZ.
- Los servicios regionales sin VPC (S3, DynamoDB, SQS, Lambda fuera de VPC) van dentro de la Región pero **fuera** de la VPC.
- Los servicios globales (CloudFront, Route 53, IAM) van fuera de la Región.
- Fuentes: el deck oficial 2023 muestra AWS Cloud con AZ y ASG anidados; [AWS Builder Center (2026-05-18)](https://builder.aws.com/content/3DttzYU07FWj09CqNczGbfSnYF4/how-to-design-better-aws-architecture-diagrams) recomienda construir de la base hacia arriba (cuenta y región, VPC, AZ, subnets, gateways, servicios). **[terceros + criterio propio]**

### 3.3 Convenciones de estilo publicadas por AWS

La página de convenciones de **AWS Networking Best Practices** (repo `aws/aws-networking-best-practices`, © 2026 AWS, actualizada el 2026-11-02) ([link](https://aws.github.io/aws-networking-best-practices/community/conventions/)) **[oficial AWS, repo comunitario de AWS]** fija:

- **Iconos:** usar los AWS Architecture Icons más recientes, solo para lo que representan, y **no cambiar sus colores**.
- **Texto y líneas:** #7E7E7E sobre fondo transparente. Líneas de al menos 1 pt: **sólidas para conexiones primarias y contenedores, discontinuas para las secundarias**. Puntas de flecha abiertas.
- **Etiquetas:** cortas y centradas bajo el icono; explicaciones en *callouts*. Fuente mínima de 12 px; Regular o Bold, nunca Thin.
- **Accesibilidad:** contraste ≥4,5:1; no usar el color como único diferenciador; partir los diagramas complejos; incluir texto alternativo.
- **Archivos:** PNG de máximo 1.200 px de ancho, legible a 700 px, menos de 500 KB, **acompañado del `.drawio` fuente**.

### 3.4 Buenas prácticas: niveles y vistas

- **C4 + AWS.**
  - C4 define cuatro diagramas centrales: *System Context*, *Container*, *Component* y *Code*. Los suplementarios son *System Landscape*, *Dynamic* y **Deployment**. ([c4model.com](https://c4model.com/diagrams))
  - El **Deployment diagram** muestra cómo se despliegan los contenedores sobre la infraestructura de un entorno. Usa *deployment nodes* anidables e *infrastructure nodes* (DNS, LB, firewalls) y **admite iconos de AWS si están en la leyenda**. ([deployment](https://c4model.com/diagrams/deployment)) **[terceros]**
  - Regla práctica: no mezclar niveles en un mismo diagrama. **[terceros]**
- **Mapeo sugerido** **[criterio propio]**:
  - **L0, Landscape u organización:** OUs, cuentas, red compartida (TGW o Cloud WAN), conexiones híbridas y flujos entre cuentas. Sin recursos individuales.
  - **L1, Contexto o contenedores por cuenta y región:** VPC, workloads colapsados (una caja por aplicación o stack) y servicios gestionados principales.
  - **L2, Deployment por workload:** el flujo de petición con pasos numerados (Route 53 → CloudFront → WAF → ALB → ECS → RDS), con las AZ y subnets que importan.
  - **Vistas especializadas:**
    - **Red:** subnets por AZ en grilla, tablas de rutas, NAT, IGW, VPCE, TGW y DNS.
    - **Seguridad:** referencias entre SG, WAF, cifrado KMS, confianza IAM entre cuentas y caminos de Network Access Analyzer.
    - **Flujo de datos y eventos:** colas, *streams*, EventBridge, DLQ y *triggers* de Lambda.
    - **DR:** región primaria y secundaria lado a lado, flechas de replicación (S3 CRR, Aurora Global, tablas globales de DynamoDB, Backup *cross-region*), *failover* de Route 53 y RTO/RPO en la leyenda.
    - **Costo** (opcional): mapa de calor.
- **Recomendaciones de AWS Builder Center (2026-05-18):** separar capas (ingesta, procesamiento, persistencia); flujo de arriba hacia abajo; dependencias asíncronas explícitas; un diagrama por audiencia (negocio sin detalle de red, desarrollo con servicios y *payloads*, liderazgo abstracto). ([link](https://builder.aws.com/content/3DttzYU07FWj09CqNczGbfSnYF4/how-to-design-better-aws-architecture-diagrams)) **[terceros: contenido comunitario en sitio de AWS]**
- **Estilo de la skill oficial** **[oficial AWS, AWS Labs]**: los servicios transversales (CloudWatch, CloudTrail, X-Ray, IAM) van en un grupo discontinuo, sin pasos ni aristas; solo se dibujan los servicios del flujo principal; leyenda con 7 o más servicios.

---

## 4. Recomendación de *pipeline* para el agente

### 4.1 Arquitectura del *pipeline* **[criterio propio]**

```
[0] Preflight ──► [1] Inventario amplio ──► [2] Relaciones finas ──► [3] Enriquecimiento IaC/observabilidad
                                                                              │
[7] QA + entrega ◄── [6] Render (draw.io | diagrams | Mermaid) ◄── [5] Vistas y filtros ◄── [4] Modelo JSON
```

0. **Preflight:**
   - Por cada perfil: `sts get-caller-identity` y comparación contra la lista de cuentas permitidas.
   - Regiones habilitadas.
   - ¿Hay organización? ¿Hay agregador de Config y qué tipos graba el *recorder*? ¿Hay vista multicuenta de Resource Explorer? ¿Hay red global de Network Manager?
   - Resultado: un **informe de cobertura** antes de dibujar nada.
1. **Inventario amplio (qué existe):**
   - Si hay agregador de Config: `SELECT resourceId, resourceType, accountId, awsRegion, availabilityZone, tags, relationships ...` por familia de tipos, paginado.
   - Si no, o para lo que Config no graba: Resource Explorer `ListResources` sobre la vista de organización.
   - En último caso: `tag:GetResources` y Cloud Control `list-resources` por cuenta y región.
   - **No activar nada** (ni Config, ni índices, ni el SLR) sin aprobación explícita.
2. **Relaciones finas:** `Describe*` según la tabla de 1.4, solo para los tipos presentes. En paralelo por cuenta y región, con *backoff* y respetando cuotas. Con el AWS MCP Server, empaquetar cada cuenta y región en un `run_script`.
3. **Enriquecimiento:**
   - Stacks de CFN y tags `app`/`env` para agrupar.
   - Estado de Terraform o `cdk.out` si el repo está disponible (solo lectura).
   - CloudWatch Application Map y X-Ray para aristas observadas.
   - Opcional, con aprobación y costo: Reachability Analyzer para validar caminos críticos y la exportación JSON de DevOps Agent.
4. **Modelo intermedio JSON:** canónico y versionado (ver 4.2). Única fuente para todos los renderizadores. **Lo usan también los diseños propios del agente** (estado `proposed`).
5. **Vistas:** seleccionar, filtrar y colapsar según 4.4. Cada vista es una consulta sobre el modelo, no un dibujo a mano.
6. **Render:** draw.io XML como entregable principal; `diagrams` y Mermaid como secundarios (ver 4.3).
7. **QA:**
   - **Automática:** integridad referencial, cada nodo con un solo camino de grupo, *shapes* válidas contra el catálogo `aws4`, sin solapes y etiquetas cortas.
   - **Visual:** exportar a PNG con draw.io Desktop y que el agente **lea la imagen** para revisarla.
   - **Humana.**
   - **Entrega:** `.drawio`, `.png` (con XML embebido), `model.json` y un `README` con fecha, cuentas, regiones, cobertura, supuestos y aristas inferidas.

### 4.2 Esquema del modelo intermedio (propuesta) **[criterio propio]**

```json
{
  "meta": {
    "generatedAt": "2026-11-26T12:00:00Z",
    "source": "discovered | designed",
    "accounts": ["111111111111"], "regions": ["us-east-1"],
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

- **Tipo canónico:** el nombre de CloudFormation (`AWS::EC2::VPC`), que comparten Config y Cloud Control. Resource Explorer y la Tagging API usan el formato `servicio:tipo` (por ejemplo `ec2:instance`), así que hace falta una tabla de mapeo.
- **`confidence`:** `declared` (configuración), `observed` (traces o Application Map) o `inferred` (IAM, variables de entorno). El render dibuja `inferred` con línea discontinua y lo anota en la leyenda.
- **AZ:** se identifica por **AZ ID**.

### 4.3 Comparación de renderizadores

| Criterio | **A. draw.io XML (recomendada como principal)** | **B. `diagrams` + Graphviz** | **C. Mermaid** |
|---|---|---|---|
| Calidad y "aspecto AWS oficial" | **Alta**: formas `aws4`, grupos oficiales, leyenda y pasos numerados | Media: iconos AWS, grupos genéricos | Baja o media: `architecture-beta` con *packs* o `flowchart` sin iconos |
| Editable por humanos | **Sí** (draw.io, VS Code, Confluence; el PNG lleva el XML embebido) | No (PNG o SVG; el DOT sí) | Texto editable; aspecto limitado |
| Layout | Manual: lo calcula el generador | **Automático** (bueno para cientos de nodos) | Automático, con problemas de solape en *beta* |
| Iconos al día | Depende de la librería `aws4` de draw.io (actualizada en 2024–2025) | Atrasado (release de nov 2025) | `aws-icons-mermaid.json` v23.1 (experimental) |
| Herramienta oficial de AWS | **Sí**: la skill `aws-architecture-diagram` | No (el MCP que la usaba está deprecado) | No |
| Dependencias en Windows | draw.io Desktop (para exportar); nada para generar el XML | Python + **Graphviz** (`dot` en el PATH) | Node + mermaid-cli/Chromium para exportar **[no verificado]**; nada si solo se embebe |
| Mejor uso | Entregables al cliente y diseños propios | Vistas L0 y L1 grandes, borradores rápidos | READMEs, ADRs, wikis |

**Enfoque híbrido recomendado** **[criterio propio]**: calcular la posición de los nodos con un motor de layout y emitir draw.io XML con esas coordenadas. Combina la calidad de A con el auto-layout de B.
- El motor puede ser Graphviz (`dot -Tjson` sobre el modelo con clústeres) o ELK.
- Se respetan las reglas de la skill oficial: Region decorativa, contenedores solo para VPC, AZ, subnet y SG, aristas a iconos, grilla de 10 px.
- Alternativas más simples: reutilizar directamente la skill `aws-architecture-diagram` dándole como entrada un resumen del modelo, o la importación CSV de draw.io con layout automático.

### 4.4 Cuentas grandes, multicuenta y multirregión **[criterio propio]**

- **Nunca "todo en un diagrama".** Generar un **conjunto de vistas**: L0 de la organización; L1 por cuenta y región; L2 por workload o VPC; y las vistas de red, seguridad, datos y DR.
- **Presupuesto de nodos:** unos ~25–40 iconos por diagrama. Por encima, partir o colapsar. Esto coincide con la recomendación de AWS de "mantener simple y dividir cuando sea necesario".
- **Colapsar:**
  - N recursos homogéneos en un icono con contador ("Lambda × 37", "S3 × 120").
  - Workloads enteros en una caja en L0 y L1.
  - Subnets iguales por AZ en una fila.
- **Filtrar ruido por defecto:**
  - VPC por defecto sin ENI.
  - SG por defecto.
  - ENI huérfanas.
  - *Log groups*, roles IAM y parámetros SSM, salvo en la vista de seguridad.
  - Recursos detenidos o vacíos (marcarlos en el informe, no dibujarlos).
- **Agrupar por**, en este orden: stack de CFN o tag `app`; cuenta (OU); región; VPC.
- **Multirregión:** una Región por columna; flechas de replicación entre regiones solo en la vista DR.
- **Multicuenta:** el grupo "AWS Account" muestra el nombre o alias de la cuenta, no solo el ID. Las aristas entre cuentas (TGW, *peering*, PrivateLink, RAM, buses de EventBridge) **siempre** se dibujan en L0.
- **Rendimiento del inventario:**
  - Preferir el agregador de Config: una sola API y región, sin *assume role* por cuenta.
  - Paralelismo limitado por cuenta y región; caché del inventario con fecha.
  - Re-ejecución incremental, comparando `configurationItemCaptureTime`.

### 4.5 Portabilidad (Windows 11 → otro PC) **[criterio propio, versiones verificadas al 2026-11-26]**

| Componente | Versión de referencia | Nota |
|---|---|---|
| Python | ≥3.12 (necesario para las herramientas de AWS Labs; `diagrams` pide ≥3.9) | Usar `uv` y un `venv` del proyecto |
| `diagrams` | 0.25.1 | Fijar en `requirements` |
| Graphviz | 16.1.2 | `winget install graphviz`; verificar `dot -V` |
| draw.io Desktop | 32.7.4 | Solo para exportar PNG, SVG o PDF; el CLI vive en `C:\Program Files\draw.io\draw.io.exe` |
| `@drawio/mcp` | 1.13.1 | Opcional; local, no el hospedado |
| `mermaid` | 12.3.0 | Opcional |
| aws-icons-for-plantuml | v23.1 | Opcional; fijar la *tag* |
| `mcp-proxy-for-aws` | 1.6.3 | Para el AWS MCP Server; fijar la versión, no `@latest` |

- **Sin rutas absolutas en el repo del agente.** Un *script* de *bootstrap* verifica dependencias y avisa qué falta, sin instalar en silencio.
- **Credenciales fuera del repo** (`~/.aws/config` con perfiles SSO de solo lectura). El agente solo conoce **nombres de perfil** de una lista permitida.
- **Catálogos de *shapes*** (por ejemplo `aws4-shapes-services.md`) copiados y versionados dentro del repo del agente, para que funcione sin red.

### 4.6 Riesgos y limitaciones

1. **Inventario incompleto sin aviso:**
   - Config solo ve lo que graba.
   - Resource Explorer da resultados parciales sin el SLR y corta `Search` en 1.000 resultados.
   - La Tagging API solo ve recursos con tags.
   - Cloud Control solo cubre tipos con *list handler* y algunos necesitan el padre.
   - El IaC generator excluye en silencio lo que no puede leer.
   - **Mitigación:** el informe de cobertura (paso 0) y la comparación cruzada entre fuentes.
2. **Relaciones invisibles para las APIs** (SDK, código, DNS, Kubernetes). **Mitigación:** aristas `inferred` u `observed` con evidencia; Application Map o X-Ray si existen.
3. **"Solo lectura" que no lo es:** el SLR de Resource Explorer, los escaneos del IaC generator, los análisis de Reachability y Network Access Analyzer, y activar Config. Todos crean recursos o generan costo. **Mitigación:** lista blanca de acciones y aprobación explícita.
4. **Datos sensibles:**
   - `ReadOnlyAccess` lee datos (DynamoDB y otros).
   - `GetFunctionConfiguration` devuelve variables de entorno.
   - Las definiciones de Step Functions y las plantillas CFN pueden traer secretos.
   - El MCP hospedado de draw.io y los SaaS reciben el diagrama.
   - **Mitigación:** `ViewOnlyAccess` + `SecurityAudit` + inline mínima; redacción antes de persistir; render local.
5. **Rotación de herramientas en 2026:** se deprecaron el aws-diagram-mcp-server, Workload Discovery, la consola de Infrastructure Composer, Cloudockit y el AWS API MCP Server, y Lucidscale pasó a Cloud Accelerator. **Mitigación:** el modelo JSON propio desacopla al agente de cualquier renderizador; fijar versiones; revisar trimestralmente con el calendario de iconos de AWS.
6. **Iconos desfasados:** AWS publica iconos tres veces al año y `diagrams`, draw.io y Mermaid van detrás. **Mitigación:** validar nombres de *shape* contra el catálogo y usar un icono genérico con etiqueta si falta.
7. **Layout:** los grupos anidados con muchas aristas cruzadas degradan Graphviz, y draw.io no auto-ordena al generar el XML. **Mitigación:** el enfoque híbrido de 4.3, vistas pequeñas y Region decorativa.
8. **Throttling y cuotas** en organizaciones grandes: 5 Search/s y 3 no-Search/s en Resource Explorer (sin aumento); *tokens* de la Tagging API de 15 min.
9. **Contradicciones de documentación** en las *condition keys* del AWS MCP Server y en la lista de sus tools. Verificar al implementar.

---

## 5. Fuentes (consultadas el 2026-11-26)

**AWS (oficial)**
- Config: [advanced query](https://docs.aws.amazon.com/config/latest/developerguide/querying-AWS-resources.html) · [relationship queries](https://docs.aws.amazon.com/config/latest/developerguide/examplerelationshipqueries.html) · [aggregators](https://docs.aws.amazon.com/config/latest/developerguide/aggregate-data.html) · [pricing](https://aws.amazon.com/config/pricing/) · [nuevos tipos oct 2026](https://aws.amazon.com/about-aws/whats-new/2026/10/aws-config-new-resource-types) · [sep 2026](https://aws.amazon.com/about-aws/whats-new/2026/09/aws-config-new-resource-types/) · [advanced query sin costo (2019)](https://aws.amazon.com/about-aws/whats-new/2019/03/now-you-can-query-based-on-resource-configuration-properties-in-aws-config) · [multicuenta (2020)](https://aws.amazon.com/about-aws/whats-new/2020/03/introducing-aws-config-multi-account-multi-region-support-for-advanced-query)
- Resource Explorer: [welcome](https://docs.aws.amazon.com/resource-explorer/latest/userguide/welcome.html) · [multicuenta](https://docs.aws.amazon.com/resource-explorer/latest/userguide/manage-service-multi-account.html) · [ListResources](https://docs.aws.amazon.com/resource-explorer/latest/apireference/API_ListResources.html) · [cuotas](https://docs.aws.amazon.com/resource-explorer/latest/userguide/quotas.html) · [descubrimiento inmediato oct 2025](https://aws.amazon.com/about-aws/whats-new/2025/10/aws-immediate-resource-discovery-within-region) · [filtro multivalor ago 2025](https://aws.amazon.com/about-aws/whats-new/2025/08/aws-resource-explorer-filtering-multiple-values)
- [Tagging API GetResources](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/API_GetResources.html)
- Cloud Control: [list-resources](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-list.html) · [pricing](https://aws.amazon.com/cloudcontrolapi/pricing)
- CloudFormation: [IaC generator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/generate-IaC.html) · [StackSets auto-deployment](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-manage-auto-deployment.html)
- Red: [Network Manager APIs](https://aws.amazon.com/about-aws/whats-new/2021/11/aws-transit-gateway-network-manager-new-apis-network-route-analysis-global-network) · [Route Analyzer](https://docs.aws.amazon.com/vpc/latest/tgw/route-analyzer.html) · [Reachability multicuenta](https://docs.aws.amazon.com/vpc/latest/reachability/multi-account.html) · [VPC pricing](https://aws.amazon.com/vpc/pricing/) · [AZ IDs](https://docs.aws.amazon.com/ram/latest/userguide/working-with-az-ids.html)
- Organizations e IAM: [OrganizationAccountAccessRole](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_access-cross-account-role.html) · [ViewOnlyAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/ViewOnlyAccess.html) · [SecurityAudit](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/SecurityAudit.html) · [ReadOnlyAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/ReadOnlyAccess.html)
- Agentes y MCP: [AWS MCP Server GA](https://aws.amazon.com/about-aws/whats-new/2026/05/aws-mcp-server/) · [tools](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/understanding-mcp-server-tools.html) · [multiperfil](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/multi-account-access.html) · [plugins](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/plugins.html) · [agent-toolkit-for-aws](https://github.com/aws/agent-toolkit-for-aws) · [IAM para MCP gestionados](https://aws.amazon.com/blogs/security/understanding-iam-for-managed-aws-mcp-servers) · [migración AWS API MCP](https://github.com/awslabs/mcp/blob/main/src/aws-api-mcp-server/MIGRATION.md) · [aws-diagram-mcp-server en PyPI](https://pypi.org/project/awslabs.aws-diagram-mcp-server/) · [agent-plugins](https://github.com/awslabs/agent-plugins) · [skill aws-architecture-diagram](https://raw.githubusercontent.com/awslabs/agent-plugins/main/plugins/deploy-on-aws/skills/aws-architecture-diagram/SKILL.md)
- Topología de aplicación: [DevOps Agent topology](https://docs.aws.amazon.com/devopsagent/latest/userguide/about-aws-devops-agent-what-is-a-devops-agent-topology.html) · [DevOps Agent GA](https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available) · [DevOps Agent pricing](https://aws.amazon.com/devops-agent/pricing) · [Application Map GA](https://aws.amazon.com/about-aws/whats-new/2025/10/application-map-generally-available-amazon-cloudwatch)
- Herramientas retiradas o en transición: [Workload Discovery (archivado)](https://github.com/aws-solutions/workload-discovery-on-aws) · [Infrastructure Composer](https://docs.aws.amazon.com/infrastructure-composer/latest/dg/what-is-composer.html)
- Iconos y convenciones: [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/) · [aws-icons-for-plantuml](https://github.com/awslabs/aws-icons-for-plantuml) · [Convenciones AWS Networking Best Practices](https://aws.github.io/aws-networking-best-practices/community/conventions/) · [sample-drawio-mcp](https://aws-samples.github.io/sample-drawio-mcp/)

**Terceros**
- Librerías y herramientas: [diagrams en PyPI](https://pypi.org/pypi/diagrams/json) · [diagrams, nodos AWS](https://diagrams.mingrammer.com/docs/nodes/aws) · [Graphviz](https://graphviz.org/download/) · [jgraph/drawio-mcp](https://github.com/jgraph/drawio-mcp) · [draw.io AWS](https://www.drawio.com/docs/diagram-types/aws-diagrams/) · [drawio-desktop releases](https://github.com/jgraph/drawio-desktop/releases) · [Mermaid architecture](https://mermaid.js.org/syntax/architecture.html) · [Mermaid releases](https://github.com/mermaid-js/mermaid/releases) · [Mermaid issue #6109](https://github.com/mermaid-js/mermaid/issues/6109) · [LikeC4](https://likec4.dev/dsl/styling/#icons) · [C4 diagrams](https://c4model.com/diagrams) · [C4 deployment](https://c4model.com/diagrams/deployment)
- SaaS: [Cloudcraft pricing](https://www.cloudcraft.co/pricing) · [Hava pricing](https://www.hava.io/pricing) · [Lucid Cloud Accelerator](https://help.lucid.co/hc/en-us/articles/4404376738196) · [Holori (G2)](https://www.g2.com/products/holori/pricing) · [Cloudockit](https://www.cloudockit.com/)
- Open source: [cloudmapper](https://github.com/duo-labs/cloudmapper) · [inframap](https://github.com/cycloidio/inframap) · [former2](https://github.com/iann0036/former2) · [Steampipe](https://github.com/turbot/steampipe) · [Cartography](https://github.com/cartography-cncf/cartography) · [cdk-dia](https://github.com/pistazie/cdk-dia) · [terraform graph](https://developer.hashicorp.com/terraform/cli/commands/graph)
- Artículos: [Classmethod sobre la skill de diagramas](https://dev.classmethod.jp/articles/claude-code-awslabs-aws-architecture-diagram/) · [AWS Builder Center, diseño de diagramas](https://builder.aws.com/content/3DttzYU07FWj09CqNczGbfSnYF4/how-to-design-better-aws-architecture-diagrams)
