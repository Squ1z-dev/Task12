history = []

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):

    if b == 0:
        return None
    return a / b

def add_to_history(record):
    history.append(record)

def show_history():
    if len(history) == 0:
        print("Історія операцій порожня")
    else:
        print("\n--- Історія операцій ---")
        for item in history:
            print(item)


while True:
    print("\nМеню:")
    print("1 - Додати")
    print("2 - Відняти")
    print("3 - Помножити")
    print("4 - Поділити")
    print("5 - Показати історію")
    print("6 - Вийти")

    choice = input("Ваш вибір: ")

    if choice in ["1", "2", "3", "4"]:
        a = int(input("Перше число: "))
        b = int(input("Друге число: "))

        if choice == "1":
            result = add(a, b)
            sign = "+"

        elif choice == "2":
            result = subtract(a, b)
            sign = "-"

        elif choice == "3":
            result = multiply(a, b)
            sign = "*"

        elif choice == "4":
            if b == 0:
                print("Помилка: ділення на нуль!")
                continue
            result = divide(a, b)
            sign = "/"

        record = f"{a} {sign} {b} = {result}"
        add_to_history(record)

        print("Результат:", result)

    elif choice == "5":
        show_history()

    elif choice == "6":
        print("Вихід з програми...")
        break

    else:
        print("Помилка: неправильний вибір!")
