"""Structured logging for the whole army: console + per-agent files."""
from __future__ import annotations
import logging, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
_configured = False

def get_logger(name: str = "oumar_os") -> logging.Logger:
    global _configured
    if not _configured:
        (ROOT/"logs").mkdir(exist_ok=True)
        fmt = logging.Formatter("%(asctime)s %(levelname)-7s %(name)s :: %(message)s",
                                datefmt="%Y-%m-%d %H:%M:%S")
        console = logging.StreamHandler(sys.stdout); console.setFormatter(fmt)
        fileh = logging.FileHandler(ROOT/"logs"/"oumar_os.log"); fileh.setFormatter(fmt)
        root = logging.getLogger("oumar_os")
        root.setLevel(logging.INFO); root.handlers = [console, fileh]
        root.propagate = False; _configured = True
    return logging.getLogger(f"oumar_os.{name}")
