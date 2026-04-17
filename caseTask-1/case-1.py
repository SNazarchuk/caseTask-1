import datetime

# Шаблоны цифр для "звёздочного" вывода
DIGITS = {
    "0": [" *** ", "*   *", "*   *", "*   *", "*   *", " *** "],
    "1": ["  *  ", " **  ", "  *  ", "  *  ", "  *  ", " *** "],
    "2": [" *** ", "*   *", "    *", "   * ", "  *  ", "*****"],
    "3": [" *** ", "*   *", "    *", " *** ", "    *", " *** "],
    "4": ["*   *", "*   *", "*   *", "*****", "    *", "    *"],
    "5": ["*****", "*    ", "*    ", " *** ", "    *", " *** "],
    "6": [" *** ", "*    ", "*    ", " *** ", "*   *", " *** "],
    "7": ["*****", "    *", "   * ", "  *  ", " *   ", "*    "],
    "8": [" *** ", "*   *", "*   *", " *** ", "*   *", " *** "],
    "9": [" *** ", "*   *", "*   *", " ****", "    *", " *** "],
}


def get_date_from_user():
    """Запрашивает у пользователя день, месяц и год рождения."""
    day = int(input("Введите день рождения: "))
    month = int(input("Введите месяц рождения: "))
    year = int(input("Введите год рождения: "))
    return day, month, year


def get_weekday(day, month, year):
    """Определяет день недели для указанной даты."""
    date = datetime.date(year, month, day)
    return date.strftime("%A")


def is_leap_year(year):
    """Определяет, является ли год високосным."""
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def get_age(day, month, year):
    """Вычисляет возраст пользователя на текущий момент."""
    today = datetime.date.today()
    age = today.year - year
    if (today.month, today.day) < (month, day):
        age -= 1
    return age


def print_digit(digit):
    """Выводит одну цифру в виде звёздочек."""
    for line in DIGITS[digit]:
        print(line)


def print_date_with_stars(day, month, year):
    """Выводит дату рождения в формате дд мм гггг с помощью звёздочек."""
    for i in range(6):  # по строкам шаблона
        # формируем строку для дня
        day_line = ""
        for d in f"{day:02d}":
            day_line += DIGITS[d][i] + " "

        # формируем строку для месяца
        month_line = ""
        for m in f"{month:02d}":
            month_line += DIGITS[m][i] + " "

        # формируем строку для года
        year_line = ""
        for y in str(year):
            year_line += DIGITS[y][i] + " "

        # выводим всю строку
        print(day_line + month_line + year_line)


# Основная программа
if __name__ == "__main__":
    day, month, year = get_date_from_user()

    print("\n--- Результаты ---")

    weekday = get_weekday(day, month, year)
    print(f"День недели: {weekday}")

    leap = is_leap_year(year)
    print(f"Високосный год: {'Да' if leap else 'Нет'}")

    age = get_age(day, month, year)
    print(f"Вам сейчас {age} лет.")

    print("\nВаша дата рождения в виде звёздочек:")
    print_date_with_stars(day, month, year)
