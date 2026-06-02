#!/usr/bin/env python3
"""
File Organizer — a cool terminal CLI
------------------------------------
Sorts a messy folder into category subfolders, with a slick live display.

Usage:
    python3 cli.py <folder>              organize a folder
    python3 cli.py <folder> --dry-run    preview without moving anything
    python3 cli.py --undo                revert the last organize

Examples:
    python3 cli.py ~/Downloads
    python3 cli.py ./messy --dry-run
"""

import sys
import time
from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
from rich.text import Text
from rich.align import Align

import organizer

console = Console()

# Emoji per category for a friendly display
CAT_ICON = {
    "Images": "🖼️", "Documents": "📄", "Spreadsheets": "📊",
    "Presentations": "📽️", "Videos": "🎬", "Audio": "🎵",
    "Archives": "🗜️", "Code": "💻", "Installers": "📦", "Other": "❓",
}


def banner():
    art = Text()
    art.append("📂  FILE ORGANIZER\n", style="bold yellow")
    art.append("clean up any messy folder in seconds", style="dim italic")
    console.print(Panel(Align.center(art), border_style="yellow", padding=(1, 4)))


def preview_table(folder: Path):
    """Show what's in the folder, grouped by category, before doing anything."""
    counts: dict[str, int] = {}
    for item in folder.iterdir():
        if item.is_file() and not item.name.startswith("."):
            cat = organizer.category_for(item.suffix)
            counts[cat] = counts.get(cat, 0) + 1

    if not counts:
        return 0

    table = Table(title=f"📋 Scan: {folder.name}", title_style="bold cyan",
                  border_style="dim", header_style="bold")
    table.add_column("Category", style="white")
    table.add_column("Files", justify="right", style="yellow")
    table.add_column("", justify="left")

    total = sum(counts.values())
    for cat, n in sorted(counts.items(), key=lambda x: -x[1]):
        bar = "█" * min(n, 30)
        table.add_row(f"{CAT_ICON.get(cat, '📁')}  {cat}", str(n), f"[green]{bar}[/green]")

    console.print(table)
    console.print(f"\n   [bold]{total}[/bold] loose files ready to sort\n")
    return total


def animate_move(total: int):
    """A satisfying progress bar while files 'move'."""
    with Progress(
        SpinnerColumn(style="yellow"),
        TextColumn("[bold]Sorting files..."),
        BarColumn(bar_width=40, complete_style="green", finished_style="green"),
        TextColumn("[green]{task.completed}/{task.total}"),
        console=console,
        transient=True,
    ) as progress:
        task = progress.add_task("sort", total=total)
        for _ in range(total):
            time.sleep(0.04)  # purely cosmetic; the real move is instant
            progress.advance(task)


def result_panel(report: str):
    lines = report.splitlines()
    body = Text()
    for line in lines:
        if line.startswith("Moved") or line.startswith("Would move"):
            body.append(line + "\n", style="bold green")
        elif line.strip().startswith("•"):
            body.append("   " + line.strip() + "\n", style="white")
        elif line.strip():
            body.append(line + "\n", style="dim")
    console.print(Panel(body, title="✨ Done", border_style="green", padding=(1, 2)))


def organize(folder_str: str, dry_run: bool):
    folder = Path(folder_str).expanduser()
    if not folder.is_dir():
        console.print(f"[bold red]✗ Not a folder:[/bold red] {folder}")
        sys.exit(1)

    banner()
    total = preview_table(folder)
    if total == 0:
        console.print(f"[yellow]Nothing to organize in[/yellow] {folder}")
        return

    if dry_run:
        report = organizer.organize_folder(str(folder), dry_run=True)
        result_panel(report)
        console.print("[dim italic]   (dry run — nothing was actually moved)[/dim italic]")
        return

    animate_move(total)
    report = organizer.organize_folder(str(folder))
    result_panel(report)
    console.print("[dim]   Tip: run [bold]python3 cli.py --undo[/bold] to revert.[/dim]\n")


def undo():
    banner()
    report = organizer.undo_last()
    console.print(Panel(Text(report, style="bold cyan"),
                        title="↩️  Undo", border_style="cyan", padding=(1, 2)))


def main():
    args = sys.argv[1:]
    if not args:
        console.print("[bold]Usage:[/bold] python3 cli.py <folder> [--dry-run] | --undo")
        sys.exit(1)

    if "--undo" in args:
        undo()
        return

    dry_run = "--dry-run" in args
    folders = [a for a in args if not a.startswith("--")]
    if not folders:
        console.print("[red]No folder given.[/red]")
        sys.exit(1)

    organize(folders[0], dry_run)


if __name__ == "__main__":
    main()
