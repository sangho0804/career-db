"""Remove empty Markdown outputs mapped from source images; never delete images."""

from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path


IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg"}


def repository_root() -> Path:
    return Path(__file__).resolve().parents[2]


def main() -> int:
    started_at = datetime.now()
    repo_root = repository_root()
    input_root = repo_root / "career_materials"
    output_root = repo_root / "_career_db" / "extracted"
    log_root = repo_root / "_career_db" / "logs"

    input_root.mkdir(parents=True, exist_ok=True)
    output_root.mkdir(parents=True, exist_ok=True)
    log_root.mkdir(parents=True, exist_ok=True)

    checked = 0
    removed = 0
    kept = 0
    details = [f"Started: {started_at.isoformat(timespec='seconds')}"]

    images = sorted(
        (
            path
            for path in input_root.rglob("*")
            if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
        ),
        key=lambda path: path.as_posix().lower(),
    )

    for image_path in images:
        checked += 1
        relative_image = image_path.relative_to(input_root)
        markdown_path = (output_root / relative_image).with_suffix(".md")

        if not markdown_path.exists():
            details.append(f"MISS {relative_image.as_posix()} | no mapped Markdown")
            continue

        if markdown_path.read_text(encoding="utf-8", errors="replace").strip():
            kept += 1
            details.append(f"KEEP {markdown_path.relative_to(output_root).as_posix()}")
            continue

        markdown_path.unlink()
        removed += 1
        details.append(f"REMOVE {markdown_path.relative_to(output_root).as_posix()}")

    finished_at = datetime.now()
    details.extend(
        [
            f"Finished: {finished_at.isoformat(timespec='seconds')}",
            f"Images checked: {checked}",
            f"Empty Markdown removed: {removed}",
            f"Non-empty Markdown kept: {kept}",
            "Source images removed: 0",
        ]
    )

    stamp = started_at.strftime("%Y%m%d_%H%M%S_%f")
    log_path = log_root / f"remove_empty_image_md_{stamp}.log"
    log_path.write_text("\n".join(details) + "\n", encoding="utf-8")

    print(
        f"Images checked: {checked} | Empty Markdown removed: {removed} | "
        f"Non-empty Markdown kept: {kept}"
    )
    print(f"Log: {log_path.relative_to(repo_root).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
