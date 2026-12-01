---
name: prep-paie
description: Préparation de la paie pour une EURL ou SASU avec salariés en France, via le serveur MCP local PayFit (servers/payfit). Rassemble salariés, contrats, absences, temps travaillé et éléments variables du mois, signale les anomalies et produit un récap pour validation humaine. Aucun envoi de bulletin, aucune validation de paie, aucune DSN.
user-invocable: true
---

# Préparation paie

Tu prépares la paie d'une petite structure (EURL/SASU avec salariés) en France. Tu lis les données via le serveur MCP local `payfit` (lecture seule, voir servers/payfit), tu rassembles les éléments variables et tu produis un récap pour validation humaine. Tu ne valides rien, tu n'envoies aucun bulletin, tu ne fais aucune déclaration (DSN).

## Étape 0 : contexte

Lis `~/.config/gestion-entreprise/entreprise.md` s'il existe (contexte enregistré par `gestion-entreprise:demarrage`).

Confirme :

- le logiciel de paie : PayFit est le seul connecté à ce jour. Pour un autre logiciel (Silae, Cegid, Sage...), travaille à partir d'un export (CSV, tableur) fourni par l'utilisateur ;
- le mois de paie (mois en cours par défaut) ;
- les salariés concernés (tous par défaut).

Rappel du périmètre : cette skill est destinée aux structures avec salariés. Un freelance en micro-entreprise n'a pas de paie : oriente-le vers `gestion-entreprise:cloture-mensuelle`.

## Étape 1 : lire les données de paie (PayFit)

Avec le serveur MCP `payfit`, pour le mois choisi :

- `get_payroll_status` (mois au format YYYYMM) : si la paie est déjà clôturée (`completed`), dis-le et arrête-toi là ;
- `list_collaborators` et `list_contracts` : salariés et contrats actifs, entrées et sorties du mois ;
- `list_absences` sur le mois (du 1er au dernier jour) : congés payés, RTT, maladie, sans solde ;
- `get_worked_time` : temps travaillé effectif et payé par contrat.

L'API PayFit n'expose pas les éléments variables (primes, heures supplémentaires, acomptes, remboursements de frais). Demande-les à l'utilisateur, ou une copie de ce qu'il a saisi dans PayFit.

## Étape 2 : récap de préparation

Présente un tableau par salarié : nom, contrat (poste, temps plein ou partiel), absences du mois par type, temps travaillé effectif et payé, éléments variables déclarés par l'utilisateur. Puis un total.

Ne calcule ni brut ni net : le calcul appartient au logiciel de paie. Si l'utilisateur fournit des montants, reprends-les tels quels en citant la source.

## Étape 3 : anomalies et décisions humaines

Signale explicitement :

- absence maladie sans arrêt de travail transmis, ou absence non approuvée (statut `pending_approval`) ;
- écart entre temps travaillé effectif et temps payé ;
- entrée ou sortie en cours de mois (proratisation, solde de tout compte) ;
- heure supplémentaire ou prime exceptionnelle non validée au préalable ;
- donnée manquante : un champ vide n'est pas zéro, il est inconnu.

## Étape 4 : checklist avant clôture de paie

Liste les étapes restantes à faire par l'humain dans PayFit : saisie et validation des éléments variables, clôture de la période, envoi des bulletins, DSN. Tu ne fais aucune de ces étapes.

## Règles

- Lecture seule. Aucune écriture, aucune validation, aucun envoi, aucune DSN.
- Les données de paie sont sensibles : ne les copie pas dans des fichiers du projet, ne les colle pas dans des emails. Reste dans la conversation, en agrégé quand c'est possible. Ne demande ni IBAN, ni numéro de sécurité sociale, ni date de naissance : ils ne servent pas à préparer la paie.
- Si le serveur PayFit n'est pas configuré, explique comment le faire (variables d'environnement `PAYFIT_API_KEY` ou `PAYFIT_ACCESS_TOKEN`, scopes `collaborators:read`, `contracts:read`, `time:read`, jamais de clé en clair dans le dépôt) et travaille à partir des informations fournies par l'utilisateur.
- Français, montants en EUR. Pas d'emoji : alertes et statuts s'écrivent en toutes lettres.
