class Persona:
    def __init__(self, nombre, edad, nacionalidad = "española"):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad

alumna = Persona("Ana", 20, "argentina")
alumno = Persona("Pepe", 30)

print(alumna.nombre)
print(alumno.nombre)

alumna.edad=22 #no es aconsejable hacerlo así (como en java). Pero python es más flexible y deja hacerlo.
print(alumna.edad)