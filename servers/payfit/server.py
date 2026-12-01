#!/usr/bin/env python3
"""Wrapper MCP stdio en lecture seule pour l'API partenaire PayFit.

PayFit n'expose pas de MCP officiel : ce serveur est la preuve du pattern
"wrapper stdio maison" applicable à toute API sans MCP (Lucca, Cegid...).

Auth : clé API privée PayFit (PAYFIT_API_KEY, créée dans PayFit > Intégrations >
API) ou jeton OAuth2 partenaire (PAYFIT_ACCESS_TOKEN), envoyé en Bearer. Lus dans
l'environnement, dans $PLUGIN_DATA/payfit.env ou dans
~/.config/gestion-entreprise/payfit.env (voir charger_config).
L'identifiant d'entreprise est lu par introspection du jeton
(POST https://oauth.payfit.com/introspect), ou forcé via PAYFIT_COMPANY_ID.
Référence : https://developers.payfit.io

Scopes utiles (lecture) : collaborators:read, contracts:read, time:read.
Ne pas accorder les scopes bank-info, social-security, legal-identity ni
personal : ces données ne servent pas à préparer la paie. Par sécurité, le
serveur retire de toute façon ces champs des réponses.

Protocole : JSON-RPC 2.0, un message par ligne sur stdin/stdout (MCP stdio).
"""
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

def dossier_config():
    """Dossier persistant, commun à Vibe et Claude Code (XDG)."""
    base = os.environ.get("XDG_CONFIG_HOME") or os.path.join(os.path.expanduser("~"), ".config")
    return os.path.join(base, "gestion-entreprise")


def lire_env(chemin):
    """Lit un fichier CLE=valeur (lignes vides et # ignorées)."""
    valeurs = {}
    if os.path.isfile(chemin):
        with open(chemin, encoding="utf-8") as f:
            for ligne in f:
                ligne = ligne.strip()
                if ligne and not ligne.startswith("#") and "=" in ligne:
                    cle, valeur = ligne.split("=", 1)
                    valeurs[cle.strip()] = valeur.strip().strip('"').strip("'")
    return valeurs


def charger_config():
    """Variables PAYFIT_*, par priorité décroissante : environnement, puis
    $PLUGIN_DATA/payfit.env, puis ~/.config/gestion-entreprise/payfit.env.

    Vibe ne transmet pas l'environnement du shell aux serveurs stdio, et son
    PLUGIN_DATA est recréé à chaque session : la clé se range donc dans le
    fichier persistant de ~/.config (hors dépôt).
    """
    config = lire_env(os.path.join(dossier_config(), "payfit.env"))
    dossier = os.environ.get("PLUGIN_DATA") or os.environ.get("CLAUDE_PLUGIN_DATA")
    if dossier:
        config.update(lire_env(os.path.join(dossier, "payfit.env")))
    config.update({k: v for k, v in os.environ.items() if k.startswith("PAYFIT_") and v})
    return config


CONFIG = charger_config()
API_BASE = CONFIG.get("PAYFIT_API_BASE", "https://partner-api.payfit.com").rstrip("/")
OAUTH_BASE = CONFIG.get("PAYFIT_OAUTH_BASE", "https://oauth.payfit.com").rstrip("/")
TOKEN = CONFIG.get("PAYFIT_ACCESS_TOKEN") or CONFIG.get("PAYFIT_API_KEY") or ""
COMPANY_ID = CONFIG.get("PAYFIT_COMPANY_ID", "")

MAX_PAGES = 20  # 20 pages x 50 éléments : largement assez pour une PME
MOIS = re.compile(r"^2\d{3}(0[1-9]|1[0-2])$")  # format YYYYMM attendu par PayFit
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# Données personnelles inutiles à la préparation de paie : jamais renvoyées.
CHAMPS_SENSIBLES = {
    "iban", "bic", "socialSecurityNumber", "temporaryTechnicalNumber",
    "nationalIdentificationNumber", "nationalIdentificationType", "birthDate",
    "birthName", "nationality", "countryOfBirth", "addresses", "phoneNumbers",
}

MOIS_SCHEMA = {"type": "string", "description": "Mois au format YYYYMM, ex. 202611."}
TOOLS = [
    {
        "name": "get_company_info",
        "description": "Informations de l'entreprise connectée (nom, SIREN, nombre de contrats actifs).",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "list_collaborators",
        "description": "Liste les salariés ayant un contrat (nom, matricule, équipe, contrats). "
                       "Les données bancaires et d'identité sont retirées.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "list_contracts",
        "description": "Liste les contrats (poste, dates, statut ACTIVE/ARCHIVED/PENDING).",
        "inputSchema": {"type": "object", "properties": {
            "include_in_progress": {"type": "boolean", "description": "Inclure les contrats en cours de création."},
        }},
    },
    {
        "name": "list_absences",
        "description": "Absences (congés payés, RTT, maladie, sans solde...) chevauchant une période.",
        "inputSchema": {"type": "object", "properties": {
            "begin_date": {"type": "string", "description": "Début de période, YYYY-MM-DD."},
            "end_date": {"type": "string", "description": "Fin de période, YYYY-MM-DD."},
            "status": {"type": "string", "description": "approved (défaut), pending_approval, declined, cancelled, pending_cancellation, ou all."},
        }, "required": ["begin_date", "end_date"]},
    },
    {
        "name": "get_worked_time",
        "description": "Temps travaillé effectif et payé par contrat pour un mois (France uniquement).",
        "inputSchema": {"type": "object", "properties": {"month": MOIS_SCHEMA}, "required": ["month"]},
    },
    {
        "name": "get_payroll_status",
        "description": "Indique si la paie d'un mois est clôturée (completed) ou non.",
        "inputSchema": {"type": "object", "properties": {"month": MOIS_SCHEMA}, "required": ["month"]},
    },
]


def requete(url, data=None):
    if not TOKEN:
        ou = os.path.join(dossier_config(), "payfit.env")
        raise RuntimeError(
            "PAYFIT_API_KEY ou PAYFIT_ACCESS_TOKEN manquant : créer une clé API privée dans "
            f"PayFit (Intégrations > API) et l'enregistrer dans {ou} (ligne PAYFIT_API_KEY=..., "
            "fichier lisible par vous seul : chmod 600), ou dans la variable d'environnement PAYFIT_API_KEY."
        )
    headers = {"Authorization": f"Bearer {TOKEN}", "Accept": "application/json"}
    body = None
    if data is not None:
        headers["Content-Type"] = "application/json"
        body = json.dumps(data).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers=headers,
                                 method="POST" if data is not None else "GET")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:300]
        raise RuntimeError(f"PayFit HTTP {exc.code} : {detail}") from None


def company_id():
    global COMPANY_ID
    if not COMPANY_ID:
        info = requete(OAUTH_BASE + "/introspect", {"token": TOKEN})
        if not info.get("active") or not info.get("company_id"):
            raise RuntimeError("Jeton PayFit inactif ou sans company_id (introspection).")
        COMPANY_ID = info["company_id"]
    return COMPANY_ID


def get(path, params=None):
    query = urllib.parse.urlencode({k: v for k, v in (params or {}).items() if v is not None})
    return requete(f"{API_BASE}/companies/{company_id()}{path}" + (f"?{query}" if query else ""))


def get_pagine(path, cle, params=None):
    """Suit meta.nextPageToken jusqu'à la dernière page (50 éléments par page)."""
    params = dict(params or {}, maxResults="50")
    items = []
    for _ in range(MAX_PAGES):
        page = get(path, params)
        items.extend(page.get(cle) or [])
        token = (page.get("meta") or {}).get("nextPageToken")
        if not token:
            return {cle: items, "count": len(items)}
        params["nextPageToken"] = token
    return {cle: items, "count": len(items), "tronque": True}


def verifier(valeur, motif, nom):
    if not isinstance(valeur, str) or not motif.match(valeur):
        raise ValueError(f"Paramètre {nom} invalide : {valeur!r}")
    return valeur


def call_tool(name, args):
    if name == "get_company_info":
        return get("")
    if name == "list_collaborators":
        data = get_pagine("/collaborators", "collaborators")
        data["collaborators"] = [
            {k: v for k, v in c.items() if k not in CHAMPS_SENSIBLES}
            for c in data["collaborators"]
        ]
        return data
    if name == "list_contracts":
        inclure = "true" if args.get("include_in_progress") else None
        return get_pagine("/contracts", "contracts", {"includeInProgressContracts": inclure})
    if name == "list_absences":
        return get_pagine("/absences", "absences", {
            "beginDate": verifier(args.get("begin_date"), DATE, "begin_date"),
            "endDate": verifier(args.get("end_date"), DATE, "end_date"),
            "status": args.get("status"),
        })
    if name == "get_worked_time":
        mois = verifier(args.get("month"), MOIS, "month")
        return get_pagine("/contracts/time", "contracts", {"date": mois})
    if name == "get_payroll_status":
        return get("/payroll-status", {"date": verifier(args.get("month"), MOIS, "month")})
    raise ValueError(f"Tool inconnu : {name}")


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
                    "serverInfo": {"name": "payfit-wrapper", "version": "0.2.0"},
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
                    "result": {"content": [{"type": "text", "text": f"Erreur : {exc}"}], "isError": True},
                })
        else:
            if rid is not None:
                send({"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": "Method not found"}})


if __name__ == "__main__":
    main()
