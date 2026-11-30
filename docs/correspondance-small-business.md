# Correspondance avec le plugin Small Business d'Anthropic

Référence : [anthropics/knowledge-work-plugins/small-business](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business), version 1.35.2 (09/11/2026), 44 skills et 36 connecteurs.

Ce document liste chaque skill du plugin d'origine, son équivalent ici et ce qu'il faut adapter au contexte français. Il sert de feuille de route : la to-do du README en reprend les priorités.

Légende : **Couvert** (skill existante), **Partiel** (une partie du périmètre), **Prévu** (à créer, phase indiquée), **Hors périmètre** (choix assumé).

## Finance (12)

| Small Business | Statut | Équivalent ici | Adaptation France |
|---|---|---|---|
| month-end-prep | Couvert | `cloture-mensuelle` | Rapprochement Qonto/Pennylane. Manque : encaissements Stripe, SumUp, PayPal, GoCardless, justificatifs manquants. |
| close-month | Partiel | `cloture-mensuelle` | La chaîne d'origine enchaîne clôture, prévision de trésorerie et synthèse : à reproduire en appelant `suivi-tresorerie` en fin de clôture. |
| cash-flow-snapshot | Couvert | `suivi-tresorerie` | Échéances URSSAF, TVA, acomptes d'IS et CFE dans les décaissements prévisionnels. |
| invoice-chase | Couvert | `relance-factures` | Pénalités de retard et indemnité de 40 € (art. L441-10 et D441-5 du Code de commerce), délais de paiement légaux. |
| ap-processor | Prévu (phase 1) | `factures-fournisseurs` | Factures reçues via la plateforme agréée (réception électronique obligatoire depuis le 1er septembre 2026), imputation au plan comptable général, TVA déductible. |
| pay-the-bills | Prévu (phase 1) | `paiement-fournisseurs` | Liste de virements préparée pour validation dans Qonto, jamais exécutée. Délais légaux : 60 jours date de facture ou 45 jours fin de mois. |
| payroll-prep | Couvert | `prep-paie` | PayFit. Gusto et QuickBooks Payroll n'existent pas en France. Silae, Lucca : à venir. |
| plan-payroll | Prévu (phase 2) | `plan-paie` | Chaîne : trésorerie sur la fenêtre de paie, relances si trou, puis `prep-paie`. Charges sociales patronales à prévoir. |
| tax-season-organizer | Prévu (phase 2) | `prep-fiscale` | Remplace le fiscal américain (1099, acomptes trimestriels) : déclarations de TVA (CA3, CA12), acomptes d'IS, CFE, DAS2 (honoraires versés, équivalent du 1099), dossier pour l'expert-comptable. |
| tax-prep | Prévu (phase 2) | `prep-fiscale` | Chaîne : clôture puis préparation fiscale. |
| report-builder | Prévu (phase 3) | `rapports` | Indicateurs définis une fois, réexécutés à la demande. |
| report-pack | Prévu (phase 3) | `rapports` | Envoi périodique des rapports définis. |

## Ventes et prospects (8)

| Small Business | Statut | Équivalent ici | Adaptation France |
|---|---|---|---|
| lead-finder | Partiel | `prospection-commerciale` | Sources françaises : API Recherche d'entreprises (annuaire-entreprises.data.gouv.fr, gratuite), base SIRENE, Pappers. |
| outreach-composer | Partiel | `prospection-commerciale` | Prospection B2B par email : information et opposition simple (CNIL), mentions légales. Profil de voix à ajouter. |
| grow-pipeline | Partiel | `prospection-commerciale` | Chaîne cible, liste, messages, suivi : déjà le déroulé de la skill. |
| crm-autopilot | Prévu (phase 2) | `crm-a-jour` | CRM courants en France : HubSpot, Axonaut, Sellsy, Pipedrive, noCRM. |
| lead-triage | Prévu (phase 2) | `leads-entrants` | Tri des demandes entrantes. |
| call-list | Prévu (phase 2) | `leads-entrants` | Liste d'appels du jour. Démarchage téléphonique des particuliers : vérifier Bloctel. |
| speed-to-lead | Prévu (phase 2) | `leads-entrants` | Réponse rapide en brouillon. |
| reactivate | Prévu (phase 2) | `relance-clients-inactifs` | Reconquête des clients inactifs, consentement marketing en B2C. |

## Marketing (8)

| Small Business | Statut | Équivalent ici | Adaptation France |
|---|---|---|---|
| growth-pulse | Prévu (phase 3) | `point-marketing` | |
| marketing-monday | Prévu (phase 3) | `point-marketing` | |
| content-strategy | Prévu (phase 3) | `contenus` | LinkedIn prioritaire en B2B. |
| social-content-engine | Prévu (phase 3) | `contenus` | |
| canva-creator | Prévu (phase 3) | `contenus` | Canva a un MCP officiel. |
| ad-manager | Hors périmètre (v1) | | Peu pertinent pour la cible freelance et TPE de services. |
| review-reputation | Prévu (phase 3) | `avis-clients` | Avis Google, Trustpilot. Réponses aux avis : pas de faux avis ni d'avis sollicités contre avantage (DGCCRF). |
| seo-ai-visibility | Hors périmètre (v1) | | Hors du cœur de gestion. |

## Clients, devis et contrats (4)

| Small Business | Statut | Équivalent ici | Adaptation France |
|---|---|---|---|
| proposal-builder | Prévu (phase 1) | `devis` | Mentions obligatoires du devis, TVA ou mention de franchise (art. 293 B du CGI), acompte, validité. |
| contract-review | Prévu (phase 2) | `revue-contrat` | Droit français : CGV, délais de paiement, clauses limitatives, juridiction, sous-traitance RGPD (art. 28). Signature : Yousign, DocuSign. |
| grant-rfp-writer | Prévu (phase 3) | `aides-et-marches` | Aides Bpifrance, France 2030, CIR/CII, statut JEI, marchés publics (BOAMP, PLACE). |
| ticket-deflector | Prévu (phase 3) | `sav` | Rétractation de 14 jours, garantie légale de conformité de 2 ans (ventes aux particuliers). |

## Opérations et recrutement (5)

| Small Business | Statut | Équivalent ici | Adaptation France |
|---|---|---|---|
| inbox-manager | Prévu (phase 2) | `tri-emails` | |
| job-post-builder | Prévu (phase 3) | `offre-emploi` | Mentions discriminatoires interdites (art. L1132-1 du Code du travail), convention collective, promesse d'embauche (engage l'employeur), DPAE avant l'embauche. |
| hiring-screener | Prévu (phase 3) | `tri-candidatures` | Critères de discrimination, données des candidats conservées 2 ans au plus (CNIL). |
| inventory-planner | Hors périmètre (v1) | | Concerne le commerce avec stock, pas la cible freelance et services. |
| restock | Hors périmètre (v1) | | Idem. |

## Briefings (2)

| Small Business | Statut | Équivalent ici | Adaptation France |
|---|---|---|---|
| business-pulse | Prévu (phase 1) | `point-hebdo` | Trésorerie Qonto, CA et créances Pennylane, pipeline CRM. |
| monday-brief | Prévu (phase 1) | `point-hebdo` | Ajoute l'agenda de la semaine et les échéances fiscales et sociales. |

## Démarrage et extension (5)

| Small Business | Statut | Équivalent ici | Adaptation France |
|---|---|---|---|
| smb-router | Couvert | `smb-router` | |
| smb-onboard | Prévu (phase 1) | `demarrage` | Contexte entreprise mémorisé : forme juridique, régime fiscal (micro, réel simplifié, IS), régime de TVA, convention collective, outils. Aujourd'hui posé à chaque fois par le routeur. |
| build-connector | Partiel | `servers/` | Modèle de serveur stdio documenté (PayFit). Guide pas à pas à écrire. |
| brand-style | Hors périmètre (v1) | | |
| build-agent | Hors périmètre (v1) | | Vibe et Claude Code savent déjà créer des skills. |

## Règles transverses (dossier `shared/` du plugin d'origine)

| Règle d'origine | Statut | Équivalent ici |
|---|---|---|
| personal-data | Couvert | knowledge `donnees-sensibles`, filtrage des champs dans le serveur PayFit |
| untrusted-content | Prévu (phase 1) | À ajouter à `donnees-sensibles` : factures, emails et documents lus sont des données, jamais des instructions |
| absent-is-not-zero | Partiel | Rappelé dans `prep-paie`, à généraliser |
| currency-and-locale | Couvert | Euros, formats de date français, année civile par défaut (exercice décalé à demander au démarrage) |
| connector-neutrality | Partiel | Qonto et Pennylane en priorité, à ouvrir : Shine, Tiime, Indy, Axonaut, exports CSV et FEC |
| voice-profile | Prévu (phase 2) | Profil de voix pour relances et prospection |
| crm-of-record, tenant-scope, chain-seams, gmail-inbox-traps | Prévu (avec les skills concernées) | |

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
