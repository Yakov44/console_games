import random
from pyfiglet import figlet_format
import time
import score_manager


def math():
    print(figlet_format('Mathematics'))
    print('В этой игре вы должны решать математические примеры!')
    print('\n Выберите уровень сложности! \n1. Легкий'
          '\n2. Средний'
          '\n3. Сложный')
    while True:
        try:
            level = int(input('\nУровень сложности (введите число): '))
            if level not in (1, 2, 3):
                print('\nОшибка ввода! Чтобы выбрать уровень сложности, введите число от 1 до 3.')
                continue
            quantity_examples = int(input('Сколько примеров вы хотите решить?: '))
            if quantity_examples <= 0:
                print('Число должно быть положительным!')
                continue
            solved_examples = 0
        except ValueError:
            print('Ошибка ввода! Должны ввести число!')

        while quantity_examples != solved_examples:
            answer = 0.1
            if level == 1:
                num_1 = random.randint(-100, 100)
                num_2 = random.randint(-100, 100)
                operator = random.choice(('+', '-'))
                if operator == '+':
                    t1 = time.perf_counter()
                    while answer != (num_1 + num_2):
                        answer = int(input(f'{num_1} + {num_2} = '))
                        if answer == (num_1 + num_2):
                            print(f'Верно! Пример решен за {time.perf_counter() - t1:.2f} сек')
                            print('Следующий пример: ')
                            score_manager.add_score(level)
                            solved_examples += 1
                        else:
                            print('Неправильно! Попробуйте еще раз. ')


                if operator == '-':
                    t1 = time.perf_counter()
                    while answer != (num_1 - num_2):
                        answer = int(input(f'{num_1} - {num_2} = '))
                        if answer == (num_1 - num_2):
                            print(f'Верно! Пример решен за {time.perf_counter() - t1:.2f} сек')
                            print('Следующий пример: ')
                            score_manager.add_score(level)
                            solved_examples += 1
                        else:
                            print('Неправильно! Попробуйте еще раз. ')


            if level == 2:
                num_1 = random.randint(200, 1000)
                num_2 = random.randint(200, 1000)
                operator = random.choice(('+', '-'))
                if operator == '+':
                    t1 = time.perf_counter()
                    while answer != (num_1 + num_2):
                        answer = int(input(f'{num_1} + {num_2} = '))
                        if answer == (num_1 + num_2):
                            print(f'Верно! Пример решен за {time.perf_counter() - t1:.2f} сек')
                            print('Следующий пример: ')
                            score_manager.add_score(level)
                            solved_examples += 1
                        else:
                            print('Неправильно! Попробуйте еще раз. ')


                if operator == '-':
                    t1 = time.perf_counter()
                    while answer != (num_1 - num_2):
                        answer = int(input(f'{num_1} - {num_2} = '))
                        if answer == (num_1 - num_2):
                            print(f'Верно! Пример решен за {time.perf_counter() - t1:.2f} сек')
                            print('Следующий пример: ')
                            score_manager.add_score(level)
                            solved_examples += 1
                        else:
                            print('Неправильно! Попробуйте еще раз. ')


            if level == 3:
                num_1 = random.randint(0, 1000)
                num_2 = random.randint(-1000, 1000)
                num_3 = random.randint(200, 1000)
                operator_1 = random.choice(('+', '-'))
                operator_2 = random.choice(('+', '-'))
                if operator_1 == '+' and operator_2 == '+':
                    t1 = time.perf_counter()
                    while answer != (num_1 + num_2 + num_3):
                        answer = int(input(f'{num_1} + {num_2} + {num_3} = '))
                        if answer == num_1 + num_2 + num_3:
                            print(f'Верно! Пример решен за {time.perf_counter() - t1:.2f} сек')
                            print('Следующий пример: ')
                            score_manager.add_score(level)
                            solved_examples += 1
                        else:
                            print('Неправильно! Попробуйте еще раз. ')


                elif operator_1 == '-' and operator_2 == '-':
                    t1 = time.perf_counter()
                    while answer != (num_1 - num_2 - num_3):
                        answer = int(input(f'{num_1} - {num_2} - {num_3} = '))
                        if answer == (num_1 - num_2 - num_3):
                            print(f'Верно! Пример решен за {time.perf_counter() - t1:.2f} сек')
                            print('Следующий пример: ')
                            score_manager.add_score(level)
                            solved_examples += 1
                        else:
                            print('Неправильно! Попробуйте еще раз. ')


                elif operator_1 == '+' and operator_2 == '-':
                    t1 = time.perf_counter()
                    while answer != (num_1 + num_2 - num_3):
                        answer = int(input(f'{num_1} + {num_2} - {num_3} = '))
                        if answer == (num_1 + num_2 - num_3):
                            print(f'Верно! Пример решен за {time.perf_counter() - t1:.2f} сек')
                            print('Следующий пример: ')
                            score_manager.add_score(level)
                            solved_examples += 1
                        else:
                            print('Неправильно! Попробуйте еще раз. ')


                elif operator_1 == '-' and operator_2 == '+':
                    t1 = time.perf_counter()
                    while answer != (num_1 - num_2 + num_3):
                        answer = int(input(f'{num_1} - {num_2} + {num_3} = '))
                        if answer == (num_1 - num_2 + num_3):
                            print(f'Верно! Пример решен за {time.perf_counter() - t1:.2f} сек')
                            print('Следующий пример: ')
                            score_manager.add_score(level)
                            solved_examples += 1
                        else:
                            print('Неправильно! Попробуйте еще раз. ')


        print('Все примеры решены!')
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
    math()