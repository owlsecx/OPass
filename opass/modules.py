from __future__ import annotations

from typing import List
import getpass
import re
import string

from .banner_help import banner
from .clipboard import _copy_to_clipboard
from .colours import C, color
from .config import _CFG, _HISTORY
from .core import build_charset, generate_passphrase, generate_password, generate_pattern, generate_pin, generate_pronounceable
from .output_helpers import _display_passwords, _offer_clipboard, _save_bulk_csv, _save_passwords
from .scoring import _COMMON_PASSWORDS, _STRENGTH_COLOR, _strength_bar, score_password
from .ui import _prompt, _prompt_bool, _prompt_choice, _prompt_int, clear, err, nfo, ok, print_header, row, section, warn

# ═══════════════════════════════════════════════════════════════
# Interactive modules
# ═══════════════════════════════════════════════════════════════


def module_generate() -> None:
    global _CFG
    clear(); banner()
    print_header("Generate Passwords")
    print()
    cfg = _CFG

    section("Current Parameters")
    row("Length",  cfg.length)
    row("Count",   cfg.count)
    charset_str = (
        ("L" if cfg.use_lower else "") +
        ("U" if cfg.use_upper else "") +
        ("D" if cfg.use_digits else "") +
        ("S" if cfg.use_symbols else "") +
        ("  [easy-read]" if cfg.easy_read else "") +
        ("  [hex]" if cfg.hex_mode else "")
    )
    row("Charset", charset_str or "(none)")

    print()
    if _prompt_bool("Customize for this run?"):
        cfg.length      = _prompt_int("Length",              cfg.length, 4, 512)
        cfg.count       = _prompt_int("Count",               cfg.count,  1, 1000)
        cfg.use_lower   = _prompt_bool("Lowercase (a-z)?",   cfg.use_lower)
        cfg.use_upper   = _prompt_bool("Uppercase (A-Z)?",   cfg.use_upper)
        cfg.use_digits  = _prompt_bool("Digits (0-9)?",      cfg.use_digits)
        cfg.use_symbols = _prompt_bool("Symbols (!@#...)?",  cfg.use_symbols)
        cfg.easy_read   = _prompt_bool("Easy-read mode?",    cfg.easy_read)
        cfg.hex_mode    = _prompt_bool("Hex output mode?",   cfg.hex_mode)

    pool = build_charset(cfg)
    if not pool:
        err("No character set selected — enable at least one."); return

    passwords: List[str] = []
    for _ in range(cfg.count):
        try:
            passwords.append(generate_password(cfg.length, pool, cfg))
        except ValueError as e:
            err(f"Generation error: {e}"); return

    _HISTORY.add("password", passwords)
    _display_passwords(passwords)

    if cfg.count == 1:
        _offer_clipboard(passwords[0])

    if cfg.save_output:
        path = _save_passwords(passwords, cfg.output_dir)
        ok(f"Saved → {path}")


def module_passphrase() -> None:
    clear(); banner()
    print_header("Passphrase Generator")
    print()
    cfg = _CFG

    section("Current Parameters")
    row("Word count", cfg.word_count)
    row("Separator",  repr(cfg.separator))
    row("Count",      cfg.count)

    print()
    if _prompt_bool("Customize?"):
        cfg.word_count = _prompt_int("Number of words",         cfg.word_count, 2, 20)
        cfg.separator  = _prompt("Separator",                   cfg.separator)
        cfg.count      = _prompt_int("How many passphrases?",   cfg.count, 1, 200)

    capitalize = _prompt_bool("Capitalize words?", False)
    phrases: List[str] = [
        generate_passphrase(cfg.word_count, cfg.separator, capitalize)
        for _ in range(cfg.count)
    ]

    _HISTORY.add("passphrase", phrases)
    section("Generated Passphrases")
    for i, pp in enumerate(phrases, 1):
        level, entropy, _ = score_password(pp)
        sc = _STRENGTH_COLOR.get(level, C.WHITE)
        print(f"  {color(str(i).rjust(3) + '.', C.DIM)}  "
              f"{color(pp, C.CYAN + C.BOLD)}"
              f"{color(f'  [{level}]', sc)}"
              f"{color(f'  {entropy:.0f}b', C.DIM)}")

    if cfg.count == 1:
        _offer_clipboard(phrases[0])

    if cfg.save_output:
        path = _save_passwords(phrases, cfg.output_dir)
        ok(f"Saved → {path}")


def module_pin() -> None:
    clear(); banner()
    print_header("PIN Generator")
    print()
    cfg = _CFG

    row("PIN length", cfg.pin_length)
    row("Count",      cfg.count)
    print()
    if _prompt_bool("Customize?"):
        cfg.pin_length = _prompt_int("PIN length",     cfg.pin_length, 4, 32)
        cfg.count      = _prompt_int("How many PINs?", cfg.count, 1, 200)

    pins = [generate_pin(cfg.pin_length) for _ in range(cfg.count)]
    _HISTORY.add("pin", pins)

    section("Generated PINs")
    for i, pin in enumerate(pins, 1):
        print(f"  {color(str(i).rjust(3) + '.', C.DIM)}  "
              f"{color(pin, C.MAGENTA + C.BOLD)}")

    if cfg.count == 1:
        _offer_clipboard(pins[0])

    if cfg.save_output:
        path = _save_passwords(pins, cfg.output_dir)
        ok(f"Saved → {path}")


def module_pronounceable() -> None:
    clear(); banner()
    print_header("Pronounceable Passwords")
    print()
    nfo("Easy-to-say, syllable-based, still cryptographically random.")
    print()
    length  = _prompt_int("Length", 14, 6, 64)
    count   = _prompt_int("Count", 1, 1, 100)
    add_sym = _prompt_bool("Include a symbol?", True)
    passwords: List[str] = []
    for _ in range(count):
        pw, _bits = generate_pronounceable(length, add_digits=True, add_symbol=add_sym)
        passwords.append(pw)
    _HISTORY.add("pronounceable", passwords)
    _display_passwords(passwords)
    if count == 1:
        _offer_clipboard(passwords[0])
    if _CFG.save_output:
        ok(f"Saved → {_save_passwords(passwords, _CFG.output_dir)}")


def module_pattern() -> None:
    clear(); banner()
    print_header("Pattern / Template Generator")
    print()
    nfo("Tokens:  A=UPPER  a=lower  #/d=digit  !/s=symbol  ?=any class")
    nfo("         c=consonant  v=vowel  C/V=upper  x/X=hex   \\=literal")
    print()
    pattern = _prompt("Pattern", "Cvccvc##!")
    if not pattern:
        warn("No pattern entered."); return
    count = _prompt_int("Count", 1, 1, 100)
    passwords: List[str] = []
    try:
        for _ in range(count):
            pw, _bits = generate_pattern(pattern)
            passwords.append(pw)
    except ValueError as e:
        err(str(e)); return
    _HISTORY.add("pattern", passwords)
    _display_passwords(passwords)
    if count == 1:
        _offer_clipboard(passwords[0])
    if _CFG.save_output:
        ok(f"Saved → {_save_passwords(passwords, _CFG.output_dir)}")


def module_bulk() -> None:
    clear(); banner()
    print_header("Bulk Generate — CSV Export")
    print()
    cfg = _CFG

    row("Count",   cfg.bulk_count)
    row("Length",  cfg.length)
    charset_str = (
        ("L" if cfg.use_lower else "") +
        ("U" if cfg.use_upper else "") +
        ("D" if cfg.use_digits else "") +
        ("S" if cfg.use_symbols else "")
    )
    row("Charset", charset_str or "(none)")
    print()
    if _prompt_bool("Customize?"):
        cfg.bulk_count = _prompt_int("How many passwords?", cfg.bulk_count, 1, 1_000_000)
        cfg.length     = _prompt_int("Length",              cfg.length, 4, 512)

    pool = build_charset(cfg)
    if not pool:
        err("No character set selected."); return

    nfo(f"Generating {cfg.bulk_count:,} passwords…")
    passwords: List[str] = [
        generate_password(cfg.length, pool, cfg)
        for _ in range(cfg.bulk_count)
    ]

    _HISTORY.add("bulk", passwords)
    path = _save_bulk_csv(passwords, cfg.output_dir)
    ok(f"Bulk CSV → {path}")
    ok(f"Generated {cfg.bulk_count:,} passwords  (length={cfg.length})")


def module_check_strength() -> None:
    clear(); banner()
    print_header("Password Strength Checker")
    print()

    nfo("Input is hidden (uses secure getpass).")
    try:
        pw = getpass.getpass(color("  [»] Password: ", C.YELLOW))
    except Exception:
        pw = _prompt("Password (visible fallback)")

    if not pw:
        err("No password entered."); return

    level, entropy, desc = score_password(pw)
    sc = _STRENGTH_COLOR.get(level, C.WHITE)

    section("Strength Analysis")
    row("Length",  len(pw))
    row("Charset", desc)
    row("Entropy", f"{entropy:.1f} bits")
    row("Level",   color(level, sc))
    print()
    print("  " + color("Entropy bar: ", C.DIM) + _strength_bar(entropy))

    # Contextual advice
    print()
    advice: List[str] = []
    if entropy < 40:
        advice.append("Password is too weak. Use ≥16 chars with mixed charsets.")
    elif entropy < 60:
        advice.append("Decent strength. Add symbols or increase length for better security.")
    else:
        ok("Password entropy is good.")

    if len(pw) < 12:
        advice.append("Length < 12 — consider a longer password.")
    if not any(c in string.punctuation for c in pw):
        advice.append("Adding symbols significantly boosts entropy.")
    if pw.lower() in _COMMON_PASSWORDS:
        advice.append("This is a commonly known password — change it immediately!")
    if re.search(r'(.)\1{3,}', pw):
        advice.append("Contains long repeated characters — avoid this pattern.")

    for a in advice:
        warn(a)


def module_history() -> None:
    clear(); banner()
    print_header("Session History")
    print()

    all_pw = _HISTORY.all_passwords()
    if not all_pw:
        nfo("No passwords generated this session."); return

    nfo(f"Total passwords this session: {len(all_pw)}")
    print()

    choice = _prompt_choice(
        "Action",
        ["V", "E", "C", "X"],
        "V"
    )
    # V=view, E=export json, C=copy last, X=cancel

    if choice == "V":
        section("All Session Passwords")
        for i, pw in enumerate(all_pw, 1):
            level, entropy, _ = score_password(pw)
            sc = _STRENGTH_COLOR.get(level, C.WHITE)
            print(f"  {color(str(i).rjust(4) + '.', C.DIM)}  "
                  f"{color(pw, C.GREEN)}"
                  f"{color(f'  [{level}]', sc)}"
                  f"{color(f'  {entropy:.0f}b', C.DIM)}")

    elif choice == "E":
        path = _HISTORY.export(_CFG.output_dir)
        if path:
            ok(f"History exported → {path}")
        else:
            err("Export failed.")

    elif choice == "C":
        last = all_pw[-1]
        if _copy_to_clipboard(last):
            ok(f"Copied last password to clipboard.")
        else:
            warn("Clipboard tool not available.")

    elif choice == "X":
        return


def module_settings() -> None:
    clear(); banner()
    print_header("Settings")
    print()
    cfg = _CFG

    section("Password Defaults")
    row("Length",          cfg.length)
    row("Count",           cfg.count)
    row("Lowercase",       cfg.use_lower)
    row("Uppercase",       cfg.use_upper)
    row("Digits",          cfg.use_digits)
    row("Symbols",         cfg.use_symbols)
    row("Easy-read",       cfg.easy_read)
    row("Hex mode",        cfg.hex_mode)

    section("Passphrase")
    row("Word count",      cfg.word_count)
    row("Separator",       repr(cfg.separator))

    section("PIN")
    row("PIN length",      cfg.pin_length)

    section("Bulk / Output")
    row("Bulk count",      cfg.bulk_count)
    row("Output dir",      cfg.output_dir)
    row("Auto-save",       cfg.save_output)
    row("Clipboard first", cfg.clipboard_first)

    print()
    action = _prompt_choice("Action", ["E", "R", "X"], "E")
    # E=edit, R=reset, X=cancel

    if action == "X":
        return

    if action == "R":
        if _prompt_bool("Reset all settings to defaults?", False):
            cfg.reset()
            cfg.save()
        return

    # Edit
    section("Password Defaults")
    cfg.length          = _prompt_int("Default length",     cfg.length, 4, 512)
    cfg.count           = _prompt_int("Default count",      cfg.count,  1, 1000)
    cfg.use_lower       = _prompt_bool("Lowercase?",        cfg.use_lower)
    cfg.use_upper       = _prompt_bool("Uppercase?",        cfg.use_upper)
    cfg.use_digits      = _prompt_bool("Digits?",           cfg.use_digits)
    cfg.use_symbols     = _prompt_bool("Symbols?",          cfg.use_symbols)
    cfg.easy_read       = _prompt_bool("Easy-read?",        cfg.easy_read)
    cfg.hex_mode        = _prompt_bool("Hex output mode?",  cfg.hex_mode)

    section("Passphrase")
    cfg.word_count      = _prompt_int("Word count",         cfg.word_count, 2, 20)
    cfg.separator       = _prompt("Separator",              cfg.separator)

    section("PIN")
    cfg.pin_length      = _prompt_int("PIN length",         cfg.pin_length, 4, 32)

    section("Bulk / Output")
    cfg.bulk_count      = _prompt_int("Bulk count",         cfg.bulk_count, 1, 1_000_000)
    cfg.output_dir      = _prompt("Output directory",       cfg.output_dir)
    cfg.save_output     = _prompt_bool("Auto-save?",        cfg.save_output)
    cfg.clipboard_first = _prompt_bool("Default clipboard?",cfg.clipboard_first)

    cfg.save()
