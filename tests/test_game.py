
import pytest
from game import HangmanGame


def test_game_initialization():
    """Провекра создания игрового объекта."""
    game = HangmanGame("кот", 10)

    assert game.word == "кот"
    assert game.attempts_left == 10
    assert game.max_attempts == 10
    assert game.guessed_letters == set()


def test_get_mask():
    """Проверка отображения закрытыт и открыттых букв."""
    game = HangmanGame("кот", 10)
    game.check_letter("к")

    assert game.get_mask() == "к _ _"


def test_correct_letter():
    """Проверка отображения угаданной буквы."""
    game = HangmanGame("кот", 10)

    result = game.check_letter("к")

    assert result == "Вы угадали букву!"
    assert "к" in game.guessed_letters
    assert game.attempts_left == 10


def test_wrong_letter():
    """Проверка уменьшения количества попыток."""
    game = HangmanGame("кот", 10)

    result = game.check_letter("а")

    assert result == "Такой буквы нет"
    assert game.attempts_left == 9


def test_repeated_letter():
    """Проверка повтора буквы."""
    game = HangmanGame("кот", 10)

    game.check_letter("а")
    result = game.check_letter("а")

    assert result == "Такая буква уже была"
    assert game.attempts_left == 9


def test_win():
    """Проверка победы."""
    game = HangmanGame("кот", 10)

    game.check_letter("к")
    game.check_letter("о")
    game.check_letter("т")

    assert game.is_won() is True


def test_loss():
    """Проверка поражения."""
    game = HangmanGame("кот", 2)

    game.check_letter("а")
    game.check_letter("б")

    assert game.is_lost() is True


