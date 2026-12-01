#!/usr/bin/env python3
"""Vérifie que les fichiers propres à Vibe et à Claude Code restent synchronisés.

- name, version, description identiques dans plugin.json et .claude-plugin/plugin.json ;
- mêmes serveurs (nom, type, URL ou script) dans mcp.json et .mcp.json ;
- mêmes serveurs métier dans les regex de scripts/guard.py, ai.mistral.vibe/hooks.toml
  et hooks/hooks.json ;
- skills de référence (reglementation-fr, donnees-sensibles) identiques à la
  knowledge Vibe du même nom ;
- chaque skill : dossier = name du frontmatter, description et user-invocable
  présents, citée dans smb-router et le README ;
- pas de tiret cadratin dans le contenu.

Sortie 0 si tout est cohérent, 1 sinon (liste des écarts sur stderr).
"""
import json
import pathlib
import re
import sys
import tomllib

RACINE = pathlib.Path(__file__).resolve().parent.parent
ecarts = []


def lire_json(chemin):
    return json.loads((RACINE / chemin).read_text(encoding="utf-8"))


def verifier(condition, message):
    if not condition:
        ecarts.append(message)


def manifestes():
    vibe, claude = lire_json("plugin.json"), lire_json(".claude-plugin/plugin.json")
    for cle in ("name", "version", "description"):
        verifier(vibe.get(cle) == claude.get(cle),
                 f"{cle} diffère entre plugin.json et .claude-plugin/plugin.json")


def serveurs_mcp():
    vibe = lire_json("mcp.json")["mcpServers"]
    claude = lire_json(".mcp.json")["mcpServers"]
    verifier(set(vibe) == set(claude),
             f"serveurs différents : mcp.json {sorted(vibe)}, .mcp.json {sorted(claude)}")
    types = {"streamable-http": "http", "http": "http", "stdio": "stdio"}
    for nom in set(vibe) & set(claude):
        v, c = vibe[nom], claude[nom]
        verifier(types.get(v.get("type")) == types.get(c.get("type")), f"{nom} : type différent")
        verifier(v.get("url") == c.get("url"), f"{nom} : URL différente")
        script = lambda s: [a.split("}/", 1)[-1] for a in s.get("args", [])]
        verifier(script(v) == script(c), f"{nom} : arguments différents")
    return set(vibe)


def noms_dans(texte):
    """Ensemble des noms listés dans le premier groupe (a|b|c) contenant qonto."""
    m = re.search(r"\(((?:[a-z]+\|)*qonto(?:\|[a-z]+)*)\)", texte)
    return set(m.group(1).split("|")) if m else set()


def regex_garde(serveurs):
    guard = (RACINE / "scripts/guard.py").read_text(encoding="utf-8")
    toml = tomllib.loads((RACINE / "ai.mistral.vibe/hooks.toml").read_text(encoding="utf-8"))
    hooks = lire_json("hooks/hooks.json")["hooks"]["PreToolUse"]
    m = re.search(r"SERVEURS_METIER = re\.compile\((.*?)\n\)", guard, re.S)
    sources = {
        "scripts/guard.py (SERVEURS_METIER)": noms_dans(m.group(1) if m else ""),
        "hooks/hooks.json": noms_dans(" ".join(h["matcher"] for h in hooks)),
        "ai.mistral.vibe/hooks.toml": noms_dans(
            " ".join(h["match"] for h in toml["hooks"] if h["name"] == "garde-fous-irrevocables")
        ) - {"hubspot"},
    }
    for source, noms in sources.items():
        verifier(noms == serveurs, f"{source} couvre {sorted(noms)}, attendu {sorted(serveurs)}")


def skills():
    router = (RACINE / "skills/smb-router/SKILL.md").read_text(encoding="utf-8")
    readme = (RACINE / "README.md").read_text(encoding="utf-8")
    for dossier in sorted((RACINE / "skills").iterdir()):
        if not dossier.is_dir():
            continue
        fichier = dossier / "SKILL.md"
        if not fichier.is_file():
            ecarts.append(f"{dossier.name} : SKILL.md manquant")
            continue
        texte = fichier.read_text(encoding="utf-8")
        tete = re.match(r"---\n(.*?)\n---\n", texte, re.S)
        if not tete:
            ecarts.append(f"{dossier.name} : frontmatter manquant")
            continue
        champs = dict(re.findall(r"^([\w-]+):\s*(.*)$", tete.group(1), re.M))
        verifier(champs.get("name") == dossier.name, f"{dossier.name} : name du frontmatter différent")
        verifier(champs.get("description"), f"{dossier.name} : description manquante")
        verifier(champs.get("user-invocable") in ("true", "false"),
                 f"{dossier.name} : user-invocable manquant")
        knowledge = RACINE / "ai.mistral.vibe/knowledge" / dossier.name / "KNOWLEDGE.md"
        if knowledge.is_file():
            # Skill de référence : copie de la knowledge Vibe (que Vibe 3.1.1
            # n'expose pas au modèle et que Claude Code ne charge pas).
            corps = lambda t: re.sub(r"^\s*<!--.*?-->\s*", "", t.split("\n---\n", 1)[1], flags=re.S).strip()
            verifier(corps(texte) == corps(knowledge.read_text(encoding="utf-8")),
                     f"{dossier.name} : contenu différent de {knowledge.relative_to(RACINE)}")
            verifier(champs.get("user-invocable") == "false", f"{dossier.name} : doit être user-invocable: false")
        elif dossier.name != "smb-router":
            verifier(f"gestion-entreprise:{dossier.name}`" in router,
                     f"{dossier.name} : absente du tableau de smb-router")
        verifier(f"`{dossier.name}`" in readme or f"{dossier.name}/" in readme,
                 f"{dossier.name} : absente du README")


def tirets():
    exclus = {".git", "node_modules", "__pycache__", "results"}
    for f in RACINE.rglob("*"):
        if f.is_file() and not exclus & set(f.parts) and f.suffix in {".md", ".json", ".toml", ".py", ".yml", ".yaml"}:
            if chr(0x2014) in f.read_text(encoding="utf-8", errors="ignore"):
                ecarts.append(f"{f.relative_to(RACINE)} : tiret cadratin")


def main():
    manifestes()
    regex_garde(serveurs_mcp())
    skills()
    tirets()
    for e in ecarts:
        print(f"écart : {e}", file=sys.stderr)
    if not ecarts:
        print("cohérence ok")
    return 1 if ecarts else 0


if __name__ == "__main__":
    sys.exit(main())
