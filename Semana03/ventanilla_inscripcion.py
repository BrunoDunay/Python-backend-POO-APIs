# Utilizar clases (Persona, Direccion, Estudiante), la clase EdadInvalidaError y la función inscribir. Tal cual, sin cambiarles nada.

# Cree una lista vacía llamada padron, donde se va a guardar quien sí quede inscrito.
# Escriba una función atender(nombre, edad_texto, escuela, direccion) que llame a inscribir dentro de un try, agregue el resultado a la lista padron y avise que la persona quedó inscrita. Con dos except: uno para la edad escrita con letras y otro para la edad fuera de rango, cada uno con su propio mensaje.
# Llame a atender tres veces, en este orden: Ximena Ruvalcaba con "19", Karla Pedroza con "veintidós" y Regina Alvarado con "7". Cada una con su propia Direccion.
# Recorra el padrón con un for que, por cada persona inscrita, llame a presentarse() y a credencial().
# Termine imprimiendo cuántas personas quedaron inscritas y una línea de cierre. Si esa línea de cierre aparece, tu ventanilla no se cayó.

from direccion import Direccion
from estudiante import EdadInvalidaError, Estudiante

padron = []

def inscribir(nombre, edad_texto, escuela, direccion):
    if not edad_texto.isdigit():
        raise ValueError(f"{nombre} dio {edad_texto} y la edad se escribe con números")
    
    edad = int(edad_texto)
    if edad < 15 or edad > 99:
        raise EdadInvalidaError(
            f"{nombre} dio {edad} años y la ventanilla para inscribirse es de 15 a 99"
        )
    return Estudiante(nombre, edad, escuela, direccion)

def atender(nombre, edad_texto, escuela, direccion):
    try:
        persona = inscribir(nombre, edad_texto, escuela, direccion)
        padron.append(persona)
        print(f"{nombre} quedó inscrito.")
    except ValueError as error:
        print(f"{nombre} no quedó inscrito: {error}")
    except EdadInvalidaError as error:
        print(f"{nombre} no quedó inscrito: {error}")

atender("Ximena Ruvalcaba", "19", "UAA", Direccion("Av. de la Convención #512", "Aguascalientes"))
atender("Karla Pedroza", "veintidós", "CONALEP", Direccion("Av. Eleuterio González #123", "Monterrey"))
atender("Regina Alvarado", "7", "UAA", Direccion("Calle 5 de Mayo #456", "Guadalajara"))

print("___ Padrón del día")
for inscrita in padron: 
    inscrita.presentarse()
    inscrita.credencial()

print(f"Inscritas hoy: {len(padron)}")
print("La ventanilla cerró sin problemas")