def sumar_hasta(n):
    if n == 1:
        return 1
    else:
        return n + sumar_hasta(n - 1)

limite = int(input("¿Hasta qué número querés sumar?: "))
resultado = sumar_hasta(limite)
print("La suma total es:", resultado)