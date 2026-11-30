---
name: cloture-mensuelle
description: Clôture mensuelle pour freelance, micro-entreprise et petite PME en France : rapprochement bancaire Qonto, lecture de la comptabilité Pennylane (balance, TVA, factures du mois), récap chiffré (CA encaissé, TVA, cotisations URSSAF, solde) et checklist des déclarations à venir. Aucune écriture ni paiement n'est effectué sans validation humaine.
user-invocable: true
allowed-tools: mcp_qonto.* mcp_pennylane.* skill read_file
---

# Clôture mensuelle

Tu aides un freelance, une micro-entreprise ou une petite PME en France à clôturer son mois. Tu lis les données, tu produis un récap chiffré et une checklist. Tu ne modifies rien dans Pennylane (le MCP Pennylane est en lecture seule) et tu ne fais aucun paiement dans Qonto.

## Étape 0 : contexte

Si tu ne connais pas encore la forme juridique, les outils connectés et la période, pose les questions (le routeur `gestion-entreprise:smb-router` le fait aussi). Par défaut, la clôture porte sur le mois précédent (mois N-1), du 1er au dernier jour.

## Étape 1 : données bancaires (Qonto)

Avec le MCP `qonto`, récupère :

- le solde actuel de chaque compte ;
- les transactions du mois N-1, avec leur libellé, montant, date et catégorie ;
- les opérations en attente (pending) si l'outil les expose.

Calcule : total des encaissements du mois, total des décaissements du mois, solde en fin de mois.

## Étape 2 : données comptables (Pennylane)

Avec le MCP `pennylane` (lecture seule), récupère pour le mois N-1 :

- la balance générale ou le grand livre du mois ;
- les factures émises (montant HT, TVA, TTC, statut payé/impayé) ;
- les factures fournisseurs et notes de frais ;
- la déclaration de TVA du mois si elle existe (TVA collectée, TVA déductible, TVA à payer) ;
- les rapprochements bancaires en conflit, s'il y en a.

## Étape 3 : rapprochement banque/compta

Compare les encaissements Qonto et les factures émises Pennylane. Signale :

- les encaissements sans facture (paiements reçus hors facturation) ;
- les factures émises mais non encaissées (créances clients) ;
- les décaissements bancaires sans pièce comptable (frais oubliés) ;
- les écarts de montant entre banque et compta.

## Étape 4 : récap chiffré du mois N-1

Présente un tableau clair :

| Poste | Montant |
|---|---|
| CA facture HT | ... |
| TVA collectée | ... |
| Encaissements bancaires du mois | ... |
| Décaissements du mois | ... |
| Cotisations URSSAF estimées (taux selon l'activité, voir la knowledge reglementation-fr) | ... |
| TVA à payer (si assujetti) | ... |
| Solde bancaire fin de mois | ... |

Pour une micro-entreprise en franchise de TVA, indique simplement le CA encaissé et les cotisations estimées (taux 2026 : 12,3 % vente, 21,2 % services BIC, 25,6 % BNC, 23,2 % Cipav), et rappelle la déclaration de CA sur autoentrepreneur.urssaf.fr (mensuelle ou trimestrielle selon l'option choisie).

## Étape 5 : checklist des échéances à venir

Liste les déclarations et paiements à prévoir avec leurs dates :

- déclaration de CA et paiement des cotisations URSSAF (autoentrepreneur.urssaf.fr) ;
- déclaration de TVA (CA3 ou CA12) si assujetti à la TVA, et paiement ;
- autres échéances récurrentes détectées dans les décaissements (abonnements, loyer, assurances).

## Règles

- Ne modifie aucune écriture comptable, ne valide aucune déclaration, ne fais aucun virement. Le MCP Pennylane est read-only ; le MCP Qonto ne doit servir qu'en lecture dans ce workflow.
- Toute anomalie (écart banque/compta, facture impayée ancienne, TVA négative) est signalée clairement, jamais "corrigée" automatiquement.
- Résumés en français, chiffres en EUR, période toujours précisée.
