"""Console entry point for SE Visualization Kit."""

import argparse

from se_visualization_kit._version import __version__

__all__ = ["main"]


def main() -> None:
    """Show command help or the package version."""
    parser = argparse.ArgumentParser(
        prog="se-visualization-kit",
        description="Show information about SE Visualization Kit.",
        allow_abbrev=False,
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    parser.parse_args()
    parser.print_help()
