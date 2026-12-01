"""Embed state card packs into the app's index.html.
Usage: python3 embed.py <index.html> <dir with XX.json packs>
Each state becomes <script type="application/json" id="sp-XX"> (parsed only when that state is picked),
plus one small <script type="application/json" id="sp-meta"> with names and exam facts for the picker.
"""
import json, sys, glob, os, re, html

idx, src = sys.argv[1], sys.argv[2]
s = open(idx).read()
START, END = "<!--STATEPACKS-->", "<!--/STATEPACKS-->"
meta, blocks = {}, []
for p in sorted(glob.glob(os.path.join(src, "*.json"))):
    d = json.load(open(p))
    st = d["state"]
    if st in ("WA", "IL"):
        continue  # built into the app already
    cards = [[c["cat"], c["q"].strip(), c["a"].strip(), [x.strip() for x in c["d"]], c.get("why", "").strip(), c.get("ref", "").strip(), c.get("src", "").strip()]
             + ([c["exp"]] if c.get("exp") else []) for c in d["cards"]]
    ex = d.get("exam") or {}
    meta[st] = {
        "name": d["name"], "program": bool(d.get("program", True)), "agency": d.get("agency", ""),
        "agency_url": d.get("agency_url", ""), "rules_cite": d.get("rules_cite", ""), "rules_url": d.get("rules_url", ""),
        "rules_amended": d.get("rules_amended"),
        "exam": {k: ex.get(k) for k in ["questions", "pass_pct", "minutes", "format", "fee_usd", "study_url", "notes", "src"]},
        "summary": d.get("summary", [])[:12], "checked": d.get("checked", "2026-11"), "unverified": d.get("unverified", [])[:12], "n": len(cards),
    }
    j = json.dumps(cards, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    blocks.append(f'<script type="application/json" id="sp-{st}">{j}</script>')
mj = json.dumps(meta, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
block = START + "\n" + f'<script type="application/json" id="sp-meta">{mj}</script>\n' + "\n".join(blocks) + "\n" + END
if START in s:
    s = s[: s.index(START)] + block + s[s.index(END) + len(END):]
else:
    i = s.index("<script>/* ts-fsrs")
    s = s[:i] + block + "\n" + s[i:]
open(idx, "w").write(s)
print(f"embedded {len(meta)} states, {sum(m['n'] for m in meta.values())} cards, {len(block)//1024} KB")
