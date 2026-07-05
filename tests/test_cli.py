from noutils import cli


def test_parse_csv_flags_trims_dedupes_and_ignores_empty_values() -> None:
    values = cli._parse_csv_flags([" util , helper ", "", "helper", "common, , util"])

    assert values == {"util", "helper", "common"}


def test_parse_csv_flags_supports_multiple_entries() -> None:
    values = cli._parse_csv_flags(["alpha", "beta,gamma", "gamma"])

    assert values == {"alpha", "beta", "gamma"}


def test_cli_default_bans_util(capsys) -> None:
    code = cli.main(["utils.py", "image_helpers.py", "image_transform.py"])

    captured = capsys.readouterr()
    assert code == 1
    assert "active banned keywords: util" in captured.out
    assert "utils.py" in captured.out
    assert "image_helpers.py" not in captured.out


def test_cli_ban_replaces_defaults(capsys) -> None:
    code = cli.main(["--ban", "common", "image_helpers.py", "common.py"])

    captured = capsys.readouterr()
    assert code == 1
    assert "active banned keywords: common" in captured.out
    assert "image_helpers.py" not in captured.out
    assert "common.py" in captured.out


def test_cli_ban_can_include_defaults_explicitly(capsys) -> None:
    code = cli.main(["--ban", "util,helper,common", "common.py", "image_helpers.py"])

    captured = capsys.readouterr()
    assert code == 1
    assert "active banned keywords: common, helper, util" in captured.out
    assert "common.py" in captured.out
    assert "image_helpers.py" in captured.out


def test_cli_parses_comma_separated_keyword_values(capsys) -> None:
    code = cli.main(["--ban", "alpha,beta", "x_alpha.py", "gamma.py"])

    captured = capsys.readouterr()
    assert code == 1
    assert "active banned keywords: alpha, beta" in captured.out
    assert "x_alpha.py" in captured.out
    assert "gamma.py" not in captured.out


def test_cli_returns_zero_when_no_violations(capsys) -> None:
    code = cli.main(["image_transform.py", "normalize.py"])

    captured = capsys.readouterr()
    assert code == 0
    assert captured.out == ""


def test_cli_prints_help_when_called_without_arguments(capsys) -> None:
    code = cli.main([])

    captured = capsys.readouterr()
    assert code == 0
    assert "usage: noutils" in captured.out
    assert "Prevent generic utility filenames in Python projects." in captured.out
    assert captured.err == ""


def test_cli_exception_exempts_specific_file(capsys) -> None:
    code = cli.main(
        [
            "--exception",
            "legacy/image_utils.py",
            "legacy/image_utils.py",
            "api/image_utils.py",
        ]
    )

    captured = capsys.readouterr()
    assert code == 1
    assert "temporary exceptions active: 1" in captured.out
    assert "api/image_utils.py" in captured.out
    assert "- legacy/image_utils.py:" not in captured.out


def test_cli_exception_can_use_basename(capsys) -> None:
    code = cli.main(["--exception", "utils.py", "utils.py", "image_utils.py"])

    captured = capsys.readouterr()
    assert code == 1
    assert "image_utils.py" in captured.out
    assert "- utils.py:" not in captured.out


def test_cli_exception_supports_comma_separated_values(capsys) -> None:
    code = cli.main(
        [
            "--exception",
            "legacy/image_utils.py,helpers.py",
            "legacy/image_utils.py",
            "helpers.py",
            "api/image_utils.py",
        ]
    )

    captured = capsys.readouterr()
    assert code == 1
    assert "temporary exceptions active: 2" in captured.out
    assert "- api/image_utils.py:" in captured.out
    assert "- legacy/image_utils.py:" not in captured.out
    assert "- helpers.py:" not in captured.out


def test_cli_extensions_can_target_non_python_files(capsys) -> None:
    code = cli.main(["--extensions", "ts", "utils.ts", "helpers.py", "image_ops.ts"])

    captured = capsys.readouterr()
    assert code == 1
    assert "utils.ts" in captured.out
    assert "helpers.py" not in captured.out
    assert "image_ops.ts" not in captured.out
