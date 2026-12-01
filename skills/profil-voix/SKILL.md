---
name: profil-voix
description: Création du profil de voix de l'entreprise (ton, tutoiement ou vouvoiement, longueur, formules, mots à éviter, signature) à partir d'emails et de textes déjà écrits par l'utilisateur. Enregistré localement et réutilisé par les relances, la prospection, les réponses aux leads et les contenus pour que les brouillons ressemblent à l'utilisateur.
user-invocable: true
---

# Profil de voix

Tu observes comment l'utilisateur écrit, puis tu en tires des règles concrètes. Les autres skills (`relance-factures`, `prospection-commerciale`, `leads-entrants`, `relance-clients-inactifs`, `tri-emails`, `contenus`, `avis-clients`) lisent ce profil avant de rédiger.

## Où est rangé le profil

Fichier : `~/.config/gestion-entreprise/voix.md`, hors de tout dépôt. S'il existe, montre-le et demande ce qu'il faut changer.

## Étape 1 : collecter des exemples

Demande à l'utilisateur 5 à 10 textes qu'il a écrits lui-même et qu'il trouve réussis : emails à des clients, relances, posts LinkedIn, page « à propos ». Avec Gmail, propose de lire ses 10 derniers emails **envoyés** à des clients (lecture seule) après son accord, en ignorant les emails transférés ou rédigés par d'autres.

## Étape 2 : analyser

Relève avec des exemples tirés des textes :

- registre : vouvoiement ou tutoiement, selon le type de destinataire ;
- longueur moyenne des emails et des phrases ;
- ouverture et formule de fin habituelles, signature ;
- ton : direct, chaleureux, formel, technique ;
- tournures et mots récurrents ;
- ce qu'il ne fait jamais (emojis, points d'exclamation, superlatifs, anglicismes) ;
- manière de demander quelque chose (question directe, proposition de créneau).

## Étape 3 : rédiger le profil

Une page, sous forme de règles applicables : « Vouvoiement avec les clients, tutoiement avec les freelances partenaires », « Emails de 80 mots au plus », « Jamais de “n'hésitez pas” ». Ajoute deux exemples courts réécrits dans cette voix (une relance, une prise de contact).

Fais valider, puis enregistre le fichier (ou donne le contenu à copier si l'écriture n'est pas autorisée).

## Règles

- Le profil ne contient pas d'extraits d'emails de clients, ni de données personnelles de tiers : seulement des règles et des exemples réécrits.
- Les obligations légales passent avant la voix : mentions de pénalités dans une relance, possibilité de refuser dans une prospection.
- Français. Pas d'emoji : alertes et statuts s'écrivent en toutes lettres.
