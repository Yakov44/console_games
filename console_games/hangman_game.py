import random
from pyfiglet import figlet_format
import score_manager

def hangman():
    HANGMAN_PICS = (
    """
     ------
     |    |
     |
     |
     |
     |
     |
    =====
    """,
    """
     ------
     |    |
     |    O
     |
     |
     |
     |
    =====
    """,
    """
     ------
     |    |
     |    O
     |    |
     |    |
     |
     |
    =====
    """,
    """
     ------
     |    |
     |    O
     |   /|
     |    |
     |
     |
    =====
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |    |
     |
     |
    =====
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |    |
     |   /
     |
    =====
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |    |
     |   / \\
     |
    =====
    """
)
    print(figlet_format('Hangman'))
    print('\tВиселица - это классическая словесная игра, где нужно угадать загаданное слово по буквам.'
          '\nЗа каждую ошибку добавляется часть виселицы - если рисунок завершится, игра проиграна!')
    MAX_WRONG = len(HANGMAN_PICS) - 1
    WORDS = {
    1:
    ("кот", "дом", "лес", "нос", "рот", "сом", "шар", "лук", "море", "река",
    "зима", "лето", "осень", "весна", "солнце", "луна", "дождь", "снег"),

    2:
    ("компьютер", "телефон", "библиотека", "автомобиль", "самолет", "корабль",
    "учитель", "ученик", "тетрадь", "карандаш", "ручка", "линейка",
    "математика", "русский", "история", "география"),

    3:
    ("достопримечательность", "государство", "президент", "правительство",
    "эксперимент", "лаборатория", "исследование", "университет",
    "телевидение", "радиостанция", "космонавтика", "астрономия")
    }
    while True:
        try:
            level = int(input('\n Выберите уровень сложности! \n1. Легкий '
                              '\n2. Средний '
                              '\n3. Сложный '
                              '\n(введите число): '))
            if level not in (1, 2, 3):
                print('\nОшибка ввода! Чтобы выбрать уровень сложности, введите число от 1 до 3.')
                continue
            else:
                if level == 1:
                    word = random.choice(WORDS[1])
                elif level == 2:
                    word = random.choice(WORDS[2])
                elif level == 3:
                    word = random.choice(WORDS[3])
                so_far = '-' * len(word)
                wrong = 0
                used = []
        except ValueError:
            print('\nОшибка ввода! Чтобы выбрать уровень сложности, введите число от 1 до 3.')
            continue

        while wrong < MAX_WRONG and so_far != word:
            print(HANGMAN_PICS[wrong])
            print('\nВы предлагали следующие буквы:\n', used)
            print('\nСлово сейчас выглядит так:\n', so_far)
            guess = input('Введите букву: ')
            guess = guess.upper()
            while guess in used:
                print('Вы уже предлагали эту букву!')
                guess = input('Введите букву: ')
                guess = guess.upper()
            used.append(guess)

            if guess in word:
                print(f'Да, буква {guess} есть в слове!')
                new = ''
                for i in range(len(word)):
                    if guess == word[i]:
                        new += word[i]
                    else:
                        new += so_far[i]
                so_far = new
            else:
                print(f'\nК сожалению, буквы {guess} нет.')
                wrong += 1

        if wrong == MAX_WRONG:
            print(HANGMAN_PICS[wrong])
            print('\nВас повесели!')
        else:
            print(f'Поздравляю, вы отгадали!')
            print(f'Кол-во полученных очков: {score_manager.add_score(level)}')
        print('\nЗагаданное слово:', word)

        while True:
            try:
                choice = int(input('\nВведите цифру [1], если хотите продолжить игру.'
                                   '\nВведите цифру [2], если хотите выйти в меню. '))
                if choice not in (1, 2):
                    print('\nОшибка ввода! Введите 1 или 2.')
                    continue
                if choice == 1:
                    break
                elif choice == 2:
                    return None
            except ValueError:
                print('\nОшибка ввода! Введите 1 или 2.')

if __name__ == '__main__':
    hangman()