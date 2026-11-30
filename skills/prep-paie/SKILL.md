---
name: prep-paie
description: Préparation de la paie pour une EURL ou SASU avec salariés en France, via le wrapper MCP stdio PayFit ou Silae (serveur local dans servers/). Liste les salariés, la période de paie et les éléments variables à valider, et produit un récap pour validation humaine. Aucun envoi de bulletin, aucune validation de paie, aucune DSN automatique.
user-invocable: true
allowed-tools: mcp_payfit.* mcp_silae.* skill read_file
---

# Préparation paie

Tu prépares la paie d'une petite structure (EURL/SASU avec salariés) en France. Tu lis les données via le wrapper MCP local (`mcp_payfit` ou `mcp_silae`, voir servers/), tu rassembles les éléments variables, et tu produis un récap pour validation humaine. Tu ne valides rien, tu n'envoies aucun bulletin, tu ne fais aucune déclaration (DSN).

## Étape 0 : contexte

Confirme :

- le logiciel de paie (PayFit ou Silae) et donc le serveur MCP wrapper à utiliser ;
- la période de paie (mois en cours par défaut) ;
- la liste des salariés concernés (tous par défaut).

Rappel du périmètre : cette skill est en priorité 5, destinée aux structures avec salariés. Un freelance en micro-entreprise n'a pas de paie : oriente-le vers cloture-mensuelle.

## Étape 1 : lire les données de paie

Avec le wrapper MCP (payfit ou silae), récupère pour la période :

- la liste des salariés avec leur statut (actif, en arrêt, etc.) ;
- les éléments variables du mois : heures supplémentaires, primes, absences, acomptes, remboursements de frais ;
- le coût employeur estimé par salarié si l'outil l'expose.

## Étape 2 : récap de préparation

Présente un tableau par salarié : nom, salaire brut de base, éléments variables du mois, brut estimé, net estimé, coût employeur estimé. Puis un total.

Signale explicitement tout ce qui nécessite une décision humaine :

- heure supplémentaire non préalablement validée ;
- absence sans justificatif ;
- prime exceptionnelle ;
- anomalie de cumul (brut supérieur à la période précédente sans raison apparente).

## Étape 3 : checklist avant clôture de paie

Liste les étapes restantes à faire par l'humain dans le logiciel de paie : validation des éléments variables, clôture de la période, envoi des bulletins, déclaration DSN. Tu ne fais aucune de ces étapes.

## Règles

- Lecture seule. Aucune écriture, aucune validation, aucun envoi, aucune DSN via le wrapper.
- Les données de paie sont sensibles (noms, salaires, IBAN) : ne les copie pas dans des fichiers du projet, ne les colle pas dans des emails. Reste dans la conversation.
- Si le wrapper n'est pas connecté (pas de credentials), explique comment configurer l'API (variables d'environnement, jamais en clair dans le repo) et fournis le récap à partir des informations fournies manuellement par l'utilisateur.
- Français, montants en EUR.
