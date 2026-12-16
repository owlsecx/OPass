from __future__ import annotations

from typing import Tuple
import math
import re
import string

from .colours import C, color

# ═══════════════════════════════════════════════════════════════
# Strength scoring
# ═══════════════════════════════════════════════════════════════


_COMMON_PASSWORDS = frozenset({
    "password", "password1", "123456", "12345678", "qwerty",
    "letmein", "welcome", "admin", "admin123", "iloveyou",
    "monkey", "dragon", "master", "sunshine", "princess",
    "shadow", "abc123", "pass", "root", "toor",
})

def score_password(pw: str) -> Tuple[str, float, str]:
    """Return (level, entropy_bits, charset_description)."""
    cs = 0
    has = {
        "lower":  any(c in string.ascii_lowercase for c in pw),
        "upper":  any(c in string.ascii_uppercase for c in pw),
        "digit":  any(c in string.digits for c in pw),
        "symbol": any(c in string.punctuation for c in pw),
    }
    if has["lower"]:  cs += 26
    if has["upper"]:  cs += 26
    if has["digit"]:  cs += 10
    if has["symbol"]: cs += 32

    entropy = len(pw) * math.log2(max(cs, 1))

    # Pattern penalties
    penalty = 0.0
    if re.search(r'(.)\1{2,}', pw):
        penalty += 10                                   # repeated chars
    if re.search(r'(012|123|234|345|456|567|678|789|890'
                 r'|abc|bcd|cde|def|efg|fgh|ghi|hij'
                 r'|ijk|jkl|klm|lmn|mno|nop)', pw.lower()):
        penalty += 10                                   # sequential run
    if pw.lower() in _COMMON_PASSWORDS:
        penalty += 40                                   # known bad password
    if len(pw) < 8:
        penalty += 15                                   # short password
    if re.fullmatch(r'[0-9]+', pw):
        penalty += 8                                    # pure numeric

    entropy = max(0.0, entropy - penalty)

    if   entropy >= 80: level = "VERY STRONG"
    elif entropy >= 60: level = "STRONG"
    elif entropy >= 40: level = "MODERATE"
    elif entropy >= 25: level = "WEAK"
    else:               level = "VERY WEAK"

    desc = ", ".join(k for k, v in has.items() if v) or "none"
    return level, round(entropy, 1), desc


_STRENGTH_COLOR = {
    "VERY STRONG": C.GREEN + C.BOLD,
    "STRONG":      C.GREEN,
    "MODERATE":    C.YELLOW,
    "WEAK":        C.ORANGE,
    "VERY WEAK":   C.RED,
}

def _strength_bar(entropy: float) -> str:
    filled = int(min(entropy, 100) / 5)
    bar    = "█" * filled + "░" * (20 - filled)
    if   entropy >= 80: c = C.GREEN + C.BOLD
    elif entropy >= 60: c = C.GREEN
    elif entropy >= 40: c = C.YELLOW
    elif entropy >= 25: c = C.ORANGE
    else:               c = C.RED
    return color(bar, c) + color(f"  {entropy:.1f} bits", C.DIM)
