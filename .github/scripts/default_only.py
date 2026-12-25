"""Safety rule of the demo: the book shows only what ProReq brings by default.

The demo shall show ProReq exactly as a new project gets it from the template, nothing of its own (project
lead, 11 Dec 2026: "in der Demo darf es NUR Seiten geben, die dem Template von ProReq entsprechen. Ich will
dort NUR den Default erleben"). This script fails the build when the project has anything else:

- the pages lie in the folder of the primary language (`de/<area>/<chapter>/`, ProReq D988); ProReq itself says
  which place a path means, so the rule follows its folder names;
- the root page (`de/index.md`) holds only the short text of the start page (ProReq #873): without `contents` it
  adds no area and no chapter;
- no page of a whole area: it would add own chapters;
- a page fills a fixed chapter of the standard navigation (`<area>/<chapter>/index.md`); no own area or chapter;
- the architecture holds only arc42 pages with `arc42_chapter: 1` to `12` in the header, no chapter page;
- the communication strategy holds only pages of the situation analysis, no chapter page;
- `context/` holds only `corporate-identity/<element>/` with the files of a primary element of the Corporate
  Identity pages (logo, colour, typeface, icons; ProReq D319), see `FILES_FOLDER` and `ELEMENTS` below;
- besides the pages only images (SVG, PNG, JPEG, GIF, WebP) that a page shows, e.g. the logo;
- no `contents`, `part` or `group` in a front matter; no folder `elements/`;
- no own schema (`schemas.json`): the default schema of ProReq applies;
- `book/` holds only `conf.py` with the project name and the default extensions.

Usage: python .github/scripts/default_only.py [project root]
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path

import yaml

from proreq.schema import load_project_settings
from proreq.schema.folders import fold_all
from proreq.schema.layout import element_number
from proreq.schema.standard_navigation import AREAS

# The folder of the brand files below `context/` and its sub-folders. They stand here and not in an import, because they
# are private names of ProReq that move: a moved one stopped the delivery of the demo (ProReq #797). ProReq keeps them
# in `proreq/migrate/design_elements.py` (`FOLDER`, `_FOLDERS`).
FILES_FOLDER = "corporate-identity"
ELEMENTS = ("logo", "colour", "typeface", "icons")
EXTENSIONS = ["myst_parser", "sphinx_needs", "proreq.sphinx"]
IMAGES = (".svg", ".png", ".jpg", ".jpeg", ".gif", ".webp")


def places() -> set[str]:
    """The keys of the places: fixed chapters that the project fills, not the parts ProReq writes."""
    return {chapter.key for area in AREAS for chapter in area.chapters if not chapter.generated}


def front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    return yaml.safe_load(text.split("---\n", 2)[1]) or {}


def page_problem(key: str, area: str | None, header: dict, keys: set[str]) -> str | None:
    """What is wrong with the place `key` (e.g. `scope.md`, `architecture/x.md`) that ProReq reads from the path."""
    part, _, page = key.rpartition("/")
    stem = page.removesuffix(".md")
    if (area or "").startswith("own:"):
        return "no own area"
    if key == "index.md" and not area:
        return None  # the text of the start page; `contents`, `part` and `group` are refused for every page
    if not part:
        return None if stem in keys else "a page fills a fixed chapter of the standard navigation, nothing else"
    if stem in ("README", "index") or part not in ("architecture", "communication-strategy"):
        return "no own chapter and no chapter page"
    if part == "architecture" and header.get("arc42_chapter") not in range(1, 13):
        return "the architecture holds only arc42 pages (`arc42_chapter: 1` to `12` in the header)"
    return None


def problems(root: Path) -> list[str]:
    found: list[str] = []
    language = load_project_settings(root).languages.primary
    base = root / language
    keys = places()
    if (root / "elements").exists():
        found.append("elements/: the elements lie in the folder of their chapter")
    if not base.is_dir():
        found.append(f"{language}/: the folder of the primary language is missing")
    pages: list[str] = []
    for path in sorted(base.rglob("*")):
        relative = path.relative_to(root)
        if path.is_dir() or path.name in ("README.md", ".gitattributes"):  # both written by ProReq (D991)
            continue
        if element_number(relative) is not None or element_number(f"{relative.parent}.md") is not None:
            continue  # an element, or a file in the folder of an element
        if path.suffix == ".md":
            pages.append(path.relative_to(base).as_posix())
        elif path.suffix.lower() not in IMAGES:
            found.append(f"{relative.as_posix()}: only Markdown pages and the images they show")
    for page, (key, area) in fold_all(pages).items():
        header = front_matter(base / page)
        if problem := page_problem(key, area, header, keys):
            found.append(f"{language}/{page}: {problem}")
        for name in ("contents", "part", "group"):
            if name in header:
                found.append(f"{language}/{page}: `{name}` makes an own chapter or area")
    context = root / "context"
    for path in sorted(context.rglob("*")):
        parts = path.relative_to(context).parts
        brand = parts[0] == FILES_FOLDER and (len(parts) == 1 or parts[1] in ELEMENTS)
        if not brand or path.is_dir() != (len(parts) < 3):
            found.append(
                f"{path.relative_to(root).as_posix()}: context/ holds only {FILES_FOLDER}/<{'|'.join(ELEMENTS)}>/ with files"
            )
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
