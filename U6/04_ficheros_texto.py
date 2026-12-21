from os import strerror

# Leer completo
try:
    with open("ej.txt", "rt", encoding="utf-8") as fichero:
        contenido = fichero.read()  # leo el fichero completo en un string
        print(contenido)
except OSError as exc:
    print("Error con los ficheros:", strerror(exc.errno))


# Completo, pero guardando el contenido en una lista (una línea por elemento)
try:
    with open("ej.txt", "rt", encoding="utf-8") as fichero:
        lineas = fichero.readlines()
        for linea in lineas:
            print(linea, end="")
except OSError as exc:
    print("Error con los ficheros:", strerror(exc.errno))


# Leerlo línea a línea
try:
    with open("ej.txt", "rt", encoding="utf-8") as fichero:
        for linea in fichero:
            print(linea.rstrip("\n"), len(linea))  # len incluye el salto de línea
except OSError as exc:
    print("Error con los ficheros:", strerror(exc.errno))


# Leerlo carácter a carácter
try:
    with open("ej.txt", "rt", encoding="utf-8") as fichero:
        c = fichero.read(1)
        while c != "":  # "" significa fin de fichero
            print(c, end="")
            c = fichero.read(1)
except OSError as exc:
    print("Error con los ficheros:", strerror(exc.errno))



#Leerlo caracter a caracter
try:
    with open("ej.txt", "rt", encoding="utf-8") as fichero:
        c = fichero.read(1)
        while c:
            print(c, end="")
            c = fichero.read(1)
except OSError as exc:
    print("Error con los ficheros:", strerror(exc.errno))



#Reposicionarse
try:
    with open("ej.txt", "rt", encoding="utf-8") as fichero:
        caracteres = fichero.read(3)
        print(caracteres)
        fichero.seek(0)
        caracteres = fichero.read(3)
        print(caracteres)
except OSError as exc:
    print("Error con los ficheros:", strerror(exc.errno))




#Escribir una linea
try:
    with open("nuevo.txt", "wt", encoding="utf-8") as fichero:
        fichero.write("Línea 1\n")
        fichero.write("Línea 2\n")
except OSError as exc:
    print("Error con los ficheros:", strerror(exc.errno))




#Escribir líneas desde una lista
juegos = ["Absolum\n", "Orbitals\n", "Mario\n"]

try:
    with open("nuevo.txt.", "wt", encoding="utf-8") as fichero:
        fichero.write(f"El número de juegos es {len(juegos)}\n\n")
        fichero.writelines(juegos)
except OSError as exc:
    print("Error con los ficheros:", strerror(exc.errno))



#Escribir líneas desde una lista
masjuegos = ["GTA VI\n", "Zelda\n"]

try:
    with open("nuevo.txt.", "at", encoding="utf-8") as fichero:
        fichero.writelines(masjuegos)
except OSError as exc:
    print("Error con los ficheros:", strerror(exc.errno))


