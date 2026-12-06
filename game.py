class HangmanGame:
    """Класс, инкапсулирующий логику и состояние игры 'Виселица'."""
    def __init__(
            self,
            word: str,
            max_attempts = int
    ):
        self.word = word.lower() # загаданное слово
        self.guessed_letters = set() # названные буквы
        self.attempts_left = max_attempts # оставшиеся попытки
        self.max_attempts = max_attempts # максимальное количество попыток

    def get_mask(self) -> str:
         """Возвращает слово с открытыми угаданными буквами."""
         # если буква есть в угаданных - оставляем, иначе "_"
         return " ".join(
            char if char in self.guessed_letters else "_"
            for char in self.word
        )

    def check_letter(self, letter: str) -> str:
        """Обработка введенной буквы."""
        char = letter.lower()
        if char in self.guessed_letters: # буква уже была введена
            return "Такая буква уже была"
        elif char in self.word: # буква есть в слове, добавляем в угаданные
            self.guessed_letters.add(char)
            return "Вы угадали букву!"
        else: # буквы нет: оставшиеся попытки -1, добавляем в угаданные
            self.attempts_left -= 1
            self.guessed_letters.add(char)
            return "Такой буквы нет"

    def is_won(self) -> bool:
        """Проверить победу."""
        # если множество букв слова является подмножеством угаданных букв
        return self.guessed_letters >= set(self.word)

    def is_lost(self) -> bool:
        """Проверить поражение."""
        return self.attempts_left <= 0

