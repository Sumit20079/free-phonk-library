#!/usr/bin/env python3
"""Check catalog.json and rebuild README.md, CREDITS.md and catalog.csv.

Add a track: put the mp3 in tracks/<licence>/, add an entry to catalog.json, run
    python3 tools/build.py
"""
import csv, hashlib, json, pathlib, sys
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
LICENCES = {
    "CC0 1.0": "https://creativecommons.org/publicdomain/zero/1.0/",
    "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/",
    "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/",
    "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/",
}
tracks = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
errors = []
for t in tracks:
    name = f'{t["artist"]} - {t["title"]}'
    if t["license"] not in LICENCES:
        errors.append(f'{name}: licence "{t["license"]}" is not on the allowed list')
    if t["license"] != "CC0 1.0" and not t["credit"]:
        errors.append(f"{name}: needs a credit")
    if t["file"]:
        p = ROOT / t["file"]
        if not p.is_file():
            errors.append(f"{name}: missing {t['file']}")
        else:
            digest = hashlib.sha256(p.read_bytes()).hexdigest()
            t["sha256"] = t["sha256"] or digest
            if t["sha256"] != digest:
                errors.append(f"{name}: file has changed since it was added")
listed = {t["file"] for t in tracks if t["file"]}
for p in (ROOT / "tracks").rglob("*.mp3"):
    if p.relative_to(ROOT).as_posix() not in listed:
        errors.append(f"{p.name}: not in catalog.json")
if errors:
    sys.exit("\n".join(errors))

tracks.sort(key=lambda t: (not t["file"], t["artist"].lower(), t["title"].lower()))
(ROOT / "catalog.json").write_text(json.dumps(tracks, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
with open(ROOT / "catalog.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(tracks[0]))
    w.writeheader()
    w.writerows({**t, "moods": ", ".join(t["moods"])} for t in tracks)

esc = lambda s: str(s or "").replace("|", "\\|")
hosted = [t for t in tracks if t["file"]]
fma = [t for t in tracks if not t["file"] and t["source"] == "Free Music Archive"]
fsm = [t for t in tracks if not t["file"] and t["source"] == "free-stock-music.com"]

def table(rows, link, extra=()):
    out = ["| Track | Artist | Length | Licence |" + "".join(f" {h} |" for h, _ in extra), "|" + "---|" * (4 + len(extra))]
    for t in rows:
        r = f'| [{esc(t["title"])}]({link(t)}) | {esc(t["artist"])} | {t["length"]} | {t["license"]} |'
        out.append(r + "".join(f" {cell(t)} |" for _, cell in extra))
    return "\n".join(out)

page = (ROOT / "tools/README.template.md").read_text(encoding="utf-8")
for k, v in {
    "HOSTED_N": len(hosted), "LINKED_N": len(fma) + len(fsm), "FMA_N": len(fma), "FSM_N": len(fsm),
    "HOSTED": table(hosted, lambda t: quote(t["file"]), [("Source", lambda t: f'[page]({t["page"]})')]),
    "FMA": table(fma, lambda t: t["page"]),
    "FSM": table(fsm, lambda t: t["page"], [("BPM", lambda t: t["bpm"] or ""), ("Mood", lambda t: ", ".join(t["moods"]))]),
}.items():
    page = page.replace("{{" + k + "}}", str(v))
(ROOT / "README.md").write_text(page, encoding="utf-8")

c = ["# Credits", "", "Copy the block for each track you use into your video description.", ""]
for t in tracks:
    c += [f'### {t["artist"]} - {t["title"]}', "", "```text", t["credit"] or "No credit needed (CC0).", "```"]
    if t["notes"]:
        c += ["", t["notes"]]
    c.append("")
(ROOT / "CREDITS.md").write_text("\n".join(c), encoding="utf-8")
print(f"OK: {len(hosted)} hosted, {len(fma) + len(fsm)} linked")
