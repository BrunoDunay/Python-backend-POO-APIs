from alumno import Alumno
from task import Task

# ----------- 1. Cinco alumnos recorridos con un for ----------

alumnos = [
    Alumno("Karla", 20),
    Alumno("Luis", 23),
    Alumno("Ana", 19),
    Alumno("Diego", 22),
    Alumno("Sofia", 21),
]

print("--- Saludos del día ---")

mayor = alumnos[0]

for alumno in alumnos:
    alumno.saludar()
    if alumno.es_mayor_que(mayor):
        mayor = alumno

print("El mayor es:")
mayor.describir()

# ----------- 2. Tres tareas con su estado ----------

tasks = [Task("Lavar trastes"), Task("Estudiar POO"), Task("Hacer mi primer clase")]

print("--- Tareas del día ---")
for task in tasks:
    print(task.description)