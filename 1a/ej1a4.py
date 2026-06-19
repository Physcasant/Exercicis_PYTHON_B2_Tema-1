"""
Enunciado:
Desarrolla un sistema de gestión de tareas simple en Python, utilizando `Enum` para definir estados de las tareas y
`typing.NamedTuple` para modelar las tareas y tipado estático.

Funciones a desarrollar:
- `create_task(title: str) -> int`:
    Descripción:
    Añade una nueva tarea al sistema con un estado inicial "Pendiente". La función genera un ID único para cada tarea,
    lo asigna junto con el título proporcionado, y retorna el ID de la tarea creada, mantiene la siguiente estructura:
    `tasks[id] = Task(id, title, TaskStatus.PENDING)`.
    Parámetros:
        - `title` (str): El título de la tarea a crear.

- `change_task_status(task_id: int, new_status: TaskStatus) -> bool`:
    Descripción:
    Actualiza el estado de una tarea existente basándose en su ID. Retorna `True` si la operación es exitosa, o `False`
    si la tarea no se encuentra realizada.
    Parámetros:
        - `task_id` (int): El ID de la tarea a actualizar.
        - `new_status` (TaskStatus): El nuevo estado asignado a la tarea.

- `list_tasks() -> None`:
    Descripción:
    Imprime una lista de todas las tareas registradas, manteniendo el siguiente formato: "ID: {task.id},
    Title: {task.title}, Status: {task.status.value}".


Clases y Enums:
- `TaskStatus(Enum)`: Define los posibles estados de una tarea, incluyendo "Pendiente", "En Progreso" y "Completada".
- `Task(typing.NamedTuple)`: Modelo de una tarea, incluyendo campos para ID, título y estado.

Ejemplo:
    id1 = create_task("Learn Python")
    id2 = create_task("Read Enum documentation")
    change_task_status(id1, TaskStatus.IN_PROGRESS)
    change_task_status(id2, TaskStatus.COMPLETED)
    list_tasks()

Salida esperada:
- Creación y actualización exitosa de tareas en el sistema, seguida por una impresión de todas las tareas, mediante
`Enum` para estados de tarea y `typing.NamedTuple` para la estructura de datos de tarea.
"""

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
    # Write here your code
    # Genero un ID únic.

    # Si no hi ha tarees, començant per 1.
    # Si ja no hi ha tarees, farem servir el ID màxim + 1.
    task_id = max(tasks.keys(), default=0) + 1

    # Creo la tarea amb un estat inicial de PENDING
    task = Task(task_id, title, TaskStatus.PENDING)

    # Guardo la tarea en el diccionari
    tasks[task_id] = task

    # Retorno el ID creat
    return task_id   
    pass


def change_task_status(task_id: int, new_status: TaskStatus) -> bool:
    # Write here your code
    if task_id in tasks:
        # Com Task és un NamedTuple, és inmutable.
        # Per això, no podem modificar directament tasks[task_id].status.
        # Creo una nova Task amb el nou estat.
        old_task = tasks[task_id]
        tasks[task_id] = Task(
            old_task.id,
            old_task.title,
            new_status
        )
        return True

    # Si la tarea no existeix
    return False    
    pass


def list_tasks() -> None:
    # Write here your code
    for task in tasks.values():
        print(f"ID: {task.id}, Title: {task.title}, Status: {task.status.value}")    
    pass


# Para probar el código, descomenta las siguientes líneas 
if __name__ == "__main__":
    id1 = create_task("Learn Python")
    id2 = create_task("Read Enum documentation")
    change_task_status(id1, TaskStatus.IN_PROGRESS)
    change_task_status(id2, TaskStatus.COMPLETED)
    list_tasks()
