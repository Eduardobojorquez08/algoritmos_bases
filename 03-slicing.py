"""
Ejercicio: Suma de los primeros y últimos N elementos de una lista
Temas: slicing, concatenación de listas, sum()

Dada una lista de números, calcular la suma de los primeros 3
y los últimos 3 elementos (sin repetir si se traslapan).
"""

numeros = [5, 8, 2, 10, 3, 7, 15, 4, 9]

primeros = numeros[0:3]
ultimos = numeros[-3:]

total = sum(primeros + ultimos)
print(total)