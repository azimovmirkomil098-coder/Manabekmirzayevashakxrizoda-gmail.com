"""Render startup compatibility: remove an orphaned AI template block before Python imports core.py."""
from pathlib import Path
import re

path = Path(__file__).with_name("core.py")
if path.exists():
    text = path.read_text(encoding="utf-8")
    fixed = re.sub(
        r'\n\s+"buttons": \[\("b_chat".*?\("b_contact".*?\]\},',
        "",
        text,
        count=1,
        flags=re.DOTALL,
    )
    if fixed != text:
        path.write_text(fixed, encoding="utf-8")
