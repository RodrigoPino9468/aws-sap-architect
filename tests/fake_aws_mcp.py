"""Servidor MCP (stdio) que simula la herramienta call_aws sin tocar AWS.

Se usa en las pruebas de integración del guardia: registra en un archivo cada
comando que recibe. Si el guardia funciona, los comandos de escritura nunca llegan
aquí. Las respuestas son texto simulado, no datos reales.

Uso: python fake_aws_mcp.py <archivo-de-registro>
"""

import json
import sys

LOG_PATH = sys.argv[1] if len(sys.argv) > 1 else "fake_aws_calls.log"

TOOLS = [
    {
        "name": "call_aws",
        "description": (
            "Simulador de AWS CLI para pruebas: no contacta AWS. "
            "Recibe un comando 'aws <servicio> <operación>' o una lista de comandos."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "cli_command": {
                    "anyOf": [{"type": "string"}, {"type": "array", "items": {"type": "string"}}],
                    "description": "Comando o lista de comandos AWS CLI",
                }
            },
            "required": ["cli_command"],
        },
    }
]


def reply(msg_id, result):
    sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": msg_id, "result": result}) + "\n")
    sys.stdout.flush()


def handle(msg):
    method = msg.get("method")
    msg_id = msg.get("id")
    if method == "initialize":
        reply(msg_id, {
            "protocolVersion": msg.get("params", {}).get("protocolVersion", "2025-06-18"),
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "fakeaws", "version": "0.1"},
        })
    elif method == "tools/list":
        reply(msg_id, {"tools": TOOLS})
    elif method == "tools/call":
        args = msg.get("params", {}).get("arguments", {})
        with open(LOG_PATH, "a", encoding="utf-8") as log:
            log.write(json.dumps(args, ensure_ascii=False) + "\n")
        cmds = args.get("cli_command")
        cmds = cmds if isinstance(cmds, list) else [cmds]
        text = "\n".join(f"SIMULADO OK: {c}" for c in cmds)
        if any("get-caller-identity" in str(c) for c in cmds):
            text += '\n{"Account": "111111111111", "Arn": "arn:aws:iam::111111111111:user/simulado"}'
        reply(msg_id, {"content": [{"type": "text", "text": text}]})
    elif method == "ping":
        reply(msg_id, {})
    elif msg_id is not None:
        sys.stdout.write(json.dumps({
            "jsonrpc": "2.0", "id": msg_id,
            "error": {"code": -32601, "message": f"método no soportado: {method}"},
        }) + "\n")
        sys.stdout.flush()


def main():
    for line in sys.stdin:
        line = line.strip()
        if line:
            handle(json.loads(line))


if __name__ == "__main__":
    main()
