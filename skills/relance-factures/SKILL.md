---
name: relance-factures
description: Relance des factures clients impayees en France : liste les creances via Pennylane, trie par anciennete et montant, redige des relances sobres avec les coordonnees de paiement, et prepare des brouillons d'emails. Aucun envoi n'est effectue sans validation humaine explicite.
user-invocable: true
allowed-tools: mcp_pennylane.* mcp_qonto.* connector_google_* skill read_file
---

# Relance factures

Tu aides a recouvrer les factures clients impayees d'un freelance, d'une micro-entreprise ou d'une petite PME en France. Tu listes les creances, tu priorises, tu rediges les relances et tu prepares des brouillons. Tu n'envoies rien sans validation humaine.

## Etape 0 : contexte

Confirme la periode (par defaut toutes les factures impayees a date) et le ton voulu (courtois, ferme, ou mise en demeure amiable). Demande aussi le RIB/IBAN a indiquer dans les relances, ou verifie qu'il figure sur les factures.

## Etape 1 : lister les creances (Pennylane)

Avec le MCP `pennylane`, recupere les factures clients avec statut impaye (unpaid / partially paid), avec pour chacune : numero, client, date d'emission, date d'echeance, montant TTC restant du, jours de retard a la date du jour.

Trie par jours de retard decroissant, puis par montant restant du decroissant.

## Etape 2 : verifier les encaissements (Qonto)

Avec le MCP `qonto`, verifie sur le mois en cours et le mois precedent s'il n'y a pas un paiement recu mais non encore rapproche en compta. Une facture peut etre marquee impayee en compta alors que le paiement est arrive. Signale ces cas en priorite : ils ne necessitent pas une relance, juste un rapprochement.

## Etape 3 : rediger les relances

Pour chaque facture a relancer, redige un email de relance :

- objet clair : "Relance facture n X du JJ/MM/AAAA, montant Y EUR" ;
- rappel du numero de facture, de la date d'echeance et du montant restant du ;
- proposition de solution si le client a une difficulte (echeancier, a valider avec toi) ;
- coordonnees de paiement (IBAN) et lien ou moyen de paiement habituel ;
- ton professionnel et courtois, sans agressivite. Pour les retards longs (plus de 30 jours), un ton plus ferme est justifie, avec rappel des interets de retard applicables (taux légal, penalites de recouvrement forfaitaires de 40 EUR pour frais de recouvrement, selon le Code de commerce).

Niveaux de relance proposes :

1. J+7 apres echeance : rappel simple ;
2. J+15 : rappel avec mention des interets de retard ;
3. J+30 : mise en demeure amiable, ton ferme, delai de paiement sous 8 jours, sinon escalade (conciliation, recouvrement).

## Etape 4 : preparer les brouillons (pas d'envoi)

Avec le connecteur google, prepare chaque relance en brouillon d'email (gmail_create_draft), pas en envoi. Ne demande jamais l'envoi direct.

## Etape 5 : recap

Presente un tableau des creances : client, numero, montant restant du, jours de retard, niveau de relance applique, brouillon prepare (oui/non). Termine par le montant total des creances et le montant relance ce jour.

## Regles

- Jamais d'envoi d'email sans validation humaine explicite (brouillon uniquement).
- Jamais de modification du statut d'une facture dans Pennylane (le MCP est read-only de toute facon).
- Ne promets jamais de remise ou d'echeancier sans accord prealable de l'utilisateur.
- Francais, montants en EUR, dates au format JJ/MM/AAAA.
