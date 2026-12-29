import json, pathlib, shutil, sys
from babel.messages.pofile import read_po, write_po
src, dst = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
mine = json.load(open(sys.argv[3]))
base = pathlib.Path("locales/en/LC_MESSAGES")
for name in sorted({e["catalog"] for e in mine}):
    s, d = src / base / name, dst / base / name
    if not d.exists():
        d.parent.mkdir(parents=True, exist_ok=True); shutil.copy(s, d); continue
    with s.open("rb") as f: cs = read_po(f, locale="en")
    with d.open("rb") as f: cd = read_po(f, locale="en")
    for e in (e for e in mine if e["catalog"] == name):
        m = cs.get(e["msgid"]); cd.add(m.id, m.string, locations=m.locations)
    with d.open("wb") as f: write_po(f, cd, width=76)
