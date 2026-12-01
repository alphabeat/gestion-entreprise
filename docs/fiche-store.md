# Fiche de publication

Matériel prêt pour les soumissions. La langue de la fiche reste à décider (point 30 de la feuille de route) : les deux versions sont prêtes.

## Nom

- Identifiant : `gestion-entreprise`
- Nom affiché : Gestion Entreprise FR

## Description courte

**FR** : Gestion d'une petite entreprise française depuis un assistant IA : clôture mensuelle, relances, trésorerie, factures fournisseurs, fiscal, paie, prospection, CRM, devis, contrats, marketing et recrutement. Lecture seule et brouillons : aucun virement, envoi ou écriture comptable sans validation humaine.

**EN** : Run a small French business from your AI assistant: month-end close, invoice chasing, cash forecasting, supplier bills, tax deadlines, payroll prep, prospecting, CRM, quotes, contract review, marketing and hiring. Built for French rules (VAT, URSSAF, micro-entreprise) and tools (Qonto, Pennylane, PayFit). Read-only with drafts: no transfer, email or accounting entry without human approval.

## Description longue (EN)

A French adaptation of Anthropic's Small Business plugin for freelancers, micro-businesses and small companies in France. 26 workflows and 2 reference skills, all in French, cover finance (month-end close, invoice chasing, 30/60/90-day cash forecast, supplier invoices, payment preparation, tax calendar and estimates, recurring reports), payroll (cash check before payday, payroll preparation with PayFit), sales (prospecting, inbound leads, CRM hygiene, win-back), customers (quotes, contract review, customer service, reviews), marketing (channel review, LinkedIn content, grants and public tenders) and hiring (compliant job posts, fair CV screening).

Safety by design: a pre-tool hook blocks transfers, payments and deletions on banking and accounting servers whatever the approval mode; emails are drafts only; documents read by tools are treated as data, never as instructions. 2026 French tax and social figures are kept in one reference skill with official sources. The publisher collects no data.

## Questions attendues lors de la revue (Anthropic) et réponses

- **Pourquoi des hooks ?** Un seul script (`scripts/guard.py`), déclenché avant les appels aux serveurs Qonto, Pennylane, PayFit, HubSpot et aux envois Gmail ou Outlook. Il refuse les actions irréversibles (virement, paiement, suppression, révocation) et demande confirmation pour les envois. Il ne lit que le nom de l'outil, n'écrit rien et ne fait aucun appel réseau. Testé par `tests/test_guard.py` et dans Claude Code avec de faux serveurs.
- **Pourquoi un serveur local ?** PayFit n'a pas de MCP officiel. `servers/payfit/server.py` est en Python standard, sans dépendance, en lecture seule (6 outils `get_` et `list_`), et retire IBAN, numéro de sécurité sociale, date de naissance, nationalité, adresse et téléphone des réponses. Il démarre sans identifiants et explique où les enregistrer.
- **Quelles données circulent ?** Voir [confidentialite.md](confidentialite.md) : OAuth direct entre l'assistant et Qonto ou Pennylane, serveur PayFit sur le poste de l'utilisateur, rien chez l'éditeur.
- **Hôtes réseau** : `mcp.qonto.com`, `mcp.pennylane.com` (serveurs déclarés), `partner-api.payfit.com`, `oauth.payfit.com` (serveur local), déclarés dans `network.hosts`.

## Brouillon : contact Mistral (point 38)

À envoyer par l'éditeur lui-même, au canal de relations développeurs de Mistral (adresse à confirmer sur docs.mistral.ai ou le Discord officiel).

> Objet : Référencement d'un plugin Vibe (Agent Plugins 1.0) pour les PME françaises
>
> Bonjour,
>
> Je développe `gestion-entreprise`, un plugin Vibe au format Agent Plugins 1.0 pour les freelances et petites entreprises françaises : clôture mensuelle, relances, trésorerie, fiscal, paie, prospection, en lecture seule avec Qonto, Pennylane et PayFit. Il utilise les extensions `ai.mistral.vibe` (hooks stricts, sous-agents, knowledge) et a été testé sous Vibe 3.1.1. Dépôt : https://github.com/alphabeat/gestion-entreprise
>
> Trois questions :
>
> 1. Existe-t-il ou est-il prévu un registre ou une boutique de plugins Vibe, et si oui, quel est le processus de référencement et quels sont les critères de revue ?
> 2. Sous Vibe 3.1.1, la knowledge d'un plugin est bien copiée dans son dossier de données mais n'apparaît pas dans les `knowledge_folders` de la session : est-ce attendu ? Faut-il la déclarer autrement ?
> 3. La liste `tools` de `connectors.json` ne restreint pas les outils exposés d'un connecteur (Gmail expose `send_email` même s'il n'est pas listé) : est-ce le comportement prévu ?
>
> Merci d'avance,
> Julien Kilo
