"""Build only the offline chapter 14 pilot. Never evaluate lesson content."""
import json
from pathlib import Path

assets = Path(__file__).resolve().parent
chapter = assets.parent
lesson = json.loads((chapter / "lesson-data.json").read_text(encoding="utf-8"))
flow, = [q for q in lesson["level1"] if q["lens"] == "flow"]
visual = flow["visual"]
labels = [f"{target} · WAN {link}" for target in ("Máy in", "Website") for link in ("nối", "ngắt")]
if visual["kind"] != "simulate" or [row[0] for row in visual["items"]] != labels:
    raise ValueError("Expected four printer/web × WAN scenarios in control order")
data = dict(caption=visual["caption"], cases=visual["items"], sources=[p["src"] for p in flow["points"]])
template = (assets / "anatomy.template").read_text(encoding="utf-8")
payload = json.dumps(data, ensure_ascii=False, indent=2).replace("<", "\\u003c")
page = template.replace("__FLOW_DATA__", payload, 1)
(chapter / "anatomy.html").write_bytes(page.encode("utf-8"))
