from pathlib import Path

import pytest

from logtool.logtool import grep


def test_grep_finds_lines(tmp_path: Path) -> None:
    path = tmp_path / "test.txt"
    path.write_text(
        "[2025-05-23 16:26:11]\n🔧 Запуск очистки системы...\n🧹 Очистка apt-кэша...\n\nWARNING: apt does not have a stable CLI interface. Use with caution in scripts.",
        encoding="utf-8",
    )
    result = grep(path, "apt")
    assert result == [
        "🧹 Очистка apt-кэша...",
        "WARNING: apt does not have a stable CLI interface. Use with caution in scripts.",
    ]


def test_grep_returns_empty_list_if_no_matches(tmp_path: Path) -> None:
    path = tmp_path / "test.txt"
    path.write_text(
        "[2025-05-23 16:26:11]\n🔧 Запуск очистки системы...\n🧹 Очистка apt-кэша...\n\nWARNING: apt does not have a stable CLI interface. Use with caution in scripts.",
        encoding="utf-8",
    )
    result = grep(path, "search substring")
    assert result == []


def test_grep_raises_file_not_found() -> None:
    with pytest.raises(FileNotFoundError):
        grep("no_such_file.txt", "apt")


def test_grep_ignore_case_true(tmp_path: Path) -> None:
    path = tmp_path / "test.txt"
    path.write_text(
        "[2025-05-23 16:26:11]\n🔧 Запуск очистки системы...\n🧹 Очистка APT-кэша...\n\nWARNING: apt does not have a stable CLI interface. Use with caution in scripts.",
        encoding="utf-8",
    )
    result = grep(path, "APT", ignore_case=True)
    assert result == [
        "🧹 Очистка APT-кэша...",
        "WARNING: apt does not have a stable CLI interface. Use with caution in scripts.",
    ]


def test_grep_ignore_case_false(tmp_path: Path) -> None:
    path = tmp_path / "test.txt"
    path.write_text(
        "[2025-05-23 16:26:11]\n🔧 Запуск очистки системы...\n🧹 Очистка APT-кэша...\n\nWARNING: apt does not have a stable CLI interface. Use with caution in scripts.",
        encoding="utf-8",
    )
    result = grep(path, "APT", ignore_case=False)
    assert result == ["🧹 Очистка APT-кэша..."]
