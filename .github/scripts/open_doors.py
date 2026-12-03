# Publie dans keys.js les clés (chiffrées par le mot de passe) des portes dont l'heure est passée.
import json, os
from datetime import datetime
from zoneinfo import ZoneInfo

wrapped = json.loads(os.environ["AVENT_KEYS"])
now = datetime.now(ZoneInfo("Europe/Zurich"))
out = {}
for d in range(1, 25):
    if now >= datetime(2026, 12, d, 8, 0, tzinfo=ZoneInfo("Europe/Zurich")):
        out[str(d)] = wrapped[str(d)]
js = "window.__WRAPPED=" + json.dumps(out, separators=(",", ":")) + ";\n"
old = open("keys.js").read() if os.path.exists("keys.js") else ""
if js != old:
    open("keys.js", "w").write(js)
    print("Portes ouvertes :", ", ".join(out))
else:
    print("Rien de nouveau.")
