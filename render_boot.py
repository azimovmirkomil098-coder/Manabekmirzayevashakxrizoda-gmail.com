"""Render boot helper: remove orphaned AI template text, validate Python, then start the bot."""
from pathlib import Path
import os
import py_compile
import sys

root = Path(__file__).resolve().parent
core = root / "core.py"
text = core.read_text(encoding="utf-8")

orphan = '''               "buttons": [("b_chat", "💬 Suhbat"), ("b_clear", "🧹 Yangi suhbat"), ("b_buy", "💳 Hisob / Paketlar"),
                            ("b_help", "❓ Yordam"), ("b_contact", "☎️ Aloqa")]},
'''
text = text.replace(orphan, "")
core.write_text(text, encoding="utf-8")

# Compile every application module before starting Telegram polling.
for path in root.glob("*.py"):
    py_compile.compile(str(path), doraise=True)

os.execv(sys.executable, [sys.executable, str(root / "botforge_bot.py")])
