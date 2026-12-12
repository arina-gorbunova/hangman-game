
import ui


def test_choose_level(monkeypatch):
    """Проверка, что при выборе 1 возвращается уровень easy."""
    monkeypatch.setattr(
        "builtins.input",
        lambda _: "1"
    )

    assert ui.choose_level() == "easy"


def test_choose_level_invalid_input(monkeypatch):
    """Проверка, чтонеправильный выбор не принимается."""
    answers = iter(["5", "2"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(answers)
    )

    assert ui.choose_level() == "medium"


def test_get_player_letter(monkeypatch):
    """Проверка, что заглавная буква преобразуется в строчную."""
    monkeypatch.setattr(
        "builtins.input",
        lambda _: "К"
    )

    assert ui.get_player_letter() == "к"


def test_get_player_letter_invalid(monkeypatch):
    """Проверка, что ввод нескольких символов отклоняется."""
    answers = iter(["123", "а"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(answers)
    )

    assert ui.get_player_letter() == "а"

def test_get_player_letter_only_russian(monkeypatch):
    """Тест: проверка, что английские буквы отклоняются."""
    answers = iter(["a", "к"])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(answers)
    )
    
    assert ui.get_player_letter() == "к"