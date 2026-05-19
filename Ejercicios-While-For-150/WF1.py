import time

def cuenta_regresiva(numero):
    if numero < 0:
        print("¡Fin del conteo!")
    else:
        print("Faltan:", numero)
        time.sleep(1)
        cuenta_regresiva(numero - 1)

limite = int(input("¿Desde qué número querés empezar?: "))
cuenta_regresiva(limite)