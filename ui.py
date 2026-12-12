import re

# уровни сложности
LEVEL_CHOICES = {
    "1": ("Лёгкий (8 попыток)", "easy"),
    "2": ("Средний (7 попыток)", "medium"),
    "3": ("Сложный (5 попыток)", "hard")
}

def choose_level() -> str:
    """Выводит меню и возвращает выбранные уровень сложности"""
    print("\n" + "-"*30)
    print("Выберите уровень сложнсоти:")
    
    # выводим доступные варианты
    for key, value in LEVEL_CHOICES.items():
        print(f"{key} - {value[0]}")
    print("-"*30)

    while True:
        choice = input("Ваш выбор:").strip()
        # проверяем, есть ли введенная строка среди ключей словаря
        if choice in LEVEL_CHOICES:
            break
        else: 
            print("Ошибка! Введите 1, 2 или 3.")

    return LEVEL_CHOICES[choice][1]


def get_player_letter() -> str:
    """Запрашивает и проверяет букву."""
    while True:
        try:
            letter = input("Введите вашу букву: ").strip()
            if len(letter) != 1:
                print("Ошибка! введите только одну букву.")
                continue
            if not re.fullmatch(r"[а-яё]", letter, re.IGNORECASE):
                raise ValueError("Разрешены только русские буквы!") # проверка корректного ввода
            
            return letter.lower() 

        except ValueError as e:
            print(f"Ошибка {e}. Попробуйте снова.")       


def draw_game_state(game) -> None:
    """Выводит текущий статус игры."""

    mask = game.get_mask()

    # сортируем буквы по алфавиту и красиво склеиваем через запятую
    letters = ", ".join(sorted(game.guessed_letters))
    if not letters:
        letters = "нет"

    print("\n" + "-" * 40)
    print(f" Слово: {mask}")
    print(f" Попытки: {game.attempts_left} / {game.max_attempts}")
    print(f" Вы называли: {letters}")
    print("-" * 40)
