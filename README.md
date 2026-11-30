# gestion-entreprise

Plugin agentique pour gérer une petite entreprise française depuis un assistant IA : clôture mensuelle, relance des factures impayées, suivi de trésorerie, prospection commerciale et préparation de la paie.

Il s'adresse aux freelances, micro-entreprises, EURL/SASU et petites PME. Il se branche sur les outils déjà utilisés (Qonto, Pennylane, PayFit, HubSpot, Notion) et ne fait **que lire et préparer** : aucun virement, aucun envoi, aucune écriture comptable sans validation humaine.

Conçu pour [Mistral Vibe](https://mistral.ai) (format Agent Plugins 1.0), inspiré du plugin Small Business d'Anthropic et adapté au contexte français (TVA, URSSAF, micro-entreprise, DSN).

## Ce que fait le plugin

| Workflow | Ce que vous obtenez | Outils lus |
|---|---|---|
| **Clôture mensuelle** | Rapprochement banque/compta, récapitulatif chiffré du mois (CA, TVA, cotisations URSSAF, solde), échéances à venir | Qonto, Pennylane |
| **Relance factures** | Liste des impayés triée par retard, relances rédigées en trois niveaux, brouillons d'emails prêts à valider | Pennylane, Qonto, Gmail |
| **Suivi de trésorerie** | Prévision à 30, 60 et 90 jours, alertes quand le solde passe sous un seuil | Qonto, Pennylane |
| **Prospection commerciale** | Pitch, séquence de trois messages, liste de prospects dédupliquée, brouillons | HubSpot, Notion, Google Sheets, Gmail |
| **Préparation paie** | Récapitulatif par salarié et liste des décisions à prendre avant clôture de la paie | PayFit (Silae prévu) |

Pas besoin de connaître le nom des workflows : le **routeur** (`smb-router`) comprend une demande en langage naturel, vérifie le contexte (forme juridique, outils, période) et lance le bon workflow.

> Exemple : « Fais-moi la clôture d'octobre » ou « Qui me doit de l'argent ? »

## Installation (Vibe)

1. Copier ou cloner ce dépôt dans l'un de ces dossiers :
   - `~/.vibe/plugins/gestion-entreprise/` pour tous vos projets ;
   - `.vibe/plugins/gestion-entreprise/` pour un seul projet (le dossier doit être de confiance).
2. Dans Vibe, lancer `/reload`, puis `/plugins` pour vérifier que le plugin est chargé.
3. Connecter les outils (voir ci-dessous).
4. Appeler une skill avec `/gestion-entreprise:<skill>`, ou simplement décrire votre besoin.

## Connecter vos outils

**Qonto et Pennylane** : MCP officiels, connexion par OAuth au premier appel. Aucune clé à saisir.

**PayFit** : PayFit n'a pas de MCP officiel. Le plugin fournit un petit serveur local (`servers/payfit/`), en lecture seule :

```bash
cp .env.example .env
# Renseigner PAYFIT_API_KEY (clé API privée créée dans PayFit)
# ou PAYFIT_ACCESS_TOKEN (jeton OAuth2)
```

Le fichier `.env` est ignoré par git. Ne jamais mettre de vraie clé dans `.env.example`, qui est versionné.

**Notion, HubSpot** : connecteurs gérés par Vibe, déclarés dans `connectors.json`. Pour activer d'autres connecteurs de votre compte (Gmail, Slack, Google Drive), ajoutez une entrée avec les noms de tools exacts, au format tirets (ex. `notion-search`). Un nom inconnu produit un simple avertissement.

## Sécurité

- **Lecture seule par défaut.** Les données bancaires, comptables et de paie sont lues, jamais modifiées.
- **Garde-fou automatique.** Un hook (`scripts/guard.py`) bloque toute action irréversible sur Qonto, Pennylane, PayFit ou Silae (virement, paiement, suppression, révocation), quel que soit le mode d'approbation. Les envois (factures, emails) déclenchent un rappel de validation.
- **Brouillons uniquement.** Les relances et messages de prospection sont préparés en brouillon, jamais envoyés automatiquement.
- **Aucun secret en clair.** Authentification par OAuth ou par variables d'environnement locales.
- **Données de paie** affichées uniquement dans la conversation, jamais copiées dans un fichier ou un email.

## Structure du dépôt

```
gestion-entreprise/
├── plugin.json                  # manifeste Agent Plugins 1.0 (lu par Vibe)
├── .claude-plugin/plugin.json   # manifeste minimal pour Claude Code
├── mcp.json                     # serveurs MCP : Qonto, Pennylane (distants), PayFit (local)
├── connectors.json              # connecteurs gérés par Vibe (Notion, HubSpot)
├── .env.example                 # variables à renseigner pour les serveurs locaux
├── skills/                      # un dossier par workflow
│   ├── smb-router/              # point d'entrée : comprend la demande et oriente
│   ├── cloture-mensuelle/
│   ├── relance-factures/
│   ├── suivi-tresorerie/
│   ├── prospection-commerciale/
│   └── prep-paie/
├── servers/                     # serveurs MCP locaux pour les logiciels sans MCP officiel
│   └── payfit/
├── scripts/guard.py             # garde-fou appelé par les hooks
└── ai.mistral.vibe/             # extensions propres à Vibe
    ├── hooks.toml               # déclenchement du garde-fou avant chaque appel d'outil
    ├── agents/                  # sous-agents : comptable, paie, commercial
    └── knowledge/               # réglementation FR 2026, règles sur les données sensibles
```

## Étendre à d'autres logiciels

Cegid, Sage, EBP, Lucca ou Silae n'ont pas de MCP public. Le serveur `servers/payfit/server.py` sert de modèle : un fichier Python sans dépendance, en lecture seule, qui lit ses identifiants dans l'environnement. Voir `servers/README.md`.

## Limites actuelles

- Version 0.1 (MVP), segment prioritaire : freelance et micro-entreprise.
- Le serveur Silae n'est pas encore écrit.
- Facturation électronique (réforme 2026-2027) hors périmètre de cette version.
- Les taux et seuils (TVA, URSSAF) sont ceux de 2026 : à vérifier sur les sources officielles avant toute déclaration. Le plugin aide à préparer, il ne remplace pas un expert-comptable.
- Claude Code : seules les skills sont réutilisables en l'état. Les hooks, sous-agents et la configuration MCP sont spécifiques à Vibe.

## Licence

MIT
