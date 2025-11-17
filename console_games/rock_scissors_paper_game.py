import random
from pyfiglet import figlet_format
import score_manager

def rock_scissors_paper():
    print(figlet_format('ROCK! SCISSORS! PAPER'))
    print('\tКлассическая игра КАМЕНЬ НОЖНИЦЫ БУМАГА')
    while True:
        try:
            sequence_wins = int(input('До скольки побед вы хотите играть? (введите число) '))
            if sequence_wins <= 0:
                print('\nЧисло должно быть положительным!')
                continue
        except ValueError:
            print('\nОшибка ввода! Введите число.')
            continue

        user_wins = 0
        comp_wins = 0
        while user_wins < sequence_wins and comp_wins < sequence_wins:
            try:
                comp_hand = random.choice(['камень', 'ножницы', 'бумага'])
                user_hand = input('Напишите - Камень, ножницы или бумага. ').lower()
                if user_hand not in ('камень', 'ножницы', 'бумага'):
                    print('Ошибка ввода!')
                    continue
            except ValueError:
                print('Ошибка ввода!')
                continue

            if (comp_hand == 'камень' and user_hand == 'ножницы') or (comp_hand == 'ножницы' and user_hand == 'бумага') or (comp_hand == 'бумага' and user_hand == 'камень'):
                comp_wins += 1
                print(f'\nКомпьютер: {comp_hand} У вас: {user_hand} ({comp_wins}|{user_wins})')
            elif (comp_hand == 'ножницы' and user_hand == 'камень') or (comp_hand == 'бумага' and user_hand == 'ножницы') or (comp_hand == 'камень' and user_hand == 'бумага'):
                user_wins += 1
                print(f'\nКомпьютер: {comp_hand} У вас: {user_hand} ({comp_wins}|{user_wins})')
            else:
                print(f'\nКомпьютер: {comp_hand} У вас: {user_hand} ({comp_wins}|{user_wins})')
        if user_wins == sequence_wins:
            print('\nВы выйграли!' )
            print(f'Кол-во полученных очков: {score_manager.add_score()}')
        elif comp_wins == sequence_wins:
            print('\nВы проиграли!')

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
    rock_scissors_paper()