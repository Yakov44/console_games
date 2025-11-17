import random
from pyfiglet import figlet_format
import score_manager


def anagrams():
    print(figlet_format('Anagrams'))
    print('Игра в жанре словесных головоломок, где нужно составлять слова из перемешанных букв (анаграмм)')
    anagram_words = {
        1: ("кот", "мир", "лес", "пила", 'юла', 'оса', 'рука', 'лось', 'вино'),
        2: ("апельсин", "каприз", "колбаса", 'медведь', 'европа', 'сорока', 'мольберт'),
        3: ("авианосец", "водопровод", "землетрясение", 'конституция', 'трансформация', 'параллелепипед', )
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
                    word = random.choice(anagram_words[1])
                elif level == 2:
                    word = random.choice(anagram_words[2])
                elif level == 3:
                    word = random.choice(anagram_words[3])
                anagram = ''
                correct = word
        except ValueError:
            print('\nОшибка ввода! Чтобы выбрать уровень сложности, введите число от 1 до 3.')
            continue

        while word:
            position = random.randrange(len(word))
            anagram += word[position]
            word = word[:position] + word[position + 1:]
        print()
        print(anagram)
        guess = input('Попробуйте отгадать исходное слово: ')
        while guess != correct and guess != '':
            print('Неправильно!')
            guess = input('Попробуйте отгадать исходное слово: ')
        if guess == correct:
            print('Правильно! Вы отгадали!')
            print(f'Кол-во полученных очков: {score_manager.add_score(level)}')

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
    anagrams()