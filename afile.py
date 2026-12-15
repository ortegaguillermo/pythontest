"""Run with `python3 afile.py` to check that the selected interpreter works."""

import platform


def main() -> None:
    """Print the running Python version without installing dependencies."""
    print(f"Python {platform.python_version()}")


if __name__ == "__main__":
    main()
