#!/usr/bin/env python3
"""Export the self-contained blog preview as a static GitHub Pages site."""

import argparse
import base64
import hashlib
import json
import re
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("preview", type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    original = args.preview.read_text(encoding="utf-8")
    assets = root / "assets"
    assets.mkdir(exist_ok=True)
    replacements = {}

    def extract(match):
        mime, encoded = match.groups()
        data = base64.b64decode(encoded, validate=True)
        extension = {"image/jpeg": "jpg", "video/mp4": "mp4"}[mime]
        digest = hashlib.sha256(data).hexdigest()
        relative = f"assets/{digest[:20]}.{extension}"
        (root / relative).write_bytes(data)
        replacements[relative] = match.group(0)
        return relative

    html = re.sub(r"data:(image/jpeg|video/mp4);base64,([A-Za-z0-9+/=]+)", extract, original)
    restored = html
    for relative, embedded in replacements.items():
        restored = restored.replace(relative, embedded)
    assert restored == original, "The export must preserve the source content and media bytes"
    html = html.replace("<title>RoboHarness-Zero blog (draft)</title>",
                        "<title>Detect, Retry, Resume — RoboHarness-Zero</title>")
    html = html.replace("</head>", '<link rel="canonical" href="https://odessey159.github.io/roboharness-blog/">\n</head>', 1)
    (root / "index.html").write_text(html, encoding="utf-8")
    (root / ".nojekyll").touch()
    manifest = {
        "source_file": args.preview.name,
        "source_sha256": hashlib.sha256(args.preview.read_bytes()).hexdigest(),
        "site": "https://odessey159.github.io/roboharness-blog/",
        "content_preserved": True,
        "changes": ["Externalized embedded media without re-encoding", "Published page title and canonical URL"],
        "files": {},
    }
    for path in [root / "index.html", *sorted(assets.iterdir())]:
        data = path.read_bytes()
        manifest["files"][path.relative_to(root).as_posix()] = {
            "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()
        }
    (root / "publication.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
