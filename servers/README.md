# servers/ : wrappers MCP stdio pour les API sans MCP officiel

Pattern : quand un logiciel francais n'expose pas de MCP public (PayFit, Silae, Lucca, Cegid, Sage, EBP), on ecrit un petit serveur MCP stdio en Python stdlib, declare dans `mcp.json`, qui appelle l'API officielle en lecture seule.

Regles du pattern :

- Lecture seule au MVP : aucun tool d'ecriture, aucun envoi, aucun paiement.
- Credentials uniquement via variables d'environnement (ex. `PAYFIT_API_KEY`), jamais en clair dans le repo. Voir `.env.example`.
- Le serveur demarre meme sans credentials et repond aux appels par une erreur explicite, pour que le plugin charge sans erreur partout.
- Le meme squelette sert pour Silae (`servers/silae/server.py`, a écrire sur le meme modele) et tout autre éditeur API-only.

## payfit/

Wrapper pour l'API partenaire PayFit (`https://partner-api.payfit.com`), auth Bearer (cle API privee ou jeton OAuth2). Tools exposés : `list_employees`, `get_company_info`.
