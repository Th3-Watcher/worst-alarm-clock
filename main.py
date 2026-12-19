"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """Beep. Beep. Beep. The dog needs walking, the dishwasher finished, and I have decided today is your problem. Beep."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
