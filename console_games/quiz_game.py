import score_manager
from pyfiglet import figlet_format
import os


def create_questions_file():
    """Создает файл с вопросами"""
    questions_content = """Программирование и Python
Что выведет этот код? print(2 ** 3 ** 2)
64
512
256
16
2
Программирование и Python
Какой тип данных в Python является неизменяемым (immutable)?
Список (list)
Словарь (dict)
Множество (set)
Кортеж (tuple)
4
Программирование и Python
Для чего используется ключевое слово def в Python?
Для определения переменной
Для определения функции
Для определения класса
Для импорта модуля
2
Наука
Какая планета известна как "Красная планета"?
Венера
Юпитер
Марс
Сатурн
3
Наука
Какой химический элемент обозначается символом "Au"?
Серебро
Аргон
Алюминий
Золото
4
Наука
Сколько костей в теле взрослого человека?
196
206
216
226
2
География
Какая страна имеет самую длинную береговую линию в мире?
Россия
Канада
Индонезия
Австралия
2
География
Какая самая длинная река в мире?
Амазонка
Нил
Янцзы
Миссисипи
2
География
Столицей какой страны является город Оттава?
США
Канада
Австралия
Норвегия
2
История
В каком году началась Вторая мировая война?
1937
1939
1941
1945
2
История
Кто был первым человеком в космосе?
Нил Армстронг
Джон Гленн
Юрий Гагарин
Алан Шепард
3
Искусство и культура
Кто написал картину "Звездная ночь"?
Пабло Пикассо
Клод Моне
Винсент Ван Гог
Сальвадор Дали
3
Искусство и культура
Какой композитор написал "Лунную сонату"?
Вольфганг Амадей Моцарт
Иоганн Себастьян Бах
Людвиг ван Бетховен
Фредерик Шопен
3
Разное
Сколько сторон у стандартного шестигранного карандаша?
4
5
6
8
3
Разное
Какое животное является национальным символом Австралии?
Страус
Кенгуру
Лев
Медведь
2"""

    with open('quiz_questions.txt', 'w', encoding='utf-8') as f:
        f.write(questions_content)
    print("Файл с вопросами создан!")


def load_questions():
    """Загружает вопросы из файла"""
    if not os.path.exists('quiz_questions.txt'):
        create_questions_file()

    try:
        with open('quiz_questions.txt', 'r', encoding='utf-8') as f:
            content = f.read().strip()
    except IOError:
        print("Ошибка при чтении файла!")
        return []

    lines = [line.strip() for line in content.split('\n') if line.strip()]

    questions = []
    i = 0
    while i < len(lines):
        try:
            if i + 5 < len(lines):
                category = lines[i]
                question = lines[i + 1]
                answers = lines[i + 2:i + 6]
                correct = lines[i + 6]

                questions.append({
                    'category': category,
                    'question': question,
                    'answers': answers,
                    'correct': correct
                })
                i += 7
            else:
                break
        except IndexError:
            break

    return questions


def welcome():
    """Приветствует игрока"""
    print(figlet_format('QUIZ'))
    print('\tДобро пожаловать в игру "Викторина"!')


def main():
    while True:
        questions = load_questions()

        if not questions:
            print("Не удалось загрузить вопросы!")
            return


        welcome()

        cnt_score = 0

        for i, q in enumerate(questions, 1):
            print("\n" + "=" * 50)
            print(f"Вопрос {i} из {len(questions)}")
            print(f"Категория: {q['category']}")
            print(f"Вопрос: {q['question']}")
            print()

            for j, answer in enumerate(q['answers'], 1):
                print(f"    {j} - {answer}")

            print()

            while True:
                try:
                    user_answer = input('Ваш ответ (1-4): ').strip()
                    if user_answer in ['1', '2', '3', '4']:
                        break
                    else:
                        print("Пожалуйста, введите число от 1 до 4")
                except KeyboardInterrupt:
                    print("\nИгра прервана!")
                    return

            if user_answer == q['correct']:
                print(' Верно!')
                cnt_score += 1
                score_manager.add_score(level=1)
            else:
                print(f'Неверно! Правильный ответ: {q["correct"]} - {q["answers"][int(q["correct"]) - 1]}')

        print("\n" + "=" * 50)
        print("Игра окончена!")
        print(f"Ваш результат: {cnt_score} из {len(questions)}")

        if len(questions) > 0:
            percentage = (cnt_score / len(questions)) * 100
            print(f"Процент правильных ответов: {percentage:.1f}%")

            # Оценка результата
            if percentage >= 90:
                print("Отличный результат!")
            elif percentage >= 70:
                print("Хороший результат!")
            elif percentage >= 50:
                print("Неплохо, но можно лучше!")
            else:
                print("Стоит повторить материал!")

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