"""Publish the SVG exported next to each *.plantuml file of this folder.

The SVG is exported by hand next to its source (VS Code PlantUML extension),
because plantuml.com refuses scripts and the school server is down.
This script moves it to static/images/ (site) and copies it to medias/ of the slides repository,
so the site page and the slides show the same diagram.

Usage:
    python copy_svg.py                          # every *.plantuml file
    python copy_svg.py methode_en_v_sequence    # only the given diagrams (names without extension)
"""

import shutil
import sys
from pathlib import Path

SOURCE_DIR = Path(__file__).resolve().parent                                   # static/images/plantuml/
SITE_DIR = SOURCE_DIR.parent                                                   # static/images/
SLIDES_DIR = SOURCE_DIR.parents[3] / "2243.2-Genie_Logiciel-SLIDES" / "medias"


def publish(source: Path) -> bool:
    exported = SOURCE_DIR / f"{source.stem}.svg"
    site = SITE_DIR / exported.name
    if not exported.exists():
        if site.exists():
            print(f"skip    {exported.name} (no new export)")
            return True
        print(f"MISSING {exported.name} (export it next to {source.name})")
        return False
    exported.replace(site)
    shutil.copyfile(site, SLIDES_DIR / exported.name)
    print(f"ok      {exported.name} -> static/images/ + slides medias/")
    return True


def main() -> int:
    if not SLIDES_DIR.is_dir():
        print(f"Slides repository not found: {SLIDES_DIR}")
        return 1
    names = sys.argv[1:]
    sources = [SOURCE_DIR / f"{name}.plantuml" for name in names] if names else sorted(SOURCE_DIR.glob("*.plantuml"))
    missing = [source.name for source in sources if not source.exists()]
    if missing:
        print("Not found: " + ", ".join(missing))
        return 1
    results = [publish(source) for source in sources]
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
