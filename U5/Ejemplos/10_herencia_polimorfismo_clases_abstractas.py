from abc import ABC, abstractmethod


class Persona(ABC):
    def __init__(self, nombre, edad):
        self.__nombre = nombre
        self.__edad = edad


    @property
    def nombre(self):
        return self.__nombre

    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, nueva_edad):
        self.__edad = nueva_edad

    @abstractmethod
    def saludar(self):
        pass
  
    
class Estudiante(Persona):

    def __init__(self, nombre, edad, ciclo):
        super().__init__(nombre, edad)
        # Persona.__init__(nombre, edad)

        self.__ciclo = ciclo

    @property
    def ciclo(self):
        return self.__ciclo

    @ciclo.setter
    def ciclo(self, nuevo_ciclo):
        self.__ciclo = nuevo_ciclo

    def saludar(self):
        print(
            f"Soy una persona, mi nombre es {self.nombre}, mi edad es {self.edad}"
        )
        print(f"y estoy estudiando del ciclo {self.ciclo}")


class Docente(Persona):

    def __init__(self, nombre, edad, modulo):
        super().__init__(nombre, edad)
        self.__modulo = modulo

    def saludar(self):
        print(
            f"Soy una persona, mi nombre es {self.nombre}, mi edad es {self.edad}"
        )
        print(f"e imparto clase en el modulo {self.__modulo}")


class Ciclo:

    def __init__(self, nombre):
        self.__nombre = nombre
        self.__miembros = [] #lista

    def aniadir_miembro(self, persona):
        self.__miembros.append(persona)

    def listar_miembros(self):
        for persona in self.__miembros:
            persona.saludar()


estudiante1 = Estudiante("Mario", 23, "DAW")
estudiante2 = Estudiante("Ana", 30, "DAW")
docente1 = Docente("Alvaro", 48, "PEP")

ciclo = Ciclo("DAW")

ciclo.aniadir_miembro(estudiante1)
ciclo.aniadir_miembro(estudiante2)
ciclo.aniadir_miembro(docente1)


ciclo.listar_miembros()