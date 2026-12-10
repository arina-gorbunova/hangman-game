
import pytest
from word_provider import load_words, get_random_word
import word_provider

def test_load_words(tmp_path, monkeypatch):
    """Проверка, что файл существует и содержит слова."""
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    file_path = data_dir / "easy.txt"
    file_path.write_text(
        "КОТ\nДОМ\nЛЕС\n",
        encoding="utf-8"
    )

    monkeypatch.setitem(
        word_provider.LEVEL_FILES,
        "easy",
        file_path
    )

    words = load_words("easy")
    assert words == ["кот", "дом", "лес"]


def test_file_not_found(tmp_path, monkeypatch):
    """Проверка, что файл не существует."""
    missing_file = tmp_path / "missing.txt"
    monkeypatch.setitem(
        word_provider.LEVEL_FILES,
        "easy",
        missing_file
    )

    with pytest.raises(FileNotFoundError):
        load_words("easy")


def test_empty_file(tmp_path, monkeypatch):
    """Проверк пустоты файла."""
    empty_file = tmp_path / "empty.txt"
    empty_file.write_text("", encoding="utf-8")
    monkeypatch.setitem(
        word_provider.LEVEL_FILES,
        "easy",
        empty_file
    )

    with pytest.raises(ValueError):
        load_words("easy")


def test_unknown_level():
    """Неизвестный уровень сложности."""
    with pytest.raises(ValueError):
        load_words("unknown")


def test_random_word():
    """Проверка случайного слова."""
    words = ["кот", "дом", "лес"]
    result = get_random_word(words)
    assert result in words

def test_invalid_word_in_file(tmp_path, monkeypatch):
    """Ошибка при наличии цифр в слове."""
    bad_file = tmp_path / "bad.txt"
    bad_file.write_text("кот\nдом1\nлес", encoding="utf-8")
    
    monkeypatch.setitem(word_provider.LEVEL_FILES, "easy", bad_file)
    
    with pytest.raises(ValueError):
        word_provider.load_words("easy")