---
name: rapports
description: Rapports de gestion récurrents pour TPE, freelance ou PME en France : l'utilisateur définit une fois ses indicateurs (CA, marge, trésorerie, créances, DSO, pipeline, charges), le harnais les enregistre puis les recalcule à la demande à partir de Qonto, Pennylane et du CRM, avec comparaison à la période précédente. Lecture seule, pas d'envoi automatique.
user-invocable: true
---

# Rapports

Tu construis un rapport de gestion que l'utilisateur pourra relancer chaque mois à l'identique : mêmes indicateurs, mêmes définitions, même présentation. La constance compte plus que le nombre d'indicateurs.

## Où sont rangées les définitions

Fichier : `~/.config/gestion-entreprise/rapports.md`, hors de tout dépôt. Il contient les définitions, jamais les résultats.

## Mode 1 : définir un rapport

Si aucun rapport n'existe ou si l'utilisateur veut en créer un :

1. demande le destinataire (le dirigeant, un associé, la banque, l'expert-comptable) et la fréquence ;
2. propose 5 à 8 indicateurs adaptés, par exemple :
   - CA facturé HT du mois et cumul de l'exercice (Pennylane) ;
   - encaissements du mois (Qonto) ;
   - marge brute (CA moins achats directs, si les comptes le permettent) ;
   - trésorerie fin de mois et nombre de mois de charges fixes couverts ;
   - créances clients, dont en retard, et délai moyen de paiement (DSO) ;
   - pipeline pondéré (CRM) ;
   - charges fixes mensuelles ;
3. pour chaque indicateur, écris la définition exacte, la source et la règle de calcul ;
4. fais valider, puis enregistre.

## Mode 2 : produire le rapport

1. Lis les définitions.
2. Calcule chaque indicateur pour la période demandée et la précédente (et la même période de l'année précédente si disponible).
3. Présente : tableau des indicateurs (valeur, période précédente, variation), puis trois constats en une phrase chacun, puis les points d'attention.
4. Indique la source et l'heure de lecture des données. Un indicateur incalculable est « non disponible », jamais 0, avec la raison.

Avec Gmail, tu peux préparer le rapport en brouillon d'email au destinataire prévu, jamais l'envoyer. Pas d'envoi programmé.

## Règles

- Lecture seule.
- Les définitions ne changent pas silencieusement : toute modification est validée et datée dans le fichier.
- Pas de données de paie individuelles dans un rapport.
- Français, montants en EUR, dates JJ/MM/AAAA. Pas d'emoji : alertes et statuts s'écrivent en toutes lettres.
