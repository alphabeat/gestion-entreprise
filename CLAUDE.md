# CLAUDE.md

Plugin agentique `gestion-entreprise` : workflows de gestion (clôture mensuelle, relances, trésorerie, prospection, paie) pour freelances, micro-entreprises et petites PME en France. Cible principale : Mistral Vibe (manifeste Agent Plugins 1.0). Compatibilité Claude Code partielle (voir plus bas).

Pas de build, pas de dépendances : du Markdown, du JSON/TOML et deux scripts Python stdlib.

## Carte du dépôt

- `plugin.json` : manifeste Agent Plugins 1.0 (source de vérité). `.claude-plugin/plugin.json` en est une copie réduite : garder `name`, `version` et `description` synchronisés.
- `skills/<nom>/SKILL.md` : une skill par workflow. `smb-router` est le point d'entrée, il charge les autres.
- `ai.mistral.vibe/` : extensions propres à Vibe (sous-agents, hooks, knowledge).
- `mcp.json` : MCP distants officiels (Qonto, Pennylane) et wrappers stdio locaux (`servers/`).
- `connectors.json` : connecteurs gérés par Vibe (Notion, HubSpot), noms de tools au format tirets.
- `scripts/guard.py` : garde-fou appelé par les hooks `pre_tool`.

## Règles du projet (non négociables)

- **Lecture seule par défaut.** Aucun tool, skill ou agent ne fait de virement, paiement, suppression, envoi d'email, validation d'écriture, bulletin ou DSN. Les envois passent par des brouillons validés par un humain.
- **Aucun secret dans le dépôt.** Credentials uniquement par OAuth (MCP distants) ou variables d'environnement (`.env` local, ignoré par git). Toute nouvelle variable va dans `.env.example`, vide.
- **Wrappers `servers/`** : Python stdlib uniquement, lecture seule, démarrage possible sans credentials (erreur explicite à l'appel, jamais de crash).
- **Chiffres réglementaires** (taux, seuils, PASS) : uniquement dans `ai.mistral.vibe/knowledge/reglementation-fr/`, avec la source officielle. Les skills y renvoient au lieu de dupliquer, sauf rappel bref.
- **Langue** : tout le contenu est en français. Toujours écrire avec les accents, sauf dans les identifiants (noms de skills, de dossiers, de hooks, clés JSON/TOML, `keywords`). Pas de tiret cadratin.

## Conventions de nommage des tools (Vibe)

- MCP : `mcp_<serveur>.<tool>` (ex. `mcp_qonto.list_transactions`). Les regex de `hooks.toml` et de `guard.py` reposent sur ce format.
- Connecteurs gérés : la notation est aujourd'hui incohérente (`connector_hubspot.*` dans les agents, `connector_hubspot_*` dans les skills). À trancher avec la doc Vibe avant d'en ajouter.

## Ajouter un élément

- **Skill** : `skills/<nom>/SKILL.md` avec frontmatter `name`, `description`, `user-invocable`, `allowed-tools` (liste séparée par des espaces). L'ajouter au tableau de `smb-router` et à la structure du README.
- **Wrapper API** : copier `servers/payfit/server.py`, déclarer le serveur dans `mcp.json` avec `${PLUGIN_ROOT}`, ajouter le serveur aux regex `SERVEURS_METIER` (`guard.py`) et `match` (`hooks.toml`).
- **Tool d'écriture sur un serveur métier** : interdit sans décision explicite du mainteneur. `guard.py` bloque tout nom d'action qui ne commence pas par un verbe de lecture et contient `transfer`, `payment`, `delete`, `archive`, etc.

## Vérifier

```bash
# JSON et TOML valides
for f in plugin.json .claude-plugin/plugin.json mcp.json connectors.json; do python3 -m json.tool "$f" >/dev/null && echo "$f ok"; done
python3 -c "import tomllib,glob;[tomllib.load(open(f,'rb')) for f in glob.glob('ai.mistral.vibe/**/*.toml',recursive=True)];print('toml ok')"

# Garde-fou : la lecture passe (sortie vide), l'irréversible est refusé
echo '{"tool_name":"mcp_qonto.list_transfers"}' | python3 scripts/guard.py
echo '{"tool_name":"mcp_qonto.create_transfer"}' | python3 scripts/guard.py

# Wrapper PayFit : répond sans credentials, ne plante pas
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | python3 servers/payfit/server.py
```

## Points ouverts (non vérifiés)

- Clé du payload hook lue par `guard.py` (`tool_name`) et résolution du chemin `scripts/guard.py` dans `hooks.toml` (relatif au cwd, contrairement à `${PLUGIN_ROOT}` dans `mcp.json`) : à confirmer avec la doc Vibe.
- Endpoints PayFit (`/collaborators`, `/company`) : l'API partenaire semble attendre `/companies/{companyId}/...`. À confirmer avant le premier test réel.
- `mcp_silae.*` est référencé par la skill `prep-paie` et l'agent `paie`, mais aucun serveur Silae n'existe encore.
- Le connecteur Google (brouillons Gmail) est utilisé par plusieurs skills mais absent de `connectors.json`.
- Claude Code : seules les skills sont réutilisables. Claude attend `.mcp.json` et `${CLAUDE_PLUGIN_ROOT}`, ignore `ai.mistral.vibe/` et utilise un autre nommage de tools dans `allowed-tools`.
