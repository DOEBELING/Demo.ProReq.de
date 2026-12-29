import pathlib
from proreq.translate.catalogs import GettextCatalogUpdater
u = GettextCatalogUpdater(); root = pathlib.Path(".")
u.update(root, ["en"])
p = u.pending(root, "en")
print(len(p))
import json
json.dump([e.model_dump(mode="json") for e in p], open("../draft/pending.json","w"), ensure_ascii=False, indent=1)
