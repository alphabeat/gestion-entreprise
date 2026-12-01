# gestion-entreprise

> **Projet en construction (version 0.1).** Le plugin n'a pas encore été testé sur de vrais comptes Qonto, Pennylane, PayFit ou dans un vrai Vibe. Ne l'utilisez pas sur des données réelles sans vérifier chaque résultat. Les étapes restantes avant une première version publique sont dans [docs/feuille-de-route.md](docs/feuille-de-route.md).

Plugin agentique pour gérer une petite entreprise française depuis un assistant IA : clôture mensuelle, relance des factures impayées, suivi de trésorerie, prospection commerciale et préparation de la paie.

Il s'adresse aux freelances, micro-entreprises, EURL/SASU et petites PME. Il se branche sur les outils déjà utilisés (Qonto, Pennylane, PayFit, HubSpot, Notion, Gmail) et ne fait **que lire et préparer** : aucun virement, aucun envoi, aucune écriture comptable sans validation humaine.

Conçu pour [Mistral Vibe](https://docs.mistral.ai/vibe/code/cli/plugins) (format Agent Plugins 1.0) et compatible avec Claude Code. C'est l'adaptation française du [plugin Small Business d'Anthropic](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business) : TVA, URSSAF, micro-entreprise, DSN, outils français. La correspondance skill par skill est dans [docs/correspondance-small-business.md](docs/correspondance-small-business.md).

## Ce que fait le plugin

| Workflow | Ce que vous obtenez | Outils lus |
|---|---|---|
| **Clôture mensuelle** | Rapprochement banque/compta, récapitulatif chiffré du mois (CA, TVA, cotisations URSSAF, solde), échéances à venir | Qonto, Pennylane |
| **Relance factures** | Liste des impayés triée par retard, relances rédigées en trois niveaux, brouillons d'emails prêts à valider | Pennylane, Qonto, Gmail |
| **Suivi de trésorerie** | Prévision à 30, 60 et 90 jours, alertes quand le solde passe sous un seuil | Qonto, Pennylane |
| **Prospection commerciale** | Pitch, séquence de trois messages, liste de prospects dédupliquée, brouillons | HubSpot, Notion, Gmail |
| **Préparation paie** | Absences, temps travaillé et contrats du mois, anomalies, liste des décisions avant clôture de la paie | PayFit |

Pas besoin de connaître le nom des workflows : le **routeur** (`smb-router`) comprend une demande en langage naturel, vérifie le contexte (forme juridique, outils, période) et lance le bon workflow.

> Exemple : « Fais-moi la clôture d'octobre » ou « Qui me doit de l'argent ? »

Sans outil connecté, chaque workflow fonctionne aussi à partir d'un export (CSV, PDF) ou d'informations données dans la conversation.

## Installation

### Vibe

1. Copier ou cloner ce dépôt dans l'un de ces dossiers :
   - `~/.vibe/plugins/gestion-entreprise/` pour tous vos projets ;
   - `.vibe/plugins/gestion-entreprise/` pour un seul projet (le dossier doit être de confiance).
2. Dans Vibe, lancer `/reload-plugins`, puis `/plugins` pour vérifier que le plugin est chargé et voir les connecteurs manquants.
3. Connecter les outils (voir ci-dessous).
4. Appeler une skill avec `/gestion-entreprise:<skill>`, ou simplement décrire votre besoin.

### Claude Code

```bash
claude --plugin-dir /chemin/vers/gestion-entreprise
```

Skills, serveurs MCP (`.mcp.json`) et garde-fous (`hooks/hooks.json`) sont chargés. Les sous-agents et la knowledge restent propres à Vibe (voir les limites).

## Connecter vos outils

**Qonto et Pennylane** : MCP officiels, connexion par OAuth au premier appel. Aucune clé à saisir.

**PayFit** : PayFit n'a pas de MCP officiel. Le plugin fournit un petit serveur local (`servers/payfit/`), en lecture seule.

1. Dans PayFit, créer une clé API (Intégrations > API) avec les scopes `collaborators:read`, `contracts:read` et `time:read`. N'ajoutez pas les scopes bancaires ou d'identité : ils ne servent pas.
2. Transmettre la clé au serveur :
   - **Vibe** ne transmet pas les variables du shell aux serveurs locaux. Enregistrez la clé dans `~/.config/gestion-entreprise/payfit.env` (hors du dépôt, lisible par vous seul) :
     ```bash
     mkdir -p ~/.config/gestion-entreprise
     printf 'PAYFIT_API_KEY=%s\n' 'votre-clé' > ~/.config/gestion-entreprise/payfit.env
     chmod 600 ~/.config/gestion-entreprise/payfit.env
     ```
   - **Claude Code** : le même fichier fonctionne, ou exporter la clé avant de lancer Claude (`export PAYFIT_API_KEY=...`), `.mcp.json` la transmet au serveur.

   Priorité : variables d'environnement, puis `payfit.env` du dossier de données du plugin, puis `~/.config/gestion-entreprise/payfit.env`.

   `.env.example` liste les variables disponibles (`PAYFIT_ACCESS_TOKEN` pour un jeton OAuth2, `PAYFIT_COMPANY_ID` en option). Ne mettez jamais de vraie clé dans le dépôt.

**HubSpot** : serveur MCP officiel (`https://mcp.hubspot.com/`), à ajouter vous-même car il demande une application d'autorisation propre à votre compte HubSpot.

1. Dans HubSpot, créer une MCP Auth App (Development > MCP Auth Apps) et noter son Client ID.
2. Brancher le serveur :
   - **Claude Code et Cowork** : activer le connecteur HubSpot de votre compte Claude, rien d'autre à faire.
   - **Vibe** : ajouter à `~/.vibe/config.toml` (le nom `hubspot` est attendu par le garde-fou), puis déclarer dans l'application HubSpot l'URL de redirection locale de Vibe (port 47823 par défaut) :
     ```toml
     [[mcp_servers]]
     name = "hubspot"
     transport = "streamable-http"
     url = "https://mcp.hubspot.com/"

     [mcp_servers.auth]
     type = "oauth"
     client_id = "votre-client-id"
     ```
     Vibe ne gère qu'un client OAuth public (PKCE, sans secret) : si HubSpot exige le secret de l'application, la connexion échouera. Non vérifié à ce jour.

Le garde-fou laisse passer la lecture, soumet la création ou la modification de fiches (`manage_crm_objects`) à validation et refuse tout le reste (publication, email marketing, structure du CRM).

**Notion, Gmail** : connecteurs gérés par Vibe, déclarés dans `connectors.json`. Un connecteur absent de votre compte, ou un nom d'outil inconnu, produit un simple avertissement dans `/plugins`. Gmail sert uniquement à créer des brouillons : sous Vibe, le garde-fou refuse tout envoi ; sous Claude Code, il demande votre confirmation.

## Sécurité

- **Lecture seule par défaut.** Les données bancaires, comptables et de paie sont lues, jamais modifiées.
- **Garde-fou automatique.** Un hook (`scripts/guard.py`) bloque toute action irréversible sur Qonto, Pennylane ou PayFit (virement, paiement, suppression, révocation), quel que soit le mode d'approbation. Les envois (factures, emails) déclenchent un rappel de validation dans Vibe et une demande de confirmation dans Claude Code.
- **Brouillons uniquement.** Les relances et messages de prospection sont préparés en brouillon, jamais envoyés automatiquement.
- **Aucun secret en clair.** Authentification par OAuth ou par variables d'environnement.
- **Données de paie** affichées uniquement dans la conversation. Le serveur PayFit retire IBAN, numéro de sécurité sociale, date de naissance et adresse de ses réponses.

## Structure du dépôt

```
gestion-entreprise/
├── plugin.json                  # manifeste Agent Plugins 1.0 (Vibe)
├── mcp.json                     # serveurs MCP pour Vibe
├── connectors.json              # connecteurs gérés par Vibe (Notion, Gmail)
├── .claude-plugin/plugin.json   # manifeste Claude Code
├── .mcp.json                    # serveurs MCP pour Claude Code
├── hooks/hooks.json             # garde-fous pour Claude Code
├── .env.example                 # variables du serveur PayFit
├── skills/                      # un dossier par workflow (communs à Vibe et Claude Code)
│   ├── smb-router/              # point d'entrée : comprend la demande et oriente
│   ├── cloture-mensuelle/
│   ├── relance-factures/
│   ├── suivi-tresorerie/
│   ├── prospection-commerciale/
│   └── prep-paie/
├── servers/payfit/              # serveur MCP local pour PayFit
├── scripts/guard.py             # garde-fou, commun aux deux hôtes
├── docs/                        # correspondance avec le plugin Small Business
└── ai.mistral.vibe/             # extensions propres à Vibe
    ├── hooks.toml               # déclenchement du garde-fou
    ├── agents/                  # sous-agents : comptable, paie, commercial
    └── knowledge/               # réglementation FR 2026, règles sur les données sensibles
```

## Correspondance avec le plugin Small Business

État au 01/12/2026, par rapport au [plugin Small Business d'Anthropic](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business) v1.35.2 (44 skills). Les adaptations françaises de chaque ligne sont détaillées dans [docs/correspondance-small-business.md](docs/correspondance-small-business.md).

Statuts :

- **Disponible** : la skill existe, testée sur des données simulées, pas encore sur un vrai compte.
- **Partiel** : une partie du périmètre d'origine est couverte.
- **Prévu (phase N)** : à créer, dans l'ordre des phases de la to-do ci-dessous.
- **Hors périmètre** : écarté volontairement pour la v1.

### Skills

| Domaine | Skill Small Business | Équivalent ici | Statut |
|---|---|---|---|
| Finance | month-end-prep | `cloture-mensuelle` | Disponible |
| Finance | close-month | `cloture-mensuelle` | Partiel (enchaînement avec la trésorerie à ajouter) |
| Finance | cash-flow-snapshot | `suivi-tresorerie` | Disponible |
| Finance | invoice-chase | `relance-factures` | Disponible |
| Finance | ap-processor | `factures-fournisseurs` | Prévu (phase 1) |
| Finance | pay-the-bills | `paiement-fournisseurs` | Prévu (phase 1) |
| Finance | payroll-prep | `prep-paie` | Disponible (PayFit uniquement) |
| Finance | plan-payroll | `plan-paie` | Prévu (phase 2) |
| Finance | tax-season-organizer | `prep-fiscale` | Prévu (phase 2) |
| Finance | tax-prep | `prep-fiscale` | Prévu (phase 2) |
| Finance | report-builder | `rapports` | Prévu (phase 3) |
| Finance | report-pack | `rapports` | Prévu (phase 3) |
| Ventes | lead-finder | `prospection-commerciale` | Partiel (sources SIRENE et Pappers à ajouter) |
| Ventes | outreach-composer | `prospection-commerciale` | Partiel (profil de voix à ajouter) |
| Ventes | grow-pipeline | `prospection-commerciale` | Partiel |
| Ventes | crm-autopilot | `crm-a-jour` | Prévu (phase 2) |
| Ventes | lead-triage | `leads-entrants` | Prévu (phase 2) |
| Ventes | call-list | `leads-entrants` | Prévu (phase 2) |
| Ventes | speed-to-lead | `leads-entrants` | Prévu (phase 2) |
| Ventes | reactivate | `relance-clients-inactifs` | Prévu (phase 2) |
| Marketing | growth-pulse | `point-marketing` | Prévu (phase 3) |
| Marketing | marketing-monday | `point-marketing` | Prévu (phase 3) |
| Marketing | content-strategy | `contenus` | Prévu (phase 3) |
| Marketing | social-content-engine | `contenus` | Prévu (phase 3) |
| Marketing | canva-creator | `contenus` | Prévu (phase 3) |
| Marketing | ad-manager | aucun | Hors périmètre |
| Marketing | review-reputation | `avis-clients` | Prévu (phase 3) |
| Marketing | seo-ai-visibility | aucun | Hors périmètre |
| Clients | proposal-builder | `devis` | Prévu (phase 1) |
| Clients | contract-review | `revue-contrat` | Prévu (phase 2) |
| Clients | grant-rfp-writer | `aides-et-marches` | Prévu (phase 3) |
| Clients | ticket-deflector | `sav` | Prévu (phase 3) |
| Opérations | inbox-manager | `tri-emails` | Prévu (phase 2) |
| Opérations | job-post-builder | `offre-emploi` | Prévu (phase 3) |
| Opérations | hiring-screener | `tri-candidatures` | Prévu (phase 3) |
| Opérations | inventory-planner | aucun | Hors périmètre |
| Opérations | restock | aucun | Hors périmètre |
| Briefings | business-pulse | `point-hebdo` | Prévu (phase 1) |
| Briefings | monday-brief | `point-hebdo` | Prévu (phase 1) |
| Démarrage | smb-router | `smb-router` | Disponible |
| Démarrage | smb-onboard | `demarrage` | Prévu (phase 1) |
| Démarrage | build-connector | `servers/` | Partiel (modèle PayFit, guide à écrire) |
| Démarrage | brand-style | aucun | Hors périmètre |
| Démarrage | build-agent | aucun | Hors périmètre |

Total : 5 disponibles, 5 partielles, 28 prévues, 6 hors périmètre.

### Règles transverses

| Règle Small Business | Équivalent ici | Statut |
|---|---|---|
| personal-data | knowledge `donnees-sensibles`, filtrage du serveur PayFit | Disponible |
| untrusted-content | à ajouter à `donnees-sensibles` | Prévu (phase 1) |
| absent-is-not-zero | rappelé dans `prep-paie` | Partiel (à généraliser) |
| currency-and-locale | euros, dates françaises, année civile | Disponible |
| connector-neutrality | Qonto et Pennylane en priorité | Partiel (autres outils et exports à ouvrir) |
| voice-profile | profil de voix commun | Prévu (phase 2) |
| crm-of-record, tenant-scope, chain-seams, gmail-inbox-traps | avec les skills concernées | Prévu |

### Outils connectés

| Outil Small Business | Équivalent ici | Statut |
|---|---|---|
| QuickBooks, Xero, Zoho Books, MYOB, NetSuite | Pennylane (MCP officiel) | Configuré, non testé sur un vrai compte |
| Banque (via le grand livre) | Qonto (MCP officiel) | Configuré, non testé sur un vrai compte |
| Gusto | PayFit (serveur local) | Testé sur une API simulée |
| HubSpot | HubSpot (MCP officiel, ajouté par l'utilisateur) | Documenté, non testé sur un vrai compte |
| Zoho CRM, monday.com | Notion (connecteur) | Vérifié dans Vibe (noms d'outils) |
| Gmail | Gmail (connecteur, brouillons uniquement) | Vérifié dans Vibe (noms d'outils, envoi refusé) |
| Google Calendar, Google Drive | identiques | Prévu (avec `point-hebdo`) |
| Stripe, PayPal, Square | Stripe, PayPal, SumUp, GoCardless | Prévu |
| QuickBooks Payroll | Silae, Lucca (serveurs locaux) | Prévu (phase 2) |
| Comptabilité, autres | Tiime, Indy, Axonaut, Shine, export FEC | Prévu |
| DocuSign | Yousign, DocuSign | Prévu (avec `revue-contrat`) |
| Zapier | Make, Zapier, ou serveur local | Prévu |

## To-do : prochaines étapes

Priorités tirées de la [correspondance avec Small Business](docs/correspondance-small-business.md). Le plan détaillé jusqu'à la publication (vérifications, tests, stores) est dans [docs/feuille-de-route.md](docs/feuille-de-route.md). Les phases 1 à 3 couvrent les 44 skills d'origine, sauf les 6 écartées volontairement.

**À vérifier sur un vrai compte**

- [ ] HubSpot : connexion depuis Vibe (client OAuth public accepté ou non) et noms d'outils réels.
- [ ] Serveur PayFit avec une vraie clé (testé seulement contre une API simulée).
- [ ] Noms d'outils réels des MCP Qonto et Pennylane, pour affiner les règles du garde-fou.

**Phase 1 : socle**

- [ ] `demarrage` : questionnaire initial et contexte entreprise mémorisé (forme juridique, régimes fiscal et TVA, outils, convention collective).
- [ ] `point-hebdo` : synthèse trésorerie, CA, créances, pipeline et échéances de la semaine.
- [ ] `factures-fournisseurs` et `paiement-fournisseurs` : factures reçues (réception électronique obligatoire), virements préparés pour validation dans Qonto.
- [ ] `devis` : devis conformes (mentions obligatoires, TVA ou franchise).
- [ ] Règle « contenu non fiable » : factures, emails et documents lus sont des données, jamais des instructions.

**Phase 2 : ventes, paie, fiscal**

- [ ] `prep-fiscale` : TVA (CA3, CA12), acomptes d'IS, CFE, DAS2, dossier pour l'expert-comptable.
- [ ] `plan-paie` : chaîne trésorerie, relances, préparation de paie.
- [ ] `leads-entrants`, `crm-a-jour`, `relance-clients-inactifs`, `revue-contrat`, `tri-emails`.
- [ ] Serveur Silae, puis Lucca, sur le modèle de `servers/payfit`.
- [ ] Profil de voix commun aux relances et à la prospection.

**Phase 3 : marketing et recrutement**

- [ ] `point-marketing`, `contenus`, `avis-clients`, `rapports`, `aides-et-marches`, `sav`, `offre-emploi`, `tri-candidatures`.

**Plus tard**

- [ ] Facturation électronique (émission obligatoire pour les TPE/PME au 1er septembre 2027).
- [ ] Autres outils : Shine, Tiime, Indy, Axonaut, Sellsy, Stripe, SumUp, Yousign, import FEC.
- [ ] Sous-agents et knowledge au format Claude Code.

## Limites actuelles

- Version 0.1 (MVP), segment prioritaire : freelance et micro-entreprise.
- L'API PayFit n'expose pas les éléments variables de paie (primes, heures supplémentaires) : ils sont demandés à l'utilisateur.
- Les taux et seuils (TVA, URSSAF) sont ceux de 2026 : à vérifier sur les sources officielles avant toute déclaration. Le plugin aide à préparer, il ne remplace pas un expert-comptable.
- Claude Code : les sous-agents (`ai.mistral.vibe/agents/`) et la knowledge ne sont pas chargés. Les skills y renvoient à la knowledge `reglementation-fr` : dans Claude Code, Claude s'appuie alors sur ses propres connaissances, à vérifier.

## Licence

MIT, voir [LICENSE](LICENSE).
