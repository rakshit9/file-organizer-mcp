#!/usr/bin/env python3
"""
Seed a messy folder INSIDE this project so you can demo the organizer locally.

Creates ./messy/ with lots of mixed files (and a few nested subfolders),
exactly the kind of clutter the organizer cleans up.

Run:  python3 seed_messy.py
Then organize it with the CLI or the MCP server (via Claude).
"""

import random
import shutil
from pathlib import Path

HERE = Path(__file__).parent
MESSY = HERE / "messy"

# A big pool of realistic messy filenames across every category
FILES = [
    # Images
    "vacation_2024.jpg", "IMG_0423.jpg", "IMG_0424.jpg", "logo_final.png",
    "logo_final_v2.png", "screenshot 2026-05-30.png", "banner.webp", "icon.svg",
    "selfie.heic", "diagram.png",
    # Documents
    "resume.pdf", "resume_OLD.pdf", "invoice_march.pdf", "contract_signed.pdf",
    "notes.txt", "todo.txt", "README_draft.md", "meeting_notes.docx",
    "cover_letter.docx", "ebook.pdf",
    # Spreadsheets
    "budget_2026.xlsx", "expenses.xlsx", "data_export.csv", "leads.csv",
    "analytics.csv",
    # Presentations
    "pitch_deck.pptx", "demo_slides.key",
    # Videos
    "screen_recording.mp4", "demo.mov", "birthday.mp4",
    # Audio
    "voice_memo.m4a", "podcast_ep12.mp3", "song.flac",
    # Archives
    "project_backup.zip", "photos.zip", "old_site.tar.gz", "release.dmg",
    # Code
    "main.py", "utils.py", "index.html", "styles.css", "app.js",
    "config.json", "Dockerfile", "test_main.py",
    # Installers
    "Setup.pkg", "tool.deb",
    # Other / weird
    "untitled", "stuff.xyz", "._weirdcache", "random.bak",
]

# A few nested subfolders with their own clutter (organizer works per-folder,
# so these stay as-is — they show the "before" is realistically messy)
SUBFOLDERS = {
    "New folder": ["draft1.docx", "draft2.docx", "image1.png"],
    "untitled folder": ["data.csv", "script.py", "archive.zip"],
}


def seed():
    if MESSY.exists():
        shutil.rmtree(MESSY)
    MESSY.mkdir(parents=True)

    for name in FILES:
        (MESSY / name).write_text("dummy content for demo")

    for folder_name, contents in SUBFOLDERS.items():
        sub = MESSY / folder_name
        sub.mkdir()
        for name in contents:
            (sub / name).write_text("dummy content")

    loose = len(FILES)
    print(f"Created messy folder at:\n  {MESSY}\n")
    print(f"  • {loose} loose files")
    print(f"  • {len(SUBFOLDERS)} cluttered subfolders")
    print(f"\nNow organize it:\n  python3 cli.py \"{MESSY}\"")
    print(f"Preview first:\n  python3 cli.py \"{MESSY}\" --dry-run")


if __name__ == "__main__":
    seed()
