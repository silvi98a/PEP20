#decorador property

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

    @property # este método va a ser una propiedad de la persona
    def edad(self):
        return self.__edad

    @edad.setter 
    def edad(self, nueva_edad):
        if nueva_edad < 0:  # con esto podemos lanzar excepciones
            raise ValueError("La edad no puede ser negativa")
        self.__edad = nueva_edad


    @property # este método va a ser una propiedad de la persona
    def dni(self):
        return self.__dni

    @dni.setter  # como crear un set
    def dni(self, nuevo_dni):
        if len(nuevo_dni) != 9:  # con esto podemos lanzar excepciones
            raise ValueError("El DNI debe tener al menos 9 caracteres")
        self.__dni = nuevo_dni
            
    def set_dni(self, nuevo_dni):
        self.__dni = nuevo_dni

    def __eq__(self, otra):
        return self.get_dni() == otra.get_dni()

        
alumna1 = Persona("Ana", 20, "324325435Z" "argentina")
alumna2 = Persona("Ana", 20, "324325435Z" "argentina")

print(alumna1.dni)
print(alumna1.dni()) #se puede poner de las dos maneras

alumna1.dni("2342333334222F")