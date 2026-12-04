"""Build course-files.zip: what participants download on the day.

Contents: the practice folders, unpacked
from props/*.zip so nobody has to unzip a zip inside a zip. Flat: unzipped into
the practice folder, it gives practice/decrap-me, practice/ai-label-paper, and so on.
Rebuild after re-rendering the handout or changing a prop:

    quarto render courses/2026-12-economics/handout.qmd
    python3 courses/2026-12-economics/make-course-files.py
"""

import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROPS = ["ai-label-paper", "decrap-me", "references-practice"]

out = HERE / "course-files.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    stamp = (2026, 12, 4, 13, 0, 0)
    for prop in PROPS:
        with zipfile.ZipFile(HERE / "props" / f"{prop}.zip") as src:
            names = src.namelist()
            # Some props have a top folder named after them; some don't.
            prefix = "" if all(n.startswith(f"{prop}/") for n in names) else f"{prop}/"
            for n in names:
                info = zipfile.ZipInfo(f"{prefix}{n}", stamp)
                if n.endswith("/"):
                    info.external_attr = 0o40755 << 16
                    z.writestr(info, b"")
                else:
                    z.writestr(info, src.read(n), zipfile.ZIP_DEFLATED)
print(f"Wrote {out.relative_to(HERE.parent.parent)} ({out.stat().st_size // 1024} KB)")
