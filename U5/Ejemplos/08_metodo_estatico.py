class Rectangulo:
    lados = 4
    rectangulos = 0

    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
        Rectangulo.rectangulos += 1

    def area(self):
        return self.base * self.altura

    def mostrar_info(self):
        print(f"Rectángulo con base {self.base} y altura {self.altura}")

    @classmethod 
    def contar_rectangulos(cls): #cls hace referencia a la clase en sí
        return cls.rectangulos


    @staticmethod #función que no tiene nada que ver con los objetos ni los métodos que tiene la clase
    def tipo_figura():
        print("Rectángulo")


rectangulo = Rectangulo(4,5)
rectangulo1 = Rectangulo(6,3)
rectangulo2 = Rectangulo(6,3)


print(Rectangulo.lados)
print(Rectangulo.contar_rectangulos()) #se le llama a nivel de la clase


#invoco aquí el static
print(rectangulo.tipo_figura())