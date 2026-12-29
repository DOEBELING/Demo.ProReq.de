import json, pathlib, sys
sys.path.insert(0, sys.argv[1]); from en import EN
from proreq.interfaces.translation import TranslationEntry
from proreq.translate.catalogs import GettextCatalogUpdater
entries = [TranslationEntry.model_validate(e) for e in json.load(open(sys.argv[1] + "/mine.json"))]
for e, t in zip(entries, EN, strict=True):
    if "1790" in e.msgid: print(repr(e.msgid))
print(len(GettextCatalogUpdater().apply(pathlib.Path("."), "en", entries, EN)))
