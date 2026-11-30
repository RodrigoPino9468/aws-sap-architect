"""Pruebas del guardia de solo lectura (hooks/readonly_guard.py y hooks/guard.sh).

Ejecutar desde la raíz del repo:  python -m unittest discover -s tests -v
"""

import importlib.util
import json
import pathlib
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
HOOKS = ROOT / "plugins" / "aws-sap-architect" / "hooks"

_spec = importlib.util.spec_from_file_location("readonly_guard", HOOKS / "readonly_guard.py")
guard = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(guard)

AGENT = "aws-sap-architect"
CALL_AWS = "mcp__proyecto-aws__call_aws"
RUN_SCRIPT = "mcp__aws-mcp__aws___run_script"


def event(tool_name, tool_input, agent_type=AGENT):
    data = {"hook_event_name": "PreToolUse", "tool_name": tool_name, "tool_input": tool_input}
    if agent_type is not None:
        data["agent_type"] = agent_type
    return data


class AgentScopeTests(unittest.TestCase):
    def test_main_conversation_is_not_guarded(self):
        self.assertIsNone(guard.evaluate(event(CALL_AWS, {"cli_command": "aws ec2 create-vpc"}, None)))

    def test_other_agent_is_not_guarded(self):
        self.assertIsNone(guard.evaluate(event(CALL_AWS, {"cli_command": "aws ec2 create-vpc"}, "general-purpose")))

    def test_plugin_prefixed_agent_is_guarded(self):
        reason = guard.evaluate(event(CALL_AWS, {"cli_command": "aws ec2 create-vpc"}, "aws-sap-architect:aws-sap-architect"))
        self.assertIsNotNone(reason)

    def test_reviewer_is_guarded(self):
        self.assertIsNotNone(guard.evaluate(event(CALL_AWS, {"cli_command": "aws ec2 create-vpc"}, "aws-sap-reviewer")))

    def test_non_mcp_tools_pass(self):
        self.assertIsNone(guard.evaluate(event("Read", {"file_path": "x"})))

    def test_shell_tools_denied_for_agent(self):
        self.assertIsNotNone(guard.evaluate(event("Bash", {"command": "aws ec2 describe-vpcs"})))
        self.assertIsNotNone(guard.evaluate(event("PowerShell", {"command": "aws ec2 describe-vpcs"})))


class McpToolTests(unittest.TestCase):
    def test_doc_tools_allowed(self):
        for tool in (
            "mcp__plugin_aws-sap-architect_aws-knowledge__aws___search_documentation",
            "mcp__plugin_aws-sap-architect_aws-knowledge__aws___read_documentation",
            "mcp__plugin_aws-sap-architect_aws-knowledge__aws___get_regional_availability",
            "mcp__proyecto-aws__suggest_aws_commands",
        ):
            self.assertIsNone(guard.evaluate(event(tool, {})), tool)

    def test_presigned_url_denied(self):
        self.assertIsNotNone(guard.evaluate(event("mcp__aws-mcp__aws___get_presigned_url", {"bucket": "b"})))

    def test_unknown_mcp_tool_denied(self):
        self.assertIsNotNone(guard.evaluate(event("mcp__bitbucket__crear_pr", {"titulo": "x"})))
        self.assertIsNotNone(guard.evaluate(event("mcp__firebase__firebase_deploy", {})))


class CliTests(unittest.TestCase):
    def assertAllowed(self, command):
        self.assertIsNone(guard.evaluate(event(CALL_AWS, {"cli_command": command})), command)

    def assertDenied(self, command):
        self.assertIsNotNone(guard.evaluate(event(CALL_AWS, {"cli_command": command})), command)

    def test_read_operations_allowed(self):
        for cmd in (
            "aws sts get-caller-identity",
            "aws ec2 describe-vpcs --region us-east-1",
            "aws ec2 describe-instances --region *",
            "aws --region us-east-1 ec2 describe-subnets",
            "aws --region=us-east-1 --output json ec2 describe-route-tables",
            "aws ec2 --region us-east-1 describe-nat-gateways",
            "aws lambda list-functions",
            "aws lambda get-function-configuration --function-name f",
            "aws s3 ls",
            "aws s3api list-buckets",
            "aws s3api get-bucket-policy --bucket b",
            "aws iam simulate-principal-policy --policy-source-arn arn:aws:iam::111111111111:role/r --action-names s3:GetObject",
            "aws cloudformation get-template --stack-name s",
            "aws configservice select-aggregate-resource-config --expression x --configuration-aggregator-name a",
            "aws resource-explorer-2 search --query-string x",
            "aws ec2 describe-instances --query \"Reservations[].Instances[?State.Name=='running'] | [0]\"",
        ):
            self.assertAllowed(cmd)

    def test_write_operations_denied(self):
        for cmd in (
            "aws ec2 create-vpc --cidr-block 10.0.0.0/16",
            "aws ec2 delete-vpc --vpc-id vpc-1",
            "aws ec2 terminate-instances --instance-ids i-1",
            "aws s3api put-bucket-policy --bucket b --policy x",
            "aws iam attach-role-policy --role-name r --policy-arn a",
            "aws cloudformation deploy --template-file t --stack-name s",
            "aws lambda invoke --function-name f out.json",
            "aws sqs receive-message --queue-url q",
            "aws ec2 create-tags --resources i-1 --tags Key=a,Value=b --dry-run",
            "aws s3 cp s3://b/k .",
            "aws s3 rm s3://b/k",
            "aws s3 sync . s3://b",
            "aws s3 presign s3://b/k",
            "aws configure get aws_secret_access_key",
            "aws configure list",
            "aws ec2 wait instance-running",
        ):
            self.assertDenied(cmd)

    def test_sensitive_reads_denied(self):
        for cmd in (
            "aws s3api get-object --bucket b --key k out",
            "aws secretsmanager get-secret-value --secret-id s",
            "aws ssm get-parameter --name p",
            "aws ssm get-parameters-by-path --path /",
            "aws ssm describe-parameters --with-decryption",
            "aws dynamodb get-item --table-name t --key k",
            "aws dynamodb scan --table-name t",
            "aws logs get-log-events --log-group-name g --log-stream-name s",
            "aws logs filter-log-events --log-group-name g",
            "aws lambda get-function --function-name f",
            "aws ec2 get-password-data --instance-id i-1",
            "aws ecr get-login-password",
            "aws sts get-session-token",
            "aws apigateway get-api-keys --include-values",
            "aws s3 ls s3://bucket",
            "aws s3 ls bucket/prefix/ --recursive",
            "aws s3api list-objects-v2 --bucket b",
            "aws s3api list-object-versions --bucket b",
            "aws ec2 describe-instance-attribute --instance-id i-1 --attribute userData",
            "aws ec2 describe-launch-template-versions --launch-template-id lt-1",
            "aws codebuild batch-get-projects --names p",
            "aws cloudtrail lookup-events",
        ):
            self.assertDenied(cmd)

    def test_inventory_sources_allowed(self):
        for cmd in (
            "aws s3 ls --region us-east-1",
            "aws ec2 describe-instance-attribute --instance-id i-1 --attribute instanceType",
            "aws ec2 describe-launch-templates",
            "aws configservice select-aggregate-resource-config --configuration-aggregator-name org "
            "--expression \"SELECT resourceId, resourceType WHERE relationships.resourceId = 'vpc-1'\"",
            "aws configservice select-resource-config --expression \"SELECT resourceId WHERE resourceType = 'AWS::EC2::VPC'\"",
            "aws resource-explorer-2 search --query-string 'service:ec2' --view-arn arn:aws:resource-explorer-2:us-east-1:111111111111:view/v/1",
            "aws resource-explorer-2 list-resources --view-arn arn:aws:resource-explorer-2:us-east-1:111111111111:view/v/1",
        ):
            self.assertAllowed(cmd)

    def test_malformed_or_tricky_commands_denied(self):
        for cmd in (
            "",
            "ls -la",
            "aws",
            "aws ec2",
            "aws --endpoint-url http://x ec2 describe-vpcs",
            "aws ec2 describe-vpcs ; aws ec2 delete-vpc --vpc-id v",
            "aws ec2 describe-vpcs && aws ec2 delete-vpc --vpc-id v",
            "aws ec2 describe-vpcs | aws ec2 delete-vpc",
            "aws ec2 'describe-vpcs",
            "aws EC2 DescribeVpcs",
        ):
            self.assertDenied(cmd)

    def test_batch_with_one_write_denied(self):
        reason = guard.evaluate(event(CALL_AWS, {"cli_command": ["aws ec2 describe-vpcs", "aws ec2 delete-vpc --vpc-id v"]}))
        self.assertIsNotNone(reason)
        self.assertIn("delete-vpc", reason)

    def test_batch_all_reads_allowed(self):
        self.assertIsNone(guard.evaluate(event(CALL_AWS, {"cli_command": ["aws ec2 describe-vpcs", "aws ec2 describe-subnets"]})))

    def test_missing_command_denied(self):
        self.assertIsNotNone(guard.evaluate(event(CALL_AWS, {})))
        self.assertIsNotNone(guard.evaluate(event(CALL_AWS, {"cli_command": 42})))


class ScriptTests(unittest.TestCase):
    def assertAllowed(self, script):
        self.assertIsNone(guard.evaluate(event(RUN_SCRIPT, {"script": script})), script)

    def assertDenied(self, script):
        self.assertIsNotNone(guard.evaluate(event(RUN_SCRIPT, {"script": script})), script)

    def test_read_scripts_allowed(self):
        self.assertAllowed(
            "import boto3\n"
            "ec2 = boto3.client('ec2', region_name='us-east-1')\n"
            "vpcs = ec2.describe_vpcs()['Vpcs']\n"
            "print(len(vpcs))\n"
        )
        self.assertAllowed(
            "import boto3, json\n"
            "from concurrent.futures import ThreadPoolExecutor, as_completed\n"
            "regions = ['us-east-1', 'us-west-2']\n"
            "def fns(r):\n"
            "    c = boto3.client('lambda', region_name=r)\n"
            "    out = []\n"
            "    for page in c.get_paginator('list_functions').paginate():\n"
            "        out.extend(f['FunctionName'] for f in page['Functions'])\n"
            "    return r, out\n"
            "with ThreadPoolExecutor(max_workers=4) as ex:\n"
            "    futures = [ex.submit(fns, r) for r in regions]\n"
            "    for fut in as_completed(futures):\n"
            "        print(json.dumps(fut.result()))\n"
        )
        self.assertAllowed("import boto3\nsts = boto3.client('sts')\nprint(sts.get_caller_identity()['Account'])\n")
        self.assertAllowed(
            "import boto3\n"
            "s = boto3.Session()\n"
            "cfg = s.client('config')\n"
            "r = cfg.select_aggregate_resource_config(Expression='SELECT resourceId', ConfigurationAggregatorName='org')\n"
            "rex = s.client('resource-explorer-2')\n"
            "print(rex.search(QueryString='service:ec2'))\n"
        )

    def test_write_scripts_denied(self):
        for script in (
            "import boto3\nboto3.client('ec2').create_vpc(CidrBlock='10.0.0.0/16')\n",
            "import boto3\nclients = {'a': boto3.client('ec2')}\nclients['a'].delete_vpc(VpcId='v')\n",
            "import boto3\nfrom concurrent.futures import ThreadPoolExecutor\nc = boto3.client('s3')\n"
            "with ThreadPoolExecutor() as ex:\n    ex.submit(c.delete_bucket, Bucket='b')\n",
            "import boto3\nboto3.resource('s3').Bucket('b').delete()\n",
            "import boto3\nc = boto3.client('ec2')\ngetattr(c, 'create_vpc')(CidrBlock='x')\n",
            "import boto3\nc = boto3.client('ec2')\nc._make_api_call('CreateVpc', {})\n",
            "import boto3\nc = boto3.client('lambda')\nc.get_paginator(name)\n",
            "import boto3\nc = boto3.client('ec2')\nc.get_waiter('instance_running').wait()\n",
            "import boto3\nc = boto3.client('s3')\nc.generate_presigned_url('get_object', Params={})\n",
            "import boto3\nc = boto3.client('dynamodb')\nc.scan(TableName='t')\n",
            "import boto3\nc = boto3.client('dynamodb')\nc.query(TableName='t')\n",
            "import boto3\nc = boto3.client('kms')\nc.decrypt(CiphertextBlob=b'x')\n",
            "import boto3\nc = boto3.client('bedrock-runtime')\nc.converse(modelId='m', messages=[])\n",
            "import boto3\nc = boto3.client('sqs')\nc.receive_message(QueueUrl='q')\n",
        ):
            self.assertDenied(script)

    def test_sensitive_reads_denied(self):
        for script in (
            "import boto3\nboto3.client('s3').get_object(Bucket='b', Key='k')\n",
            "import boto3\nboto3.client('secretsmanager').get_secret_value(SecretId='s')\n",
            "import boto3\nboto3.client('ssm').get_parameter(Name='p', WithDecryption=True)\n",
            "import boto3\nboto3.client('dynamodb').get_item(TableName='t', Key={})\n",
            "import boto3\nboto3.client('lambda').get_function(FunctionName='f')\n",
            "import boto3\nboto3.client('s3').list_objects_v2(Bucket='b')\n",
            "import boto3\nboto3.client('ec2').describe_instance_attribute(InstanceId='i', Attribute='userData')\n",
            "import boto3\nboto3.client('codebuild').batch_get_projects(names=['p'])\n",
            "import boto3\nboto3.client('cloudtrail').lookup_events()\n",
        ):
            self.assertDenied(script)

    def test_dangerous_python_denied(self):
        for script in (
            "import os\nos.system('aws ec2 delete-vpc')\n",
            "import subprocess\nsubprocess.run(['aws'])\n",
            "exec('print(1)')\n",
            "eval('1+1')\n",
            "open('x', 'w').write('y')\n",
            "__import__('os')\n",
            "import boto3\nprint(boto3.__dict__)\n",
            "from os import path\nprint(path)\n",
            "import boto3\nimport boto3 as b\nx = b.client('ec2')\nx.modify_instance_attribute(InstanceId='i')\n",
            "import boto3\ndef f(:\n  pass\n",
        ):
            self.assertDenied(script)

    def test_missing_script_denied(self):
        self.assertIsNotNone(guard.evaluate(event(RUN_SCRIPT, {})))
        self.assertIsNotNone(guard.evaluate(event(RUN_SCRIPT, {"script": "texto sin codigo"})))


@unittest.skipIf(shutil.which("bash") is None, "bash no disponible")
class WrapperTests(unittest.TestCase):
    """Prueba guard.sh de punta a punta, como lo ejecuta Claude Code."""

    def run_wrapper(self, payload):
        # Ruta completa: en Windows, CreateProcess con "bash" a secas encuentra
        # primero el bash.exe de WSL en System32 y no el de Git.
        proc = subprocess.run(
            [shutil.which("bash"), str(HOOKS / "guard.sh")],
            input=json.dumps(payload),
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=60,
        )
        return proc.returncode, proc.stdout

    def test_non_agent_call_is_silent(self):
        code, out = self.run_wrapper(event(CALL_AWS, {"cli_command": "aws ec2 create-vpc"}, None))
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "")

    def test_agent_write_is_denied(self):
        code, out = self.run_wrapper(event(CALL_AWS, {"cli_command": "aws ec2 create-vpc"}))
        self.assertEqual(code, 0)
        decision = json.loads(out)["hookSpecificOutput"]
        self.assertEqual(decision["permissionDecision"], "deny")
        self.assertIn("create-vpc", decision["permissionDecisionReason"])

    def test_agent_read_is_silent(self):
        code, out = self.run_wrapper(event(CALL_AWS, {"cli_command": "aws ec2 describe-vpcs"}))
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "")


if __name__ == "__main__":
    unittest.main()
