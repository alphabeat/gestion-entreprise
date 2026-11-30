---
name: donnees-sensibles
description: Regles de handling des donnees sensibles du harnais (bancaires, comptables, paie, RGPD) : OAuth et scopes minimaux, jamais de credentials en clair, actions irreversibles avec validation humaine, donnees de paie jamais exportees hors de la conversation.
display_name: Donnees sensibles
icon: lock
---

# Donnees sensibles : regles du harnais

## Categories de donnees sensibles

- Bancaires : soldes, transactions, IBAN, beneficiaires (via Qonto).
- Comptables : grand livre, factures, TVA, clients et fournisseurs (via Pennylane).
- Paie et RH : noms, salaires, IBAN salaries, arrets de travail (via PayFit/Silae).
- Clients : contacts, echanges, donnees personnelles (RGPD).

## Regles absolues

1. Jamais de mot de passe, cle API, token ou secret en clair dans un prompt, un fichier du repo, un brouillon d'email ou un log. L'authentification passe exclusivement par OAuth (Qonto, Pennylane) ou par des variables d'environnement lues par les wrappers locaux (PAYFIT_*, SILAE_*), jamais commitees.
2. Scopes OAuth minimaux : lecture seule quand c'est suffisant (Pennylane MCP est read-only par construction).
3. Aucune action irreversible sans validation humaine explicite : virement, paiement, envoi d'email a un client, envoi de facture, validation d'ecriture comptable, envoi de bulletin de paie, declaration DSN. Le hook `garde-fous-actions` (voir ai.mistral.vibe/hooks.toml) bloque les actions irreversibles pures (virements, suppressions) quel que soit le mode d'approbation.
4. Donnees de paie : ne jamais copier dans un fichier du projet, un email ou un message a un tiers. Les afficher uniquement dans la conversation, en recap agregé quand c'est possible.
5. RGPD : les donnees clients (contacts, echanges) servent uniquement aux workflows demandes par l'utilisateur. Pas d'export massif, pas de partage avec des tiers non autorises. Droit d'acces, de rectification et d'effacement : repondre aux demandes en orientant vers les outils officiels (Qonto, Pennylane, PayFit).
6. En cas de doute sur la sensibilite d'une donnee, la traiter comme sensible.

## En cas d'incident

Si un secret a fuité (commit, log, email) : le revoquer immediatement cote fournisseur (Qonto, Pennylane, PayFit), purger l'historique git si necessaire, et informer l'utilisateur sans delai.
