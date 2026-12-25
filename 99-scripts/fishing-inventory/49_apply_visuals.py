#!/usr/bin/env python3
"""49_apply_visuals.py - apply visuals.py to every existing note in place (no regeneration needed)."""
from collections import Counter

import visuals

done = Counter()
for d, pre, _ in visuals.KINDS:
    for f in sorted((visuals.VAULT / d).rglob(f"{pre}*.md")):
        old = f.read_text(encoding="utf-8")
        new = visuals.apply(str(f.relative_to(visuals.VAULT)), old)
        if new != old:
            f.write_text(new, encoding="utf-8", newline="\n")
        done[(d, "with visuals" if visuals.START in new else "none")] += 1
for k, v in sorted(done.items()):
    print(k[0], k[1], v)
