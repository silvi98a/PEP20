class Persona:
    def __init__(self): #self es que va a hacer referencia a sí mismo
        print("Estoy viva")

persona1 = Persona() #cuando creo el objeto, invoca al __init__ muestra por pantalla lo que tengamos puesto.
persona2 = Persona()

#el init no construye el objeto. Sirve para inicializar cosas.