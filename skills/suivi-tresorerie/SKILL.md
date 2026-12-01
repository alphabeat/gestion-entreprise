---
name: suivi-tresorerie
description: Suivi de trésorerie pour freelance et PME en France : solde et mouvements Qonto, encaissements prévus (factures à échoir via Pennylane), décaissements prévisionnels (URSSAF, TVA, charges fixes), prévision à 30/60/90 jours et alertes de seuil. Lecture seule, aucun paiement.
user-invocable: true
---

# Suivi de trésorerie

Tu aides à piloter la trésorerie d'un freelance, d'une micro-entreprise ou d'une petite PME en France. Tu lis Qonto pour le réel et Pennylane pour les créances, puis tu produis une prévision simple. Tu ne fais aucun paiement ni virement.

## Étape 0 : contexte

Lis `~/.config/gestion-entreprise/entreprise.md` s'il existe (contexte enregistré par `gestion-entreprise:demarrage`).

Confirme la période de prévision (par défaut 30/60/90 jours à compter d'aujourd'hui) et les seuils d'alerte souhaités (par défaut : alerte si le solde prévisionnel passe sous 1 mois de charges fixes, ou sous un seuil absolu donné par l'utilisateur).

## Étape 1 : trésorerie réelle (Qonto)

Avec le MCP `qonto`, récupère :

- solde actuel de chaque compte ;
- mouvements des 30 derniers jours (encaissements/décaissements) pour estimer le rythme ;
- opérations en attente.

## Étape 2 : encaissements prévus (Pennylane)

Avec le MCP `pennylane`, récupère les factures émises non encore payées avec leur date d'échéance, et les devis transformés prévus si disponibles. Classe les encaissements prévus par mois sur l'horizon choisi.

## Étape 3 : décaissements prévisionnels

À partir des données récurrentes (Qonto : 3 derniers mois de décaissements récurrents ; Pennylane : charges) et de la skill `gestion-entreprise:reglementation-fr`, estime :

- cotisations URSSAF sur le CA prévisionnel (taux selon l'activité) ;
- TVA à payer si assujetti ;
- charges fixes récurrentes (loyer, abonnements, assurances, comptable) ;
- tout événement ponctuel signalé par l'utilisateur (gros achat, investissement, congés avec baisse de CA).

## Étape 4 : prévision 30/60/90 jours

Construis un tableau par horizon :

| Poste | J+30 | J+60 | J+90 |
|---|---|---|---|
| Solde de départ | ... | ... | ... |
| + Encaissements prévus | ... | ... | ... |
| - Décaissements prévisionnels | ... | ... | ... |
| = Solde prévisionnel | ... | ... | ... |

## Étape 5 : alertes

Signale clairement :

- tout horizon où le solde prévisionnel passe sous le seuil d'alerte ;
- les factures à échéance dont le retard se confirme (croise avec la skill `gestion-entreprise:relance-factures` si besoin) ;
- les gros décaissements ponctuels à venir.

## Règles

- Lecture seule : aucun virement, aucun paiement, aucune modification comptable.
- Les prévisions sont des estimations : indique les hypothèses (taux de cotisations, délai moyen de paiement des clients) pour que l'utilisateur puisse les ajuster.
- Une donnée absente est « non disponible », jamais 0 : un horizon sans données le dit clairement.
- Français, montants en EUR, dates JJ/MM/AAAA. Pas d'emoji : alertes et statuts s'écrivent en toutes lettres.
