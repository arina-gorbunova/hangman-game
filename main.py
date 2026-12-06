import ui
import word_provider
from game import HangmanGame

def main():
    """Главная функция игры: управляет меню, игровым циклом и выводом результатов."""
    # получаем сложность
    level_name = ui.choose_level()

    # извлечени слов из файла и проверка на его существование
    try:
        words = word_provider.load_words(level_name)
    except FileNotFoundError:
           print("Ошибка: Файл со словами не найден!")
           return
    except ValueError as e:
        print(f"Ошибка: {e}")
        return

    # получаем слово
    word = word_provider.get_random_word(words)

    # получаем количество попыток
    max_attempts = word_provider.LEVEL_ATTEMPTS[level_name]

    game = HangmanGame(word, max_attempts)

    # основной игровой цикл: работает, пока игрок не победил и не проиграл
    while not game.is_won() and not game.is_lost():
        ui.draw_game_state(game)

        user_letter = ui.get_player_letter()
        result = game.check_letter(user_letter)

        # обрабатываем результат хода
        if result == "Такая буква уже была":
            print("Вы уже называли эту букву!")
        elif result == "Вы угадали букву!":
             print("Вы угадали букву!")
        elif result == "Такой буквы нет":
            print("Нет такой буквы!")

    if game.is_won():
        print(f"Победа! Загаданное слов: {game.word}")
    else:
        print(f"Поражение! Загаданное слово: {game.word}")

if __name__ == "__main__":
    main()