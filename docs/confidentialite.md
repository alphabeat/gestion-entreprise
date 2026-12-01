# Politique de confidentialité

Plugin `gestion-entreprise` pour Claude Code, Cowork et Mistral Vibe. Dernière mise à jour : 01/12/2026.

## En bref

L'éditeur du plugin ne collecte, ne reçoit et ne conserve **aucune donnée** des utilisateurs. Le plugin est un ensemble d'instructions (skills), de règles de sécurité (hooks) et d'un petit serveur local. Il s'exécute sur votre poste, dans l'assistant IA que vous utilisez, et parle directement aux services que vous connectez vous-même.

## Éditeur

Julien Kilo, éditeur indépendant (https://julienkilo.com). Contact pour toute question sur cette politique : ouvrir une demande sur https://github.com/alphabeat/gestion-entreprise/issues (mention « confidentialité »), ou par le formulaire de contact de julienkilo.com.

## Flux de données

| Flux | Données | Chemin | Rôle de l'éditeur |
|---|---|---|---|
| Qonto | soldes, transactions, bénéficiaires | votre assistant vers `mcp.qonto.com`, connexion OAuth avec votre compte Qonto | aucun accès |
| Pennylane | factures, écritures, clients, fournisseurs | votre assistant vers `mcp.pennylane.com`, connexion OAuth | aucun accès |
| PayFit | salariés, contrats, absences, temps de travail | serveur local du plugin, sur votre poste, vers l'API PayFit avec votre clé | aucun accès |
| HubSpot, Notion, Gmail, Google Calendar | contacts, affaires, pages, emails, agenda | connecteurs de votre compte Claude ou Vibe, ou serveur que vous ajoutez | aucun accès |
| Assistant IA (Anthropic ou Mistral) | conversation, y compris les données lues par les outils | selon les conditions du fournisseur de l'assistant | aucun accès |

Les données lues par les outils passent dans la conversation avec l'assistant IA. Leur traitement relève alors de la politique de confidentialité de ce fournisseur (Anthropic pour Claude, Mistral AI pour Vibe) et des réglages de votre compte.

## Ce que le plugin enregistre sur votre poste

Uniquement si vous le demandez, dans `~/.config/gestion-entreprise/` (votre dossier personnel, hors de tout dépôt) :

- `entreprise.md` : contexte de l'entreprise (forme juridique, régimes, outils), sans secret ;
- `voix.md` : règles de style d'écriture ;
- `rapports.md`, `sav.md` : définitions d'indicateurs et réponses types ;
- `payfit.env` : votre clé API PayFit, lisible par vous seul.

Vous pouvez supprimer ces fichiers à tout moment. Aucun n'est transmis à l'éditeur.

## Minimisation

- Lecture seule par défaut : un garde-fou refuse les virements, paiements et suppressions, et les envois d'emails passent par des brouillons.
- Le serveur PayFit retire de ses réponses l'IBAN, le numéro de sécurité sociale, la date de naissance, la nationalité, l'adresse et le téléphone des salariés.
- Les skills demandent de ne pas copier les données de paie ou de candidats dans des fichiers.

## RGPD

Pour les données personnelles de vos clients, salariés ou candidats que vous traitez avec le plugin, **vous restez responsable de traitement**. L'éditeur n'est pas sous-traitant au sens de l'article 28 du RGPD, puisqu'il ne traite aucune de ces données. Les fournisseurs des services connectés (Qonto, Pennylane, PayFit, HubSpot, Google, Notion) et de l'assistant IA ont leurs propres engagements.

Pour exercer vos droits sur les données conservées par ces services, adressez-vous à chacun d'eux.

## Modifications

Toute modification de cette politique est publiée dans ce fichier et signalée dans le [CHANGELOG](../CHANGELOG.md).
