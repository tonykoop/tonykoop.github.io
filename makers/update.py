"""Regenerate maker links after a catalog refresh. No network access."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / "makers"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("feed", type=Path, help="Maker instrument-video-curator scripts/feed.py")
    p.add_argument("--as-of", help="Date for a reproducible snapshot. Omit to use today.")
    p.add_argument("--listings", action="store_true", help="Include explicitly labeled discovery links")
    args = p.parse_args()
    catalog = ROOT / "catalog.json"
    index = ROOT / "library.html"
    text = index.read_text(encoding="utf-8")
    text = re.sub(r'<a class="maker-guide" href="watch.html#[a-z0-9-]+">[^<]*</a>', "", text)
    with tempfile.TemporaryDirectory() as tmp:
        command = [sys.executable, str(args.feed), "build", str(catalog), str(HERE / "techniques.json"),
                   str(HERE / "videos.json"), tmp]
        if args.listings:
            command.append("--listings")
        if args.as_of:
            command.extend(["--as-of", args.as_of])
        subprocess.run(command, check=True)
        page = (Path(tmp) / "watch.html").read_text(encoding="utf8")
        for item in json.loads(catalog.read_text(encoding="utf8")):
            slug = item["slug"]
            record = json.loads((Path(tmp) / "packets" / (slug + ".json")).read_text(encoding="utf8"))
            label = "▶ Maker videos" if record["clips"] else "Find technique videos"
            link = f'<a class="maker-guide" href="watch.html#{slug}">{label}</a>'
            pattern = rf'(<article data-slug="{re.escape(slug)}"(?:(?!</article>).)*)(</article>)'
            text, n = re.subn(pattern, lambda m: m[1]+link+m[2], text, flags=re.S)
            if n != 1:
                raise ValueError(f"Expected one library card for {slug}")
        if 'href="watch.html"' not in text:
            anchor = '<a href="#browse">Browse</a>'
            if anchor not in text:
                raise ValueError("Missing library navigation")
            text = text.replace(anchor, anchor+'<a href="watch.html">Watch makers</a>', 1)
        if "/* Maker links */" not in text:
            text = text.replace("</style>", """/* Maker links */
.maker-guide{display:inline-block;margin-top:12px;color:var(--sea);font:600 15px system-ui;text-underline-offset:4px}
</style>""", 1)
        page = page.replace('<div class="eyebrow">Instrument workshop',
                            '<a href="library.html#browse" style="color:#fffaf0">← Instrument library</a>'
                            '<div class="eyebrow">Instrument workshop', 1)
        (ROOT / "watch.html").write_bytes(page.encode())
        index.write_bytes(text.encode())


if __name__ == "__main__":
    main()
