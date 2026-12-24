#!/usr/bin/env python3
"""Validate every skill and plugin, then build one installable zip per skill.

Usage: python3 scripts/build.py
Output: dist/<skill>.zip (for upload in the Claude app), dist/cit4life-labs-todas.zip
(a package with the individual zips and a LEIA-ME.txt, not itself installable), and the hub page data: docs/catalog.js and docs/downloads/ (a copy of dist/).
"""
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SITE = ROOT / "docs"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
EM_DASH = "—"

README_BUNDLE = """CIT4LIFE LABS: PACOTE COMPLETO

Este pacote NÃO deve ser enviado inteiro ao Claude.
Ele reúne um arquivo .zip para cada ferramenta, e cada um é instalado separadamente.

1. Extraia este pacote no computador.
2. Não extraia os arquivos .zip que estão dentro dele.
3. No Claude, abra Configurações > Capacidades e ative a execução de código
   e criação de arquivos (Code execution and file creation).
4. Abra Plugins no menu lateral, ou acesse https://claude.ai/plugins
5. Clique em Adicionar (Add) e em Enviar plugin (Upload plugin).
6. Escolha o .zip de uma ferramenta. Repita os passos 5 e 6 para cada ferramenta que quiser.

Se o seu menu ainda mostra Personalizar (Customize): abra Customize > Skills,
clique em "+", em Create skill e em Upload a skill.

Ferramentas neste pacote:
"""

errors = []


def parse_scalar(raw: str, where: str) -> str:
    """Read a one-line YAML value, rejecting what a YAML parser would reject."""
    value = raw.strip()
    if value.startswith('"'):
        try:
            return json.loads(value)
        except ValueError:
            errors.append(f"{where}: invalid double-quoted value")
            return value
    if ": " in value or " #" in value or value.endswith(":") or value[:1] in tuple("'[]{}&*!|>%@`#,?-"):
        errors.append(f"{where}: wrap the value in double quotes (invalid YAML otherwise)")
    return value


def check_skill(skill_dir: Path) -> None:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        errors.append(f"{skill_dir}: missing SKILL.md")
        return
    text = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        errors.append(f"{skill_md}: missing frontmatter")
        return
    fields = dict(
        line.split(":", 1) for line in match.group(1).splitlines() if ":" in line
    )
    name = parse_scalar(fields.get("name", ""), f"{skill_md}: name")
    description = parse_scalar(fields.get("description", ""), f"{skill_md}: description")
    if name != skill_dir.name:
        errors.append(f"{skill_md}: name '{name}' differs from folder '{skill_dir.name}'")
    if not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"{skill_md}: invalid name '{name}'")
    if not description or len(description) > 1024:
        errors.append(f"{skill_md}: description empty or over 1024 chars ({len(description)})")
    for ref in re.findall(r"`(references/[^`]+)`", text):
        if not (skill_dir / ref).exists():
            errors.append(f"{skill_md}: referenced file not found: {ref}")
    for path in skill_dir.rglob("*.md"):
        if EM_DASH in path.read_text(encoding="utf-8"):
            errors.append(f"{path}: contains an em dash")


def main() -> int:
    marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    skills = []
    for entry in marketplace["plugins"]:
        plugin_dir = (ROOT / entry["source"]).resolve()
        manifest = plugin_dir / ".claude-plugin/plugin.json"
        if not manifest.exists():
            errors.append(f"{plugin_dir}: missing plugin.json")
            continue
        if json.loads(manifest.read_text())["name"] != entry["name"]:
            errors.append(f"{manifest}: name differs from marketplace entry")
        for skill_dir in sorted((plugin_dir / "skills").iterdir()):
            if skill_dir.is_dir():
                check_skill(skill_dir)
                skills.append(skill_dir)

    catalog = check_catalog(skills, marketplace)

    if errors:
        print("Validation failed:")
        for error in errors:
            print(" -", error)
        return 1

    DIST.mkdir(exist_ok=True)
    for old in DIST.glob("*.zip"):
        old.unlink()
    with zipfile.ZipFile(DIST / "cit4life-labs-todas.zip", "w", zipfile.ZIP_DEFLATED) as bundle:
        for skill_dir in skills:
            target = DIST / f"{skill_dir.name}.zip"
            with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as single:
                for path in sorted(skill_dir.rglob("*")):
                    if path.is_file():
                        arcname = Path(skill_dir.name) / path.relative_to(skill_dir)
                        single.write(path, arcname)
            bundle.write(target, target.name)
            print(f"built {target.relative_to(ROOT)}")
        titles = {t["skill"]: t["title"] for t in catalog["tools"]}
        listing = "".join(f"- {s.name}.zip: {titles[s.name]}\n" for s in skills)
        bundle.writestr("LEIA-ME.txt", (README_BUNDLE + listing).replace("\n", "\r\n").encode("utf-8-sig"))
    build_site(catalog)
    print(f"{len(skills)} skills in {len(marketplace['plugins'])} plugins: OK")
    return 0


def check_catalog(skills, marketplace) -> dict:
    """The hub's catalog must list every skill once, under its plugin's topic."""
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    plugin_of = {s.name: s.parent.parent.name for s in skills}
    topics = {t["id"]: t for t in catalog["topics"]}
    plugin_names = {e["name"] for e in marketplace["plugins"]}
    for topic in catalog["topics"]:
        if topic["plugin"] not in plugin_names:
            errors.append(f"catalog.json: topic '{topic['id']}' names unknown plugin '{topic['plugin']}'")
    listed = [t["skill"] for t in catalog["tools"]]
    for name in sorted(set(plugin_of) - set(listed)):
        errors.append(f"catalog.json: skill '{name}' is missing")
    for name in sorted(set(listed) - set(plugin_of)):
        errors.append(f"catalog.json: '{name}' is not a skill")
    for name in sorted({n for n in listed if listed.count(n) > 1}):
        errors.append(f"catalog.json: '{name}' is listed more than once")
    for tool in catalog["tools"]:
        topic = topics.get(tool["topic"])
        if topic is None:
            errors.append(f"catalog.json: '{tool['skill']}' has unknown topic '{tool['topic']}'")
        elif tool["skill"] in plugin_of and plugin_of[tool["skill"]] != tool["topic"]:
            errors.append(f"catalog.json: '{tool['skill']}' is in plugin folder '{plugin_of[tool['skill']]}', not '{tool['topic']}'")
    for path in [ROOT / "catalog.json", *SITE.glob("*.html"), *SITE.glob("*.css"), *SITE.glob("app.js")]:
        if EM_DASH in path.read_text(encoding="utf-8"):
            errors.append(f"{path.relative_to(ROOT)}: contains an em dash")
    return catalog


def build_site(catalog: dict) -> None:
    """Write the catalog for the hub page and copy the zips next to it."""
    (SITE / "catalog.js").write_text(
        "window.CATALOG = " + json.dumps(catalog, ensure_ascii=False, indent=2) + ";\n",
        encoding="utf-8",
    )
    downloads = SITE / "downloads"
    if downloads.exists():
        shutil.rmtree(downloads)
    shutil.copytree(DIST, downloads)
    print(f"built {SITE.relative_to(ROOT)}/ (catalog.js and downloads/)")


if __name__ == "__main__":
    sys.exit(main())
