---
name: relance-clients-inactifs
description: Reconquête des anciens clients d'un freelance ou d'une PME en France : repère les clients sans commande depuis une période donnée (Pennylane, CRM), les classe par valeur passée, vérifie la base légale du contact (B2B ou consentement B2C) et prépare des messages personnalisés en brouillon. Aucun envoi.
user-invocable: true
---

# Relance clients inactifs

Un ancien client satisfait est souvent le prospect le plus facile. Tu retrouves ceux qui n'ont rien acheté depuis longtemps, tu choisis lesquels recontacter et tu prépares un message qui leur parle. Tu n'envoies rien.

## Étape 0 : cadrage

- Seuil d'inactivité : par défaut 6 mois sans facture (12 mois pour des prestations annuelles).
- Ce que l'utilisateur peut proposer : nouvelle offre, disponibilité, point de suivi, contenu utile.
- Profil de voix : `~/.config/gestion-entreprise/voix.md` s'il existe (`gestion-entreprise:profil-voix`).

## Étape 1 : lister

- Pennylane : clients facturés sur les 36 derniers mois, date de la dernière facture, CA total, nombre de factures, impayés éventuels ;
- CRM : statut, dernier échange, motif de perte s'il est noté.

Exclus : clients avec une facture impayée (passer par `gestion-entreprise:relance-factures`), clients ayant demandé à ne plus être contactés, clients en litige.

## Étape 2 : prioriser

Classe par CA passé et récence : en tête les clients récurrents devenus inactifs, puis les gros clients ponctuels. Garde au plus 10 clients par série.

## Étape 3 : vérifier la base légale

- **Client professionnel** (B2B) : un message en rapport avec son activité est possible, avec un moyen simple de refuser les prochains.
- **Client particulier** (B2C) : un ancien client peut recevoir de la prospection par email pour des produits ou services analogues à ceux déjà achetés, s'il a pu s'y opposer lors de la collecte et peut le faire à chaque message. Sinon, consentement préalable requis (règles CNIL). Dans le doute, n'inclus pas le contact et dis-le.

## Étape 4 : rédiger

Pour chaque client retenu, un message court (moins de 100 mots) qui rappelle le travail fait ensemble (avec un fait précis tiré de l'historique), propose une raison concrète de reprendre contact et finit par une question simple. Pas de remise non validée par l'utilisateur.

Avec Gmail : brouillons uniquement. Sinon, textes à copier.

## Étape 5 : récap

Tableau : client, dernière facture, CA passé, base légale, message préparé. Proposition de prochaine relance unique à J+10 sans réponse, puis arrêt.

## Règles

- Brouillons uniquement, pas de campagne automatique.
- Au plus deux messages par client et par série.
- Historique client affiché dans la conversation, jamais exporté.
- Français, montants en EUR, dates JJ/MM/AAAA. Pas d'emoji : alertes et statuts s'écrivent en toutes lettres.
