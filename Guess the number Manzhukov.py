import random

def play_game():
    print("=" * 40)
    print("Добро пожаловать в игру 'Угадай число'!")
    print("Правила: Я загадал число от 1 до 100.")
    print("У вас есть 7 попыток, чтобы его угадать.")
    print("=" * 40)

    # Генерация случайного числа
    target_number = random.randint(1, 100)
    max_attempts = 7
    attempts = 0

    # Основной цикл игры
    while attempts < max_attempts:
        print(f"\nПопытка {attempts + 1} из {max_attempts}.")
        user_input = input("Введите ваше предположение: ")

        # Валидация ввода и обработка ошибок
        try:
            guess = int(user_input)
            if guess < 1 or guess > 100:
                print("Ошибка: число должно быть в диапазоне от 1 до 100.")
                continue
        except ValueError:
            print("Ошибка: пожалуйста, введите целое число.")
            continue

        # Проверка числа и вывод подсказок
        if guess == target_number:
            print(f"\nПоздравляю! Вы угадали число {target_number} за {attempts + 1} попыток!")
            return True
        elif guess < target_number:
            print("Подсказка: Загаданное число БОЛЬШЕ.")
        else:
            print("Подсказка: Загаданное число МЕНЬШЕ.")

        attempts += 1

    # Если попытки закончились
    print(f"\nК сожалению, попытки закончились. Загаданное число было: {target_number}")
    return False

# Цикл для возможности повторной игры
while True:
    play_game()
    
    # Валидация ввода для повторной игры
    while True:
        replay = input("\nХотите сыграть еще раз? (введите 'Да' или 'Нет'): ").strip()
        if replay in ('Да', 'Нет'):
            break
        print("Пожалуйста, ответьте 'Да' или 'Нет'.")
        
    if replay == 'Нет':
        print("Спасибо за игру! До свидания.")
        break