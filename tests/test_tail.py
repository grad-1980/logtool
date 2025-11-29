from pathlib import Path

import pytest

from logtool.logtool import tail


def test_tail_returns_last_n_lines(tmp_path: Path) -> None:
    path = tmp_path / "test.txt"
    path.write_text("строка1\nстрока2\nстрока3\nстрока4\nстрока5\n", encoding="utf-8")

    result = tail(path, 3)

    assert result == ["строка3", "строка4", "строка5"]


def test_tail_returns_all_lines_if_n_greater_than_file(tmp_path: Path) -> None:
    path = tmp_path / "test.txt"
    path.write_text("строка1\nстрока2\nстрока3\nстрока4\nстрока5\n", encoding="utf-8")

    result = tail(path, 10)

    assert result == ["строка1", "строка2", "строка3", "строка4", "строка5"]


def test_tail_returns_empty_list_when_n_zero(tmp_path: Path) -> None:
    path = tmp_path / "test.txt"
    path.write_text("строка1\nстрока2\nстрока3\nстрока4\nстрока5\n", encoding="utf-8")

    result = tail(path, 0)

    assert result == []


def test_tail_returns_empty_list_when_n_negative(tmp_path: Path) -> None:
    path = tmp_path / "test.txt"
    path.write_text("строка1\nстрока2\nстрока3\nстрока4\nстрока5\n", encoding="utf-8")

    result = tail(path, -5)

    assert result == []


def test_tail_raises_file_not_found_if_file_missing() -> None:
    with pytest.raises(FileNotFoundError):
        tail("no_such_file.txt", 3)


def test_tail_empty_file_returns_empty_list(tmp_path: Path) -> None:
    path = tmp_path / "empty.txt"
    path.write_text("", encoding="utf-8")

    result = tail(path, 3)

    assert result == []


def test_tail_handles_unicode_characters(tmp_path: Path) -> None:
    path = tmp_path / "unicode.txt"
    path.write_text("привет\nмир\n🙂✨🔥\n", encoding="utf-8")

    result = tail(path, 3)

    assert result == ["привет", "мир", "🙂✨🔥"]
