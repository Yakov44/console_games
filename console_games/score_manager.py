total_score = 0

def add_score(level=1):
    """Функция должна считать, сколько кол-во очков начисляется игроку за выйгрыш в игре"""
    global total_score
    score = 0
    if level == 1:
        score = 1
        total_score += score
    elif level == 2:
        score = 3
        total_score += score
    elif level == 3:
        score = 5
        total_score += score
    return score


def get_total_score():
    """Возвращает текущие кол-во очков"""
    return total_score