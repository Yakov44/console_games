import random
from pyfiglet import figlet_format
import score_manager



def guess_number():
    print(figlet_format('Guess The Number!'))
    print('\n\tКомпьютер загадал число от 1 до 100. Вы должно отгадать его за наименьшее количество попыток. Компьютер будет'
          ' \n подсказывать, загаданное число меньше или больше.'
          '\n Выберите уровень сложности! \n1. Легкий (7 попыток) '
          '\n2. Средний (6 попыток) '
          '\n3. Сложный (5 попыток)')
    while True:
        try:
            difficulty_level = int(input('\nУровень сложности (введите число): '))
            if difficulty_level not in (1, 2, 3):
                print('\nОшибка ввода! Чтобы выбрать уровень сложности, введите число от 1 до 3.')
                continue
            else:
                if difficulty_level == 1:
                    attempt = 7
                elif difficulty_level == 2:
                    attempt = 6
                elif difficulty_level == 3:
                    attempt = 5
        except ValueError:
            print('\nОшибка ввода! Чтобы выбрать уровень сложности, введите число от 1 до 3.')
            continue


        user_attempt = 0
        number = random.randint(1, 100)
        guess = 0

        while number != guess and user_attempt != attempt:
            try:
                guess = int(input("Введите число: "))
                if guess < 1 or guess > 100:
                    print('\nОшибка ввода! Вы ввели число в неправильном диапазоне.'
                          '\nЧисло должно быть от 0 до 100')
                    continue
            except ValueError:
                print('\nОшибка ввода! Вы должны ввести число от 0 до 100.')
                continue

            if guess > number:
                print('Загаданное число меньше!')
            elif guess < number:
                print('Загаданное число больше!')
            elif guess == number:
                print('Поздравляю, вы отгадали!')
                print(f'\nКол-во полученных очков: {score_manager.add_score(difficulty_level)}')
                break
            user_attempt += 1
            print(f'Осталось попыток: {attempt - user_attempt}')
            if user_attempt == attempt:
                print(f'\nВы проиграли! Загаданное число было {number}' )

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
    guess_number()