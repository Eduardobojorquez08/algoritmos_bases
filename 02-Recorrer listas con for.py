"""
Ejercicio: Separar y sumar pares e impares
Temas: iteración con for, operador módulo (%), append(), 
acumuladores, f-strings

Dada una lista de números:
1. Separar los números en dos listas: pares e impares.
2. Contar cuántos hay de cada tipo.
3. Calcular la suma total de cada grupo.
"""

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 91, 34, 26, 67]
pares = []
impares = []
total_pares = 0
total_impares = 0

for i in numeros:
    if i % 2 == 0:
        pares.append(i)
        total_pares += i
    else:
        impares.append(i)
        total_impares += i




print(pares)
print(impares)
print(f"hay {len(pares)} pares en la lista")
print(f"hay {len(impares)} impares en la lista")
print(f"Total de todos los pares sumados: {total_pares}")
print(f"Total de todos los impares sumados: {total_impares}")