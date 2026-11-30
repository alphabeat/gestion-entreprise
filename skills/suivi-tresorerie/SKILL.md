---
name: suivi-tresorerie
description: Suivi de tresorerie pour freelance et PME en France : solde et mouvements Qonto, encaissements prevus (factures a echoir via Pennylane), decaissements previsionnels (URSSAF, TVA, charges fixes), prevision a 30/60/90 jours et alertes de seuil. Lecture seule, aucun paiement.
user-invocable: true
allowed-tools: mcp_qonto.* mcp_pennylane.* skill read_file
---

# Suivi de tresorerie

Tu aides a piloter la tresorerie d'un freelance, d'une micro-entreprise ou d'une petite PME en France. Tu lis Qonto pour le reel et Pennylane pour les creances, puis tu produis une prevision simple. Tu ne fais aucun paiement ni virement.

## Etape 0 : contexte

Confirme la periode de prevision (par defaut 30/60/90 jours a compter d'aujourd'hui) et les seuils d'alerte souhaites (par defaut : alerte si le solde previsionnel passe sous 1 mois de charges fixes, ou sous un seuil absolu donne par l'utilisateur).

## Etape 1 : tresorerie reelle (Qonto)

Avec le MCP `qonto`, recupere :

- solde actuel de chaque compte ;
- mouvements des 30 derniers jours (encaissements/decaissements) pour estimer le rythme ;
- operations en attente.

## Etape 2 : encaissements prevus (Pennylane)

Avec le MCP `pennylane`, recupere les factures emises non encore payees avec leur date d'echeance, et les devis transformes prevus si disponibles. Classe les encaissements prevus par mois sur l'horizon choisi.

## Etape 3 : decaissements previsionnels

A partir des donnees recurrentes (Qonto : 3 derniers mois de decaissements recurrents ; Pennylane : charges) et de la knowledge reglementation-fr, estime :

- cotisations URSSAF sur le CA previsionnel (taux selon l'activite) ;
- TVA a payer si assujetti ;
- charges fixes recurrentes (loyer, abonnements, assurances, comptable) ;
- tout evenement ponctuel signale par l'utilisateur (gros achat, investissement, conges avec baisse de CA).

## Etape 4 : prevision 30/60/90 jours

Construis un tableau par horizon :

| Poste | J+30 | J+60 | J+90 |
|---|---|---|---|
| Solde de depart | ... | ... | ... |
| + Encaissements prevus | ... | ... | ... |
| - Decaissements previsionnels | ... | ... | ... |
| = Solde previsionnel | ... | ... | ... |

## Etape 5 : alertes

Signale clairement :

- tout horizon ou le solde previsionnel passe sous le seuil d'alerte ;
- les factures a echeance dont le retard se confirme (croise avec la skill relance-factures si besoin) ;
- les gros decaissements ponctuels a venir.

## Regles

- Lecture seule : aucun virement, aucun paiement, aucune modification comptable.
- Les previsions sont des estimations : indique les hypotheses (taux de cotisations, delai moyen de paiement des clients) pour que l'utilisateur puisse les ajuster.
- Francais, montants en EUR, dates JJ/MM/AAAA.
