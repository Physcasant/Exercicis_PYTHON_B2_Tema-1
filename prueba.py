from enum import Enum
from typing import NamedTuple, Dict


class TaskStatus(Enum):
    PENDING = "Pending"
    IN_PROGRESS = "In Progress"
    COMPLETED = "Completed"


class Task(NamedTuple):
    id: int
    title: str
    status: TaskStatus
    

tasks: Dict[int, Task] = {}


def create_task(title: str) -> int:
    # Generamos un ID único.
    # Si no hay tareas, empezamos por 1.
    # Si ya hay tareas, usamos el ID máximo + 1.
    task_id = max(tasks.keys(), default=0) + 1

    # Creamos la tarea con estado inicial PENDING
    task = Task(task_id, title, TaskStatus.PENDING)

    # Guardamos la tarea en el diccionario
    tasks[task_id] = task

    # Devolvemos el ID creado
    return task_id


def change_task_status(task_id: int, new_status: TaskStatus) -> bool:
    # Comprobamos si la tarea existe
    if task_id in tasks:
        # Como Task es un NamedTuple, es inmutable.
        # Por eso no podemos modificar directamente tasks[task_id].status.
        # Creamos una nueva Task con el nuevo estado.
        old_task = tasks[task_id]
        tasks[task_id] = Task(
            old_task.id,
            old_task.title,
            new_status
        )
        return True

    # Si la tarea no existe
    return False


def list_tasks() -> None:
    for task in tasks.values():
        print(f"ID: {task.id}, Title: {task.title}, Status: {task.status.value}")


# Para probar el código
if __name__ == "__main__":
    id1 = create_task("Learn Python")
    id2 = create_task("Read Enum documentation")

    change_task_status(id1, TaskStatus.IN_PROGRESS)
    change_task_status(id2, TaskStatus.COMPLETED)

    list_tasks()