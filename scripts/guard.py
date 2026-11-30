#!/usr/bin/env python3
"""Garde-fou pre_tool du harnais gestion-entreprise.

Lit le payload JSON du hook sur stdin et decide :
- deny (bloquant) les actions irreversibles pures sur les connecteurs metier
  (virements, paiements, suppressions) ;
- allow avec system_message de rappel pour les envois vers l'exterieur
  (factures, emails), qui doivent passer par une validation humaine.

Un stdout vide = pass through (comportement par defaut).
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


def repondre(obj):
    print(json.dumps(obj, ensure_ascii=False))


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return  # stdout vide : pass through

    tool = payload.get("tool_name") or ""

    if SERVEURS_METIER.match(tool) and IRREVERSIBLE.search(tool):
        repondre({
            "decision": "deny",
            "reason": "Action irreversible interdite via le harnais (virement, paiement, "
                      "suppression, révocation). A realiser manuellement dans l'application "
                      "officielle avec validation forte.",
        })
        return

    if SERVEURS_METIER.match(tool) and ENVOI.search(tool):
        repondre({
            "decision": "allow",
            "system_message": "Envoi detecte via un connecteur metier : valider le contenu "
                              "et le destinataire avant envoi (brouillon ou approbation explicite).",
        })
        return

    if re.search(r"gmail|google", tool, re.IGNORECASE) and ENVOI.search(tool):
        repondre({
            "decision": "allow",
            "system_message": "Envoi d'email : preparer un brouillon (gmail_create_draft) et "
                              "valider destinataire et contenu avant tout envoi.",
        })
        return

    # pass through


if __name__ == "__main__":
    main()
