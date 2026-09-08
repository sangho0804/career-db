"""Convert files under career_materials to Markdown while preserving paths."""

from __future__ import annotations

import sys
import warnings
from datetime import datetime
from pathlib import Path


SUPPORTED_EXTENSIONS = {
    ".pdf",
    ".pptx",
    ".docx",
    ".xlsx",
    ".xls",
    ".txt",
    ".csv",
    ".png",
    ".jpg",
    ".jpeg",
}
TEXT_EXTENSIONS = {".txt", ".csv"}
TEXT_ENCODINGS = ("utf-8", "utf-8-sig", "cp949", "euc-kr")


def repository_root() -> Path:
    return Path(__file__).resolve().parents[2]


def read_text_with_fallback(source: Path) -> tuple[str, str]:
    for encoding in TEXT_ENCODINGS:
        try:
            return source.read_text(encoding=encoding), encoding
        except UnicodeDecodeError:
            continue
    return source.read_text(encoding="utf-8", errors="replace"), "utf-8 (replacement)"


def discover_sources(input_root: Path) -> list[Path]:
    return sorted(
        (
            path
            for path in input_root.rglob("*")
            if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS
        ),
        key=lambda path: path.as_posix().lower(),
    )


def output_path_for(source: Path, input_root: Path, output_root: Path) -> Path:
    relative = source.relative_to(input_root)
    return (output_root / relative).with_suffix(".md")


def convert_with_markitdown(source: Path) -> str:
    try:
        from markitdown import MarkItDown
    except ImportError as exc:
        raise RuntimeError(
            "MarkItDown is not installed. Run: python -m pip install -r requirements.txt"
        ) from exc

    result = MarkItDown().convert(str(source))
    text = getattr(result, "text_content", None)
    if text is None:
        raise RuntimeError("MarkItDown returned no text_content field")
    return text


def write_log(log_root: Path, started_at: datetime, lines: list[str]) -> Path:
    log_root.mkdir(parents=True, exist_ok=True)
    stamp = started_at.strftime("%Y%m%d_%H%M%S_%f")
    log_path = log_root / f"convert_to_md_{stamp}.log"
    log_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return log_path


def main() -> int:
    started_at = datetime.now()
    repo_root = repository_root()
    input_root = repo_root / "career_materials"
    output_root = repo_root / "_career_db" / "extracted"
    log_root = repo_root / "_career_db" / "logs"

    input_root.mkdir(parents=True, exist_ok=True)
    output_root.mkdir(parents=True, exist_ok=True)

    sources = discover_sources(input_root)
    success = 0
    skipped = 0
    failed = 0
    details = [
        f"Started: {started_at.isoformat(timespec='seconds')}",
        f"Supported files found: {len(sources)}",
    ]

    claimed_outputs: dict[Path, Path] = {}

    for source in sources:
        relative_source = source.relative_to(input_root)
        output_path = output_path_for(source, input_root, output_root)

        previous_source = claimed_outputs.get(output_path)
        if previous_source is not None:
            failed += 1
            details.append(
                "FAIL "
                f"{relative_source.as_posix()} | output collision with "
                f"{previous_source.relative_to(input_root).as_posix()}"
            )
            continue
        claimed_outputs[output_path] = source

        try:
            if output_path.exists() and output_path.stat().st_mtime >= source.stat().st_mtime:
                skipped += 1
                details.append(f"SKIP {relative_source.as_posix()} | output is current")
                continue

            if source.suffix.lower() in TEXT_EXTENSIONS:
                content, encoding = read_text_with_fallback(source)
                method = f"text reader: {encoding}"
            else:
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    content = convert_with_markitdown(source)
                method = "MarkItDown"

            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(content, encoding="utf-8")
            success += 1
            details.append(
                f"OK   {relative_source.as_posix()} -> "
                f"{output_path.relative_to(output_root).as_posix()} | {method}"
            )
        except Exception as exc:  # Keep batch conversion running and log each failure.
            failed += 1
            details.append(
                f"FAIL {relative_source.as_posix()} | {type(exc).__name__}: {exc}"
            )

    finished_at = datetime.now()
    details.extend(
        [
            f"Finished: {finished_at.isoformat(timespec='seconds')}",
            f"Success: {success}",
            f"Skipped: {skipped}",
            f"Failed: {failed}",
        ]
    )
    log_path = write_log(log_root, started_at, details)

    print(f"Found: {len(sources)} | Success: {success} | Skipped: {skipped} | Failed: {failed}")
    print(f"Log: {log_path.relative_to(repo_root).as_posix()}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

