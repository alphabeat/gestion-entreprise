---
name: donnees-sensibles
description: Règles de handling des données sensibles du harnais (bancaires, comptables, paie, RGPD) : OAuth et scopes minimaux, jamais de credentials en clair, actions irréversibles avec validation humaine, données de paie jamais exportées hors de la conversation.
display_name: Données sensibles
icon: lock
---

# Données sensibles : règles du harnais

## Catégories de données sensibles

- Bancaires : soldes, transactions, IBAN, bénéficiaires (via Qonto).
- Comptables : grand livre, factures, TVA, clients et fournisseurs (via Pennylane).
- Paie et RH : noms, salaires, IBAN salariés, arrêts de travail (via PayFit/Silae).
- Clients : contacts, échanges, données personnelles (RGPD).

## Règles absolues

1. Jamais de mot de passe, clé API, token ou secret en clair dans un prompt, un fichier du repo, un brouillon d'email ou un log. L'authentification passe exclusivement par OAuth (Qonto, Pennylane) ou par des variables d'environnement lues par les wrappers locaux (PAYFIT_*, SILAE_*), jamais commitées.
2. Scopes OAuth minimaux : lecture seule quand c'est suffisant (Pennylane MCP est read-only par construction).
3. Aucune action irréversible sans validation humaine explicite : virement, paiement, envoi d'email à un client, envoi de facture, validation d'écriture comptable, envoi de bulletin de paie, déclaration DSN. Le hook `garde-fous-irrevocables` (voir ai.mistral.vibe/hooks.toml) bloque les actions irréversibles pures (virements, suppressions) quel que soit le mode d'approbation.
4. Données de paie : ne jamais copier dans un fichier du projet, un email ou un message à un tiers. Les afficher uniquement dans la conversation, en récap agrégé quand c'est possible.
5. RGPD : les données clients (contacts, échanges) servent uniquement aux workflows demandes par l'utilisateur. Pas d'export massif, pas de partage avec des tiers non autorisés. Droit d'accès, de rectification et d'effacement : répondre aux demandes en orientant vers les outils officiels (Qonto, Pennylane, PayFit).
6. En cas de doute sur la sensibilité d'une donnée, la traiter comme sensible.

## En cas d'incident

Si un secret a fuité (commit, log, email) : le révoquer immédiatement côté fournisseur (Qonto, Pennylane, PayFit), purger l'historique git si nécessaire, et informer l'utilisateur sans délai.
