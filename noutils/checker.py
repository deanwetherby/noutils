from __future__ import annotations

import pathlib
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Violation:
    """A single filename-policy violation reported by the checker."""

    path: pathlib.Path
    reason: str


class NoUtilsFilenameChecker:
    """Check file paths for banned utility-style Python filenames."""

    DEFAULT_BANNED_KEYWORDS = {
        "util",
    }
    DEFAULT_FILE_EXTENSIONS = {
        ".py",
    }

    def __init__(
        self,
        banned_keywords: set[str] | None = None,
        exception_paths: set[str] | None = None,
        file_extensions: set[str] | None = None,
    ) -> None:
        """Initialize checker state with normalized banned keywords and exceptions."""
        selected_keywords = (
            banned_keywords
            if banned_keywords is not None
            else self.DEFAULT_BANNED_KEYWORDS
        )
        selected_extensions = (
            file_extensions
            if file_extensions is not None
            else self.DEFAULT_FILE_EXTENSIONS
        )
        # Normalize once so checks are cheap and case-insensitive.
        self._banned_keywords = {
            keyword.strip().lower() for keyword in selected_keywords if keyword.strip()
        }
        self._exception_paths = {
            self._normalize_path_value(value)
            for value in (exception_paths or set())
            if self._normalize_path_value(value)
        }
        self._file_extensions = {
            self._normalize_extension(value)
            for value in selected_extensions
            if self._normalize_extension(value)
        }

    def find_violations(self, filenames: Iterable[str]) -> list[Violation]:
        """Return all violations found in the provided filename iterable."""
        violations: list[Violation] = []

        for filename in filenames:
            path = pathlib.Path(filename)

            if path.suffix.lower() not in self._file_extensions:
                continue

            if self._is_exception(path):
                continue

            stem_tokens = self._split_tokens(path.stem)
            banned_token = self._first_banned_token(stem_tokens)

            if banned_token is not None:
                violations.append(
                    Violation(
                        path=path,
                        reason=f"filename contains banned keyword '{banned_token}'",
                    )
                )

        return violations

    @staticmethod
    def _split_tokens(stem: str) -> list[str]:
        """Split a filename stem into normalized underscore-delimited tokens."""
        normalized = stem.replace("-", "_").lower()
        return [token for token in normalized.split("_") if token]

    def _first_banned_token(self, tokens: list[str]) -> str | None:
        """Return the first banned keyword matched by token equality or prefix."""
        for token in tokens:
            for keyword in self._banned_keywords:
                if token == keyword or token.startswith(keyword):
                    return keyword
        return None

    def _is_exception(self, path: pathlib.Path) -> bool:
        """Check whether a path is exempt by full relative path or basename."""
        if not self._exception_paths:
            return False

        normalized_path = self._normalize_path_value(path.as_posix())
        normalized_basename = path.name.lower()

        return (
            normalized_path in self._exception_paths
            or normalized_basename in self._exception_paths
        )

    @staticmethod
    def _normalize_path_value(value: str) -> str:
        """Normalize path-like input for stable, case-insensitive comparisons."""
        normalized = value.strip().replace("\\", "/").lower()
        while normalized.startswith("./"):
            normalized = normalized[2:]
        return normalized

    @staticmethod
    def _normalize_extension(value: str) -> str:
        """Normalize extension strings to lowercase dotted form (e.g. '.py')."""
        normalized = value.strip().lower()
        if not normalized:
            return ""
        if not normalized.startswith("."):
            normalized = f".{normalized}"
        return normalized
