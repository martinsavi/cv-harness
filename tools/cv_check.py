"""Check a one-page CV PDF.

Usage: python tools/cv_check.py cv.pdf [cv.png]

Passes when:
- the PDF has exactly one page;
- every bullet has at most 2 lines and its last line reaches >= 90% of the text width;
- the text fills >= 95% of the page height (no empty space at the bottom).
The optional PNG is a render of the page: always look at it before calling the CV done.
"""
import sys
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")

LINE_FILL = 0.90
PAGE_FILL = 0.95

pdf = sys.argv[1]
doc = pymupdf.open(pdf)
page = doc[0]
if len(sys.argv) > 2:
    page.get_pixmap(dpi=110).save(sys.argv[2])

lines = []
for b in page.get_text("dict")["blocks"]:
    for l in b.get("lines", []):
        text = "".join(s["text"] for s in l["spans"]).strip()
        if text:
            lines.append((round(l["bbox"][1], 1), l["bbox"][0], l["bbox"][2], l["bbox"][3], text))

# merge spans that share a baseline
rows = {}
for y, x0, x1, y1, t in sorted(lines):
    key = next((k for k in rows if abs(k - y) < 2), y)
    r = rows.setdefault(key, [x0, x1, y1, ""])
    r[0], r[1], r[2], r[3] = min(r[0], x0), max(r[1], x1), max(r[2], y1), (r[3] + " " + t).strip()
rows = [(y, *v) for y, v in sorted(rows.items())]

right = max(r[2] for r in rows)
top = min(r[0] for r in rows)
bottom = max(r[3] for r in rows)
page_h = page.rect.height
margin = top  # assume symmetric top/bottom margins
page_fill = (bottom - top) / (page_h - 2 * margin)

items, cur, prev_y, bullet_x = [], None, None, None
for y, x0, x1, y1, t in rows:
    if t.startswith("•"):
        cur = {"text": t, "lines": [(x0, x1)]}
        items.append(cur)
        bullet_x = x0
    elif cur and x0 > bullet_x + 3 and prev_y is not None and abs(y - prev_y) < 16:
        cur["lines"].append((x0, x1))
    else:
        cur = None
    prev_y = y

ok = len(doc) == 1
print(f"{'OK ' if len(doc) == 1 else 'FIX'} pages={len(doc)}")
for it in items:
    x0_text = it["lines"][1][0] if len(it["lines"]) > 1 else it["lines"][0][0] + 8
    fill = (it["lines"][-1][1] - x0_text) / (right - x0_text)
    good = len(it["lines"]) <= 2 and fill >= LINE_FILL
    ok &= good
    print(f"{'OK ' if good else 'FIX'} lines={len(it['lines'])} last={fill:4.0%}  {it['text'][:70]}")
good = page_fill >= PAGE_FILL
ok &= good
print(f"{'OK ' if good else 'FIX'} page filled={page_fill:4.0%} (need >= {PAGE_FILL:.0%})")
print("ALL OK" if ok else "NEEDS WORK")
sys.exit(0 if ok else 1)
