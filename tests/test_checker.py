from noutils.checker import NoUtilsFilenameChecker


def test_defaults_block_util_related_names() -> None:
    checker = NoUtilsFilenameChecker()

    violations = checker.find_violations(
        [
            "utils.py",
            "image_util.py",
            "image_utils.py",
            "image_helper.py",
            "image_helpers.py",
            "image_transform.py",
        ]
    )

    violation_paths = {str(v.path) for v in violations}
    assert violation_paths == {
        "utils.py",
        "image_util.py",
        "image_utils.py",
    }


def test_checker_only_evaluates_python_files() -> None:
    checker = NoUtilsFilenameChecker()

    violations = checker.find_violations(
        [
            "helpers.js",
            "util.ts",
            "README.md",
            "image_util.py",
        ]
    )

    assert [str(v.path) for v in violations] == ["image_util.py"]


def test_file_extensions_replace_defaults_not_add() -> None:
    """file_extensions parameter replaces the default, like --ban does."""
    checker = NoUtilsFilenameChecker(file_extensions={"ts", "js"})

    violations = checker.find_violations(
        [
            "utils.py",  # Python ignored
            "utils.ts",  # TypeScript checked
            "utils.js",  # JavaScript checked
            "utils.tsx",  # TSX not in extensions
        ]
    )

    violation_paths = [str(v.path) for v in violations]
    assert set(violation_paths) == {"utils.ts", "utils.js"}


def test_multi_language_violation_detection() -> None:
    """Verify violations are detected across multiple languages."""
    checker = NoUtilsFilenameChecker(file_extensions={"py", "ts", "js"})

    violations = checker.find_violations(
        [
            "utils.py",
            "util.ts",
            "image_utils.js",
            "helpers.go",  # Go ignored
            "request.py",
            "handler.ts",
        ]
    )

    violation_paths = {str(v.path) for v in violations}
    assert violation_paths == {"utils.py", "util.ts", "image_utils.js"}


def test_custom_keywords_replace_defaults_when_constructed_explicitly() -> None:
    checker = NoUtilsFilenameChecker(banned_keywords={"common"})

    violations = checker.find_violations(
        [
            "common.py",
            "utils.py",
            "image_helper.py",
        ]
    )

    assert [str(v.path) for v in violations] == ["common.py"]


def test_keyword_matching_is_case_insensitive_and_prefix_based() -> None:
    checker = NoUtilsFilenameChecker(banned_keywords={"util"})

    violations = checker.find_violations(["Utility.py", "tools.py"])

    assert [str(v.path) for v in violations] == ["Utility.py"]


def test_exception_paths_can_exempt_specific_basename() -> None:
    checker = NoUtilsFilenameChecker(exception_paths={"utils.py"})

    violations = checker.find_violations(["utils.py", "image_utils.py"])

    assert [str(v.path) for v in violations] == ["image_utils.py"]


def test_exception_paths_can_exempt_specific_relative_path() -> None:
    checker = NoUtilsFilenameChecker(exception_paths={"legacy/image_utils.py"})

    violations = checker.find_violations(
        ["legacy/image_utils.py", "api/image_utils.py"]
    )

    assert [str(v.path) for v in violations] == ["api/image_utils.py"]


def test_checker_can_target_non_python_extensions_when_configured() -> None:
    checker = NoUtilsFilenameChecker(file_extensions={"ts"})

    violations = checker.find_violations(["utils.ts", "helpers.py", "image_ops.ts"])

    assert [str(v.path) for v in violations] == ["utils.ts"]
