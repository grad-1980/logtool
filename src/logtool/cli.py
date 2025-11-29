import argparse
import sys
from .logtool import tail, grep, stats
from . import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="LogTool CLI")
    parser.add_argument(
        "-V", "--version", action="store_true", help="Show version and exit"
    )
    subparsers = parser.add_subparsers(dest="command")

    # --- подкоманда TAIL ---
    tail_parser = subparsers.add_parser("tail", help="Show last N lines of file")
    tail_parser.add_argument("path", help="Path to the file")
    tail_parser.add_argument("-n", "--lines", type=int, default=10, help="Lines count")

    # --- подкоманда GREP ---
    grep_parser = subparsers.add_parser("grep", help="Find substring in file")
    grep_parser.add_argument("path", help="Path to the file")
    grep_parser.add_argument("substring", help="Substring to search for")
    grep_parser.add_argument(
        "-i",
        "--ignore-case",
        action="store_true",
        help="Ignore case when searching",
    )

    # --- подкоманда STATS ---
    stats_parser = subparsers.add_parser(
        "stats",
        help="Show basic statistics about the file",
    )
    stats_parser.add_argument("path", help="Path to the file")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    # Если пользователь попросил версию — показываем и выходим
    if getattr(args, "version", False):
        print(f"logtool {__version__}")
        return 0

    if args.command is None:
        parser.print_help()
        return 0

    try:
        if args.command == "tail":
            for line in tail(args.path, args.lines):
                print(line)

        elif args.command == "grep":
            for line in grep(args.path, args.substring, args.ignore_case):
                print(line)

        elif args.command == "stats":
            info = stats(args.path)
            print(f"lines: {info['lines']}")
            print(f"empty: {info['empty']}")
            print(f"chars: {info['chars']}")

        return 0

    except FileNotFoundError:
        print(f"error: file not found: {args.path}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())


# ======================================================
# def main() -> int:
#     """Входная точка CLI. Пока ничего не делает, просто заглушка."""
#     print("logtool: hello")
#     return 0
#
#
# if __name__ == "__main__":
#     raise SystemExit(main())


# Пояснение:
#
# main() возвращает код завершения (int), это стандарт для CLI.
#
# if __name__ == "__main__": позволяет запускать файл как скрипт:
#
# python src/logtool/cli.py
#
# raise SystemExit(main()) — аккуратно завершает программу с кодом, который вернул main.
