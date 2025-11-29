from pathlib import Path

import pytest

from logtool.logtool import stats


def test_stats_basic_mixed_lines(tmp_path: Path) -> None:
    """Смешанный файл: обычные строки, пустые строки, пробелы."""
    path = tmp_path / "test.txt"
    path.write_text(
        "hello\n" "\n" "world\n" "  \n" "Python\n",
        encoding="utf-8",
    )

    result = stats(path)

    # строки:
    # 1: "hello"
    # 2: ""          -> пустая
    # 3: "world"
    # 4: "  "        -> пустая (после strip() == "")
    # 5: "Python"
    assert result["lines"] == 5
    assert result["empty"] == 2

    # chars считаем без \n:
    # "hello"  -> 5
    # ""       -> 0
    # "world"  -> 5
    # "  "     -> 2
    # "Python" -> 6
    assert result["chars"] == 5 + 0 + 5 + 2 + 6


def test_stats_empty_file(tmp_path: Path) -> None:
    """Пустой файл → все счётчики по нулям."""
    path = tmp_path / "empty.txt"
    path.write_text("", encoding="utf-8")

    result = stats(path)

    assert result == {"lines": 0, "empty": 0, "chars": 0}


def test_stats_only_whitespace_lines(tmp_path: Path) -> None:
    """Строки только из пробельных символов считаются пустыми, но символы считаем."""
    path = tmp_path / "spaces.txt"
    path.write_text(
        "   \n"  # три пробела + \n
        " \t \n"  # пробел, таб, пробел + \n
        "\n",  # просто \n
        encoding="utf-8",
    )

    result = stats(path)

    # Все три строки существуют → lines = 3
    assert result["lines"] == 3
    # Каждая после strip() == "" → empty = 3
    assert result["empty"] == 3
    # chars считаем по rstrip("\r\n"):
    # "   "   -> 3
    # " \t "  -> 3
    # ""      -> 0
    assert result["chars"] == 3 + 3 + 0


def test_stats_handles_unicode(tmp_path: Path) -> None:
    """Юникод: русские буквы и эмодзи должны корректно учитываться в длине."""
    path = tmp_path / "unicode.txt"
    path.write_text("привет\nмир\n🙂✨🔥\n", encoding="utf-8")

    result = stats(path)

    # "привет" -> 6 символов
    # "мир"    -> 3 символа
    # "🙂✨🔥"  -> 3 символа (каждый эмодзи — 1 Unicode-символ)
    assert result["lines"] == 3
    assert result["empty"] == 0
    assert result["chars"] == 6 + 3 + 3


def test_stats_raises_file_not_found() -> None:
    """Если файл не существует — ожидаем FileNotFoundError."""
    with pytest.raises(FileNotFoundError):
        stats("no_such_file.txt")
