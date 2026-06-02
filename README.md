# 🗂️ File Organizer MCP

Clean up any messy folder in seconds — from your terminal, or by simply asking
Claude: **"organize my Downloads folder."**

![File Organizer CLI in action](assets/cli-demo.png)

It sorts loose files into neat category folders (Images, Documents, Code,
Videos…) and gives you a one-command **undo**.

Built as an **MCP (Model Context Protocol)** server, so the same logic works as
a tool any AI assistant — Claude, Cursor, VS Code — can call on its own.

```
Before                          After
──────                          ─────
messy/                          messy/
├── vacation.jpg                ├── Images/      (vacation.jpg, logo.png …)
├── invoice.pdf                 ├── Documents/   (invoice.pdf, notes.txt …)
├── main.py                     ├── Code/        (main.py, index.html …)
├── demo.mp4                    ├── Videos/      (demo.mp4 …)
└── backup.zip                  └── Archives/    (backup.zip …)
```

---

## What is MCP? (in one line)

MCP is an open standard that lets AI assistants **use tools** — instead of just
talking, Claude can call functions you expose (like organizing files) on its own.

This project exposes **3 tools**:

| Tool | What it does |
|------|--------------|
| `scan_folder` | Reports what file types are in a folder (read-only, safe) |
| `organize_folder` | Sorts loose files into category subfolders |
| `undo_last` | Reverts the last organize — your safety net |

File categories: **Images · Documents · Spreadsheets · Presentations · Videos ·
Audio · Archives · Code · Installers · Other**

---

## 📦 Install

```bash
git clone https://github.com/rakshit9/file-organizer-mcp.git
cd file-organizer-mcp
pip install -r requirements.txt
```

---

## ⌨️ Option A — Use the CLI

A slick terminal experience with a scan table, animated progress bar, and a
clean summary.

```bash
python3 seed_messy.py             # create a demo ./messy folder to play with
python3 cli.py ./messy --dry-run  # preview what would move (safe, moves nothing)
python3 cli.py ./messy            # organize it for real
python3 cli.py --undo             # revert the last organize
```

Point it at any real folder:

```bash
python3 cli.py ~/Downloads
```

---

## 🤖 Option B — Use it through an AI assistant (MCP)

This is the fun part. Connect the server once, then just **ask in plain English**.

> First, find the full path to a Python that has `mcp` installed:
> ```bash
> python3 -c "import sys; print(sys.executable)"
> ```
> Use that path (shown below as `/PATH/TO/python3`) and the full path to
> `server.py` in the configs.

### Claude Desktop

Edit (create if missing):
`~/Library/Application Support/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "file-organizer": {
      "command": "/PATH/TO/python3",
      "args": ["/full/path/to/file-organizer-mcp/server.py"]
    }
  }
}
```

Restart Claude Desktop. You'll see a 🔌 tools icon, then just chat:

> "Organize my Downloads folder"
> "What's cluttering my Desktop?"
> "Undo that"

### Cursor

Settings ▸ **MCP** ▸ Add, or edit `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "file-organizer": {
      "command": "/PATH/TO/python3",
      "args": ["/full/path/to/file-organizer-mcp/server.py"]
    }
  }
}
```

Look for a **green dot** next to `file-organizer`. Switch the chat to **Agent**
mode (only Agent mode can call tools), then:

> "Use the file-organizer to organize /Users/you/Downloads"

### VS Code (Copilot agent mode)

Create `.vscode/mcp.json`:

```json
{
  "servers": {
    "file-organizer": {
      "command": "/PATH/TO/python3",
      "args": ["/full/path/to/file-organizer-mcp/server.py"]
    }
  }
}
```

### Claude Code (CLI)

```bash
claude mcp add file-organizer /PATH/TO/python3 /full/path/to/file-organizer-mcp/server.py
```

> **The pattern is always the same:** `command` = which program to run (python3),
> `args` = what to run (server.py). Write the server once → plug it into anything
> that speaks MCP.

---

## 🧠 How it works

```
You: "organize my Downloads folder"
      ↓
AI reads each tool's docstring → picks organize_folder
      ↓
asks your permission → runs your Python
      ↓
files sorted → AI replies "Moved 23 files"
```

The project is split so the core logic has **zero dependencies**:

```
organizer.py   ← pure file-sorting logic (no external packages)
   ├── server.py   wraps it as MCP tools (for AI assistants)
   └── cli.py      wraps it as a rich terminal app
```

---

## 🛟 Safety built in

- `--dry-run` previews moves without touching anything
- Never overwrites — duplicate names get `_1`, `_2` suffixes
- Every organize is logged so `undo_last` can fully revert it
- Skips hidden/system files (anything starting with `.`)

---

## 🩹 Troubleshooting

**Tool doesn't show up in Claude/Cursor?** Almost always the Python path.

- Use the **full** path (`/opt/homebrew/bin/python3`), not bare `python3` —
  apps don't share your terminal's PATH.
- Use the **full** path to `server.py`.
- **Fully quit and reopen** the app (not just close the window).
- Confirm the green dot (Cursor) or tools listed under the 🔌 icon (Claude).

---

## License

MIT — free to use, learn from, and build on.

Made by [@rakshit9](https://github.com/rakshit9) 🚀
