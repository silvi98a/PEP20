"""
Objetivos:
- Comprender el duck typing de Python.
- Utilizar objetos diferentes que ofrecen el mismo comportamiento.
"""


class Pato:
    def hacer_sonido(self):
        print("Cuac cuac")

    def __str__(self):
        return "Soy un pato"

class PersonaImitandoPato:
    def hacer_sonido(self):
        print("Cuac... (imitación)")

    def __str__(self):
        return "Soy una persona imitando a pato"


class Rectangulo:

    def __init__(self, base, altura):
        self.__base=base
        self.__altura=altura

    def __str__(self):
        return f"Esto es un rectangulo con base {self.__base} y altura {self.__altura}"

    def hacer_sonido(self):
        print("Soy un raectagulo que hace Cuac cuac")

        
p1 = Pato()
p2 = PersonaImitandoPato()
r1 = Rectangulo(3,5)

p1.hacer_sonido()
p2.hacer_sonido()

lista =[p1,p2,r1]

for e in lista:
   print(e)

lista =[p1,p2,r1]

for e in lista:
   e.hacer_sonido()



























