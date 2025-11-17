from pyfiglet import figlet_format
import score_manager

X = 'X'
O = 'O'
EMPTY = ' '
TIE = 'Ничья'
NUM_SQUARES = 9

def welcome():
    """ Выводит на экран инструкцию для игрока """
    print(figlet_format('TIC-TAC-TOE'))
    print(
    '''
    Добро пожаловать в игру "Крестики-нолики".
    Чтобы сделать ход, введи число от 0 до 8. Числа однозначно соответствуют полям
    доски - так, как показано ниже:
    0 | 1 | 2
    ---------
    3 | 4 | 5
    ---------
    6 | 7 | 8
    '''
    )

def ask_yes_on(question):
    """ Задает вопрос с ответом 'Да' или 'Нет'. """
    response = None
    while response not in ('да', 'нет'):
        response = input(question).lower()
    return response

def ask_number(question, low, high):
    """ Просит ввести число из диапазона. """
    response = None
    while response not in range(low, high):
        response = int(input(question))
    return response

def pieces():
    """Определяет принадлежность первого хода"""
    go_first = ask_yes_on('Хочешь ходить первым? (Да/Нет)').lower()
    if go_first == 'да':
        print('Ты ходишь первым! Играешь крестиками.')
        human = X
        computer = O
    else:
        print('Я хожу первым! Ты играешь ноликами.')
        human = O
        computer = X
    return computer, human

def new_board():
    """Создает новую игровую доску"""
    board = []
    for square in range(NUM_SQUARES):
        board.append(EMPTY)
    return board

def display_bord(board):
    """Отображает игровую доску на экране."""
    print("\n\t", board[0], "|", board[1], "|", board[2])
    print("\t", "---------")
    print("\t", board[3], "|", board[4], "|", board[5])
    print("\t", "---------")
    print("\t", board[6], "|", board[7], "|", board[8], "\n")

def legal_moves(board):
    """Создает список доступных ходов"""
    moves = []
    for square in range(NUM_SQUARES):
        if board[square] == EMPTY:
            moves.append(square)
    return moves

def winner(board):
    """Определяет победителя игры"""
    WAYS_TO_WIN = ((0, 1, 2),
                   (3, 4, 5),
                   (6, 7, 8),
                   (0, 3, 6),
                   (1, 4, 7),
                   (2, 5, 8),
                   (0, 4, 8),
                   (2, 4, 6))
    for row in WAYS_TO_WIN:
        if board[row[0]] == board[row[1]] == board[row[2]] != EMPTY:
            winner = board[row[0]]
            return winner

        if EMPTY not in board:
            return TIE


def human_move(board, human):
    """Получает ход человека."""
    legal = legal_moves(board)
    move = None
    while move not in legal:
        move = ask_number('Твой ход. Выбери одно из полей (0 - 8):', 0, NUM_SQUARES)
        if move not in legal:
            print('\nЭто поле уже занято. Выбери другое!\n')
    print('Ладно..')
    return move

def computer_move(board, computer, human):
    """Делает ход компьютер"""
    board = board[:]
    BEST_MOVES = (4, 0, 2, 6, 8, 1, 3, 5, 7)
    print('Я выберу поле номер', end=' ')

    for move in legal_moves(board):
        board[move] = computer
        if winner(board) == computer:
            print(move)
            return move
        board[move] = EMPTY

    for move in legal_moves(board):
        board[move] = human
        if board[move] == human:
            print(move)
            return move
        board[move] = EMPTY

    for move in BEST_MOVES:
        if move in legal_moves(board):
            print(move)
            return move

def next_turn(turn):
    """Осуществляет переход хода"""
    if turn == X:
        return O
    else:
        return X

def congrat_winner(the_winner, human):
    """Поздравляет победителя игры"""
    if the_winner != TIE:
        print('Три', the_winner, 'в ряд!\n')
    else:
        print('Ничья!\n')
    if the_winner == human:
        print(f'Кол-во полученных очков: {score_manager.add_score(level=2)}')



def main():
    while True:
        welcome()
        computer, human = pieces()
        turn = X
        board = new_board()
        display_bord(board)
        while not winner(board):
            if turn == human:
                move = human_move(board, human)
                board[move] = human
            else:
                move = computer_move(board, computer, human)
                board[move] = computer
            display_bord(board)
            turn = next_turn(turn)

        the_winner = winner(board)
        congrat_winner(the_winner, human)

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
    main()