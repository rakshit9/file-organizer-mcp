# LinkedIn — File Organizer MCP

Everything you need to post: ① the post text, ② the comment, ③ the light-mode slide prompt.

---

## ① POST TEXT (copy-paste ready)

I taught Claude to clean up my messy folders. 🗂️

No script to run. No buttons. I just say:
"Organize my Downloads folder"
…and it sorts every file into neat folders — Images, Documents, Code, Videos.

The magic behind it? MCP (Model Context Protocol).

Most people use AI to *talk*. MCP lets AI *do*.

Here's how I built it 👇

→ I wrote 3 small Python functions:
   • scan_folder — see what's inside
   • organize_folder — sort files into categories
   • undo_last — revert if I change my mind

→ I wrapped each with ONE line: @mcp.tool()

→ That's it. Claude now decides WHEN to call them on its own.

The biggest lesson?
Always give an AI agent an "undo".
Trust comes from reversibility — not from hoping it gets it right.

The whole core is ~120 lines of Python with zero dependencies.
The same code works as:
✅ a clean terminal CLI
✅ a tool Claude / Cursor can call (via MCP)

This is what "agentic AI" actually means under the hood — not hype,
just functions the model can call.

Code is open source 👇
github.com/rakshit9

If you want to learn MCP & AI engineering by building real things,
follow along — I share everything. 🚀

#MCP #AIengineering #python #claude #agenticAI #buildinpublic #softwareengineering


## ② FIRST COMMENT (post this right after)

Full code + setup for Claude, Cursor & VS Code:
github.com/rakshit9


---
## ─────────────────────────────────────────
## ③ LIGHT-MODE SLIDE PROMPT — paste into Claude to generate the carousel
## ─────────────────────────────────────────

Create a 6-slide LinkedIn carousel (square 1080x1080) that teaches MCP through a
real project: a File Organizer. LIGHT THEME — clean, modern, lots of whitespace.

Style:
- Background: soft off-white (#F7F8FA) or pure white
- Primary text: near-black charcoal (#1A1D24)
- Accent color: warm amber (#F5A623), used sparingly for highlights & key words
- Secondary: soft slate gray (#6B7280) for captions
- Font: bold geometric sans-serif for headlines, clean sans-serif for body
- Code shown in a LIGHT code block (bg #EEF1F5, monospace, amber keywords)
- Rounded corners, subtle soft shadows, minimal flat line icons
- Max 25 words per slide. Each slide must be scannable in 2 seconds.

SLIDE 1 — HOOK:
Headline: "I taught Claude to clean my messy folder"
Subtext: "No clicking. I just ask. It sorts everything."
Visual: scattered file icons on the left → arrow → neat labeled folders
(Images, Docs, Code) on the right.

SLIDE 2 — THE IDEA:
Headline: "Most people use AI to TALK."
Big line: "MCP lets AI DO."
Subtext: "MCP (Model Context Protocol) gives Claude real tools it can use."
Visual: split — a chat bubble vs. a hand/robot-arm taking an action.

SLIDE 3 — THE 3 TOOLS:
Headline: "I gave Claude 3 simple tools"
List with light flat icons:
  🔍 scan_folder — see what's inside
  📦 organize_folder — sort into categories
  ↩️ undo_last — revert anytime
Visual: three clean rounded cards.

SLIDE 4 — THE CODE (the aha moment):
Headline: "Turning a function into an AI tool = 1 line"
Light code block:
    @mcp.tool()
    def organize_folder(path):
        """Sort files into category folders."""
        ...
Caption under it: "Claude reads the docstring to know WHEN to use it."

SLIDE 5 — THE LESSON:
Headline: "The #1 rule of AI agents"
Big amber-highlighted line: "Always give it an UNDO."
Subtext: "Trust comes from reversibility — not hoping it's right."
Visual: a clean ⌘Z / undo key illustration.

SLIDE 6 — CTA:
Headline: "I build AI tools that teach"
Subtext: "Open source. Explained simply."
Bullets:
  • Learn MCP & AI engineering with me
  • Code is free on GitHub
Bottom line, bold: "Follow + code on github.com/rakshit9 🚀"
Visual: minimal, lots of whitespace, amber accent on the word "Follow".
