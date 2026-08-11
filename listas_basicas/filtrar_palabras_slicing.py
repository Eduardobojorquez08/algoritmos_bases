"""
Ejercicio: Filtrar palabras por posición y longitud
Temas: slicing con salto, enumerate(), len(), f-strings

Dada una lista de palabras:
1. Obtener las palabras en posiciones pares usando slicing con salto.
2. Imprimir las palabras con más de 5 letras junto con su índice.
"""


palabras = ["sol", "luna", "estrella", "cometa", "planeta", "galaxia"]

pares = palabras[::2]
print(pares)

for i, par in enumerate(palabras):
    if len(par) >5:
        print(f"indice {i}: palabra {par} letras {len(par)} ")