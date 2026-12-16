from __future__ import annotations

import os
import sys

# ═══════════════════════════════════════════════════════════════
# Terminal colours & width
# ═══════════════════════════════════════════════════════════════


if sys.version_info < (3, 8):
    sys.exit("OPass requires Python 3.8 or higher.")

# ── Terminal width helper ─────────────────────────────────────
def _term_width() -> int:
    try:
        return min(os.get_terminal_size().columns, 120)
    except OSError:
        return 72

# ── ANSI color support detection ──────────────────────────────
_USE_COLOR: bool = (
    sys.stdout.isatty()
    and os.environ.get("NO_COLOR", "") == ""
    and os.environ.get("TERM", "") != "dumb"
)

class C:
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    BOLD    = "\033[1m"
    RESET   = "\033[0m"
    MAGENTA = "\033[95m"
    BLUE    = "\033[94m"
    DIM     = "\033[2m"
    ORANGE  = "\033[38;5;208m"
    UNDER   = "\033[4m"

def color(text: object, clr: str) -> str:
    if not _USE_COLOR:
        return str(text)
    return clr + str(text) + C.RESET
