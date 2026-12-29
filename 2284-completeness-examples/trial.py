import pathlib, re, sys, glob, yaml
sys.path.insert(0, sys.argv[2]); from examples import EXAMPLES, SUBKINDS
root = pathlib.Path(sys.argv[1]); n = 9001
NEED = {e["head"]["subkind"]: 9001 + i for i, e in enumerate(EXAMPLES) if e["head"]["type"] == "need"}
related = int(sys.argv[3])
for e in EXAMPLES:
    head = dict(id=n, **e["head"]); head["status"] = "draft"; links = {k: [NEED.get(x, x) for x in v] for k, v in e["links"].items()}
    if head.get("subkind") == "reliability": links["related_to"] = [related]
    head["links"] = links; head["source"] = "https://github.com/DOEBELING/ProReq/issues/2284"
    d = root / e["folder"]; d.mkdir(parents=True, exist_ok=True)
    name = re.sub(r"[^A-Za-z0-9]+", "_", head["title"].replace("ä","ae").replace("ö","oe").replace("ü","ue").replace("ß","ss").replace("Ü","Ue").replace("Ä","Ae").replace("Ö","Oe")).strip("_")
    (d / f"{name}_{n}.md").write_text("---\n" + yaml.safe_dump(head, allow_unicode=True, sort_keys=False, width=1000) + "---\n" + e["body"] + "\n")
    n += 1
for num, sub in SUBKINDS.items():
    f = pathlib.Path(glob.glob(str(root / f"de/**/*_{num}.md"), recursive=True)[0])
    f.write_text(f.read_text().replace("kind: working_agreement\n", f"kind: working_agreement\nsubkind: {sub}\n", 1))
f = pathlib.Path(glob.glob(str(root / "de/**/*_1896.md"), recursive=True)[0])
f.write_text(f.read_text().replace("has_need: [1897]", f"has_need: [1897, {NEED['oem']}]"))
