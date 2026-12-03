from datetime import date, timedelta
from task import Task, PRIORITY_WEIGHT


today = date.today()

tasks = [
    Task("Экзамен", "высокий",
         (today + timedelta(days=1)).isoformat()),

    Task("Лаба", "высокий",
         (today + timedelta(days=10)).isoformat()),

    Task("Продукты", "средний",
         today.isoformat()),

    Task("Позвонить маме", "средний", ""),

    Task("Помыть посуду", "низкий",
         (today - timedelta(days=1)).isoformat()),

    Task("Старое", "низкий", "", done=True)
]


print("Результат сортировки:\n")

sorted_tasks = sorted(tasks, key=lambda t: t.sort_key())

for index, task in enumerate(sorted_tasks, 1):
    print(
        f"{index} | {task.title} | {task.priority} | "
        f"{task.deadline or 'нет срока'} | "
        f"{task.done} | {task.days_left()}"
    )


# Проверка отсутствующего срока
task = Task("Без срока")

assert task.days_left() is None
assert task.is_overdue() is False
assert task.is_deadline_soon() is False


# Проверка просроченной задачи
task = Task("Просрочено", deadline="2020-01-01")

assert task.is_overdue() is True
assert task.days_left() < 0


# Проверка приближающегося срока
task = Task(
    "Скоро",
    deadline=(today + timedelta(days=2)).isoformat()
)

assert task.is_deadline_soon() is True
assert task.is_overdue() is False


# Проверка некорректной даты
task = Task("Ошибка", deadline="2026-13-99")

assert task.deadline_date() is None
assert task.days_left() is None
assert task.is_overdue() is False


# Проверка весов приоритетов
assert PRIORITY_WEIGHT["высокий"] == 3
assert PRIORITY_WEIGHT["средний"] == 2
assert PRIORITY_WEIGHT["низкий"] == 1

assert len(set(PRIORITY_WEIGHT.values())) == 3


# Проверка сериализации
original = Task("Тест", "высокий")
restored = Task.from_dict(original.to_dict())

assert original == restored


print("\nВсе проверки успешно пройдены!")
