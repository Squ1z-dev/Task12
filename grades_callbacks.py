# Список для збереження оцінок
grades = []


# ===== ФУНКЦІЇ ДОДАВАННЯ ТА ВИВОДУ =====

def add_grade(value):
    # Валідація: оцінка має бути від 1 до 12
    if 1 <= value <= 12:
        grades.append(value)
        print("Оцінку додано")
    else:
        print("Помилка: оцінка має бути від 1 до 12")


def show_grades():
    if len(grades) == 0:
        print("Оцінок ще немає")
    else:
        print("Оцінки:", grades)


# ===== АНАЛІТИЧНІ ФУНКЦІЇ (CALLBACKS) =====

def average_grade(data):
    return sum(data) / len(data)


def max_grade(data):
    return max(data)


def min_grade(data):
    return min(data)


def count_grades(data):
    return len(data)


# ===== CALLBACK-ОБРОБНИК =====

def process_grades(data, callback):
    # Callback-функція — це функція, яку передають як аргумент
    # і викликають всередині іншої функції
    return callback(data)


# ===== МЕНЮ ПРОГРАМИ =====

while True:
    print("\nМеню:")
    print("1 - Додати оцінку")
    print("2 - Показати всі оцінки")
    print("3 - Середній бал")
    print("4 - Найвища оцінка")
    print("5 - Найнижча оцінка")
    print("6 - Кількість оцінок")
    print("7 - Вийти")

    choice = input("Ваш вибір: ")

    if choice == "1":
        value = int(input("Введіть оцінку (1-12): "))
        add_grade(value)

    elif choice == "2":
        show_grades()

    elif choice == "3":
        if len(grades) == 0:
            print("Оцінок немає")
        else:
            result = process_grades(grades, average_grade)
            print("Середній бал:", result)

    elif choice == "4":
        if len(grades) == 0:
            print("Оцінок немає")
        else:
            result = process_grades(grades, max_grade)
            print("Найвища оцінка:", result)

    elif choice == "5":
        if len(grades) == 0:
            print("Оцінок немає")
        else:
            result = process_grades(grades, min_grade)
            print("Найнижча оцінка:", result)

    elif choice == "6":
        result = process_grades(grades, count_grades)
        print("Кількість оцінок:", result)

    elif choice == "7":
        print("Вихід...")
        break

    else:
        print("Помилка: неправильний вибір")
