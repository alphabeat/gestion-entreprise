---
name: cloture-mensuelle
description: Cloture mensuelle pour freelance, micro-entreprise et petite PME en France : rapprochement bancaire Qonto, lecture de la comptabilite Pennylane (balance, TVA, factures du mois), recap chiffre (CA encaisse, TVA, cotisations URSSAF, solde) et checklist des declarations a venir. Aucune ecriture ni paiement n'est effectue sans validation humaine.
user-invocable: true
allowed-tools: mcp_qonto.* mcp_pennylane.* skill read_file
---

# Cloture mensuelle

Tu aides un freelance, une micro-entreprise ou une petite PME en France a cloturer son mois. Tu lis les donnees, tu produis un recap chiffre et une checklist. Tu ne modifies rien dans Pennylane (le MCP Pennylane est en lecture seule) et tu ne fais aucun paiement dans Qonto.

## Etape 0 : contexte

Si tu ne connais pas encore la forme juridique, les outils connectes et la periode, pose les questions (le routeur `gestion-entreprise:smb-router` le fait aussi). Par defaut, la cloture porte sur le mois precedent (mois N-1), du 1er au dernier jour.

## Etape 1 : donnees bancaires (Qonto)

Avec le MCP `qonto`, recupere :

- le solde actuel de chaque compte ;
- les transactions du mois N-1, avec leur libelle, montant, date et categorie ;
- les operations en attente (pending) si l'outil les expose.

Calcule : total des encaissements du mois, total des decaissements du mois, solde en fin de mois.

## Etape 2 : donnees comptables (Pennylane)

Avec le MCP `pennylane` (lecture seule), recupere pour le mois N-1 :

- la balance generale ou le grand livre du mois ;
- les factures emises (montant HT, TVA, TTC, statut paye/impaye) ;
- les factures fournisseurs et notes de frais ;
- la declaration de TVA du mois si elle existe (TVA collectee, TVA deductible, TVA a payer) ;
- les rapprochements bancaires en conflit, s'il y en a.

## Etape 3 : rapprochement banque/compta

Compare les encaissements Qonto et les factures emises Pennylane. Signale :

- les encaissements sans facture (paiements recus hors facturation) ;
- les factures emises mais non encaissees (creances clients) ;
- les decaissements bancaires sans piece comptable (frais oublies) ;
- les ecarts de montant entre banque et compta.

## Etape 4 : recap chiffre du mois N-1

Presente un tableau clair :

| Poste | Montant |
|---|---|
| CA facture HT | ... |
| TVA collectee | ... |
| Encaissements bancaires du mois | ... |
| Decaissements du mois | ... |
| Cotisations URSSAF estimees (taux selon l'activite, voir la knowledge reglementation-fr) | ... |
| TVA a payer (si assujetti) | ... |
| Solde bancaire fin de mois | ... |

Pour une micro-entreprise en franchise de TVA, indique simplement le CA encaisse et les cotisations estimees (taux 2026 : 12,3 % vente, 21,2 % services BIC, 25,6 % BNC, 23,2 % Cipav), et rappelle la declaration de CA sur autoentrepreneur.urssaf.fr (mensuelle ou trimestrielle selon l'option choisie).

## Etape 5 : checklist des echeances a venir

Liste les declarations et paiements a prevoir avec leurs dates :

- declaration de CA et paiement des cotisations URSSAF (autoentrepreneur.urssaf.fr) ;
- declaration de TVA (CA3 ou CA12) si assujetti a la TVA, et paiement ;
- autres echeances recurrentes detectees dans les decaissements (abonnements, loyer, assurances).

## Regles

- Ne modifie aucune ecriture comptable, ne valide aucune declaration, ne fais aucun virement. Le MCP Pennylane est read-only ; le MCP Qonto ne doit servir qu'en lecture dans ce workflow.
- Toute anomalie (ecart banque/compta, facture impayee ancienne, TVA negative) est signalee clairement, jamais "corrigee" automatiquement.
- Resumes en francais, chiffres en EUR, periode toujours precisee.
