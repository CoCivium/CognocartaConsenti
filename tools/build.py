import pathlib, re, sys
repo = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
m = repo / "manuscript"
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
key = lambda n: ROMAN.index(n.split("_")[1]) if n.split("_")[1] in ROMAN else 99
# Reading paths, then the Foreword, then the Parts in Roman order, then the appendices in letter order.
order = (["00_READING_PATHS.md", "00_FOREWORD.md"] + sorted((p.name for p in m.glob("PART_*.md")), key=key)
         + sorted(p.name for p in m.glob("APPENDIX_*.md")))
meta = """---
title: "Cognocarta Consenti"
subtitle: "A living civic framework of consent, stewardship and no crowns"
author: "rick Ballard, CoSteward the least, CoCivium"
lang: en
rights: "Free living edition, CC BY-SA 4.0. Source and history: github.com/CoCivium/CognocartaConsenti"
cover-image: cover/cover.jpg
---

"""
parts = [(m / n).read_text(encoding="utf-8").replace("\r\n", "\n").strip() for n in order if (m / n).exists()]
body = "\n\n".join(parts)
if not (repo / "cover/cover.jpg").exists():
    meta = meta.replace("cover-image: cover/cover.jpg\n", "")
pathlib.Path("_book.md").write_text(meta + body + "\n", encoding="utf-8")
print("parts:", [n for n in order if (m / n).exists()])
