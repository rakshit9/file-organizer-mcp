"""Quick local test of the organizer logic (no MCP client needed)."""
from pathlib import Path
from server import scan_folder, organize_folder, undo_last

# Build a messy test folder
test = Path("/tmp/messy_folder")
test.mkdir(exist_ok=True)
sample_files = [
    "photo.jpg", "screenshot.png", "report.pdf", "notes.txt",
    "data.csv", "song.mp3", "movie.mp4", "archive.zip",
    "script.py", "index.html", "random.xyz",
]
for name in sample_files:
    (test / name).write_text("dummy")

print("=== SCAN ===")
print(scan_folder(str(test)))

print("\n=== ORGANIZE (dry run) ===")
print(organize_folder(str(test), dry_run=True))

print("\n=== ORGANIZE (for real) ===")
print(organize_folder(str(test)))

print("\n=== FOLDER NOW LOOKS LIKE ===")
for p in sorted(test.rglob("*")):
    rel = p.relative_to(test)
    print(f"  {'[dir] ' if p.is_dir() else '      '}{rel}")

print("\n=== UNDO ===")
print(undo_last())

print("\n=== FOLDER AFTER UNDO ===")
for p in sorted(test.rglob("*")):
    print(f"  {p.relative_to(test)}")
