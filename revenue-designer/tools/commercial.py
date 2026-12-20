"""Keep the original calculator entry point available to existing callers."""
from pathlib import Path
from runpy import run_path

_calculator = run_path(str(Path(__file__).resolve().parents[2] / ".group/tools/commercial.py"))
globals().update({key: value for key, value in _calculator.items() if not key.startswith("__")})

if __name__ == "__main__":
    raise SystemExit(main())
