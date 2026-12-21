class Animal:

    numero_animales = 0 #atributo de clase


    def __init__(self, nombre, especie, edad, id_chip, peso):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.__id_chip = id_chip
        self.__peso = peso
        # MAL!!!!! self.numero_animales = self.numero_animales + 1 #incremento el número de animales
        Animal.numero_animales = Animal.numero_animales + 1 #se hace así




    @classmethod
    def contar_animales(cls): #le paso una variable que representa a la clase
        return cls.numero_animales

    @staticmethod
    def es_mayor_de_edad(edad):
        """Devuelve True si el animal se considera adulto (>= 2 años)."""
        return edad >= 2

    def saludar(self): # siempre pasar el self
        print(f"Soy un {self.especie} llamado {self.nombre} y tengo {self.edad}")

    def cumplir_anios(self):
        self.edad = self.edad + 1 #se le suma +1 a la edad

    @property
    def id_chip(self): #Antes tenía puesto get_id_chip(self):
        return self.__id_chip

    @id_chip.setter
    def set_id_chip(self, nuevo_chip):
        if isinstance(nuevo_chip, str) == False:
            raise TypeError("Debe ser un string")
        if len(nuevo_chip) == 0: #o si nuevo_chip == "" : #si la cadena está vacía
            raise ValueError("El id_chip no puede ser vacío.")

        self.__id_chip = nuevo_chip

    @property
    def peso(self):
        return self.__peso

    @peso.setter #decorador
    def peso(self, nuevo_peso):
        self.__peso = nuevo_peso

    @peso.deleter
    def peso(self):
        del self.__peso


#Prueba 3
def main():
    try:
        animal1 = Animal("Kuma", "Tigre", 5, "ARFRB3", 34)
        animal2 = Animal("Kamo", "Gato", 5, "AR123FRB3", 4)
        animal3 = Animal("Kuma", "Perro", 5, "123123P", 37)

        print(Animal.contar_animales())

        print(Animal.es_mayor_de_edad(animal1.edad))

    except Exception as e:
         print(e)

main()



# Prueba 2
# def main():
#     try:
#         animal1 = Animal("Kuma", "Tigre", 5, "ARFRB3", 34)
#         print(animal1.get_id_chip())

#         animal1.set_id_chip("DDDDDD")
#         animal1.saludar()
#         animal1.set_id_chip(1)
#     except Exception as e:
#         print(e)


# main()
   
# Prueba 1
# def main():
#     animal1 = Animal("Kuma", "Tigre", 5)
#     animal2 = Animal("Tidy", "Gato", 3)

#     animal1.saludar()
#     animal2.saludar()

#     animal1.nombre = "Kaaaa"
#     animal1.cumplir_anios()
#     animal2.cumplir_anios()

#     animal1.saludar()


#main()