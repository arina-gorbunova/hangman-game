from pathlib import Path
import random
import re

# путик файлам
LEVEL_FILES = {
    "easy": "data/easy.txt",
    "medium": "data/medium.txt",
    "hard": "data/hard.txt"
}

# количество попыток для каждого уровня
LEVEL_ATTEMPTS = {
    "easy": 8,
    "medium": 7,
    "hard": 5
}

def load_words(level_name: str) -> list[str]:
    """Читает слова из файла."""
    if level_name in LEVEL_FILES:
        file_path = Path(LEVEL_FILES[level_name])
    else:
        raise ValueError("Неизвестный уровень сложности")

    # проверка, что файл существует 
    if not file_path.exists():
        raise FileNotFoundError(f"Файл {file_path} не найден")

    # читаем строки из файла, создаем список слов
    words = []  # Создаем пустой список заранее (до открытия файла)

    with file_path.open(encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            word = line.strip().lower()
            if not word:
                continue
                
            if not is_valid_word(word):
                raise ValueError(
                    f"Некорректное слово в строке {line_number}: {word}"
                )    
            words.append(word)
    
    # проверка, что файл не пустой
    if len(words) == 0:
        raise ValueError("Файл пустой")

    return words 


def get_random_word(words: list[str]) -> str:
    """Выбирает слово."""
    chosen_word = random.choice(words)
    return(chosen_word)

def is_valid_word(word: str) -> bool:
    """Проверяет, состоит ли слово только из русских букв."""
    return bool(re.fullmatch(r"[а-яё]+", word.lower()))

