def calcular_potencia(base, exponente):
    if exponente == 0:
        return 1
    else:
        return base * calcular_potencia(base, exponente - 1)

b = int(input("Ingresá la base: "))
e = int(input("Ingresá el exponente: "))
resultado = calcular_potencia(b, e)
print("El resultado de la potencia es:", resultado)