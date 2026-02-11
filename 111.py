import string
def printset(s):
    s_list = sorted(list(s))
    for i, elem in enumerate(s_list, start=1):
        print(f"{i}: '{elem}'")

def get_valid_input(prompt):
    """Проверяет, что ввод не пустой."""
    while True:
        user_input = input(prompt)
        if user_input.strip():
            return user_input
        else:
            print("Ошибка: ввод не может быть пустым. Попробуйте снова.")

def task1():
    print("\n--- Задание 1 ---")
    sequence = get_valid_input("Введите непустую последовательность символов: ")
    arithmetic_ops = {'+', '-', '*', '/', '%', '^'}

    result_set = set()
    for char in sequence:
        if '5' <= char <= '9':
            result_set.add(char)
        elif char in arithmetic_ops:
            result_set.add(char)

    if result_set:
        print("\nМножество цифр от '5' до '9' и арифметических операций:")
        printset(result_set)
    else:
        print("\nВ введённой последовательности нет подходящих символов.")

def task2():
    print("\n--- Задание 2 ---")
    user_string = get_valid_input("Введите строку: ")

    punctuation_set = set(string.punctuation)

    user_chars = set(user_string)

    if user_chars.issubset(punctuation_set):
        print("Строка состоит только из знаков препинания.")
    else:
        print("Строка содержит другие символы, кроме знаков препинания.")

def main():
    print("Добро пожаловать в программу!")
    task1()
    task2()
    print("\nПрограмма завершена.")

if __name__ == "__main__":
    main()