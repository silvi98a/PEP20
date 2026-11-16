class Rectangulo:
    lados = 4
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def mostrar_info(self):
        print(f"Rectángulo con base {self.base} y altura {self.altura}")

rectangulo = Rectangulo(4,5)
print(rectangulo.area())

rectangulo1 = Rectangulo(8,9)
print(rectangulo1.area())

print(Rectangulo.lados)
print(rectangulo1.lados)

Rectangulo.lados = 12

print(Rectangulo.lados)
print(rectangulo1.lados)