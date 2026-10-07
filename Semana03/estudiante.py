from direccion import Direccion
from persona import Persona


class EdadInvalidaError(Exception):
    pass


class Estudiante(Persona):
    def __init__(self, nombre, edad, escuela_de_procedencia, direccion):
        super().__init__(nombre, edad)
        self.escuela_de_procedencia = escuela_de_procedencia
        self.direccion = direccion

    def presentarse(self):
        print(
            f"Soy {self.nombre}, tengo {self.edad} años y vengo de {self.escuela_de_procedencia}"
        )

    def credencial(self):
        print(f"{self.nombre} - enviar credencial a {self.direccion.una_linea()}")


def inscribir(nombre, edad_texto, escuela, direccion):
    edad = int(edad_texto)
    if edad < 15 or edad > 99:
        raise EdadInvalidaError(
            f"{nombre} dio {edad} años y la ventanilla para inscribirse es de 15 a 99"
        )


casa_de_karla = Direccion("Calle Nieto 305", "Aguascalientes")

#try:
#    karla = inscribir("Karla Pedroza", "12", "CONALEP Aguascalientes", casa_de_karla)
#    karla.presentarse()
#except ValueError:
#    print("La edad se escribe con números")
#except EdadInvalidaError as error:
#    print(f"No se pudo inscribir: {error}")
#
#print("Ventanilla lista para la siguiente persona")


# casa_ximena = Direccion("Av. de la Convención #512", "Aguascalientes")
# casa_karla = Direccion("Av. Eleuterio González #123", "Monterrey")

# fila = [
#     Persona("Regina Alvarado", 34),
#     Estudiante("Ximena Ruvalcaba", 19, "UAA", casa_ximena),
#     Estudiante("Karla Pedroza", 22, "CONALEP", casa_karla),
# ]


# for quien in fila:
#     quien.presentarse()
#     if type(quien) == Estudiante:
#         quien.credencial()