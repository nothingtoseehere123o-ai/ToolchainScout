"""Allow `python -m toolchain_scout` to run the command-line interface."""
from toolchain_scout.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
