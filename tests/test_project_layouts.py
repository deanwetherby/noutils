"""Test checker against typical project layouts using fixtures."""

from __future__ import annotations

import pytest

from noutils.checker import NoUtilsFilenameChecker


class TestProjectLayouts:
    """Test against realistic project structures."""

    def test_python_project_default_config(
        self, python_project_files: list[str]
    ) -> None:
        """Default config detects util violations in realistic Python project."""
        checker = NoUtilsFilenameChecker()
        violations = checker.find_violations(python_project_files)
        violation_paths = [str(v.path) for v in violations]

        assert len(violations) == 1
        assert "src/myapp/core/utils.py" in violation_paths
        assert "src/myapp/services/auth.py" not in violation_paths

    def test_multi_language_with_extensions(
        self, multi_language_project_files: list[str]
    ) -> None:
        """file_extensions restricts to specific languages."""
        # Python only
        checker_py = NoUtilsFilenameChecker(file_extensions={"py"})
        violations_py = checker_py.find_violations(multi_language_project_files)
        violation_paths_py = [str(v.path) for v in violations_py]
        assert len(violations_py) == 1
        assert "backend/src/api/utils.py" in violation_paths_py
        assert "frontend/src/utils.ts" not in violation_paths_py
        assert "libs/utils/src/utils.js" not in violation_paths_py

        # Multi-language
        checker_multi = NoUtilsFilenameChecker(
            file_extensions={"py", "ts", "js"}
        )
        violations_multi = checker_multi.find_violations(multi_language_project_files)
        violation_paths_multi = [str(v.path) for v in violations_multi]
        assert len(violations_multi) == 3
        assert "backend/src/api/utils.py" in violation_paths_multi
        assert "frontend/src/utils.ts" in violation_paths_multi
        assert "libs/utils/src/utils.js" in violation_paths_multi

    def test_django_project_with_custom_ban_list(
        self, django_project_files: list[str]
    ) -> None:
        """Custom ban list catches additional patterns in Django apps."""
        checker = NoUtilsFilenameChecker(banned_keywords={"util", "helper"})
        violations = checker.find_violations(django_project_files)
        violation_paths = [str(v.path) for v in violations]

        assert len(violations) == 3
        assert "apps/posts/utils.py" in violation_paths
        assert "apps/posts/helpers.py" in violation_paths
        assert "apps/common/utils.py" in violation_paths

    def test_monorepo_with_exceptions(self, monorepo_files: list[str]) -> None:
        """Exceptions can exempt specific services during refactoring."""
        # Exempt the SDK while blocking service utils
        checker = NoUtilsFilenameChecker(
            exception_paths={"libs/sdk/src/client.py"}
        )
        violations = checker.find_violations(monorepo_files)
        violation_paths = [str(v.path) for v in violations]

        assert "services/api/src/utils.py" in violation_paths
        assert "services/worker/src/utils.py" in violation_paths
        assert "apps/web/src/utils.ts" not in violation_paths  # .ts not checked by default
        assert "libs/shared/src/utils.ts" not in violation_paths  # .ts not checked

    def test_monorepo_multi_language_mixed_ban(
        self, monorepo_files: list[str]
    ) -> None:
        """Complex config: multi-language with custom ban and exceptions."""
        checker = NoUtilsFilenameChecker(
            banned_keywords={"util"},
            file_extensions={"py", "ts", "tsx"},
            exception_paths={"apps/web/src/utils.ts"},
        )
        violations = checker.find_violations(monorepo_files)
        violation_paths = [str(v.path) for v in violations]

        assert "services/api/src/utils.py" in violation_paths
        assert "services/worker/src/utils.py" in violation_paths
        assert "libs/shared/src/utils.ts" in violation_paths
        assert "apps/web/src/utils.ts" not in violation_paths  # exempted

    def test_typescript_project_with_extensions(
        self, typescript_project_files: list[str]
    ) -> None:
        """TypeScript project detects utils when configured."""
        checker = NoUtilsFilenameChecker(file_extensions={"ts", "tsx"})
        violations = checker.find_violations(typescript_project_files)
        violation_paths = [str(v.path) for v in violations]

        assert len(violations) == 2
        assert "src/utils.ts" in violation_paths
        assert "tests/unit/utils.test.ts" in violation_paths
        assert "src/hooks/useAuth.ts" not in violation_paths

    def test_go_project_with_custom_ban(self, go_project_files: list[str]) -> None:
        """Go project with custom ban list."""
        checker = NoUtilsFilenameChecker(
            banned_keywords={"util"},
            file_extensions={"go"},
        )
        violations = checker.find_violations(go_project_files)
        violation_paths = [str(v.path) for v in violations]

        assert len(violations) == 2
        assert "internal/api/utils.go" in violation_paths
        assert "pkg/config/utils.go" in violation_paths
