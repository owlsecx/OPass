from __future__ import annotations

from pathlib import Path
from typing import List, Optional
import json
import os

from .ui import err, now_str, ok, warn

# ═══════════════════════════════════════════════════════════════
# Configuration & session history
# ═══════════════════════════════════════════════════════════════



from contextlib import contextmanager
from tempfile import NamedTemporaryFile


@contextmanager
def _private_export(path, **kwargs):
    """Replace the destination only after a complete, owner-only write."""
    target = Path(path)
    with NamedTemporaryFile("w", dir=target.parent, delete=False, **kwargs) as stream:
        temp = Path(stream.name)
        try:
            yield stream
            stream.close()
            temp.replace(target)
        finally:
            stream.close()
            temp.unlink(missing_ok=True)


class OGenConfig:
    """Persistent configuration with JSON load/save."""

    _DEFAULTS = dict(
        length=16, count=5,
        use_lower=True, use_upper=True,
        use_digits=True, use_symbols=True,
        easy_read=False, hex_mode=False,
        output_dir="opass_results",
        save_output=False,
        word_count=4, separator="-",
        pin_length=6,
        bulk_count=100,
        clipboard_first=False,
    )

    def __init__(self) -> None:
        for k, v in self._DEFAULTS.items():
            setattr(self, k, v)

    # ── persistence ──────────────────────────────────────────

    def _config_path(self) -> Path:
        base = Path(os.environ.get("XDG_CONFIG_HOME",
                                   Path.home() / ".config"))
        d = base / "opass"
        d.mkdir(parents=True, exist_ok=True)
        return d / "config.json"

    def load(self) -> None:
        p = self._config_path()
        if not p.exists():
            return
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
            for k, default in self._DEFAULTS.items():
                setattr(self, k, type(default)(data.get(k, default)))
        except Exception:
            warn("Could not load config — using defaults.")

    def save(self) -> None:
        p = self._config_path()
        try:
            data = {k: getattr(self, k) for k in self._DEFAULTS}
            p.write_text(json.dumps(data, indent=2), encoding="utf-8")
            ok(f"Config saved: {p}")
        except Exception as exc:
            err(f"Could not save config: {exc}")

    def reset(self) -> None:
        for k, v in self._DEFAULTS.items():
            setattr(self, k, v)
        ok("Settings reset to defaults.")


_CFG = OGenConfig()
_CFG.load()

# ── Session history ───────────────────────────────────────────
class _History:
    def __init__(self) -> None:
        self._entries: List[dict] = []

    def add(self, mode: str, passwords: List[str]) -> None:
        self._entries.append({
            "mode": mode,
            "ts": now_str(),
            "passwords": passwords,
        })

    def all_passwords(self) -> List[str]:
        out: List[str] = []
        for e in self._entries:
            out.extend(e["passwords"])
        return out

    def __len__(self) -> int:
        return sum(len(e["passwords"]) for e in self._entries)

    def export(self, out_dir: str) -> Optional[str]:
        if not self._entries:
            return None
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "opass_history.json")
        try:
            with _private_export(path, encoding="utf-8") as f:
                json.dump(self._entries, f, indent=2, ensure_ascii=False)
            return path
        except OSError as exc:
            err(f"History export failed: {exc}")
            return None


_HISTORY = _History()
