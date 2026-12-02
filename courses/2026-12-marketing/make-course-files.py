"""Build course-files.zip: what participants download on the day.

Contents: the handout (open it in a browser) and the practice folders, unpacked
from props/*.zip so nobody has to unzip a zip inside a zip. Flat: unzipped into
the practice folder, it gives practice/handout.html, practice/decrap-me, and so on.
Rebuild after re-rendering the handout or changing a prop:

    quarto render courses/2026-12-marketing/handout.qmd
    python3 courses/2026-12-marketing/make-course-files.py
"""

import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = {
    "handout.html": HERE / "handout.html",
}
PROPS = ["ai-label-paper", "decrap-me", "founders-study", "pivot-interviews", "messy-project", "references-practice"]
README = """AI in the terminal. BI, Department of Marketing, 3 December 2026.

Open handout.html in your browser: every prompt from the day, with a copy button.
Each folder here is one exercise. Open a session in that folder to work on it.

Questions: jonas.moss@bi.no
"""

out = HERE / "course-files.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    stamp = (2026, 12, 3, 12, 0, 0)
    info = zipfile.ZipInfo("README.txt", stamp)
    z.writestr(info, README, zipfile.ZIP_DEFLATED)
    for name, path in FILES.items():
        info = zipfile.ZipInfo(name, stamp)
        z.writestr(info, path.read_bytes(), zipfile.ZIP_DEFLATED)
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
