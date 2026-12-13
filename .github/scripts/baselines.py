"""Baselines of the demo: the frozen books under `baselines/<name>/` of the site (ProReq D79).

A baseline is a Git tag of the project whose name fits the setting `baseline_names` (here `date`:
`2026-12-13`, a second one on the same day `2026-12-13.2`). A tag is never moved or deleted. The book of
a baseline is built once from the commit of its tag and then kept as it is, so that it stays the book of
that time, even when ProReq has changed since.

Commands (run in the work tree of the project, after `git fetch --tags`):

    python .github/scripts/baselines.py key
        Print the cache key of the baselines: a digest of every tag name with its commit.

    python .github/scripts/baselines.py build SITE
        Make sure that SITE/baselines/<name>/ exists for every baseline tag: a folder that was restored from
        the cache stays as it is (it must name the commit of its tag); a missing one is built from its tag
        with `proreq book --baseline`, in a work tree of its own, in the primary language of the project.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from proreq.schema import load_project_settings
from proreq.testreport import baseline_name_ok


def baseline_tags(root: Path) -> dict[str, str]:
    """Tag name -> commit of every tag that fits the naming scheme of the baselines, oldest name first."""
    scheme = load_project_settings(root).baseline_names
    out = subprocess.run(
        [
            "git",
            "for-each-ref",
            "--format=%(refname:strip=2) %(*objectname) %(objectname)",
            "refs/tags",
        ],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    found: dict[str, str] = {}
    for line in out.splitlines():
        name, *ids = line.split()
        commit = (
            ids[0] if len(ids) > 1 else ids[-1]
        )  # an annotated tag shows its commit first
        if baseline_name_ok(name, scheme):
            found[name] = commit
    return dict(sorted(found.items()))


def key(root: Path) -> str:
    text = "".join(f"{name} {commit}\n" for name, commit in baseline_tags(root).items())
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def build(root: Path, site: Path) -> int:
    tags = baseline_tags(root)
    print(f"baselines: {len(tags)} tag(s): {', '.join(tags) or 'none'}")
    problems = 0
    for name, commit in tags.items():
        folder = site / "baselines" / name
        if folder.is_dir():
            frozen = json.loads(
                (folder / "baseline.json").read_text(encoding="utf-8")
            ).get("commit")
            if frozen != commit:
                print(
                    f"::error::baseline {name}: kept book is of commit {frozen}, but the tag names {commit}"
                )
                problems += 1
            else:
                print(f"baselines: {name} is kept as it is (commit {commit[:10]})")
            continue
        with tempfile.TemporaryDirectory() as work:
            tree = Path(work) / name
            subprocess.run(
                ["git", "worktree", "add", "--detach", str(tree), commit],
                cwd=root,
                check=True,
            )
            try:
                command = [
                    "proreq",
                    "book",
                    "--root",
                    str(tree),
                    "--out",
                    str(site.resolve()),
                    "--offline",
                ]
                results = tree / "test-results.json"
                if results.is_file():
                    command += ["--results", str(results)]
                command += ["--baseline", name]
                print(f"baselines: build {name} from commit {commit[:10]}")
                if subprocess.run(command, cwd=tree, check=False).returncode != 0:
                    print(
                        f"::error::baseline {name}: the book of its tag does not build"
                    )
                    problems += 1
            finally:
                subprocess.run(
                    ["git", "worktree", "remove", "--force", str(tree)],
                    cwd=root,
                    check=False,
                )
    return 1 if problems else 0


def main(argv: list[str]) -> int:
    root = Path.cwd()
    if argv[:1] == ["key"]:
        print(key(root))
        return 0
    if len(argv) == 2 and argv[0] == "build":
        return build(root, Path(argv[1]))
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
