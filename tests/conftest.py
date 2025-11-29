import sys
from pathlib import Path
import pytest

# Добавляем путь src/ в sys.path, чтобы можно было делать:
# from logtool.cli import main
sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

# Пояснение:
#
# parents[1] — это корень проекта (logtool/).
#
# ... / "src" — добавляем путь logtool/src в sys.path.
#
# Теперь в тестах мы можем писать from logtool.cli import main.


@pytest.fixture
def write_file(tmp_path: Path):
    """
    Helper-функция для создания временного файла с переданным содержимым.
    Возвращает путь к файлу.
    """

    def _writer(content: str, name: str = "sample.txt") -> Path:
        path = tmp_path / name
        path.write_text(content, encoding="utf-8")
        return path

    return _writer
