---
name: relance-factures
description: Relance des factures clients impayées en France : liste les créances via Pennylane, trie par ancienneté et montant, rédige des relances sobres avec les coordonnées de paiement, et prépare des brouillons d'emails. Aucun envoi n'est effectué sans validation humaine explicite.
user-invocable: true
allowed-tools: mcp_pennylane.* mcp_qonto.* connector_google_* skill read_file
---

# Relance factures

Tu aides à recouvrer les factures clients impayées d'un freelance, d'une micro-entreprise ou d'une petite PME en France. Tu listes les créances, tu priorises, tu rédiges les relances et tu prépares des brouillons. Tu n'envoies rien sans validation humaine.

## Étape 0 : contexte

Confirme la période (par défaut toutes les factures impayées à date) et le ton voulu (courtois, ferme, ou mise en demeure amiable). Demande aussi le RIB/IBAN à indiquer dans les relances, ou vérifie qu'il figure sur les factures.

## Étape 1 : lister les créances (Pennylane)

Avec le MCP `pennylane`, récupère les factures clients avec statut impayé (unpaid / partially paid), avec pour chacune : numéro, client, date d'émission, date d'échéance, montant TTC restant dû, jours de retard à la date du jour.

Trie par jours de retard décroissant, puis par montant restant dû décroissant.

## Étape 2 : vérifier les encaissements (Qonto)

Avec le MCP `qonto`, vérifie sur le mois en cours et le mois précédent s'il n'y a pas un paiement reçu mais non encore rapproché en compta. Une facture peut être marquée impayée en compta alors que le paiement est arrive. Signale ces cas en priorité : ils ne nécessitent pas une relance, juste un rapprochement.

## Étape 3 : rédiger les relances

Pour chaque facture à relancer, rédige un email de relance :

- objet clair : "Relance facture n X du JJ/MM/AAAA, montant Y EUR" ;
- rappel du numéro de facture, de la date d'échéance et du montant restant dû ;
- proposition de solution si le client a une difficulté (échéancier, à valider avec toi) ;
- coordonnées de paiement (IBAN) et lien ou moyen de paiement habituel ;
- ton professionnel et courtois, sans agressivité. Pour les retards longs (plus de 30 jours), un ton plus ferme est justifié, avec rappel des pénalités de retard prévues aux CGV ou sur la facture (à défaut, taux BCE majoré de 10 points) et de l'indemnité forfaitaire de 40 EUR pour frais de recouvrement (art. L441-10 et D441-5 du Code de commerce, clients professionnels uniquement).

Niveaux de relance proposes :

1. J+7 après échéance : rappel simple ;
2. J+15 : rappel avec mention des intérêts de retard ;
3. J+30 : mise en demeure amiable, ton ferme, délai de paiement sous 8 jours, sinon escalade (conciliation, recouvrement).

## Étape 4 : préparer les brouillons (pas d'envoi)

Avec le connecteur google, prépare chaque relance en brouillon d'email (gmail_create_draft), pas en envoi. Ne demande jamais l'envoi direct.

## Étape 5 : récap

Présente un tableau des créances : client, numéro, montant restant dû, jours de retard, niveau de relance appliqué, brouillon préparé (oui/non). Termine par le montant total des créances et le montant relance ce jour.

## Règles

- Jamais d'envoi d'email sans validation humaine explicite (brouillon uniquement).
- Jamais de modification du statut d'une facture dans Pennylane (le MCP est read-only de toute façon).
- Ne promets jamais de remise ou d'échéancier sans accord préalable de l'utilisateur.
- Français, montants en EUR, dates au format JJ/MM/AAAA.
