# servers/ : wrappers MCP stdio pour les API sans MCP officiel

Pattern : quand un logiciel français n'expose pas de MCP public (PayFit, Silae, Lucca, Cegid, Sage, EBP), on écrit un petit serveur MCP stdio en Python stdlib, déclaré dans `mcp.json`, qui appelle l'API officielle en lecture seule.

Règles du pattern :

- Lecture seule au MVP : aucun tool d'écriture, aucun envoi, aucun paiement.
- Credentials uniquement via variables d'environnement (ex. `PAYFIT_API_KEY`), jamais en clair dans le repo. Voir `.env.example`.
- Le serveur démarre même sans credentials et répond aux appels par une erreur explicite, pour que le plugin charge sans erreur partout.
- Le même squelette sert pour Silae (`servers/silae/server.py`, à écrire sur le même modèle) et tout autre éditeur API-only.

## payfit/

Wrapper pour l'API partenaire PayFit (`https://partner-api.payfit.com`), auth Bearer (clé API privée ou jeton OAuth2). Tools exposés : `list_employees`, `get_company_info`.
