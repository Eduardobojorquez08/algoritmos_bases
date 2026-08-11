"""
Ejercicio: Manipulación de lista de tareas
Temas: while, remove(), insert(), reverse(), sort(), 
slicing (índice medio), pop()
"""

tareas = ["comer", "ver tiktok", "dormir", "estudiar", "ver tiktok", "ejercicio", "ver tiktok"]

while "ver tiktok" in tareas:
    tareas.remove("ver tiktok")

tareas.insert(0, "programar")
print(f"Quedaron {len(tareas)} tareas\n")
tareas.reverse()
print(f"lista al revés: \n{tareas}\n")
tareas.sort()
print(f"Tareas en orden alfabetico: \n{tareas}\n")
mitad = len(tareas) // 2
print(tareas[mitad])
eliminado = tareas.pop()
print(f"Tarea eliminada: {eliminado}")