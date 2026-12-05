class HangmanGame:
    def __init__(
            self,
            word: str,
            max_attempts = int
    ):
        self.word = word.lower()
        self.guessed_letters = set()
        self.attempts_left = max_attempts
        self.max_attempts = max_attempts

    def get_mask(self) -> str:
         """Возвращает слово с открытыми угаданными буквами."""
         return " ".join(
            char if char in self.guessed_letters else "_"
            for char in self.word
        )

    def check_letter(self, letter: str) -> str:
        """Обработка введенной буквы."""
        char = char.lower()
        if char in self.guessed_letters:
            return "Такая буква уже была"
        elif char in self.word:
            self.guessed_letters.add(char)
            return "Вы угадали букву!"
        else:
            self.attempts_left -= 1
            self.guessed_letters.add(char)
            return "Такой буквы нет"

    def is_won(self) -> bool:
        """Проверить победу."""
        return self.guessed_letters >= set(self.word)

    def is_lost(self) -> bool:
        """Проверить поражение."""
        return self.attempts_left <= 0

