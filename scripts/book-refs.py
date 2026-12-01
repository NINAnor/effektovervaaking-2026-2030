"""Pre-render step for the book.

Quarto books hide every chapter's ::: {#refs} block and collect all references
on the first chapter that has one. Our reports want their own references in
section 8, so we write the block with four colons (:::: {#refs}), which Quarto
does not detect. The submodule reports (Kystlynghei, effektovervaking_forests)
use three colons; this script switches them to four in the working copy only.
"""
import os
import re
from pathlib import Path

pat = re.compile(r"^:::(\s*\{#refs[\s}])", re.M)
for f in os.environ.get("QUARTO_PROJECT_INPUT_FILES", "").splitlines():
    p = Path(f)
    if p.suffix != ".qmd" or not p.exists():
        continue
    s = p.read_text(encoding="utf-8")
    new = pat.sub(r"::::\1", s)
    if new != s:
        p.write_text(new, encoding="utf-8")
        print(f"book-refs: {f}")
