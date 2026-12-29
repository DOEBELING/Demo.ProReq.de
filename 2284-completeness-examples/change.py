import glob, json, sys, datetime, yaml, pathlib
sys.path.insert(0, sys.argv[2]); from examples import EXAMPLES, SUBKINDS
root = pathlib.Path(sys.argv[1]); SRC = "https://github.com/DOEBELING/ProReq/issues/2284"
ref = {e["head"]["subkind"]: "new:" + e["head"]["subkind"] for e in EXAMPLES if e["head"]["type"] == "need"}
els = []
for i, e in enumerate(EXAMPLES):
    h = dict(e["head"]); h["status"] = "draft"
    links = {k: [ref.get(x, x) for x in v] for k, v in e["links"].items()}
    if h.get("subkind") == "reliability": links["related_to"] = [1634]
    h["links"] = links; h["source"] = SRC
    name = ref.get(h.get("subkind")) if h["type"] == "need" else f"new:example-{i}"
    els.append({"action": "created", "ref": name, "header": h, "body": e["body"]})
def load(n):
    t = pathlib.Path(glob.glob(str(root / f"de/**/*_{n}.md"), recursive=True)[0]).read_text().split("---\n", 2)
    h = yaml.safe_load(t[1]); h.pop("id"); return h
for n, sub in SUBKINDS.items():
    h = load(n); h["subkind"] = sub
    els.append({"action": "changed", "number": n, "header": h})
h = load(1896); h["links"]["has_need"].append("new:oem")
els.append({"action": "changed", "number": 1896, "header": h})
json.dump({"elements": els, "ticket": "DOEBELING/ProReq#2284", "sources": [SRC],
  "summary": "an example for everything that had none",
  "bodies": {"en": "The completeness check named three gaps and eleven missing subkinds. Twelve new elements and the subkind of the two definitions fill them. The new elements are drafts.",
             "de": "Die Vollständigkeitsprüfung nannte drei Lücken und elf fehlende Unterarten. Zwölf neue Elemente und die Unterart der beiden Definitionen füllen sie. Die neuen Elemente sind Entwürfe."},
  "metadata": {"author": {"name": "Andreas Döbeling [AI]", "email": "A.AI@doebeling.de"}, "author_date": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
               "committer": {"name": "Claude Sonnet 5.6", "email": "noreply@anthropic.com"}},
  "attribution": "human", "origin": "ai", "ai_models": [],
  "co_authors": [{"name": "Andreas Döbeling", "email": "A@Doebeling.de"}], "translate": False}, sys.stdout, ensure_ascii=False, indent=1)
