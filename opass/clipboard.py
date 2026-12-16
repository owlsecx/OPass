from __future__ import annotations

# ═══════════════════════════════════════════════════════════════
# Clipboard (optional)
# ═══════════════════════════════════════════════════════════════


try:
    import subprocess as _sp
    def _copy_to_clipboard(text: str) -> bool:
        for cmd in (["xclip", "-selection", "clipboard"],
                    ["xsel", "--clipboard", "--input"],
                    ["wl-copy"]):
            try:
                _sp.run(cmd, input=text.encode(), check=True,
                        capture_output=True, timeout=3)
                return True
            except (FileNotFoundError, _sp.CalledProcessError,
                    _sp.TimeoutExpired):
                continue
        return False
except Exception:
    def _copy_to_clipboard(_: str) -> bool:  # type: ignore[misc]
        return False
