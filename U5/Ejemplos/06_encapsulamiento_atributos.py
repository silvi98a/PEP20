class Persona:
    def __init__(self, nombre, edad, dni, nacionalidad = "española"):
        self.nombre = nombre
        self.edad = edad            # atributos de instancia porque son dependientes del objeto de la instancia.
        self.nacionalidad = nacionalidad
        self.__dni = dni #atributo "PRIVADO" __dni -> No será accesible como los demás.
                                #   "PROTECTED" _dni
    def saluda(self):
        print(f"Mi nombre es {self.nombre}, mi nacionalidad es {self.nacionalidad}")

    def muestra_edad(self):
        print(f"Mi edad es {self.edad}")

    def cambiar_nacionalidad(self, nueva_nacionalidad):
        self.nacionalidad = nueva_nacionalidad

    def get_dni(self):
        return self.__dni

    def set_dni(self, nuevo_dni):
        self.__dni = nuevo_dni

    def __eq__(self, otra):
        return self.get_dni() == otra.get_dni()

        
alumna = Persona("Ana", 20, "324325435Z" "argentina")

print(alumna.nombre)
alumna.edad=22

#print(alumna.__dni) # no deja acceder a él porque es "privado"
print(alumna._Persona__dni)

print(alumna.get_dni())
alumna.set_dni("324234R")

print(alumna.__dict__)

alumna1 = Persona("Ana", 20, "213123P", "argentina")
alumna2 = Persona("Ana", 20, "213123P", "argentina")

print(alumna1 == alumna2)