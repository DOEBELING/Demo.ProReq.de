"""Completeness check of the demo: everything ProReq brings by default has an example (ProReq #846).

Without AI, the check compares the default schema and the standard navigation of the installed ProReq with the
content of the demo. Nothing is copied from ProReq, so a new type or page of a release is found on its own.

- Errors: an element type, kind, state, link type or standard view without an example.
- Hints: a subkind without an example. They never fail the check.

`.github/completeness.yml` holds two lists:

- `exceptions`: what does not fit the story of the demo, each with its reason;
- `known`: errors of today that will be filled. The list only shrinks: a filled entry has to be removed, and
  `--base` refuses entries that the target branch does not have.

The id of a gap: `type:<type>`, `kind:<type>.<kind>`, `subkind:<type>.<subkind>`,
`status:<workflow>.<status>`, `implementation:<status>`, `link:<link type>`, `page:<area>/<chapter>` (or the
address of another page that the book marks as empty), `view:<view>` and `view:<view>/<category>`.

The standard views are read from a built book: the script builds the German book itself, or takes `--book`.

Usage: python .github/scripts/completeness.py [project root] [--book DIR] [--base GIT_REF]
"""

from __future__ import annotations

import argparse
import os
import posixpath
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import yaml

from proreq.schema import load_schema, read_project
from proreq.schema.standard_navigation import AREAS, fixed_docname

# Where the page of a chapter lies. A rename in ProReq breaks the import, so the check cannot pass by mistake.
from proreq.sphinx.areas.sources import EMPTY_DOCS
from proreq.views.catalog import VIEW_SPECS

LIST_FILE = ".github/completeness.yml"
LANGUAGE = "de"

# an entry of the tree that the book marks as empty (grey and italic)
EMPTY_ENTRY = re.compile(r'class="[^"]*\bempty\b[^"]*"[^>]*><a[^>]*href="([^"#]*)')


def slug_key(key: str) -> str:
    """The file name of the page of a view category, as ProReq builds it."""
    return key.lower().replace(".", "-").replace(" ", "-")


def schema_universe(schema) -> dict[str, str]:
    """Every id that the schema asks an example for → a text that names it."""
    wanted: dict[str, str] = {}
    for name, spec in schema.types.items():
        wanted[f"type:{name}"] = f"element type {name}"
        for kind, kind_spec in spec.kinds.items():
            wanted[f"kind:{name}.{kind}"] = f"kind {kind} of {name}"
            # kinds may share their subkinds (the buying roles of a person group): one example of each is enough
            for subkind in kind_spec.subkinds:
                wanted[f"subkind:{name}.{subkind}"] = f"subkind {subkind} of {name}"
        if spec.workflow:
            for status in spec.workflow.statuses:
                wanted[f"status:{spec.workflow.name}.{status}"] = f"state {status} of workflow {spec.workflow.name}"
    for status in schema.value_list("implementation_status"):
        wanted[f"implementation:{status}"] = f"implementation state {status}"
    for name in schema.link_types:
        wanted[f"link:{name}"] = f"link type {name}"
    return wanted


def schema_examples(project) -> set[str]:
    """Every id of the schema that the content of the project shows."""
    found: set[str] = set()
    if project.explorations:
        found.add("type:exploration")
    if project.context_pages:
        found.add("type:context_page")
    for item in [*project.elements.values(), *project.explorations.values()]:
        header = item.header
        name = header.type
        spec = project.schema.types[name]
        found.add(f"type:{name}")
        kind = getattr(item, "kind", "") or ""
        if kind:
            found.add(f"kind:{name}.{kind}")
            if subkind := getattr(header, "subkind", None):
                found.add(f"subkind:{name}.{subkind}")
        if spec.workflow and (status := getattr(header, "status", None)):
            found.add(f"status:{spec.workflow.name}.{status}")
        if status := getattr(getattr(header, "implementation", None), "status", None):
            found.add(f"implementation:{status}")
        if hasattr(header, "all_links"):  # not an exploration
            found.update(f"link:{link}" for link in header.all_links())
    return found


def empty_pages(book: Path) -> set[str]:
    """The pages that the tree of the built book marks as empty, as addresses without `.html`."""
    empty: set[str] = set()
    tree_seen = False
    for path in book.rglob("*.html"):
        text = path.read_text(encoding="utf-8", errors="replace")
        tree_seen = tree_seen or 'class="leaf' in text
        folder = path.parent.relative_to(book).as_posix()
        for link in EMPTY_ENTRY.findall(text):
            target = posixpath.normpath(posixpath.join(folder, link)) if link else path.relative_to(book).as_posix()
            empty.add(target.removesuffix(".html"))
    if not tree_seen:
        raise SystemExit(f"::error::completeness: no tree found in the book {book}; did ProReq change its pages?")
    return empty


def walk(chapters):
    for chapter in chapters:
        yield chapter
        yield from walk(chapter.children)


def view_gaps(book: Path) -> tuple[dict[str, str], set[str]]:
    """The standard views of ProReq: (every id → text, the ids that have an example)."""
    wanted: dict[str, str] = {}
    found: set[str] = set()
    empty = empty_pages(book)
    chapter_docs: set[str] = set()
    for area in AREAS:
        for chapter in area.chapters:
            # views, check lists, appendix: no page of their own while they have nothing to show
            if chapter.generated and chapter.generated not in EMPTY_DOCS:
                continue
            docname = EMPTY_DOCS.get(chapter.generated) or fixed_docname(area.key, chapter.key)
            chapter_docs.add(docname)
            key = f"page:{area.key}/{chapter.key}"
            wanted[key] = f"page „{chapter.title.get(LANGUAGE)}“ ({area.title.get(LANGUAGE)})"
            exists = bool(chapter.generated) or (book / f"{docname}.html").is_file()
            if exists and docname not in empty:
                found.add(key)
    for docname in empty - chapter_docs:
        wanted[f"page:{docname}"] = f"page {docname}"
    for name, view in VIEW_SPECS.items():
        wanted[f"view:{name}"] = f"view {view.title}"
        folder = view.slug.removesuffix("/index")
        shown = (book / f"{view.slug}.html").is_file()
        if shown:
            found.add(f"view:{name}")
        for chapter in walk(view.chapters):
            if chapter.select is None and not chapter.children:
                continue  # its work products live outside the book: never a page
            key = f"view:{name}/{chapter.key}"
            wanted[key] = f"category {chapter.key} of the view {view.title}"
            if (book / f"{folder}/{slug_key(chapter.key)}.html").is_file():
                found.add(key)
    # a view that is off has one gap, not one for each of its categories
    for name in VIEW_SPECS:
        if f"view:{name}" not in found:
            found.update(key for key in wanted if key.startswith(f"view:{name}/"))
    return wanted, found


def read_lists(text: str) -> tuple[dict[str, str], list[str]]:
    data = yaml.safe_load(text) or {}
    return dict(data.get("exceptions") or {}), list(data.get("known") or [])


def judge(wanted: dict[str, str], found: set[str], exceptions: dict[str, str], known: list[str], base_known=None):
    """(errors, hints, known gaps) as lines of text."""
    errors: list[str] = []
    hints: list[str] = []
    listed: list[str] = []
    for key, reason in exceptions.items():
        if key not in wanted:
            errors.append(f"exception {key}: ProReq has no such thing any more; remove it from {LIST_FILE}")
        elif not str(reason or "").strip():
            errors.append(f"exception {key}: without a reason")
        elif key in found:
            hints.append(f"exception {key} is not needed: the demo has an example")
    gaps = {key: text for key, text in wanted.items() if key not in found and key not in exceptions}
    for key in known:
        if key in exceptions:
            errors.append(f"known {key}: it is an exception already; remove it from `known`")
        elif key not in gaps or key.startswith("subkind:"):
            errors.append(f"known {key}: no open gap; remove it from `known` in {LIST_FILE}")
        if base_known is not None and key not in base_known:
            errors.append(f"known {key}: the list only shrinks; add an example or an exception with its reason")
    for key, text in gaps.items():
        if key.startswith("subkind:"):
            hints.append(f"no example: {text} [{key}]")
        elif key in known:
            listed.append(f"known, to be filled: {text} [{key}]")
        else:
            errors.append(f"no example: {text} [{key}]")
    return errors, hints, listed


def base_lists(root: Path, ref: str) -> list[str] | None:
    """The `known` list of the target branch; None if that branch has no list file yet."""
    subprocess.run(["git", "-C", str(root), "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"], check=True,
                   stdout=subprocess.DEVNULL)
    shown = subprocess.run(["git", "-C", str(root), "show", f"{ref}:{LIST_FILE}"], capture_output=True, text=True)
    return read_lists(shown.stdout)[1] if shown.returncode == 0 else None


def build_book(root: Path, out: Path) -> Path:
    command = ["proreq", "book", "--offline", "--lang", LANGUAGE, "--out", str(out)]
    if (root / "test-results.json").is_file():
        command += ["--results", "test-results.json"]
    result = subprocess.run(command, cwd=root, capture_output=True, text=True)
    if result.returncode:
        print(result.stdout[-4000:], result.stderr[-4000:], sep="\n")
        raise SystemExit("::error::completeness: the book cannot be built")
    return out / LANGUAGE


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--book", help="a built German book (folder with index.html); else the script builds one")
    parser.add_argument("--base", help="git ref of the target branch: `known` must not grow against it")
    args = parser.parse_args(argv)
    started = time.monotonic()
    root = Path(args.root).resolve()

    project = read_project(root, strict=True)
    # the default schema of ProReq, not narrowed by the settings of the project
    schema = load_schema()
    wanted = schema_universe(schema)
    found = schema_examples(project)
    with tempfile.TemporaryDirectory() as temporary:
        book = Path(args.book) if args.book else build_book(root, Path(temporary))
        view_wanted, view_found = view_gaps(book)
    wanted.update(view_wanted)
    found |= view_found

    exceptions, known = read_lists((root / LIST_FILE).read_text(encoding="utf-8"))
    base_known = base_lists(root, args.base) if args.base else None
    errors, hints, listed = judge(wanted, found, exceptions, known, base_known)

    for line in errors:
        print(f"::error::completeness: {line}")
    for line in [*listed, *hints]:
        print(line)
    summary = (
        f"completeness: {len(errors)} error(s), {len(hints)} hint(s), {len(listed)} known gap(s), "
        f"{len(exceptions)} exception(s), {time.monotonic() - started:.0f} s"
    )
    print(summary)
    if report := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(report, "a", encoding="utf-8") as handle:
            handle.write(f"### {summary}\n\n")
            for title, lines in (("Errors", errors), ("Known gaps", listed), ("Hints", hints)):
                if lines:
                    handle.write(f"**{title}**\n\n" + "".join(f"- {line}\n" for line in lines) + "\n")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
