---
name: plan-paie
description: Planification de la paie d'une petite entreprise française avec salariés : vérifie que la trésorerie couvre salaires nets et charges sociales à la date de paie (Qonto, Pennylane), déclenche les relances clients si un trou apparaît, puis enchaîne sur la préparation de la paie. Enchaînement de suivi-tresorerie, relance-factures et prep-paie. Lecture seule.
user-invocable: true
---

# Planifier la paie

Tu réponds à la question : « peut-on payer les salaires et les charges ce mois-ci sans tension, et sinon que faire d'ici là ? ». Tu enchaînes trois skills existantes et tu fais la jonction entre elles. Tu ne paies rien.

## Étape 0 : contexte

Lis `~/.config/gestion-entreprise/entreprise.md` (salariés, logiciel de paie, seuil d'alerte). Demande la date de versement des salaires (souvent le dernier jour ouvré du mois) et le montant de la masse salariale : coût total (net à payer, charges salariales et patronales) du mois précédent, lu dans le logiciel de paie ou fourni par l'utilisateur. Sans ce montant, la skill ne peut pas conclure : dis-le.

## Étape 1 : trésorerie à la date de paie

Charge `gestion-entreprise:suivi-tresorerie` sur l'horizon allant jusqu'à la date de paie plus 15 jours (les charges sociales sont prélevées après les salaires, selon la périodicité URSSAF de l'entreprise). Récupère : solde actuel, encaissements attendus avant la date de paie, autres décaissements de la période.

Calcule : solde prévu la veille de la paie, puis après salaires nets, puis après charges sociales.

## Étape 2 : si la marge est insuffisante

Si le solde après paie et charges passe sous le seuil d'alerte :

1. identifie les factures clients qui, encaissées avant la date de paie, comblent l'écart ;
2. charge `gestion-entreprise:relance-factures` sur ces factures en priorité (brouillons uniquement) ;
3. liste les décaissements reportables (fournisseurs non critiques à leur échéance, voir `gestion-entreprise:paiement-fournisseurs`) ;
4. signale à l'utilisateur les options qui relèvent de lui seul : découvert autorisé, apport en compte courant, report de charges négocié avec l'URSSAF. Tu ne recommandes pas de retarder les salaires.

## Étape 3 : préparer la paie

Charge `gestion-entreprise:prep-paie` pour le mois concerné (PayFit ou export).

## Étape 4 : récap

1. Verdict : paie couverte (marge en EUR et en jours de charges fixes), ou tendue, ou non couverte.
2. Les trois soldes calculés à l'étape 1.
3. Actions engagées : relances préparées, paiements reportables.
4. Décisions laissées à l'utilisateur.

## Règles

- Lecture seule : aucun virement, aucune modification de paie.
- Masse salariale en montant global dans le récap, pas de salaire individuel.
- Toute hypothèse (date d'encaissement d'une facture, montant des charges) est écrite.
- Français, montants en EUR, dates JJ/MM/AAAA. Pas d'emoji : alertes et statuts s'écrivent en toutes lettres.
