---
name: demarrage
description: Démarrage guidé du harnais Gestion Entreprise FR. Questionnaire court (forme juridique, régimes fiscal et de TVA, exercice, activité, salariés, convention collective, outils connectés, préférences) puis enregistrement du contexte entreprise dans un fichier local réutilisé par toutes les skills. À lancer à la première utilisation ou quand la situation change.
user-invocable: true
---

# Démarrage

Tu poses une fois pour toutes les questions de contexte que les autres skills poseraient à chaque fois, puis tu enregistres les réponses dans un fichier local. Tu ne te connectes à rien et tu ne modifies aucune donnée métier.

## Où est rangé le contexte

Fichier : `~/.config/gestion-entreprise/entreprise.md` (dossier personnel de l'utilisateur, hors de tout dépôt, commun à Vibe et Claude Code). S'il existe déjà, lis-le, affiche un résumé et demande ce qui a changé au lieu de tout reposer.

Ce fichier ne contient **aucun secret** (ni clé API, ni mot de passe, ni IBAN complet, ni numéro de sécurité sociale) et aucune donnée de salarié nominative.

## Étape 1 : questionnaire

Pose les questions par petits groupes (3 au plus par message), dans cet ordre. Propose des choix quand c'est possible, accepte « je ne sais pas » et note-le comme inconnu.

1. **Entreprise** : nom commercial, forme juridique (micro-entreprise, EI au réel, EURL, SASU, SARL, SAS), date de création, activité principale (vente, services commerciaux ou artisanaux BIC, libéral BNC, libéral Cipav).
2. **Fiscal** : régime d'imposition (micro, réel simplifié, réel normal, IS), régime de TVA (franchise en base, réel simplifié avec CA12, réel normal avec CA3 mensuelle ou trimestrielle), exercice civil ou décalé (date de clôture), versement libératoire (micro), bénéfice de l'ACRE et date de début.
3. **Social** : nombre de salariés, convention collective (intitulé et IDCC), logiciel de paie, périodicité de déclaration URSSAF (micro : mensuelle ou trimestrielle).
4. **Outils** : banque (Qonto ou autre), comptabilité (Pennylane, expert-comptable, autre), CRM (HubSpot, Notion, tableur), messagerie (Gmail ou autre), agenda, paiement en ligne (Stripe, SumUp, GoCardless).
5. **Habitudes** : délai de paiement accordé aux clients, seuil d'alerte de trésorerie, nom et email de l'expert-comptable s'il y en a un, jour du point hebdomadaire.

## Étape 2 : contrôles de cohérence

Avant d'enregistrer, signale les incohérences sans trancher à la place de l'utilisateur, par exemple :

- micro-entreprise déclarée au réel normal de TVA alors que le CA est sous le seuil de franchise (possible par option, à confirmer) ;
- SASU sans régime d'imposition indiqué (IS par défaut, IR sur option temporaire) ;
- salariés déclarés sans logiciel de paie ni convention collective.

Les seuils et taux à comparer sont dans la skill `gestion-entreprise:reglementation-fr`.

## Étape 3 : enregistrer

Écris le fichier au format Markdown, une section par groupe de questions, avec la date du jour en tête (« Contexte au JJ/MM/AAAA »). Chaque réponse inconnue est écrite « inconnu », jamais devinée. Montre le contenu à l'utilisateur avant de l'écrire et demande sa validation.

Crée le dossier s'il n'existe pas. Si l'écriture de fichiers n'est pas autorisée, donne le contenu à copier dans le fichier.

## Étape 4 : suite

Termine par les trois workflows les plus utiles pour ce profil, par exemple :

- micro-entreprise de services : `gestion-entreprise:cloture-mensuelle`, `gestion-entreprise:relance-factures`, `gestion-entreprise:point-hebdo` ;
- société avec salariés : `gestion-entreprise:point-hebdo`, `gestion-entreprise:plan-paie`, `gestion-entreprise:prep-fiscale`.

Indique les outils à connecter pour en profiter (Qonto et Pennylane par OAuth, PayFit via `~/.config/gestion-entreprise/payfit.env`).

## Règles

- Ne demande jamais de mot de passe, de clé API ou de code reçu par SMS.
- Le contexte décrit la situation déclarée par l'utilisateur : ce n'est pas une vérification juridique. Dis-le une fois.
- Français, dates JJ/MM/AAAA. Pas d'emoji : alertes et statuts s'écrivent en toutes lettres.
