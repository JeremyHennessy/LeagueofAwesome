#!/usr/bin/env python3
"""Bounded source palette checks; not a rendered accessibility audit."""
import re
from pathlib import Path
CSS = (Path(__file__).resolve().parents[1] / "prototype/style.css").read_text()
palette = dict(re.findall(r"--([\w-]+):(#(?:[0-9a-fA-F]{6}))(?:;|})", CSS))
# Literal foregrounds/backgrounds used in the current stylesheet.
palette.update(intro="#e2e9df", quiet="#bfcfc5", footer="#dce6dc",
               focus="#b45e13", border="#82938b", hover="#254841", pure="#ffffff")
for key in ("intro", "quiet", "footer", "focus", "border", "hover"):
    assert palette[key] in CSS, f"Reconcile literal colour: {key}"
def luminance(h):
    values = [int(h[i:i+2], 16)/255 for i in (1,3,5)]
    linear = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in values]
    return sum(a*b for a,b in zip(linear,(.2126,.7152,.0722)))
pairs = [
    ("ink","paper"), ("ink","white"), ("muted","paper"), ("muted","white"),
    ("link","paper"), ("link","white"), ("white","deep"), ("accent","deep"),
    ("intro","deep"), ("quiet","deep"), ("footer","deep"), ("ink","accent"),
    ("pure","deep"), ("pure","hover"), ("ink","pure"),
    ("focus","paper"), ("focus","white"), ("focus","deep"), ("border","pure"), ("border","white"),
]
for i,(fg,bg) in enumerate(pairs):
    a,b = sorted((luminance(palette[fg]), luminance(palette[bg])))
    ratio = (b+.05)/(a+.05)
    threshold = 4.5 if i < 15 else 3
    assert ratio >= threshold, f"{fg}/{bg}: {ratio:.3f} < {threshold}"
    print(f"{fg}/{bg}: {ratio:.3f}:1 (minimum {threshold})")
print("PASS: 20 selected source palette pairs; not full rendered accessibility.")
