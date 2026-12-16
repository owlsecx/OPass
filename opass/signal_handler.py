from __future__ import annotations

import sys

from .colours import C, color

# ═══════════════════════════════════════════════════════════════
# Signal handler
# ═══════════════════════════════════════════════════════════════


def _handle_signal(sig: int, _frame: object) -> None:
    print(color("\n\n  [!] Interrupted — owlsec.org  🦉\n", C.YELLOW))
    sys.exit(0)
