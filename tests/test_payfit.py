"""Serveur MCP PayFit (servers/payfit/server.py) contre une API simulée.

Couvre : protocole MCP, démarrage sans identifiants, introspection,
pagination, filtrage des champs sensibles, validation des paramètres,
erreurs HTTP. Aucun appel réseau sortant : l'API tourne en local.
"""
import http.server
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.parse

SERVEUR = pathlib.Path(__file__).resolve().parent.parent / "servers" / "payfit" / "server.py"
JETON = "jeton-de-test"
SOCIETE = "societe-demo"


class FausseApi(http.server.BaseHTTPRequestHandler):
    """Imite partner-api.payfit.com et oauth.payfit.com."""

    appels = []

    def log_message(self, *args):
        pass

    def repondre(self, code, corps):
        data = json.dumps(corps).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def autorise(self):
        if self.headers.get("Authorization") != f"Bearer {JETON}":
            self.repondre(401, {"error": "unauthorized"})
            return False
        return True

    def do_POST(self):
        FausseApi.appels.append(("POST", self.path))
        if not self.autorise():
            return
        longueur = int(self.headers.get("Content-Length", 0))
        corps = json.loads(self.rfile.read(longueur) or b"{}")
        if self.path == "/introspect" and corps.get("token") == JETON:
            self.repondre(200, {"active": True, "company_id": SOCIETE})
        else:
            self.repondre(400, {"error": "bad request"})

    def do_GET(self):
        FausseApi.appels.append(("GET", self.path))
        if not self.autorise():
            return
        url = urllib.parse.urlparse(self.path)
        q = dict(urllib.parse.parse_qsl(url.query))
        base = f"/companies/{SOCIETE}"
        if url.path == base:
            self.repondre(200, {"id": SOCIETE, "name": "Démo SAS"})
        elif url.path == base + "/collaborators":
            page = q.get("nextPageToken")
            if page is None:
                self.repondre(200, {"collaborators": [{
                    "id": "c1", "firstName": "Alice", "lastName": "Martin",
                    "iban": "FR7600000000000000000000000", "bic": "XXXXFRPP",
                    "socialSecurityNumber": "1850599000000", "birthDate": "1985-05-01",
                    "addresses": [{"city": "Lyon"}], "phoneNumbers": ["0600000000"],
                    "nationality": "FR",
                }], "meta": {"nextPageToken": "p2"}})
            else:
                self.repondre(200, {"collaborators": [{"id": "c2", "firstName": "Bruno"}], "meta": {}})
        elif url.path == base + "/contracts":
            self.repondre(200, {"contracts": [{"id": "k1", "status": "ACTIVE",
                                               "inclus": q.get("includeInProgressContracts")}]})
        elif url.path == base + "/absences":
            self.repondre(200, {"absences": [{"id": "a1", "q": q}], "meta": {}})
        elif url.path == base + "/contracts/time":
            self.repondre(200, {"contracts": [{"id": "k1", "date": q.get("date")}]})
        elif url.path == base + "/payroll-status":
            if q.get("date") == "202601":
                self.repondre(500, {"error": "panne simulée"})
            else:
                self.repondre(200, {"status": "completed", "date": q.get("date")})
        else:
            self.repondre(404, {"error": "not found"})


class Session:
    """Lance le serveur MCP en sous-processus et échange en JSON-RPC."""

    def __init__(self, env):
        self.proc = subprocess.Popen([sys.executable, str(SERVEUR)], stdin=subprocess.PIPE,
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                     text=True, env=env)
        self.n = 0

    def requete(self, methode, params=None):
        self.n += 1
        msg = {"jsonrpc": "2.0", "id": self.n, "method": methode}
        if params is not None:
            msg["params"] = params
        self.proc.stdin.write(json.dumps(msg) + "\n")
        self.proc.stdin.flush()
        return json.loads(self.proc.stdout.readline())

    def outil(self, nom, args=None):
        res = self.requete("tools/call", {"name": nom, "arguments": args or {}})["result"]
        texte = res["content"][0]["text"]
        if res.get("isError"):
            return None, texte
        return json.loads(texte), None

    def fermer(self):
        self.proc.stdin.close()
        self.proc.wait(timeout=5)
        self.proc.stdout.close()
        self.proc.stderr.close()


def env_de_base(config_home):
    """Environnement isolé : pas de PAYFIT_* ni de fichier de config de l'utilisateur."""
    env = {k: v for k, v in os.environ.items()
           if not k.startswith("PAYFIT_") and k not in ("PLUGIN_DATA", "CLAUDE_PLUGIN_DATA")}
    env["XDG_CONFIG_HOME"] = config_home
    return env


class TestPayfit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), FausseApi)
        cls.base = f"http://127.0.0.1:{cls.httpd.server_address[1]}"
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()
        cls.tmp = tempfile.TemporaryDirectory()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()
        cls.tmp.cleanup()

    def setUp(self):
        FausseApi.appels = []
        env = env_de_base(self.tmp.name)
        env.update(PAYFIT_API_KEY=JETON, PAYFIT_API_BASE=self.base, PAYFIT_OAUTH_BASE=self.base)
        self.s = Session(env)

    def tearDown(self):
        self.s.fermer()

    def test_protocole(self):
        init = self.s.requete("initialize", {})["result"]
        self.assertIn("tools", init["capabilities"])
        self.assertEqual(self.s.requete("ping")["result"], {})
        noms = {t["name"] for t in self.s.requete("tools/list")["result"]["tools"]}
        self.assertEqual(noms, {"get_company_info", "list_collaborators", "list_contracts",
                                "list_absences", "get_worked_time", "get_payroll_status"})
        self.assertEqual(self.s.requete("methode/inconnue")["error"]["code"], -32601)

    def test_lecture_seule(self):
        """Aucun outil ne porte un verbe d'écriture."""
        for t in self.s.requete("tools/list")["result"]["tools"]:
            self.assertRegex(t["name"], r"^(get|list)_")

    def test_json_invalide(self):
        self.s.proc.stdin.write("pas du json\n")
        self.s.proc.stdin.flush()
        self.assertEqual(json.loads(self.s.proc.stdout.readline())["error"]["code"], -32700)

    def test_introspection_une_seule_fois(self):
        self.s.outil("get_company_info")
        self.s.outil("get_company_info")
        self.assertEqual([a for a in FausseApi.appels if a[0] == "POST"], [("POST", "/introspect")])

    def test_pagination_et_filtrage(self):
        data, err = self.s.outil("list_collaborators")
        self.assertIsNone(err)
        self.assertEqual(data["count"], 2)
        self.assertEqual([c["id"] for c in data["collaborators"]], ["c1", "c2"])
        texte = json.dumps(data)
        for champ in ("iban", "bic", "socialSecurityNumber", "birthDate", "addresses",
                      "phoneNumbers", "nationality", "FR760", "1850599"):
            self.assertNotIn(champ, texte)
        self.assertEqual(data["collaborators"][0]["firstName"], "Alice")

    def test_parametres(self):
        data, _ = self.s.outil("list_contracts", {"include_in_progress": True})
        self.assertEqual(data["contracts"][0]["inclus"], "true")
        data, _ = self.s.outil("list_absences", {"begin_date": "2026-11-01", "end_date": "2026-11-30"})
        self.assertEqual(data["absences"][0]["q"]["beginDate"], "2026-11-01")
        data, _ = self.s.outil("get_worked_time", {"month": "202611"})
        self.assertEqual(data["contracts"][0]["date"], "202611")

    def test_validation(self):
        for nom, args in [("get_worked_time", {"month": "2026-11"}),
                          ("get_worked_time", {"month": "202613"}),
                          ("get_payroll_status", {}),
                          ("list_absences", {"begin_date": "01/11/2026", "end_date": "2026-11-30"}),
                          ("list_absences", {"begin_date": "2026-11-01", "end_date": "../x"}),
                          ("outil_inconnu", {})]:
            with self.subTest(nom=nom, args=args):
                data, err = self.s.outil(nom, args)
                self.assertIsNone(data)
                self.assertTrue(err.startswith("Erreur"))
        self.assertFalse([a for a in FausseApi.appels if "time" in a[1] or "absences" in a[1]])

    def test_erreur_http(self):
        data, err = self.s.outil("get_payroll_status", {"month": "202601"})
        self.assertIsNone(data)
        self.assertIn("HTTP 500", err)
        data, err = self.s.outil("get_payroll_status", {"month": "202611"})
        self.assertEqual(data["status"], "completed")


class TestPayfitSansIdentifiants(unittest.TestCase):
    def test_demarre_et_explique(self):
        with tempfile.TemporaryDirectory() as tmp:
            s = Session(env_de_base(tmp))
            try:
                self.assertEqual(len(s.requete("tools/list")["result"]["tools"]), 6)
                data, err = s.outil("get_company_info")
                self.assertIsNone(data)
                self.assertIn("PAYFIT_API_KEY", err)
                self.assertIn(os.path.join(tmp, "gestion-entreprise", "payfit.env"), err)
            finally:
                s.fermer()

    def test_fichier_de_config_persistant(self):
        """La clé est lue dans ~/.config/gestion-entreprise/payfit.env."""
        with tempfile.TemporaryDirectory() as tmp:
            dossier = pathlib.Path(tmp, "gestion-entreprise")
            dossier.mkdir()
            (dossier / "payfit.env").write_text(
                "# commentaire\nPAYFIT_API_KEY='jeton-fichier'\nPAYFIT_API_BASE=http://127.0.0.1:9\n")
            s = Session(env_de_base(tmp))
            try:
                _, err = s.outil("get_company_info")
                self.assertNotIn("manquant", err)
            finally:
                s.fermer()


if __name__ == "__main__":
    unittest.main()
