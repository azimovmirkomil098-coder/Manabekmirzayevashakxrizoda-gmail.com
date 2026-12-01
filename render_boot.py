"""Render boot helper: removes orphaned AI template text, validates Python, then starts the bot."""
from pathlib import Path
import os
import py_compile
import sys

root = Path(__file__).resolve().parent
core = root / "core.py"
text = core.read_text(encoding="utf-8")

# Remove the orphaned AI button block left after the video template.
marker = '               "buttons": [("b_chat",'
if marker in text:
    start = text.index(marker)
    end = text.find("\n\nBASE_LABELS", start)
    if end != -1:
        core.write_text(text[:start] + text[end:], encoding="utf-8")

for path in root.glob("*.py"):
    py_compile.compile(str(path), doraise=True)

os.execv(sys.executable, [sys.executable, str(root / "botforge_bot.py")])
