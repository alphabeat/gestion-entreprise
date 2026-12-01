#!/usr/bin/env python3
"""Garde-fou pre_tool du harnais gestion-entreprise (Vibe et Claude Code).

Lit le payload JSON du hook sur stdin et décide :
- refus (bloquant) des actions irréversibles pures sur les serveurs métier
  (virements, paiements, suppressions) ;
- rappel de validation humaine pour les envois via un connecteur métier
  (factures). Vibe : allow + system_message. Claude Code : "ask", l'utilisateur
  confirme lui-même l'appel ;
- envoi d'email : Claude Code demande confirmation ("ask") ; Vibe refuse,
  car un allow laisse partir l'email sans validation en auto-approbation.
  L'utilisateur envoie lui-même le brouillon depuis sa messagerie ;
- HubSpot : lecture libre ; manage_crm_objects (création ou modification de
  fiches, réversible) soumis à validation ; tout autre manage_* refusé
  (publication, email marketing, structure du CRM).

Noms d'outils reconnus (tool_name du payload) :
- Vibe (serveur du plugin ou de l'utilisateur) : mcp_qonto.list_transactions
  (observé sous Vibe 3.1.1 ; le préfixe plugin_gestionEntreprise_ reste
  accepté par prudence)
- Claude Code : mcp__plugin_gestion-entreprise_qonto__list_transactions

Un stdout vide = pass through (comportement par défaut).
"""
import json
import re
import sys

SERVEURS_METIER = re.compile(
    r"^(mcp_|plugin_gestionEntreprise_|mcp__plugin_gestion-entreprise_)"
    r"(qonto|pennylane|payfit)(\.|__|_)",
    re.IGNORECASE,
)
IRREVERSIBLE = re.compile(
    r"(transfer|payment|payout|bulk|beneficiary|delete|remove|void|trash|revoke|archive)",
    re.IGNORECASE,
)
# HubSpot : serveur ajouté par l'utilisateur (Vibe mcp_hubspot, Claude Code
# mcp__hubspot__), futur connecteur géré Vibe, connecteur du compte Claude.
HUBSPOT = re.compile(
    r"^(mcp_hubspot[._]|connector_[^.]*hubspot[^.]*\.|mcp__hubspot__|"
    r"mcp__claude_ai_hubspot__|mcp__plugin_gestion-entreprise_hubspot__)",
    re.IGNORECASE,
)
HUBSPOT_FICHES = "manage_crm_objects"
ENVOI = re.compile(r"(send|issue|publish|envoi)", re.IGNORECASE)
EMAIL = re.compile(r"(gmail|google|outlook|mail)", re.IGNORECASE)
# Verbes de lecture : un tool qui commence par l'un d'eux n'est jamais bloqué,
# même s'il contient "transfer", "payment" ou "archive" (ex. list_transfers).
LECTURE = re.compile(
    r"^(list|get|search|retrieve|read|fetch|find|show|describe|count)(_|-|$)",
    re.IGNORECASE,
)


def action(tool):
    """Nom de l'outil sans le serveur : ...qonto.list_transfers -> list_transfers."""
    if "." in tool:
        return tool.split(".", 1)[1]
    if "__" in tool:
        return tool.rsplit("__", 1)[1]
    return tool


def repondre(claude, decision, message):
    """Écrit la réponse au format attendu par l'hôte."""
    if claude:
        out = {"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            # Claude Code : "ask" fait confirmer l'appel par l'utilisateur.
            "permissionDecision": "deny" if decision == "deny" else "ask",
            "permissionDecisionReason": message,
        }}
    elif decision == "deny":
        out = {"decision": "deny", "reason": message}
    else:
        out = {"decision": "allow", "system_message": message}
    print(json.dumps(out, ensure_ascii=False))


def main():
    try:
        payload = json.load(sys.stdin)
        tool = payload.get("tool_name") or ""
    except Exception:
        # Payload illisible : échec explicite, le hook strict bloque (fail closed).
        print("guard.py : payload JSON illisible", file=sys.stderr)
        sys.exit(1)

    claude = payload.get("hook_event_name") == "PreToolUse"
    nom = action(tool)
    metier = bool(SERVEURS_METIER.match(tool))

    if HUBSPOT.match(tool) and nom.lower().startswith("manage_"):
        if nom.lower() == HUBSPOT_FICHES:
            repondre(claude, "allow",
                     "Création ou modification de fiches HubSpot : vérifier les doublons "
                     "et valider chaque fiche avant écriture.")
        else:
            repondre(claude, "deny",
                     "Action HubSpot hors du périmètre du harnais (publication, email "
                     "marketing, structure du CRM). À faire dans HubSpot directement.")
        return

    if metier and not LECTURE.match(nom) and IRREVERSIBLE.search(nom):
        repondre(claude, "deny",
                 "Action irréversible interdite via le harnais (virement, paiement, "
                 "suppression, révocation). À réaliser manuellement dans l'application "
                 "officielle avec validation forte.")
        return

    if metier and ENVOI.search(nom):
        repondre(claude, "allow",
                 "Envoi détecté via un connecteur métier : valider le contenu "
                 "et le destinataire avant envoi (brouillon ou approbation explicite).")
        return

    if not metier and EMAIL.search(tool) and ENVOI.search(nom):
        if claude:
            repondre(claude, "allow",
                     "Envoi d'email : valider destinataire et contenu avant tout envoi.")
        else:
            repondre(claude, "deny",
                     "Envoi d'email interdit via le harnais : laisser le message en "
                     "brouillon, l'utilisateur le relit et l'envoie lui-même depuis "
                     "sa messagerie.")
        return

    # pass through


if __name__ == "__main__":
    main()
