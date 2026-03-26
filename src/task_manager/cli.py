from .services import add_task, get_tasks_by_status, sort_tasks
from .storage import save_tasks, load_tasks
from .utlis import validate_status


Filename = "data.json"


def run_cli():
    tasks = load_tasks(Filename)

    while True:
        print("\n=== TASK MNAGER ===")
        print("1. Добавить  задачу")
        print("2. Показать все задачи")
        print("3. Фильтр по статусу")
        print("4. Сортировка")
        print("5. Сохранить")
        print("0. Выход")

        choise = input("Выберите действие: ")
        if choise == "1":
            title = input("Введите задачу: ")
            tasks = add_task(tasks, title)

        elif choise == "2":
            for task in tasks:
                print(task)

        elif choise == "3":
            status = input("Введите статус: ")
            if validate_status(status):
                result = get_tasks_by_status(tasks, status)
                for task in result:
                    print(task)
                else:
                    print("Ошибка статуса: ")

        elif choise == "4":
            order = input("По убыванию?(y/n):")
            reverse = order == "y"
            tasks = sort_tasks(tasks, reverse)
            print("Отсоритированно")

        elif choise == "5":
            save_tasks(tasks, Filename)
            print("Сохранено")

        elif choise == "0":
            save = input("Сохранить перед выходом?(y/n): ")
            if save == "y":
                save_tasks(tasks, Filename)
            break

        else:
            print("Ошибка ввода")


if __name__ == "__main__":
    run_cli()
