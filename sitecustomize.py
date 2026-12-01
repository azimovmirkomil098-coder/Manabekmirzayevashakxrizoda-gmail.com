"""Boot-time repair for the orphaned AI template tail in core.py."""
from pathlib import Path

_path = Path(__file__).resolve().with_name("core.py")
if _path.exists():
    _text = _path.read_text(encoding="utf-8")
    start = _text.find('\n               "buttons": [("b_chat",')
    if start >= 0:
        end = _text.find("\n\nBASE_LABELS", start)
        if end >= 0:
            _path.write_text(_text[:start] + _text[end:], encoding="utf-8")
