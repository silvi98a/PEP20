from os import strerror

try:
    stream = open("ej.txt", "wt", encoding="utf-8") # wt -> escritura en texto
    stream.write("Hola qué taaaaaaaaaaaaaaal. \n")
    stream.close()

    with open("ej.txt", "rt", encoding="utf-8") as stream:
        cadena = stream.read()
        print(cadena)

except OSError as exc:
    print("Error con los ficheros:", strerror(exc.errno))