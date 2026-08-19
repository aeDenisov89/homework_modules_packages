from tabulate import tabulate
import datetime
from application.salary import calculate_salary
from application.db.people import get_employees


def main():
    now = datetime.datetime.now()
    print(f"Текущая дата и время: {now.strftime('%d.%m.%Y %H:%M:%S')}")

    data = [
        ["Иванов И.И.", "Программист", 200000],
        ["Петрова В.В.", "Бухгалтер", 100000],
        ["Сидоров С.С.", "Менеджер", 80000],
    ]

    # Рисуем таблицу
    print(tabulate(data,
                   headers=["Сотрудник", "Должность", "Зарплата"],
                   tablefmt="grid",
                   numalign="right"))

    calculate_salary()
    get_employees()

    print("\nПрограмма 'Бухгалтерия' успешно завершена.")


if __name__ == '__main__':
    main()
