from __future__ import annotations

from pathlib import Path
from typing import List
import csv
import os
import sys

from .banner_help import _VERSION
from .clipboard import _copy_to_clipboard
from .colours import C, color
from .config import _CFG, _private_export
from .scoring import _STRENGTH_COLOR, score_password
from .ui import _prompt_bool, now_str, ok, section, ts_compact, warn

# ═══════════════════════════════════════════════════════════════
# Output helpers
# ═══════════════════════════════════════════════════════════════


def _display_passwords(passwords: List[str]) -> None:
    section("Generated Passwords")
    for i, pw in enumerate(passwords, 1):
        level, entropy, _ = score_password(pw)
        sc   = _STRENGTH_COLOR.get(level, C.WHITE)
        num  = color(f"  {i:3d}.", C.DIM)
        pwd  = color(pw, C.GREEN + C.BOLD)
        lvl  = color(f"  [{level}]", sc)
        bits = color(f"  {entropy:.0f}b", C.DIM)
        print(f"{num}  {pwd}{lvl}{bits}")


def _save_passwords(passwords: List[str], out_dir: str) -> str:
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    path = os.path.join(out_dir, f"opass_{ts_compact()}.txt")
    with _private_export(path, encoding="utf-8") as f:
        f.write(f"# OPass {_VERSION} — Generated {now_str()}\n")
        f.write(f"# Total: {len(passwords)}\n\n")
        for pw in passwords:
            f.write(pw + "\n")
    return path


def _save_bulk_csv(passwords: List[str], out_dir: str) -> str:
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    path = os.path.join(out_dir, f"opass_bulk_{ts_compact()}.csv")
    with _private_export(path, newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["index", "password", "length",
                    "strength", "entropy_bits", "charset"])
        for i, pw in enumerate(passwords, 1):
            level, entropy, desc = score_password(pw)
            w.writerow([i, pw, len(pw), level, entropy, desc])
    return path


def _offer_clipboard(pw: str) -> None:
    """Offer to copy a single password to clipboard."""
    if not sys.stdout.isatty():
        return
    try:
        if _prompt_bool("Copy to clipboard?", default=_CFG.clipboard_first):
            if _copy_to_clipboard(pw):
                ok("Copied to clipboard.")
            else:
                warn("Clipboard tool not found (xclip / xsel / wl-copy).")
    except KeyboardInterrupt:
        pass
