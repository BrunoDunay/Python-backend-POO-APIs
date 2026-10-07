class Alumno:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def saludar(self):
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años.")

    def describir(self):
        return print(f"{self.nombre} {self.edad} años")

    # Método que DEVUELVE y además recibe OTRO objeto Alumno.
    # self  -> el alumno que llama al método
    # otro  -> el alumno que va entre paréntesis
    def es_mayor_que(self, otro):
        return self.edad > otro.edad


# a1 = Alumno("Karla", 20)
# a2 = Alumno("Luis", 23)

# a1.saludar()
# a2.saludar()