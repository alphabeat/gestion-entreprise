# CLAUDE.md

Plugin agentique `gestion-entreprise` : workflows de gestion (clôture mensuelle, relances, trésorerie, prospection, paie) pour freelances, micro-entreprises et petites PME en France. Adaptation française du plugin Small Business d'Anthropic (correspondance dans `docs/correspondance-small-business.md`). Cible principale : Mistral Vibe (Agent Plugins 1.0), compatible Claude Code.

Pas de build, pas de dépendances : du Markdown, du JSON/TOML et deux scripts Python stdlib.

## Carte du dépôt

| Rôle | Vibe | Claude Code |
|---|---|---|
| Manifeste | `plugin.json` (source de vérité) | `.claude-plugin/plugin.json` |
| Serveurs MCP | `mcp.json` (`${PLUGIN_ROOT}`) | `.mcp.json` (`${CLAUDE_PLUGIN_ROOT}`) |
| Garde-fous | `ai.mistral.vibe/hooks.toml` | `hooks/hooks.json` |
| Skills | `skills/` (communes) | `skills/` (communes) |
| Sous-agents, knowledge | `ai.mistral.vibe/agents/`, `ai.mistral.vibe/knowledge/` | non chargés |
| Connecteurs gérés | `connectors.json` | connecteurs du compte Claude |

Vibe détecte le format natif grâce au `$schema` de `plugin.json` et ignore alors `.claude-plugin/`, `.mcp.json` et `hooks/`. Garder `name`, `version` et `description` synchronisés entre les deux manifestes, et les serveurs synchronisés entre `mcp.json` et `.mcp.json`.

## Règles du projet (non négociables)

- **Lecture seule par défaut.** Aucun outil, skill ou agent ne fait de virement, paiement, suppression, envoi d'email, validation d'écriture, bulletin ou DSN. Les envois passent par des brouillons validés par un humain.
- **Aucun secret dans le dépôt.** OAuth pour les MCP distants, variables d'environnement ou fichier `~/.config/gestion-entreprise/<serveur>.env` pour les serveurs locaux (`PLUGIN_DATA` de Vibe est recréé à chaque session). Toute nouvelle variable va dans `.env.example`, vide.
- **Serveurs `servers/`** : Python stdlib, lecture seule, démarrage sans identifiants (erreur explicite à l'appel), champs personnels inutiles retirés des réponses.
- **Chiffres réglementaires** (taux, seuils, PASS) : uniquement dans `ai.mistral.vibe/knowledge/reglementation-fr/`, avec la source officielle.
- **Langue** : tout le contenu est en français, avec les accents, sauf dans les identifiants (noms de skills, de dossiers, de hooks, clés JSON/TOML, `keywords`). Pas de tiret cadratin.

## Noms d'outils (observés dans une session Vibe 3.1.1, décembre 2026)

| Origine | Vibe (payload des hooks, `enabled_tools`) | Claude Code |
|---|---|---|
| Serveur MCP du plugin | `mcp_<serveur>.<outil>` | `mcp__plugin_gestion-entreprise_<serveur>__<outil>` |
| Serveur MCP configuré par l'utilisateur | `mcp_<serveur>.<outil>` (même nom) | `mcp__<serveur>__<outil>` |
| Connecteur | `connector_<alias>.<outil>` (alias du compte, casse variable) | `mcp__claude_ai_<Nom>__<outil>` |

- Sous Vibe 3.1.1, `toolNamespace` (`gestionEntreprise`) n'apparaît pas dans les noms d'outils : un serveur du plugin et un serveur utilisateur de même nom sont indiscernables. Les regex acceptent encore le préfixe `plugin_gestionEntreprise_` par prudence.
- Les skills s'appellent `gestion-entreprise:<skill>` dans les deux hôtes.
- Les `match` Vibe sont des globs ou des regex `re:` (correspondance complète, insensible à la casse). Les `matcher` Claude sont des regex JavaScript non ancrées et sensibles à la casse.
- Pas de `allowed-tools` dans les skills : Vibe ne l'applique pas et les noms diffèrent entre les hôtes.

## Ajouter un élément

- **Skill** : `skills/<nom>/SKILL.md` avec frontmatter `name` (identique au dossier), `description`, `user-invocable`. L'ajouter au tableau de `smb-router`, au README et à la correspondance Small Business.
- **Serveur local** : copier `servers/payfit/server.py`, déclarer le serveur dans `mcp.json` et `.mcp.json`, ajouter son nom aux regex de `scripts/guard.py`, `ai.mistral.vibe/hooks.toml` et `hooks/hooks.json`.
- **Outil d'écriture sur un serveur métier** : interdit sans décision explicite du mainteneur.

## Vérifier

```bash
# Manifestes et configs valides, compatibilité Claude Code
for f in plugin.json .claude-plugin/plugin.json mcp.json .mcp.json connectors.json hooks/hooks.json; do python3 -m json.tool "$f" >/dev/null && echo "$f ok"; done
python3 -c "import tomllib,glob;[tomllib.load(open(f,'rb')) for f in glob.glob('ai.mistral.vibe/**/*.toml',recursive=True)];print('toml ok')"
claude plugin validate .

# Garde-fou : la lecture passe (sortie vide), l'irréversible est refusé, dans les deux formats
echo '{"tool_name":"mcp_qonto.list_transfers","hook_event_name":"pre_tool"}' | python3 scripts/guard.py
echo '{"tool_name":"mcp_qonto.create_transfer","hook_event_name":"pre_tool"}' | python3 scripts/guard.py
echo '{"tool_name":"mcp__plugin_gestion-entreprise_qonto__create_transfer","hook_event_name":"PreToolUse"}' | python3 scripts/guard.py

# Serveur PayFit : répond sans identifiants, ne plante pas
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | python3 servers/payfit/server.py
```

## Points encore à vérifier sur un vrai compte

- HubSpot : pas de connecteur géré Vibe. Serveur officiel `https://mcp.hubspot.com/` ajouté par l'utilisateur sous le nom `hubspot` (Vibe : `mcp_hubspot.<outil>`), ou connecteur HubSpot du compte Claude. Connexion Vibe (client OAuth public sans secret) non vérifiée.
- Serveur PayFit avec une vraie clé (testé contre une API simulée uniquement).
