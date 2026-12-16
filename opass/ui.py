from __future__ import annotations

from datetime import datetime
from typing import List, Optional
import os

from .colours import C, _term_width, color

# ═══════════════════════════════════════════════════════════════
# UI helpers
# ═══════════════════════════════════════════════════════════════


def clear() -> None:
    os.system("cls" if os.name == "nt" else "clear")

def pause() -> None:
    input(color("\n  [↩] Press Enter to continue…", C.YELLOW))

def print_header(title: str) -> None:
    W = min(_term_width(), 64)
    print()
    print(color("─" * W, C.CYAN))
    print(color("  " + title, C.BOLD + C.CYAN))
    print(color("─" * W, C.CYAN))

def section(title: str) -> None:
    print()
    print(color("  ┌─ " + title, C.YELLOW + C.BOLD))

def row(key: str, val: object, width: int = 22,
        val_color: Optional[str] = None) -> None:
    vc  = val_color or C.WHITE
    pad = width - len(str(key))
    print("  " + color("│", C.YELLOW) + "  " +
          color(str(key) + ":" + " " * max(pad, 1), C.CYAN) +
          color(str(val), vc))

def ok(msg: str)   -> None: print("  " + color("[✔]", C.GREEN)  + "  " + color(msg, C.WHITE))
def err(msg: str)  -> None: print("  " + color("[✘]", C.RED)    + "  " + color(msg, C.RED))
def warn(msg: str) -> None: print("  " + color("[!]", C.ORANGE) + "  " + color(msg, C.YELLOW))
def nfo(msg: str)  -> None: print("  " + color("[*]", C.CYAN)   + "  " + color(msg, C.DIM + C.WHITE))

def now_str()     -> str: return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
def ts_compact()  -> str: return datetime.now().strftime("%Y%m%d_%H%M%S")

def _prompt(label: str, default: str = "") -> str:
    hint = f" [{default}]" if default else ""
    try:
        val = input(color("  [»] ", C.YELLOW) +
                    color(f"{label}{hint}: ", C.WHITE)).strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return default
    return val if val else default

def _prompt_int(label: str, default: int,
                lo: int = 1, hi: int = 9999) -> int:
    raw = _prompt(label, str(default))
    try:
        return max(lo, min(hi, int(raw)))
    except ValueError:
        warn(f"Invalid number — using default ({default}).")
        return default

def _prompt_bool(label: str, default: bool = False) -> bool:
    d   = "Y/n" if default else "y/N"
    try:
        raw = input(color("  [»] ", C.YELLOW) +
                    color(f"{label} [{d}]: ", C.WHITE)).strip().lower()
    except (EOFError, KeyboardInterrupt):
        print()
        return default
    if not raw:
        return default
    return raw in ("y", "yes", "1", "true")

def _prompt_choice(label: str, choices: List[str],
                   default: str = "") -> str:
    opts = "/".join(choices)
    raw  = _prompt(f"{label} ({opts})", default).upper()
    if raw in [c.upper() for c in choices]:
        return raw
    return default.upper()
