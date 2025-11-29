from pathlib import Path
from logtool.cli import main


def test_cli_shows_help_when_no_command(capsys) -> None:
    """Если не передано подкоманд, CLI должен показать help и завершиться без ошибок."""
    # имитируем запуск: логически то же самое, что `logtool` без аргументов
    main([])

    captured = capsys.readouterr()
    out = captured.out

    assert "LogTool CLI" in out
    assert "tail" in out
    assert "grep" in out
    assert "stats" in out


def test_cli_shows_version(capsys) -> None:
    # вызываем CLI как будто из терминала: logtool --version
    main(["--version"])

    captured = capsys.readouterr()
    out = captured.out.strip()

    assert "logtool" in out
    assert "0.1.0" in out


def test_cli_stats_shows_counts(tmp_path: Path, capsys) -> None:
    # подготавливаем временный файл
    path = tmp_path / "test.log"
    path.write_text("line1\n\nline2\n", encoding="utf-8")
    # строки:
    # 1: "line1"
    # 2: ""      -> empty
    # 3: "line2"

    # вызываем CLI как будто из терминала:
    # logtool stats test.log
    main(["stats", str(path)])

    # забираем вывод
    captured = capsys.readouterr()
    out_lines = captured.out.strip().splitlines()

    assert "lines: 3" in out_lines
    assert "empty: 1" in out_lines
    assert "chars: 10" in out_lines


def test_cli_tail_returns_last_n_lines(tmp_path: Path, capsys) -> None:
    # создаём временный файл
    path = tmp_path / "sample.txt"
    path.write_text("a\nb\nc\nd\n", encoding="utf-8")

    # вызываем CLI как будто из терминала
    main(["tail", str(path), "-n", "2"])

    # считываем вывод
    captured = capsys.readouterr()
    out_lines = captured.out.splitlines()

    # ожидаемый результат
    assert out_lines == ["c", "d"]


def test_cli_tail_all_lines_if_n_big(tmp_path: Path, capsys) -> None:
    path = tmp_path / "sample.txt"
    path.write_text("a\nb\nc\nd\n", encoding="utf-8")

    main(["tail", str(path), "-n", "10"])

    captured = capsys.readouterr()
    out_lines = captured.out.splitlines()

    assert out_lines == ["a", "b", "c", "d"]


def test_cli_tail_zero_lines(tmp_path: Path, capsys) -> None:
    path = tmp_path / "sample.txt"
    path.write_text("a\nb\nc\nd\n", encoding="utf-8")

    main(["tail", str(path), "-n", "0"])

    captured = capsys.readouterr()
    out_lines = captured.out.splitlines()

    assert out_lines == []


def test_cli_tail_negative_lines(tmp_path: Path, capsys) -> None:
    path = tmp_path / "sample.txt"
    path.write_text("a\nb\nc\nd\n", encoding="utf-8")

    main(["tail", str(path), "-n", "-6"])

    captured = capsys.readouterr()
    out_lines = captured.out.splitlines()

    assert out_lines == []


def test_cli_tail_no_such_file(capsys) -> None:
    exit_code = main(["tail", "no_file.txt"])

    assert exit_code == 1

    captured = capsys.readouterr()
    # stderr — сообщение об ошибке, stdout — пустой
    assert "file not found" in captured.err
    assert captured.out == ""


def test_cli_grep_finds_substring(write_file, capsys) -> None:
    # Подготовка файла
    path = write_file("error\nINFO\nError\n")

    # Вызов CLI
    main(["grep", str(path), "error"])

    # Чтение вывода
    captured = capsys.readouterr()
    out_lines = captured.out.splitlines()

    # "error" совпадает только со строчной версией
    assert out_lines == ["error"]


def test_cli_grep_returns_empty_if_no_match(write_file, capsys) -> None:
    path = write_file("error\nINFO\nError\n")

    main(["grep", str(path), "Hello"])

    captured = capsys.readouterr()
    out_lines = captured.out.splitlines()

    assert out_lines == []


def test_cli_grep_ignore_case(write_file, capsys) -> None:
    path = write_file("error\nINFO\nError\n")

    main(["grep", str(path), "error", "-i"])

    captured = capsys.readouterr()
    out_lines = captured.out.splitlines()

    assert out_lines == ["error", "Error"]


def test_cli_grep_no_such_file(capsys) -> None:
    exit_code = main(["tail", "no_file.txt"])

    assert exit_code == 1

    captured = capsys.readouterr()
    # stderr — сообщение об ошибке, stdout — пустой
    assert "file not found" in captured.err
    assert captured.out == ""
