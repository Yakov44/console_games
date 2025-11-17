import guess_number_game, anagrams_game, rock_scissors_paper_game, hangman_game, math_game, tic_tac_toe_game, quiz_game
import score_manager

def games_list_choice():
    """Показывает пользователю список игр и дает ему выбрать игру"""
    games_list = ('1. Угадай число', '2. Анаграммы', '3. Камень-ножницы-бумага', '4. Виселица', '5. Математика',
                  '6. Крестики-нолики', '7. Викторина')
    for game in games_list:
        print(game)
    while True:
        try:
            choice = int(input('\nВ какую игру вы хотите сыграть? (введите её номер):'
                               '\nУзнать кол-во очков (введите [0]) '))
            if choice not in (1, 2, 3, 4, 5, 6, 7, 0):
                print('\nОшибка ввода! Чтобы выбрать игру, введите число от 1 до 7!')
                continue
            else:
                if choice == 1:
                    guess_number_game.guess_number()
                elif choice == 2:
                    anagrams_game.anagrams()
                elif choice == 3:
                    rock_scissors_paper_game.rock_scissors_paper()
                elif choice == 4:
                    hangman_game.hangman()
                elif choice == 5:
                    math_game.math()
                elif choice == 6:
                    tic_tac_toe_game.main()
                elif choice == 7:
                    quiz_game.main()
                elif choice == 0:
                    print(f'Ваши очки: {score_manager.get_total_score()}')
        except ValueError:
            print(f'\nОшибка! Чтобы выбрать игру, введите число!')

if __name__ == '__main__':
    games_list_choice()
