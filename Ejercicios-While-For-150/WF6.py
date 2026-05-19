def dar_vuelta_texto(texto):
    if len(texto) == 0:
        return ""
    else:
        return texto[-1] + dar_vuelta_texto(texto[:-1])

frase = input("Escribí algo y te lo doy vuelta: ")
resultado = dar_vuelta_texto(frase)
print("Texto al revés:", resultado)