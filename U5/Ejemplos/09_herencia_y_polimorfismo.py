class Persona:

    def __init__(self, nombre, edad):
        self.__nombre = nombre
        self.__edad = edad


    @property
    def edad(self):
        return self.__edad


    #setter
    @edad.setter
    def edad(self, nueva_edad):
        self.__edad = nueva_edad


    def saludar(self):
        print(f"Soy una persona, mi nombre es {self.__nombre} y mi edad es {self.__edad}")



#Creo la clase estudiante que hereda de persona
class Estudiante(Persona):
    def __init__(self, nombre, edad, ciclo):
        super().__init__(nombre, edad)
        # en vez del super, puedo llamarlo así también -> Persona._init__(nombre, edad)
        self.__ciclo = ciclo

    @property
    def ciclo(self):
        return self.__ciclo

    #setter
    @ciclo.setter
    def ciclo(self, nuevo_ciclo):
        self.ciclo = nuevo_ciclo

    def saludar(self):
        super().saludar()
        print(f"y soy estudiando el ciclo {self.ciclo}")


#Creo la clase Docente
class Docente(Persona):

    def __init__(self, nombre, edad, modulo):
        super().__init__(nombre, edad)
        self.__modulo = modulo

    def saludar(self):
        super().saludar()
        print(f"e imparto clase en el modulo {self.__modulo}")


#Probar el polimorfismo con la clase aula
class Ciclo:
    def __init__(self, nombre):
        self.__nombre = nombre
        self.__miembros = [] #lista vacía

    def anadir_miembro(self, persona):
        self.__miembros.append(persona)

    def listar_miembros(self):
        for persona in self.__miembros:
            persona.saludar()


#Pruebas
persona1 = Persona("Ana", 20)
persona2 = Persona("Lucas", 30)
estudiante1 = Estudiante("Silvia", 28, "2DAW")
docente1 = Docente("Álvaro", 48, "PEP")


persona1.saludar()
persona2.saludar()
estudiante1.saludar()
docente1.saludar()


ciclo = Ciclo("DAW")
ciclo.anadir_miembro(estudiante1)
ciclo.anadir_miembro(docente1)
ciclo.anadir_miembro(persona1)
ciclo.anadir_miembro(persona2)

ciclo.listar_miembros()