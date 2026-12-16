from __future__ import annotations

import os
import signal
import sys

from .ui import err
from .signal_handler import _handle_signal
from .cli import _run_cli
from .menu import main_menu


def main():
    signal.signal(signal.SIGINT,  _handle_signal)
    signal.signal(signal.SIGTERM, _handle_signal)

    if len(sys.argv) > 1:
        try:
            if _run_cli(sys.argv[1:]):
                sys.exit(0)
        except SystemExit:
            raise
        except Exception as _e:
            err(f"CLI error: {_e}")
            sys.exit(1)

    try:
        main_menu()
    except SystemExit:
        pass
    except Exception as exc:
        err(f"Fatal error: {exc}")
        if os.environ.get("OPASS_DEBUG"):
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
