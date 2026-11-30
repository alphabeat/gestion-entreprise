#!/usr/bin/env python3
"""Garde-fou pre_tool du harnais gestion-entreprise.

Lit le payload JSON du hook sur stdin et décide :
- deny (bloquant) les actions irréversibles pures sur les connecteurs métier
  (virements, paiements, suppressions) ;
- allow avec system_message de rappel pour les envois vers l'extérieur
  (factures, emails), qui doivent passer par une validation humaine.

Un stdout vide = pass through (comportement par défaut).
"""
import json
import re
import sys

SERVEURS_METIER = re.compile(r"^mcp_(qonto|pennylane|payfit|silae)\.", re.IGNORECASE)
IRREVERSIBLE = re.compile(
    r"(transfer|payment|payout|bulk|beneficiary|delete|remove|void|trash|revoke|archive)",
    re.IGNORECASE,
)
ENVOI = re.compile(r"(send|issue|publish|envoi)", re.IGNORECASE)
# Verbes de lecture : un tool qui commence par l'un d'eux n'est jamais bloqué,
# même s'il contient "transfer", "payment" ou "archive" (ex. list_transfers).
LECTURE = re.compile(r"^(list|get|search|retrieve|read|fetch|find|show|describe|count)(_|-|$)", re.IGNORECASE)


def action(tool):
    """Partie du nom après le serveur : mcp_qonto.list_transfers -> list_transfers."""
    return tool.split(".", 1)[1] if "." in tool else tool


def repondre(obj):
    print(json.dumps(obj, ensure_ascii=False))


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        # Payload illisible : échec explicite, le hook strict bloque (fail closed).
        print("guard.py : payload JSON illisible", file=sys.stderr)
        sys.exit(1)

    tool = payload.get("tool_name") or ""

    est_lecture = bool(LECTURE.match(action(tool)))

    if SERVEURS_METIER.match(tool) and not est_lecture and IRREVERSIBLE.search(action(tool)):
        repondre({
            "decision": "deny",
            "reason": "Action irréversible interdite via le harnais (virement, paiement, "
                      "suppression, révocation). À réaliser manuellement dans l'application "
                      "officielle avec validation forte.",
        })
        return

    if SERVEURS_METIER.match(tool) and ENVOI.search(tool):
        repondre({
            "decision": "allow",
            "system_message": "Envoi détecté via un connecteur métier : valider le contenu "
                              "et le destinataire avant envoi (brouillon ou approbation explicite).",
        })
        return

    if re.search(r"gmail|google", tool, re.IGNORECASE) and ENVOI.search(tool):
        repondre({
            "decision": "allow",
            "system_message": "Envoi d'email : préparer un brouillon (gmail_create_draft) et "
                              "valider destinataire et contenu avant tout envoi.",
        })
        return

    # pass through


if __name__ == "__main__":
    main()
