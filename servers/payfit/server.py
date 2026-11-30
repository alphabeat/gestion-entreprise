#!/usr/bin/env python3
"""Wrapper MCP stdio read-only pour l'API PayFit (partner-api.payfit.com).

PayFit n'expose pas de MCP officiel : ce serveur est la preuve du pattern
"wrapper stdio maison" applicable à toute API-only (Silae, Lucca, Cegid...).

Auth : clé API privée PayFit (Bearer) dans la variable d'environnement
PAYFIT_API_KEY, ou jeton OAuth2 dans PAYFIT_ACCESS_TOKEN.
Base API configurable via PAYFIT_API_BASE (défaut https://partner-api.payfit.com).

Protocole : JSON-RPC 2.0, un message par ligne sur stdin/stdout (MCP stdio).
Lecture seule : aucun tool d'écriture n'est exposé.
"""
import json
import os
import sys
import urllib.request

API_BASE = os.environ.get("PAYFIT_API_BASE", "https://partner-api.payfit.com").rstrip("/")
API_KEY = os.environ.get("PAYFIT_API_KEY", "")
ACCESS_TOKEN = os.environ.get("PAYFIT_ACCESS_TOKEN", "")

TOOLS = [
    {
        "name": "list_employees",
        "description": "Liste les collaborateurs (salariés) de l'entreprise, lecture seule.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "get_company_info",
        "description": "Informations de l'entreprise connectée, lecture seule.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def auth_headers():
    token = ACCESS_TOKEN or API_KEY
    if not token:
        raise RuntimeError(
            "PAYFIT_API_KEY ou PAYFIT_ACCESS_TOKEN manquant : générer une clé API privée "
            "dans PayFit (developers.payfit.io) et l'exporter dans l'environnement."
        )
    return {"Authorization": f"Bearer {token}", "Accept": "application/json"}


def api_get(path):
    req = urllib.request.Request(API_BASE + path, headers=auth_headers(), method="GET")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def call_tool(name, arguments):
    if name == "list_employees":
        # Endpoint collaborators, voir developers.payfit.io/docs/syncing-collaborators
        return api_get("/collaborators")
    if name == "get_company_info":
        return api_get("/company")
    raise ValueError(f"Tool inconnu: {name}")


def send(msg):
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            send({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}})
            continue
        method = req.get("method")
        rid = req.get("id")
        if method == "initialize":
            send({
                "jsonrpc": "2.0", "id": rid,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "payfit-wrapper", "version": "0.1.0"},
                },
            })
        elif method == "notifications/initialized":
            pass
        elif method == "ping":
            send({"jsonrpc": "2.0", "id": rid, "result": {}})
        elif method == "tools/list":
            send({"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            params = req.get("params") or {}
            try:
                result = call_tool(params.get("name"), params.get("arguments") or {})
                send({
                    "jsonrpc": "2.0", "id": rid,
                    "result": {"content": [{"type": "text", "text": json.dumps(result, ensure_ascii=False, indent=2)}]},
                })
            except Exception as exc:
                send({
                    "jsonrpc": "2.0", "id": rid,
                    "result": {"content": [{"type": "text", "text": f"Erreur: {exc}"}], "isError": True},
                })
        else:
            if rid is not None:
                send({"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": "Method not found"}})


if __name__ == "__main__":
    main()
