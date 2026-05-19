def multiplicar(a, b):
    if b == 0:
        return 0
    else:
        return a + multiplicar(a, b - 1)

n1 = int(input("Primer número: "))
n2 = int(input("Segundo número: "))
resultado = multiplicar(n1, n2)
print("El resultado de la multiplicación es:", resultado)