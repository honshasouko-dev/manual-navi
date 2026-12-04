from pathlib import Path
from urllib.parse import quote
import json
import subprocess

root = Path(__file__).resolve().parent

items = []

for p in sorted((root / "manuals").glob("*.pdf")):

    relative_path = p.relative_to(root).as_posix()

    result = subprocess.run(
        ["git", "log", "-1", "--format=%cs", "--", relative_path],
        cwd=root,
        capture_output=True,
        text=True
    )

    updated = result.stdout.strip()

    items.append({
        "name": p.stem,
        "path": "manuals/" + quote(p.name),
        "updated": updated
    })

(root / "manuals.json").write_text(
    json.dumps(items, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

print(f"{len(items)} PDF manuals indexed")
