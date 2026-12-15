"""Safety rule of the demo: the book shows only what ProReq brings by default.

The demo shall show ProReq exactly as a new project gets it from the template, nothing of its own (project
lead, 11 Dec 2026: "in der Demo darf es NUR Seiten geben, die dem Template von ProReq entsprechen. Ich will
dort NUR den Default erleben"). This script fails the build when the project has anything else:

- no root chapter page (`context/README.md`, `context/index.md`): it would add own areas and chapters;
- a context page directly in `context/` fills a place of the standard navigation and is named after its key,
  e.g. `scope.md` or `business-rules.md`; the keys come from the installed ProReq, so the rule follows it;
- `context/architecture/` holds only arc42 pages `NN-name.md` (chapters 01 to 12), no chapter page;
- `context/communication-strategy/` holds only pages of the situation analysis, no chapter page;
- `context/corporate-identity/<element>/` holds only the files of a primary element of the Corporate Identity
  pages (logo, colour, typeface, icons); folder and elements come from the installed ProReq (D319);
- besides the pages only images (SVG, PNG, JPEG, GIF, WebP) that a page shows, e.g. the logo;
- no other folder in `context/`, no `contents`, `part` or `group` in a front matter;
- no own schema (`schemas.json`): the default schema of ProReq applies;
- `book/` holds only `conf.py` with the project name and the default extensions.

Usage: python .github/scripts/default_only.py [project root]
"""

from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

import yaml

from proreq.schema.standard_navigation import AREAS
from proreq.sphinx.identity_pages import ELEMENTS, FILES_FOLDER

EXTENSIONS = ["myst_parser", "sphinx_needs", "proreq.sphinx"]
IMAGES = (".svg", ".png", ".jpg", ".jpeg", ".gif", ".webp")
ARC42 = re.compile(r"^(0[1-9]|1[0-2])-[a-z0-9-]+\.md$")


def places() -> set[str]:
    """The keys of the places: fixed chapters that the project fills, not the parts ProReq writes."""
    return {chapter.key for area in AREAS for chapter in area.chapters if not chapter.generated}


def front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    return yaml.safe_load(text.split("---\n", 2)[1]) or {}


def problems(root: Path) -> list[str]:
    found: list[str] = []
    context = root / "context"
    keys = places()
    for path in sorted(context.rglob("*")):
        relative = path.relative_to(root).as_posix()
        parent = path.parent.relative_to(context).as_posix()
        if path.is_dir():
            brand = parent == FILES_FOLDER and path.name in ELEMENTS
            if not brand and (path.parent != context or path.name not in ("architecture", "communication-strategy", FILES_FOLDER)):
                found.append(
                    f"{relative}/: no own folder; only architecture/, communication-strategy/ and"
                    f" {FILES_FOLDER}/<{'|'.join(ELEMENTS)}>/"
                )
            continue
        if parent.split("/")[0] == FILES_FOLDER:
            if parent.count("/") != 1:
                found.append(f"{relative}: {FILES_FOLDER}/ holds files only in the folder of an element")
            continue
        if path.suffix.lower() in IMAGES:
            continue
        if path.suffix != ".md":
            found.append(f"{relative}: only Markdown pages and the images they show")
        elif parent == "." and path.stem in ("README", "index"):
            found.append(f"{relative}: no root chapter page; the standard navigation is the top level")
        elif parent == "." and path.stem not in keys:
            found.append(f"{relative}: a page in context/ fills a place; name it after one of: {', '.join(sorted(keys))}")
        elif parent == "architecture" and not ARC42.match(path.name):
            found.append(f"{relative}: architecture/ holds only arc42 pages named NN-name.md (01 to 12)")
        elif parent == "communication-strategy" and path.stem in ("README", "index"):
            found.append(f"{relative}: no chapter page in communication-strategy/")
        if path.suffix == ".md":
            header = front_matter(path)
            for key in ("contents", "part", "group"):
                if key in header:
                    found.append(f"{relative}: `{key}` makes an own chapter or area")
    if (root / "schemas.json").exists():
        found.append("schemas.json: no own schema; the default schema of ProReq applies")
    book = root / "book"
    for path in sorted(book.rglob("*")) if book.is_dir() else []:
        if path.is_file() and path.name != "conf.py":
            found.append(f"{path.relative_to(root).as_posix()}: book/ holds only conf.py")
    conf = book / "conf.py"
    if conf.is_file():
        names: dict[str, object] = {}
        for node in ast.parse(conf.read_text(encoding="utf-8")).body:
            if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
                names[node.targets[0].id] = ast.literal_eval(node.value)
            elif not isinstance(node, ast.Expr):
                found.append("book/conf.py: only `project` and `extensions`")
        if set(names) != {"project", "extensions"} or names.get("extensions") != EXTENSIONS:
            found.append(f"book/conf.py: only `project` and `extensions = {EXTENSIONS}`")
    return found


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    found = problems(root)
    for problem in found:
        print(f"::error::default only: {problem}")
    print(f"default only: {len(found)} problem(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
