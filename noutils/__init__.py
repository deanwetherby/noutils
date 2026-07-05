"""noutils package.

Pre-commit hook utilities for banning generic utility filenames.
"""

from .checker import NoUtilsFilenameChecker, Violation

__all__ = ["NoUtilsFilenameChecker", "Violation"]
