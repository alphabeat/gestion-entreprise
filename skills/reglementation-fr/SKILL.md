---
name: reglementation-fr
description: Référence réglementaire FR 2026 du harnais (plafonds micro, taux de cotisations URSSAF, ACRE, franchise de TVA, pénalités de retard, PASS), avec les sources officielles. À charger avant de chiffrer des cotisations, de la TVA, des seuils ou des pénalités.
user-invocable: false
---

<!-- Copie de ai.mistral.vibe/knowledge/reglementation-fr/KNOWLEDGE.md : modifier les deux fichiers ensemble (vérifié par scripts/coherence.py). -->

# Réglementation fiscale et sociale FR (2026)

Sources officielles : autoentrepreneur.urssaf.fr, urssaf.fr, entreprendre.service-public.gouv.fr, economie.gouv.fr, impots.gouv.fr, bofip.impots.gouv.fr, legifrance.gouv.fr. Les seuils et taux évoluent chaque année : vérifier systématiquement sur ces sources avant de chiffrer ou déclarer.

Dernière vérification des chiffres ci-dessous : 01/12/2026.

## Micro-entreprise : plafonds de chiffre d'affaires 2026 (valables 2026 à 2028)

- Prestations de services (BIC et BNC) : 83 600 EUR par an (77 700 EUR en 2025). Prorata temporis la première année, ex. 306 jours en 2026 pour une création le 1er mars 2026, soit 70 087 EUR.
- Vente de marchandises et hébergement : 203 100 EUR par an (188 700 EUR en 2025).
- Activité mixte : 203 100 EUR au total, dont 83 600 EUR au plus pour les services.
- Dépassement deux années consécutives : sortie du régime micro (bascule au réel).
- Source : entreprendre.service-public.gouv.fr (actualité A18813), economie.gouv.fr.

## Cotisations sociales micro (régime micro-social, 2026)

Taux appliqués au CA encaissé HT, hors contribution à la formation professionnelle :

| Activité | Taux 2026 |
|---|---|
| Vente de marchandises (BIC) | 12,3 % |
| Prestations de services (BIC) | 21,2 % |
| Professions libérales BNC (SSI, régime général) | 25,6 % (24,6 % en 2025, décret 2025-943 du 8 septembre 2025) |
| Professions libérales BNC relevant de la Cipav | 23,2 % |
| Location meublée de tourisme classée | 6 % |

- Contribution à la formation professionnelle (CFP) en plus : 0,1 % (commerçants), 0,2 % (libéraux), 0,3 % (artisans).
- Option versement libératoire de l'impôt sur le revenu : ajoute 1 % (vente), 1,7 % (services BIC), 2,2 % (BNC), sous plafond de revenu fiscal de référence.
- ACRE (aide aux créateurs et repreneurs) : exonération partielle des cotisations en début d'activité, sur demande auprès de l'Urssaf (obligatoire depuis le 1er janvier 2026). Micro-entreprise : 50 % pour une création ou reprise jusqu'au 30 juin 2026, 25 % à partir du 1er juillet 2026 (décret 2026-69 du 6 février 2026). Durée et conditions : à vérifier sur urssaf.fr pour chaque cas.
- Déclaration de CA et paiement des cotisations sur autoentrepreneur.urssaf.fr, mensuellement ou trimestriellement selon l'option. Même à 0 EUR de CA, la déclaration est obligatoire.
- Sources : entreprendre.service-public.gouv.fr (fiches F36232 et A18795), economie.gouv.fr, legifrance.gouv.fr (JORFTEXT000052211971).

## TVA : franchise en base (micro-entreprise, 2026)

Seuils inchangés en 2026 (le seuil unique de 25 000 EUR envisagé en 2025 a été abandonné) :

- Vente de marchandises et hébergement : 85 000 EUR (seuil de base), 93 500 EUR (seuil majoré).
- Prestations de services : 37 500 EUR (seuil de base), 41 250 EUR (seuil majoré).

Règles :

- Sous le seuil de base : franchise en base de TVA, pas de déclaration ni de paiement de TVA, pas de déduction de la TVA payée sur les achats, factures avec la mention "TVA non applicable, art. 293 B du CGI".
- Entre seuil de base et seuil majoré : franchise maintenue l'année du dépassement, perdue au 1er janvier suivant.
- Au-delà du seuil majoré : TVA exigible dès le jour du dépassement.
- Taux de TVA applicables hors franchise : normal 20 %, intermédiaire 10 %, réduit 5,5 %, particulier 2,1 %.
- Sources : entreprendre.service-public.gouv.fr, bofip.impots.gouv.fr (BOI-TVA-DECLA-40-10, mis à jour le 01/07/2026 pour l'extension de la franchise aux autres États membres de l'UE).

## Retards de paiement entre professionnels

- Pénalités de retard : taux prévu aux CGV ou sur la facture ; à défaut, taux de la dernière opération de refinancement de la BCE majoré de 10 points (art. L441-10 du Code de commerce). Le taux BCE change chaque semestre : le vérifier avant de chiffrer.
- Indemnité forfaitaire pour frais de recouvrement : 40 EUR par facture payée en retard (art. D441-5), due de plein droit aux clients professionnels uniquement. Elle doit figurer en toutes lettres sur la facture.
- Délais de paiement maximaux : 60 jours à compter de la date de facture, ou 45 jours fin de mois si le contrat le prévoit ; 30 jours à défaut de clause (art. L441-10).

## Société à l'IS (EURL à l'IS, SASU, SAS, SARL)

- Taux réduit PME : 15 % jusqu'à 42 500 EUR de bénéfice (CA HT inférieur à 10 M EUR, capital entièrement libéré et détenu à 75 % au moins par des personnes physiques), 25 % au-delà. Seuil inchangé en 2026 (le relèvement à 100 000 EUR discuté au PLF 2026 n'a pas été retenu). Source : art. 219 I b du CGI.
- Acomptes d'IS : 15 mars, 15 juin, 15 septembre, 15 décembre (exercice calé sur l'année civile), dus si l'IS de l'exercice précédent dépasse 3 000 EUR. Solde au 15 mai suivant la clôture. Source : impots.gouv.fr.

## Calendrier fiscal courant (à confirmer chaque année sur impots.gouv.fr)

- TVA au régime réel normal : déclaration CA3 mensuelle (trimestrielle si la TVA annuelle est inférieure à 4 000 EUR), date limite selon l'entreprise, entre le 15 et le 24 du mois suivant.
- TVA au régime simplifié : deux acomptes (juillet, 55 % de la TVA de l'année précédente ; décembre, 40 %), déclaration annuelle CA12 début mai (2e jour ouvré suivant le 1er mai pour un exercice civil).
- CFE : avis disponible dans l'espace professionnel impots.gouv.fr en novembre, paiement au 15 décembre. Exonération l'année de création.
- DAS2 (honoraires, commissions, droits d'auteur versés à des tiers) : à déclarer si plus de 2 400 EUR TTC par bénéficiaire et par an (1 200 EUR jusqu'aux sommes versées en 2023), avec la liasse fiscale ou au plus tard début mai. Source : art. 240 du CGI, notice du formulaire 2460-2.

## Autres références 2026

- PASS annuel 2026 : 48 060 EUR. Plafond mensuel de la Sécurité sociale (PMSS) : 4 005 EUR (arrêté du 22 décembre 2025, JO du 23 décembre 2025). Le PASS 2027 est annoncé en hausse de 1,74 %, arrêté à paraître.
- Conserver toutes les factures et pièces justificatives (achats et ventes) et les déclarations de CA.

## Hors périmètre de ce harnais (décision du projet)

- Facturation électronique (réforme PDP, obligation de réception depuis le 1er septembre 2026, émission TPE/PME au 1er septembre 2027) : volontairement hors scope du MVP, à traiter dans une version ultérieure.
