def calcular_factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * calcular_factorial(n - 1)

num = int(input("Pasame un número para sacar el factorial: "))
if num < 0:
    print("No se puede hacer el factorial de un negativo")
else:
    resultado = calcular_factorial(num)
    print("El factorial de", num, "es:", resultado)