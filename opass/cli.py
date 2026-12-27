from __future__ import annotations

import argparse
import sys

from .banner_help import _VERSION
from .config import _CFG
from .core import build_charset, generate_passphrase, generate_password, generate_pattern, generate_pin, generate_pronounceable
from .scoring import score_password

# ═══════════════════════════════════════════════════════════════
# Command-line interface
# ═══════════════════════════════════════════════════════════════


def _run_cli(argv) -> bool:
    import argparse
    ap = argparse.ArgumentParser(
        prog="OPass",
        description=f"OPass {_VERSION} \u2014 secure password & passphrase generator",
        epilog="khaled.s.haddad \u00b7 owlsec.org",
    )
    ap.add_argument("--version", action="version", version=f"OPass {_VERSION}")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--gen", action="store_true", help="Generate password(s)")
    g.add_argument("--passphrase", action="store_true", help="Generate passphrase(s)")
    g.add_argument("--pin", action="store_true", help="Generate numeric PIN(s)")
    g.add_argument("--pronounce", action="store_true", help="Generate pronounceable password(s)")
    g.add_argument("--pattern", metavar="TPL", help="Generate from a template (A a #/d !/s ? c v C V x X, \\ escapes)")
    g.add_argument("--check", metavar="PW", help="Score the strength of a password")
    ap.add_argument("-l", "--length", type=int, default=0, help="Password/PIN length")
    ap.add_argument("-n", "--count", type=int, default=1, help="How many to generate")
    ap.add_argument("-w", "--words", type=int, default=_CFG.word_count, help="Words per passphrase")
    ap.add_argument("--sep", default=_CFG.separator, help="Passphrase separator")
    ap.add_argument("--no-symbols", action="store_true", help="Exclude symbols from passwords")
    args = ap.parse_args(argv)

    if args.check is not None:
        level, ent, desc = score_password(args.check)
        print(f"{level}  {ent} bits  [{desc}]")
        return True

    cnt = max(1, args.count)

    if args.passphrase:
        for _ in range(cnt):
            print(generate_passphrase(max(2, args.words), args.sep))
        return True

    if args.pin:
        length = args.length if args.length else _CFG.pin_length
        for _ in range(cnt):
            print(generate_pin(max(4, length)))
        return True

    if args.pronounce:
        length = args.length if args.length else 14
        for _ in range(cnt):
            pw, _bits = generate_pronounceable(length, add_digits=True, add_symbol=not args.no_symbols)
            print(pw)
        return True

    if args.pattern:
        for _ in range(cnt):
            pw, _bits = generate_pattern(args.pattern)
            print(pw)
        return True

    if args.gen:
        cfg = _CFG
        if args.no_symbols:
            cfg.use_symbols = False
        cfg.length = max(4, args.length if args.length else cfg.length)
        pool = build_charset(cfg)
        if not pool:
            print("No character set enabled.", file=sys.stderr)
            return True
        for _ in range(cnt):
            print(generate_password(cfg.length, pool, cfg))
        return True

    return False
