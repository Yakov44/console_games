import games_list
from pyfiglet import figlet_format


def main():

    print(figlet_format('\tConsoleGames'))
    print('-' * 67)
    print(f'\tДобро пожаловать {name}!\nСписок классических игр в терминале: ')
    games_list.games_list_choice()


if __name__ == '__main__':
    name = input('Введите ваше имя: ')

    main()