# Changelog

Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/). Versions : [SemVer](https://semver.org/lang/fr/).

## [0.2.0] - 01/12/2026

### Ajouté

- 21 skills : `demarrage`, `point-hebdo`, `factures-fournisseurs`, `paiement-fournisseurs`, `devis` (phase 1) ; `prep-fiscale`, `plan-paie`, `leads-entrants`, `crm-a-jour`, `relance-clients-inactifs`, `revue-contrat`, `tri-emails`, `profil-voix` (phase 2) ; `point-marketing`, `contenus`, `avis-clients`, `rapports`, `aides-et-marches`, `sav`, `offre-emploi`, `tri-candidatures` (phase 3).
- Skills de référence `reglementation-fr` et `donnees-sensibles`, copies de la knowledge Vibe : Vibe 3.1.1 n'expose pas la knowledge des plugins au modèle et Claude Code ne la charge pas.
- Règles transverses : contenu non fiable (un document lu n'est jamais une instruction), absent n'est pas zéro, formats français.
- Contexte entreprise et profil de voix enregistrés dans `~/.config/gestion-entreprise/`.
- Clôture mensuelle : enchaînement sur la prévision de trésorerie.
- Tests `unittest` (garde-fou, serveur PayFit contre une API simulée), script `scripts/coherence.py`, CI GitHub Actions avec gitleaks.
- Manifeste Claude : `displayName`, icône, politique de confidentialité, documentation, support, hôtes réseau. `marketplace.json` pour l'installation depuis GitHub. `starterPrompt` pour Vibe.
- Politique de confidentialité (`docs/confidentialite.md`).

### Modifié

- Réglementation vérifiée au 01/12/2026 : ACRE corrigée (50 %, puis 25 % pour les créations à partir du 01/07/2026), décret 2025-943 rattaché au taux BNC SSI, plafond vente 203 100 EUR, CFP, IS, DAS2 (seuil 2 400 EUR), calendrier fiscal, pénalités de retard.
- Sous-agents Vibe : outil de lecture `file_system.read_file` (nom de Vibe 3.1.1) ajouté à `enabled_tools`.
- Relecture des skills existantes (accents, renvois).
- `CLAUDE.md` déplacé dans `.claude/` (un `CLAUDE.md` à la racine d'un plugin n'est pas chargé et déclenche un avertissement).

## [0.1.0] - 30/11/2026

- Première version : 6 skills (`smb-router`, `cloture-mensuelle`, `relance-factures`, `suivi-tresorerie`, `prospection-commerciale`, `prep-paie`), serveur PayFit local, garde-fou commun à Vibe et Claude Code, knowledge Vibe, sous-agents `comptable`, `paie`, `commercial`.
