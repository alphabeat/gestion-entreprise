# gestion-entreprise

Harnais agentique (plugin Vibe, compatible Claude) pour les PME, startups et freelances en France. Inspire du plugin Small Business d'Anthropic, localise pour l'ecosysteme francais.

## Perimetre MVP

Segment prioritaire : freelance / micro-entreprise.

Workflows pilotes, par ordre de priorite :

1. Cloture mensuelle
2. Relance factures
3. Suivi de tresorerie
4. Prospection commerciale
5. Preparation paie (EURL/SASU avec salaries, via wrapper API PayFit ou Silae)

Connecteurs pilotes :

- Qonto (MCP officiel, OAuth)
- Pennylane (MCP officiel, OAuth)
- PayFit ou Silae (API seule, via wrapper MCP stdio maison, pour prouver le pattern applicable aux logiciels sans MCP public : Cegid, Sage, EBP, Lucca)

## Installation (Vibe)

Le plugin se decouvre dans `~/.vibe/plugins/gestion-entreprise/` (global) ou `.vibe/plugins/gestion-entreprise/` (projet, dossier trusted). Penser a `/reload` puis verifier avec `/plugins`.

## Structure

```
gestion-entreprise/
├── plugin.json                     # manifeste Agent Plugins 1.0 (natif Vibe)
├── .claude-plugin/plugin.json      # marker compatibilite Claude Code
├── mcp.json                        # MCP distants officiels (Qonto, Pennylane)
├── connectors.json                 # connecteurs geres Vibe declares
├── skills/                         # une skill par domaine, invoquables en /gestion-entreprise:<skill>
│   ├── smb-router/                 # routeur en langage naturel (point d'entree)
│   ├── cloture-mensuelle/          # rapprochement Qonto/Pennylane, recap chiffre, checklist
│   ├── relance-factures/           # creances Pennylane, relances en brouillon email
│   ├── suivi-tresorerie/          # prevision 30/60/90 jours, alertes de seuil
│   ├── prospection-commerciale/    # cible, prospects, sequences en brouillons
│   └── prep-paie/                  # lecture PayFit/Silae, recap a valider (priorite 5)
├── servers/                        # wrappers MCP stdio pour les API sans MCP officiel
│   └── payfit/                     # preuve du pattern (API partenaire PayFit, read-only)
├── scripts/                        # guard.py, appele par les hooks pre_tool
└── ai.mistral.vibe/
    ├── hooks.toml                  # garde-fous pre_tool sur actions irreversibles
    ├── knowledge/                  # reglementation-fr (TVA/URSSAF 2026), donnees-sensibles
    └── agents/                     # sous-agents : comptable, paie, commercial
```

## Connecteurs transverse (hors MCP)

`connectors.json` declare les connecteurs geres Vibe utiles aux workflows (notion, hubspot). Quand un compte active d'autres connecteurs (gmail, slack, google_drive_mcp), ajouter leurs entrees avec les noms de tools exacts du compte (format tirets, ex. `notion-search`) : les noms inconnus ne sont qu'un avertissement non fatal.

## Regles de securite

- Donnees bancaires et comptables sensibles : OAuth avec scopes minimaux, jamais de credentials en clair dans les prompts ou le repo.
- Aucune action irreversible (virement, envoi de mail client, ecriture comptable) sans validation humaine, appliquee par hooks `pre_tool`.

## Licence

MIT
