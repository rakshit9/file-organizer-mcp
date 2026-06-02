#!/usr/bin/env python3
"""
Core file-organizing logic — pure Python, zero dependencies.

Both the MCP server (server.py) and the CLI import from here.
Keeping this dependency-free means the macOS Quick Action can run it with
the system python (/usr/bin/python3) without installing anything.
"""

import json
import shutil
from pathlib import Path

# Map file extensions -> destination folder name
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".heic", ".bmp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".md", ".rtf", ".odt", ".pages"],
    "Spreadsheets": [".xls", ".xlsx", ".csv", ".numbers"],
    "Presentations": [".ppt", ".pptx", ".key"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".webm"],
    "Audio": [".mp3", ".wav", ".flac", ".m4a", ".aac"],
    "Archives": [".zip", ".tar", ".gz", ".rar", ".7z", ".dmg"],
    "Code": [".py", ".js", ".ts", ".html", ".css", ".json", ".java", ".cpp", ".go", ".rs"],
    "Installers": [".pkg", ".exe", ".deb", ".app"],
}

# Where we remember the last move so we can undo it
UNDO_FILE = Path.home() / ".file_organizer_undo.json"


def category_for(ext: str) -> str:
    ext = ext.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Other"


def scan_folder(folder_path: str) -> str:
    """Report what file types are in a folder (read-only, moves nothing)."""
    folder = Path(folder_path).expanduser()
    if not folder.is_dir():
        return f"Error: '{folder}' is not a valid folder."

    counts: dict[str, int] = {}
    total = 0
    for item in folder.iterdir():
        if item.is_file() and not item.name.startswith("."):
            counts[category_for(item.suffix)] = counts.get(category_for(item.suffix), 0) + 1
            total += 1

    if total == 0:
        return f"'{folder}' has no loose files to organize."

    lines = [f"Found {total} files in {folder}:"]
    for category, count in sorted(counts.items(), key=lambda x: -x[1]):
        lines.append(f"  • {category}: {count} file(s)")
    return "\n".join(lines)


def organize_folder(folder_path: str, dry_run: bool = False) -> str:
    """Sort loose files into category subfolders. Records moves for undo."""
    folder = Path(folder_path).expanduser()
    if not folder.is_dir():
        return f"Error: '{folder}' is not a valid folder."

    moves: list[tuple[str, str]] = []
    summary: dict[str, int] = {}

    for item in folder.iterdir():
        if not item.is_file() or item.name.startswith("."):
            continue

        category = category_for(item.suffix)
        dest_dir = folder / category
        dest = dest_dir / item.name

        counter = 1
        while dest.exists():
            dest = dest_dir / f"{item.stem}_{counter}{item.suffix}"
            counter += 1

        if not dry_run:
            dest_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(dest))
            moves.append((str(dest), str(item)))

        summary[category] = summary.get(category, 0) + 1

    if not summary:
        return f"Nothing to organize in '{folder}'."

    verb = "Would move" if dry_run else "Moved"
    lines = [f"{verb} {sum(summary.values())} files:"]
    for category, count in sorted(summary.items(), key=lambda x: -x[1]):
        lines.append(f"  • {category}: {count} file(s)")

    if not dry_run:
        UNDO_FILE.write_text(json.dumps(moves))
        lines.append("\nDone. Say 'undo' to revert this.")
    else:
        lines.append("\n(dry run — nothing was actually moved)")

    return "\n".join(lines)


def undo_last() -> str:
    """Undo the most recent organize_folder operation."""
    if not UNDO_FILE.exists():
        return "Nothing to undo."

    moves = json.loads(UNDO_FILE.read_text())
    restored = 0
    for current_path, original_path in moves:
        current = Path(current_path)
        original = Path(original_path)
        if current.exists():
            shutil.move(str(current), str(original))
            restored += 1
            if current.parent.is_dir() and not any(current.parent.iterdir()):
                current.parent.rmdir()

    UNDO_FILE.unlink()
    return f"Restored {restored} files to their original location."
