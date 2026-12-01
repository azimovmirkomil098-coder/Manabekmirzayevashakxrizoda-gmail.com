from pathlib import Path

core = Path(__file__).with_name("core.py")
text = core.read_text(encoding="utf-8")
start = text.find('    "video": {"name": "🎞 Video yaratuvchi bot",')
if start >= 0:
    base = text.find("\nBASE_LABELS", start)
    if base >= 0:
        block = text[start:base]
        close = block.rfind("}]}")
        if close >= 0:
            keep = block[:close + 3]
            text = text[:start] + keep + text[base:]
            core.write_text(text, encoding="utf-8")
