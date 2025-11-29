from collections import deque


def tail(path: str, n: int = 10) -> list[str]:
    """Return last n lines of a text file."""
    if n <= 0:
        return []

    with open(path, mode="rt", encoding="utf-8") as file:
        return [line.rstrip("\n") for line in deque(file, maxlen=n)]


def grep(path: str, substring: str, ignore_case: bool = False) -> list[str]:
    """Return list of lines matching a substring."""
    with open(path, mode="rt", encoding="utf-8") as file:
        if ignore_case:
            return [
                line.strip("\n") for line in file if substring.lower() in line.lower()
            ]
        else:
            return [line.strip("\n") for line in file if substring in line]


def stats(path: str) -> dict[str, int]:
    result = {"lines": 0, "empty": 0, "chars": 0}

    with open(path, mode="rt", encoding="utf-8") as file:
        for line in file:
            result["lines"] += 1

            stripped = line.strip()
            if stripped == "":
                result["empty"] += 1

            # считаем символы строки без перевода
            result["chars"] += len(line.rstrip("\r\n"))

    return result
