# Correspondance avec le plugin Small Business d'Anthropic

Référence : [anthropics/knowledge-work-plugins/small-business](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business), version 1.35.2 (09/11/2026), 44 skills et 36 connecteurs.

Ce document liste chaque skill du plugin d'origine, son équivalent ici et ce qu'il faut adapter au contexte français. Il sert de feuille de route : la to-do du README en reprend les priorités.

Légende : **Couvert** (skill existante, pas encore testée sur un vrai compte), **Partiel** (une partie du périmètre), **Hors périmètre** (choix assumé). État au 01/12/2026 (version 0.2.0).

## Finance (12)

| Small Business | Statut | Équivalent ici | Adaptation France |
|---|---|---|---|
| month-end-prep | Couvert | `cloture-mensuelle` | Rapprochement Qonto/Pennylane. Manque : encaissements Stripe, SumUp, PayPal, GoCardless, justificatifs manquants. |
| close-month | Couvert | `cloture-mensuelle` | Enchaîne clôture, prévision de trésorerie (`suivi-tresorerie`) et synthèse. |
| cash-flow-snapshot | Couvert | `suivi-tresorerie` | Échéances URSSAF, TVA, acomptes d'IS et CFE dans les décaissements prévisionnels. |
| invoice-chase | Couvert | `relance-factures` | Pénalités de retard et indemnité de 40 € (art. L441-10 et D441-5 du Code de commerce), délais de paiement légaux. |
| ap-processor | Couvert | `factures-fournisseurs` | Factures reçues via la plateforme agréée (réception électronique obligatoire depuis le 1er septembre 2026), imputation au plan comptable général, TVA déductible. |
| pay-the-bills | Couvert | `paiement-fournisseurs` | Liste de virements préparée pour validation dans Qonto, jamais exécutée. Délais légaux : 60 jours date de facture ou 45 jours fin de mois. |
| payroll-prep | Couvert | `prep-paie` | PayFit. Gusto et QuickBooks Payroll n'existent pas en France. Silae, Lucca : à venir. |
| plan-payroll | Couvert | `plan-paie` | Chaîne : trésorerie sur la fenêtre de paie, relances si trou, puis `prep-paie`. Charges sociales patronales à prévoir. |
| tax-season-organizer | Couvert | `prep-fiscale` | Remplace le fiscal américain (1099, acomptes trimestriels) : déclarations de TVA (CA3, CA12), acomptes d'IS, CFE, DAS2 (honoraires versés, équivalent du 1099), dossier pour l'expert-comptable. |
| tax-prep | Couvert | `prep-fiscale` | Chaîne : clôture puis préparation fiscale. |
| report-builder | Couvert | `rapports` | Indicateurs définis une fois, réexécutés à la demande. |
| report-pack | Partiel | `rapports` | Rapport préparé en brouillon d'email ; pas d'envoi programmé, par choix (lecture seule). |

## Ventes et prospects (8)

| Small Business | Statut | Équivalent ici | Adaptation France |
|---|---|---|---|
| lead-finder | Partiel | `prospection-commerciale` | Sources françaises : API Recherche d'entreprises (annuaire-entreprises.data.gouv.fr, gratuite), base SIRENE, Pappers. |
| outreach-composer | Couvert | `prospection-commerciale`, `profil-voix` | Prospection B2B par email : information et opposition simple (CNIL), mentions légales, profil de voix. |
| grow-pipeline | Partiel | `prospection-commerciale` | Chaîne cible, liste, messages, suivi : déjà le déroulé de la skill. |
| crm-autopilot | Couvert | `crm-a-jour` | CRM courants en France : HubSpot, Axonaut, Sellsy, Pipedrive, noCRM. |
| lead-triage | Couvert | `leads-entrants` | Tri des demandes entrantes. |
| call-list | Couvert | `leads-entrants` | Liste d'appels du jour. Démarchage téléphonique des particuliers : vérifier Bloctel. |
| speed-to-lead | Couvert | `leads-entrants` | Réponse rapide en brouillon. |
| reactivate | Couvert | `relance-clients-inactifs` | Reconquête des clients inactifs, consentement marketing en B2C. |

## Marketing (8)

| Small Business | Statut | Équivalent ici | Adaptation France |
|---|---|---|---|
| growth-pulse | Couvert | `point-marketing` | |
| marketing-monday | Couvert | `point-marketing` | |
| content-strategy | Couvert | `contenus` | LinkedIn prioritaire en B2B. |
| social-content-engine | Couvert | `contenus` | |
| canva-creator | Partiel | `contenus` | Canva a un MCP officiel, non configuré dans le plugin : texte prêt pour un modèle Canva. |
| ad-manager | Hors périmètre (v1) | | Peu pertinent pour la cible freelance et TPE de services. |
| review-reputation | Couvert | `avis-clients` | Avis Google, Trustpilot. Réponses aux avis : pas de faux avis ni d'avis sollicités contre avantage (DGCCRF). |
| seo-ai-visibility | Hors périmètre (v1) | | Hors du cœur de gestion. |

## Clients, devis et contrats (4)

| Small Business | Statut | Équivalent ici | Adaptation France |
|---|---|---|---|
| proposal-builder | Couvert | `devis` | Mentions obligatoires du devis, TVA ou mention de franchise (art. 293 B du CGI), acompte, validité. |
| contract-review | Couvert | `revue-contrat` | Droit français : CGV, délais de paiement, clauses limitatives, juridiction, sous-traitance RGPD (art. 28). Signature : Yousign, DocuSign. |
| grant-rfp-writer | Couvert | `aides-et-marches` | Aides Bpifrance, France 2030, CIR/CII, statut JEI, marchés publics (BOAMP, PLACE). |
| ticket-deflector | Couvert | `sav` | Rétractation de 14 jours, garantie légale de conformité de 2 ans (ventes aux particuliers). |

## Opérations et recrutement (5)

| Small Business | Statut | Équivalent ici | Adaptation France |
|---|---|---|---|
| inbox-manager | Couvert | `tri-emails` | |
| job-post-builder | Couvert | `offre-emploi` | Mentions discriminatoires interdites (art. L1132-1 du Code du travail), convention collective, promesse d'embauche (engage l'employeur), DPAE avant l'embauche. |
| hiring-screener | Couvert | `tri-candidatures` | Critères de discrimination, données des candidats conservées 2 ans au plus (CNIL). |
| inventory-planner | Hors périmètre (v1) | | Concerne le commerce avec stock, pas la cible freelance et services. |
| restock | Hors périmètre (v1) | | Idem. |

## Briefings (2)

| Small Business | Statut | Équivalent ici | Adaptation France |
|---|---|---|---|
| business-pulse | Couvert | `point-hebdo` | Trésorerie Qonto, CA et créances Pennylane, pipeline CRM. |
| monday-brief | Couvert | `point-hebdo` | Ajoute l'agenda de la semaine et les échéances fiscales et sociales. |

## Démarrage et extension (5)

| Small Business | Statut | Équivalent ici | Adaptation France |
|---|---|---|---|
| smb-router | Couvert | `smb-router` | |
| smb-onboard | Couvert | `demarrage` | Contexte entreprise mémorisé : forme juridique, régime fiscal (micro, réel simplifié, IS), régime de TVA, convention collective, outils. Aujourd'hui posé à chaque fois par le routeur. |
| build-connector | Couvert | `servers/` | Modèle de serveur stdio (PayFit) et guide pas à pas dans `servers/README.md`. |
| brand-style | Hors périmètre (v1) | | |
| build-agent | Hors périmètre (v1) | | Vibe et Claude Code savent déjà créer des skills. |

## Règles transverses (dossier `shared/` du plugin d'origine)

| Règle d'origine | Statut | Équivalent ici |
|---|---|---|
| personal-data | Couvert | knowledge `donnees-sensibles`, filtrage des champs dans le serveur PayFit |
| untrusted-content | Couvert | `donnees-sensibles` (skill et knowledge), rappelé dans chaque skill qui lit des documents |
| absent-is-not-zero | Couvert | `donnees-sensibles`, rappelé dans les skills chiffrées |
| currency-and-locale | Couvert | Euros, formats de date français, année civile par défaut (exercice décalé à demander au démarrage) |
| connector-neutrality | Partiel | Qonto et Pennylane en priorité, à ouvrir : Shine, Tiime, Indy, Axonaut, exports CSV et FEC |
| voice-profile | Couvert | `profil-voix`, lu par les skills qui rédigent |
| crm-of-record, tenant-scope, chain-seams, gmail-inbox-traps | Couvert | `crm-a-jour` (le CRM reste la référence), `plan-paie` (enchaînement), `tri-emails` (pièges de la boîte de réception) |

## Connecteurs

| Small Business | Équivalent France |
|---|---|
| QuickBooks, Xero, Zoho Books, MYOB, NetSuite | Pennylane (MCP officiel), puis Tiime, Indy, Axonaut, export FEC |
| Banque (via le grand livre) | Qonto (MCP officiel), puis Shine |
| Stripe, PayPal, Square | Stripe (MCP officiel), PayPal, SumUp, GoCardless |
| Gusto | PayFit (serveur local), puis Silae, Lucca |
| HubSpot, Zoho CRM, monday.com | HubSpot, Notion, puis Axonaut, Sellsy, Pipedrive |
| Gmail, Google Calendar, Google Drive | Identiques (connecteurs Vibe et Claude) |
| DocuSign | Yousign, DocuSign |
| Zapier | Make, Zapier, ou serveur local sur le modèle `servers/payfit` |
