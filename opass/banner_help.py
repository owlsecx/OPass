from __future__ import annotations

import re

from .colours import C, _term_width, color

# ═══════════════════════════════════════════════════════════════
# Banner & help
# ═══════════════════════════════════════════════════════════════


_VERSION = "v2.0.0"

def banner() -> None:
    W = _term_width()
    owl = color(r"""
  ██████╗ ██████╗  █████╗ ███████╗███████╗
 ██╔═══██╗██╔══██╗██╔══██╗██╔════╝██╔════╝
 ██║   ██║██████╔╝███████║███████╗███████╗
 ██║   ██║██╔═══╝ ██╔══██║╚════██║╚════██║
 ╚██████╔╝██║     ██║  ██║███████║███████║
  ╚═════╝ ╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝
""", C.CYAN)
    print(owl)
    sub = f"  OPass — Password Generator  {_VERSION}"
    print(color(sub, C.MAGENTA + C.BOLD))
    print(color("  Secure · Scored · Passphrases · Bulk · History · Export", C.WHITE))
    print()
    print(color("  Developer : ", C.DIM) + color("khaled.s.haddad", C.CYAN) +
          color("   |   Website : ", C.DIM) + color("owlsec.org", C.CYAN))
    print(color("─" * min(W, 64), C.CYAN))
    print()


_CLEAN = re.compile(r'\033\[[0-9;]*m')

def _clean(s: str) -> str:
    return _CLEAN.sub("", s)

def show_help() -> None:
    W = min(_term_width(), 64)
    inner = W - 2
    def _box_line(content: str = "") -> None:
        raw_len = len(_clean(content))
        pad     = inner - raw_len
        print(color("║", C.CYAN) + content + " " * max(pad, 0) + color("║", C.CYAN))

    print()
    print(color("╔" + "═" * inner + "╗", C.CYAN))
    _box_line(color("          OPass — Help & Usage", C.BOLD + C.WHITE))
    print(color("╠" + "═" * inner + "╣", C.CYAN))

    sections = [
        ("DESCRIPTION", [
            "Cryptographically secure password & passphrase",
            "generator powered by Python's secrets (CSPRNG).",
        ]),
        ("MODES", [
            "[1] Passwords   — custom charset + length",
            "[2] Passphrase  — diceware-style word phrases",
            "[3] PIN         — numeric PINs",
            "[4] Bulk        — large batch → CSV",
            "[5] Check       — score any password",
            "[6] History     — view last session passwords",
            "[7] Settings    — configure defaults",
        ]),
        ("STRENGTH LEVELS", [
            color("VERY STRONG ", C.GREEN + C.BOLD) + "entropy ≥ 80 bits",
            color("STRONG      ", C.GREEN)           + "entropy ≥ 60 bits",
            color("MODERATE    ", C.YELLOW)          + "entropy ≥ 40 bits",
            color("WEAK        ", C.ORANGE)          + "entropy ≥ 25 bits",
            color("VERY WEAK   ", C.RED)             + "entropy < 25 bits",
        ]),
        ("CHARSET FLAGS", [
            "L = Lowercase (a-z)     U = Uppercase (A-Z)",
            "D = Digits (0-9)        S = Symbols (!@#...)",
            "E = Easy-read (no l,1,I,O,0)",
            "X = Hex output (0-9, a-f)",
        ]),
        ("EXPORT FILES", [
            "opass_<ts>.txt       — saved passwords (text)",
            "opass_bulk_<ts>.csv  — bulk batch export",
            "opass_history.json   — session history log",
        ]),
    ]

    for title, lines in sections:
        hdr = "  ┌─ " + title
        _box_line(color(hdr, C.YELLOW))
        for line in lines:
            entry = "  │  " + line
            _box_line(entry)
        _box_line()

    print(color("╚" + "═" * inner + "╝", C.CYAN))
    print()
