class AnimalTerrestre:

    def __init__(self, nombre, edad, peso):
        self.__nombre = nombre
        self.__edad = edad
        self.__peso = peso


    #nombre
    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter #decorador
    def nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    #edad
    @property
    def edad(self):
        return self.__edad

    @edad.setter #decorador
    def edad(self, nuevo_edad):
        self.__edad = nuevo_edad


    #peso
    @property
    def peso(self):
        return self.__peso

    @peso.setter #decorador
    def peso(self, nuevo_peso):
        self.__peso = nuevo_peso


    def saludar(self):
        print(f"Soy un animal terrestre llamado {self.nombre} y tengo {self.edad}")


class Mamifero(AnimalTerrestre):
    def __init__(self, nombre, edad, peso, gestacion_dias):
        super().__init__(nombre, edad, peso)
        self.__gestacion_dias = gestacion_dias

    @property
    def gestacion_dias(self):
        return self.__gestacion_dias

    @gestacion_dias.setter
    def gestacion_dias(self, nuevo_gestacion_dias):
        self.__gestacion_dias = nuevo_gestacion_dias

    def saludar(self):
        print(f"Soy un mamífero llamado {self.__nombre}, tengo {self.__edad} años y mi gestación dura {self.__gestacion_dias}")


class Ave(AnimalTerrestre):
    def __init__(self, nombre, edad, peso, puede_volar):
        super().__init__(nombre, edad, peso)
        self.__puede_volar = puede_volar

    @property
    def puede_volar(self):
        return self.__puede_volar

    @puede_volar.setter
    def puede_volar(self, nuevo_puede_volar):
        self.__puede_volar = nuevo_puede_volar

    def saludar(self):
        print(f"Soy un ave llamado {self.__nombre}, tengo {self.__edad} años")
        if self.__puede_volar:
            print(" y puedo volar.")
        else:
            print(" y no puedo volar")    

def main():
    try:
       animal1 = AnimalTerrestre("Hima", 10, 60)
       animal2 = Mamifero("Guah", 2, 20, 300)
       animal3 = Ave("Pepe", 4, 30, False)

       lista = []
       lista.append(animal1)
       lista.append(animal2)
       lista.append(animal3)

       for a in lista:
           a.saludar()

       animal1.saludar()
       animal2.saludar()

    except Exception as e:
         print(e)

main()

