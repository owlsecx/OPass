from __future__ import annotations

from .banner_help import banner, show_help
from .colours import C, _term_width, color
from .config import _HISTORY
from .modules import module_bulk, module_check_strength, module_generate, module_history, module_passphrase, module_pattern, module_pin, module_pronounceable, module_settings
from .ui import clear, err, now_str, pause

# ═══════════════════════════════════════════════════════════════
# Main menu
# ═══════════════════════════════════════════════════════════════


def main_menu() -> None:
    while True:
        clear()
        banner()
        print(color(f"  {now_str()}  │  session: {len(_HISTORY)} passwords", C.DIM))
        print()

        items = [
            ("1", "Passwords    ", "Custom charset · length · count",         C.GREEN),
            ("2", "Passphrase   ", "Diceware-style word phrases",              C.CYAN),
            ("3", "PIN          ", "Numeric PINs (4–32 digits)",               C.YELLOW),
            ("4", "Bulk         ", "Large batch → CSV export",                 C.MAGENTA),
            ("5", "Check        ", "Score an existing password",               C.ORANGE),
            ("6", "History      ", "View / export this session",               C.BLUE),
            ("7", "Settings     ", "Defaults, charset, output, clipboard",     C.DIM + C.WHITE),
            ("8", "Pronounceable", "Easy-to-say, still random",                C.GREEN),
            ("9", "Pattern      ", "Template: A a # ! ? c v x …",              C.CYAN),
        ]
        for num, name, desc, clr in items:
            print("  " + color(f"[{num}]", clr) + "  " +
                  color(name, C.WHITE) + color("─ " + desc, C.DIM))
        print()
        print(color("  [H]", C.YELLOW) + "  " +
              color("Help         ", C.WHITE) + color("─ Strength levels, flags, files", C.DIM))
        print(color("  [0]", C.RED) + "  " + color("Exit", C.WHITE))
        print()
        print(color("─" * min(_term_width(), 64), C.CYAN))

        try:
            choice = input(color("\n  [»] Select option: ", C.YELLOW)).strip().upper()
        except (EOFError, KeyboardInterrupt):
            break

        dispatch = {
            "1": module_generate,
            "2": module_passphrase,
            "3": module_pin,
            "4": module_bulk,
            "5": module_check_strength,
            "6": module_history,
            "7": module_settings,
            "8": module_pronounceable,
            "9": module_pattern,
            "H": lambda: (clear(), banner(), show_help()),
        }

        if choice == "0":
            break
        elif choice in dispatch:
            dispatch[choice]()
            if choice != "H":
                pause()
        else:
            err("Invalid option — choose 0-9 or H.")
            pause()

    # Graceful exit
    print(color("\n  [✔] Goodbye — owlsec.org  🦉\n", C.GREEN))
