def potencias(base, exponente):
    if exponente == 0:
        return 1
    else:
        return base * potencias(base, exponente - 1)




print(potencias(2,5))
print(potencias(7,4))