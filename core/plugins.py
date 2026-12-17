"""Plugin system: drop a .py file in plugins/, it joins the empire.

A plugin exposes ``register(army)`` and may add agents, missions or
event handlers. Broken plugins are skipped, never fatal.
"""
from __future__ import annotations
import importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PLUGINS_DIR = ROOT/"plugins"

def discover() -> list[Path]:
    PLUGINS_DIR.mkdir(exist_ok=True)
    return sorted(p for p in PLUGINS_DIR.glob("*.py") if not p.name.startswith("_"))

def load_all(army: dict) -> list[str]:
    loaded = []
    for path in discover():
        try:
            spec = importlib.util.spec_from_file_location(f"plugin_{path.stem}", path)
            module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
            if hasattr(module, "register"): module.register(army)
            loaded.append(path.stem)
        except Exception:
            continue
    return loaded
