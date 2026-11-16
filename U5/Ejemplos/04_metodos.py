class Persona:
    def __init__(self, nombre, edad, nacionalidad = "española"):
        self.nombre = nombre
        self.edad = edad            # atributos de instancia porque son dependientes del objeto de la instancia.
        self.nacionalidad = nacionalidad

    def saluda(self):
        print(f"Mi nombre es {self.nombre}, mi nacionalidad es {self.nacionalidad}")

    def muestra_edad(self):
        print(f"Mi edad es {self.edad}")

    def cambiar_nacionalidad(self, nueva_nacionalidad):
        self.nacionalidad = nueva_nacionalidad



alumna = Persona("Ana", 20, "argentina")
alumno = Persona("Pepe", 30)

alumno.saluda() #por debajo sería llamar a la clase Persona. invocando a saluda. invocando al alumno -> Persona.saluda(alumno)
alumno.cambiar_nacionalidad("Alemana")
print(alumno.nacionalidad)