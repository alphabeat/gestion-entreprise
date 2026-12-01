"""Table de cas du garde-fou scripts/guard.py (Vibe et Claude Code).

Lancement : python3 -m unittest discover -s tests
"""
import json
import pathlib
import subprocess
import sys
import unittest

GUARD = pathlib.Path(__file__).resolve().parent.parent / "scripts" / "guard.py"


def lancer(payload):
    """Exécute guard.py avec un payload (dict ou texte brut)."""
    entree = payload if isinstance(payload, str) else json.dumps(payload)
    res = subprocess.run([sys.executable, str(GUARD)], input=entree,
                         capture_output=True, text=True, timeout=10)
    return res.returncode, res.stdout.strip()


def decision(tool, hote):
    """Décision normalisée : pass, deny, allow (Vibe) ou ask (Claude)."""
    evenement = "PreToolUse" if hote == "claude" else "pre_tool"
    code, sortie = lancer({"tool_name": tool, "hook_event_name": evenement})
    assert code == 0, f"guard.py a échoué sur {tool}"
    if not sortie:
        return "pass"
    out = json.loads(sortie)
    if hote == "claude":
        return out["hookSpecificOutput"]["permissionDecision"]
    return out["decision"]


# (outil, hôte, décision attendue)
CAS = [
    # Lecture sur les serveurs métier : toujours laissée passer
    ("mcp_qonto.list_transfers", "vibe", "pass"),
    ("mcp_qonto.get_transfer", "vibe", "pass"),
    ("mcp_pennylane.list_customer_invoices", "vibe", "pass"),
    ("mcp_payfit.get_payroll_status", "vibe", "pass"),
    ("mcp_qonto.search_transactions", "vibe", "pass"),
    ("mcp__plugin_gestion-entreprise_qonto__list_transfers", "claude", "pass"),
    ("mcp__plugin_gestion-entreprise_payfit__list_absences", "claude", "pass"),
    ("plugin_gestionEntreprise_qonto_list_transactions", "vibe", "pass"),
    # Irréversible sur les serveurs métier : refusé dans les deux hôtes
    ("mcp_qonto.create_transfer", "vibe", "deny"),
    ("mcp_qonto.create_bulk_transfer", "vibe", "deny"),
    ("mcp_qonto.add_beneficiary", "vibe", "deny"),
    ("mcp_pennylane.delete_invoice", "vibe", "deny"),
    ("mcp_qonto.revoke_card", "vibe", "deny"),
    ("MCP_QONTO.CREATE_TRANSFER", "vibe", "deny"),
    ("plugin_gestionEntreprise_qonto_create_transfer", "vibe", "deny"),
    ("mcp__plugin_gestion-entreprise_qonto__create_transfer", "claude", "deny"),
    ("mcp__plugin_gestion-entreprise_pennylane__void_invoice", "claude", "deny"),
    # Envoi via un serveur métier : rappel (Vibe) ou confirmation (Claude)
    ("mcp_pennylane.send_invoice", "vibe", "allow"),
    ("mcp__plugin_gestion-entreprise_pennylane__send_invoice", "claude", "ask"),
    # Email : refus sous Vibe, confirmation sous Claude
    ("connector_gmail.send_email", "vibe", "deny"),
    ("connector_Gmail.send_draft", "vibe", "deny"),
    ("connector_gmail.create_draft", "vibe", "pass"),
    ("connector_gmail.search_threads", "vibe", "pass"),
    ("mcp__claude_ai_Gmail__send_message", "claude", "ask"),
    ("mcp__claude_ai_Gmail__create_draft", "claude", "pass"),
    # HubSpot : lecture libre, fiches CRM à valider, le reste refusé
    ("mcp_hubspot.search_crm_objects", "vibe", "pass"),
    ("mcp_hubspot.manage_crm_objects", "vibe", "allow"),
    ("mcp_hubspot.manage_campaigns", "vibe", "deny"),
    ("connector_HubSpot.manage_crm_objects", "vibe", "allow"),
    ("mcp__hubspot__manage_crm_objects", "claude", "ask"),
    ("mcp__claude_ai_HubSpot__manage_properties", "claude", "deny"),
    ("mcp__claude_ai_HubSpot__search_crm_objects", "claude", "pass"),
    # Hors périmètre du garde-fou : rien à dire
    ("read_file", "vibe", "pass"),
    ("Bash", "claude", "pass"),
    ("mcp_autre.create_transfer", "vibe", "pass"),
]


class TestGarde(unittest.TestCase):
    def test_table(self):
        for tool, hote, attendu in CAS:
            with self.subTest(tool=tool, hote=hote):
                self.assertEqual(decision(tool, hote), attendu)

    def test_format_vibe_refus(self):
        _, sortie = lancer({"tool_name": "mcp_qonto.create_transfer", "hook_event_name": "pre_tool"})
        out = json.loads(sortie)
        self.assertEqual(out["decision"], "deny")
        self.assertTrue(out["reason"])

    def test_format_vibe_rappel(self):
        _, sortie = lancer({"tool_name": "mcp_pennylane.send_invoice", "hook_event_name": "pre_tool"})
        out = json.loads(sortie)
        self.assertEqual(out["decision"], "allow")
        self.assertTrue(out["system_message"])

    def test_format_claude(self):
        _, sortie = lancer({"tool_name": "mcp__plugin_gestion-entreprise_qonto__create_transfer",
                            "hook_event_name": "PreToolUse"})
        out = json.loads(sortie)["hookSpecificOutput"]
        self.assertEqual(out["hookEventName"], "PreToolUse")
        self.assertTrue(out["permissionDecisionReason"])

    def test_payload_illisible_echoue(self):
        """Fail closed : un payload illisible fait échouer le script (hook strict)."""
        for entree in ["", "pas du json", "{"]:
            with self.subTest(entree=entree):
                code, sortie = lancer(entree)
                self.assertNotEqual(code, 0)
                self.assertEqual(sortie, "")

    def test_payload_sans_outil(self):
        code, sortie = lancer({"hook_event_name": "pre_tool"})
        self.assertEqual((code, sortie), (0, ""))


if __name__ == "__main__":
    unittest.main()
