"""Check a one-page CV PDF: page count, and for every bullet the number of lines and how full
its last line is. Usage: python tools/cv_check.py cv.pdf [out.png]
A bullet passes when it has at most 2 lines and its last line reaches >= 90% of the text width.
"""
import sys
import pymupdf

pdf = sys.argv[1]
doc = pymupdf.open(pdf)
print("pages:", len(doc))
page = doc[0]
if len(sys.argv) > 2:
    page.get_pixmap(dpi=110).save(sys.argv[2])

lines = []
for b in page.get_text("dict")["blocks"]:
    for l in b.get("lines", []):
        text = "".join(s["text"] for s in l["spans"]).strip()
        if text:
            lines.append((round(l["bbox"][1], 1), l["bbox"][0], l["bbox"][2], text))
# merge spans on the same baseline
rows = {}
for y, x0, x1, t in sorted(lines):
    key = next((k for k in rows if abs(k - y) < 2), y)
    r = rows.setdefault(key, [x0, x1, ""])
    r[0], r[1], r[2] = min(r[0], x0), max(r[1], x1), (r[2] + " " + t).strip()
rows = [(y, *v) for y, v in sorted(rows.items())]
right = max(r[2] for r in rows)
bullet_x = None
items, cur = [], None
for y, x0, x1, t in rows:
    if t.startswith("•"):
        cur = {"text": t, "lines": [(x0, x1)]}
        items.append(cur)
        bullet_x = x0
    elif cur and bullet_x is not None and x0 > bullet_x + 3 and abs(y - prev_y) < 16:
        cur["lines"].append((x0, x1))
    else:
        cur = None
    prev_y = y
ok = True
for it in items:
    x0_text = it["lines"][1][0] if len(it["lines"]) > 1 else it["lines"][0][0] + 8
    width = right - x0_text
    fill = (it["lines"][-1][1] - x0_text) / width
    flag = "OK " if len(it["lines"]) <= 2 and fill >= 0.90 else "FIX"
    ok &= flag == "OK "
    print(f"{flag} lines={len(it['lines'])} last={fill:4.0%}  {it['text'][:70]}")
print("ALL OK" if ok and len(doc) == 1 else "NEEDS WORK")
