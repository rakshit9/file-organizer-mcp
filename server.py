#!/usr/bin/env python3
"""
File Organizer MCP Server
-------------------------
Gives Claude tools to clean up messy folders.
Just tell Claude: "organize my Downloads folder" and it will:
  1. scan_folder  -> see what's inside
  2. organize_folder -> sort files into category subfolders
  3. undo_last    -> revert the last organize (safety net)

The actual logic lives in organizer.py (dependency-free) so the CLI and
the macOS Quick Action can reuse it without needing the mcp package.

Run with:  python server.py        (stdio MCP server)
"""

from mcp.server.fastmcp import FastMCP

import organizer

mcp = FastMCP("file-organizer")

# Re-export so other modules importing from server.py keep working
CATEGORIES = organizer.CATEGORIES
_category_for = organizer.category_for


@mcp.tool()
def scan_folder(folder_path: str) -> str:
    """Scan a folder and report what file types are inside (without moving anything).

    Args:
        folder_path: Absolute path to the folder to scan (e.g. ~/Downloads).
    """
    return organizer.scan_folder(folder_path)


@mcp.tool()
def organize_folder(folder_path: str, dry_run: bool = False) -> str:
    """Sort loose files in a folder into category subfolders (Images, Documents, etc.).

    Args:
        folder_path: Absolute path to the folder to organize.
        dry_run: If true, show what WOULD move without actually moving anything.
    """
    return organizer.organize_folder(folder_path, dry_run)


@mcp.tool()
def undo_last() -> str:
    """Undo the most recent organize_folder operation, moving files back."""
    return organizer.undo_last()


if __name__ == "__main__":
    mcp.run()
