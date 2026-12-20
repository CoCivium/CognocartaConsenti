import pathlib, re, sys
repo = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
m = repo / "manuscript"
order = ["00_ABOUT.md", "PART_I_DRAFT1__FIXED.md"] + sorted(
    p.name for p in m.glob("PART_*.md") if p.name != "PART_I_DRAFT1__FIXED.md")
meta = """---
title: "Cognocarta Consenti"
subtitle: "A living civic framework of consent, stewardship and no crowns"
author: "CoCivium"
lang: en
rights: "Free living edition. Source and history: github.com/CoCivium/CognocartaConsenti"
cover-image: cover/cover.jpg
---

"""
parts = [(m / n).read_text(encoding="utf-8").replace("\r\n", "\n").strip() for n in order if (m / n).exists()]
body = "\n\n".join(parts)
if not (repo / "cover/cover.jpg").exists():
    meta = meta.replace("cover-image: cover/cover.jpg\n", "")
pathlib.Path("_book.md").write_text(meta + body + "\n", encoding="utf-8")
print("parts:", [n for n in order if (m / n).exists()])
