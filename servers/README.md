# servers/ : serveurs MCP locaux pour les logiciels sans MCP officiel

Quand un logiciel français n'expose pas de MCP public (PayFit, Silae, Lucca, Cegid, Sage, EBP), on écrit un petit serveur MCP stdio en Python sans dépendance, déclaré dans `mcp.json` (Vibe) et `.mcp.json` (Claude Code), qui appelle l'API officielle en lecture seule.

Règles :

- Lecture seule : aucun outil d'écriture, aucun envoi, aucun paiement.
- Identifiants hors du dépôt. Vibe ne transmet aux serveurs stdio que `PATH`, `HOME`, etc. et les variables déclarées dans `mcp.json` : le serveur lit donc aussi un fichier `<nom>.env` dans `$PLUGIN_DATA`. Claude Code transmet les variables exportées via `.mcp.json`.
- Le serveur démarre sans identifiants et répond par une erreur explicite qui indique où les enregistrer.
- Données personnelles minimisées : les champs inutiles au workflow (IBAN, numéro de sécurité sociale, date de naissance, adresse) sont retirés des réponses.
- Pour un nouveau serveur : ajouter son nom aux regex de `scripts/guard.py`, `ai.mistral.vibe/hooks.toml` et `hooks/hooks.json`.

## payfit/

API partenaire PayFit (`https://partner-api.payfit.com`, [documentation](https://developers.payfit.io)). Authentification Bearer par clé API privée ou jeton OAuth2. L'identifiant d'entreprise est obtenu par introspection du jeton (`POST https://oauth.payfit.com/introspect`).

| Outil | Endpoint | Scope |
|---|---|---|
| `get_company_info` | `GET /companies/{companyId}` | aucun |
| `list_collaborators` | `GET /companies/{companyId}/collaborators` | `collaborators:read` |
| `list_contracts` | `GET /companies/{companyId}/contracts` | `contracts:read` |
| `list_absences` | `GET /companies/{companyId}/absences` | `time:read` |
| `get_worked_time` | `GET /companies/{companyId}/contracts/time` | `time:read` |
| `get_payroll_status` | `GET /companies/{companyId}/payroll-status` | aucun |

Les listes sont paginées (50 éléments par page, `nextPageToken`). L'API n'expose pas les éléments variables de paie (primes, heures supplémentaires).

## Ajouter un serveur pas à pas

Exemple : un serveur `lucca` en lecture seule.

1. **Vérifier l'API** : documentation officielle, mode d'authentification (clé, OAuth2), endpoints de lecture utiles au workflow, pagination, limites de débit. Noter les champs personnels à retirer.
2. **Copier le modèle** : `cp -r servers/payfit servers/lucca`, puis adapter dans `server.py` : `API_BASE`, les variables `LUCCA_*` lues par `charger_config()` (fichier `~/.config/gestion-entreprise/lucca.env`), la liste `TOOLS` (verbes `get_` et `list_` uniquement), `call_tool()` et `CHAMPS_SENSIBLES`.
3. **Valider les paramètres** avant tout appel (dates, mois, identifiants) avec des expressions régulières, comme `verifier()`.
4. **Déclarer le serveur** dans `mcp.json` (`${PLUGIN_ROOT}`) et `.mcp.json` (`${CLAUDE_PLUGIN_ROOT}`, avec les variables `LUCCA_*` dans `env`), ajouter les variables vides à `.env.example` et l'hôte de l'API à `network.hosts` de `.claude-plugin/plugin.json`.
5. **Brancher le garde-fou** : ajouter `lucca` aux regex de `scripts/guard.py` (`SERVEURS_METIER`), `ai.mistral.vibe/hooks.toml` et `hooks/hooks.json`. `python3 scripts/coherence.py` signale un oubli.
6. **Tester** : copier `tests/test_payfit.py` en `tests/test_lucca.py` avec une fausse API (démarrage sans identifiants, filtrage des champs, pagination, validation, erreurs HTTP), puis `python3 -m unittest discover -s tests`.
7. **Documenter** : section de ce fichier (outils, endpoints, scopes), README (« Connecter vos outils »), skill concernée.
