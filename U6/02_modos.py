stream = open("ej.txt", "wt", encoding="utf-8") # wt -> escritura en texto
stream.write("Hola qué taaaaaaaaaaaaaaal. \n")
stream.close()

stream = open("ej.txt", "rt", encoding="utf-8")
cadena = stream.read()
print(cadena)

stream.close()