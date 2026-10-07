# Spec · Práctica autónoma del Sprint 2 · El almacén de la papelería

**Tiempo estimado:** 90 a 120 minutos · **Se entrega:** antes de la primera sesión del Sprint 3 · **Se trabaja:** solo

## El problema

La papelería del campus lleva sus existencias en una libreta. Cada semana pasa lo mismo: alguien vende más cuadernos de los que hay y la libreta termina diciendo que quedan −4; o alguien busca «el producto 7» en una lista de tres y nadie sabe qué pasó. Además, algunos productos caducan y nadie anota cuándo, y cuando se acaba algo nadie sabe a quién llamar.

Tu trabajo es construir el programa que lleva ese almacén. **Lo escribes tú desde cero.** Este documento dice qué tiene que hacer el programa, no cómo. Las decisiones de diseño son tuyas; algunas vas a tener que justificarlas.

---

## Lo que tiene que existir

### 1. Un producto

Cada producto tiene **nombre**, **existencias** (cuántas piezas hay) y **precio** por pieza.

- Se tiene que poder **vender** una cantidad de piezas. Vender descuenta las existencias.
- Se tiene que poder **mostrar** en una línea de texto, con este formato exacto:

  ```
  Cuaderno profesional - 35 en existencia a $38.50
  ```

  El precio siempre va con dos decimales.
- Se tiene que poder registrar **quién lo surte** (ver punto 3).

### 2. Un producto que caduca

Algunos productos, además de todo lo anterior, tienen **fecha de caducidad**. Se muestran igual que un producto normal, con la caducidad al final:

```
Pegamento en barra - 25 en existencia a $22.00 (caduca el 31/03/2027)
```

Reglas:

- Un producto que caduca **es un** producto. Ninguna línea de lo que ya sabe hacer un producto se escribe dos veces.
- El texto `nombre - existencias en existencia a $precio` se arma en **un solo lugar** del programa.

### 3. Un proveedor

Cada proveedor tiene **nombre de empresa** y **teléfono**, y sabe dar su contacto así:

```
Papelería Central del Bajío (tel. 449 915 2040)
```

Reglas:

- Un producto **tiene adentro** a su proveedor. Se guarda el proveedor completo, no su nombre ni su teléfono sueltos.
- Desde un producto se tiene que poder llegar al contacto de su proveedor.

### 4. El almacén

El almacén guarda la colección de productos. Nadie de afuera toca esa colección directamente; todo pasa por el almacén.

El almacén tiene que poder:

- **Agregar** un producto normal y **agregar** un producto que caduca.
- **Listar** todos sus productos, uno por línea, cada uno con su propio formato.
- **Vender** una cantidad del producto que está en una posición dada (la primera posición es 0).
- Calcular el **valor total** del inventario: la suma de existencias × precio de todos los productos.

Regla: el método que lista **no puede preguntar de qué tipo es cada producto.** Si tu listado tiene un `if` para decidir cómo mostrar cada uno, rehazlo.

### 5. Los dos errores con nombre

Hoy el almacén falla de dos formas. Tu programa tiene que convertir cada una en un error propio, con nombre y con un mensaje que diga qué se pidió y por qué no se pudo:

| Situación | Nombre del error | Mensaje exacto |
|---|---|---|
| Piden un producto en una posición que no existe | `ProductoNoEncontradoError` | `No existe un producto en la posición 7` |
| Piden más piezas de las que hay | `ExistenciasInsuficientesError` | `Se pidieron 30 de Pegamento en barra y solo hay 25` |

Reglas:

- Cada error se lanza **en la clase que tiene el dato para decidir.** Tú decides cuál es, y lo justificas en el README.
- Una posición negativa **tampoco existe.** Ojo: Python acepta `lista[-1]` sin quejarse y te devuelve el último. Tu almacén no.
- Vender **exactamente** las piezas que hay sí se puede. Se queda en 0.
- Cuando falla una venta, las existencias no cambian.

### 6. El proyecto en cuatro archivos

La versión final se reparte así, un archivo por responsabilidad:

| Archivo | Qué vive ahí |
|---|---|
| `excepciones.py` | los dos errores propios |
| `modelos.py` | proveedor, producto y producto que caduca |
| `almacen.py` | el almacén |
| `main.py` | el programa que lo usa (la prueba de aceptación, abajo) |

Cada archivo pide con `import` los nombres que usa, y solo esos.

---

## Los nombres que tienes que usar

Todo lo demás lo decides tú, pero estos nombres son fijos, porque la prueba de aceptación los usa:

| Pieza | Nombre |
|---|---|
| Clases | `Producto`, `ProductoPerecedero`, `Proveedor`, `Almacen` |
| Errores | `ProductoNoEncontradoError`, `ExistenciasInsuficientesError` |
| Crear un producto | `Producto(nombre, existencias, precio)` |
| Crear un perecedero | `ProductoPerecedero(nombre, existencias, precio, caducidad)` |
| Crear un proveedor | `Proveedor(empresa, telefono)` |
| Métodos del producto | `vender(cantidad)`, `mostrar()`, `surtido_por(proveedor)` |
| Atributo del producto | `proveedor` (el objeto `Proveedor` que lo surte) |
| Método del proveedor | `contacto()` |
| Métodos del almacén | `agregar_producto(nombre, existencias, precio)`, `agregar_perecedero(nombre, existencias, precio, caducidad)`, `listar_productos()`, `vender(indice, cantidad)`, `valor_total()` |

---

## Cómo se construye: en dos etapas

**Etapa 1 · Todo en un archivo.** Construye todo en un solo archivo llamado `almacen_un_archivo.py`. Al final del archivo pega la prueba de aceptación de abajo, **sin las tres líneas de `import`**, y haz que su salida coincida. Cuando coincida, guarda la foto:

```
python3 almacen_un_archivo.py > antes.txt
```

**Etapa 2 · Cuatro archivos.** Reparte el programa en los cuatro archivos del punto 6. En `main.py` va la prueba de aceptación **completa, con sus `import`**. Después:

```
python3 main.py > despues.txt
diff antes.txt despues.txt
```

El `diff` no debe imprimir nada.

---

## La prueba de aceptación

Este es el **único código que se te da**, y no se modifica. Es el contrato: si tus clases lo cumplen, tu almacén funciona.

```python
from almacen import Almacen
from excepciones import ExistenciasInsuficientesError, ProductoNoEncontradoError
from modelos import Producto, Proveedor

almacen = Almacen()
almacen.agregar_producto("Cuaderno profesional", 40, 38.5)
almacen.agregar_perecedero("Pegamento en barra", 25, 22.0, "31/03/2027")
almacen.agregar_producto("Caja de plumas azules", 12, 64.0)
almacen.vender(0, 5)
almacen.listar_productos()
print(f"Valor del inventario: ${almacen.valor_total():.2f}")

pedidos = [(2, 3), (7, 1), (-1, 2), (1, 30), (1, 25)]
for indice, cantidad in pedidos:
    try:
        almacen.vender(indice, cantidad)
        print(f"Venta registrada: {cantidad} piezas de la posición {indice}")
    except ProductoNoEncontradoError as error:
        print("Aviso:", error)
    except ExistenciasInsuficientesError as error:
        print("Sin existencias:", error)

papeleria_central = Proveedor("Papelería Central del Bajío", "449 915 2040")
cuaderno = Producto("Cuaderno de dibujo", 10, 55.0)
cuaderno.surtido_por(papeleria_central)
print(cuaderno.proveedor.contacto())
print("El almacén cerró sin caerse")
```

Tiene que imprimir **exactamente** esto, línea por línea, sin un solo traceback:

```
Cuaderno profesional - 35 en existencia a $38.50
Pegamento en barra - 25 en existencia a $22.00 (caduca el 31/03/2027)
Caja de plumas azules - 12 en existencia a $64.00
Valor del inventario: $2665.50
Venta registrada: 3 piezas de la posición 2
Aviso: No existe un producto en la posición 7
Aviso: No existe un producto en la posición -1
Sin existencias: Se pidieron 30 de Pegamento en barra y solo hay 25
Venta registrada: 25 piezas de la posición 1
Papelería Central del Bajío (tel. 449 915 2040)
El almacén cerró sin caerse
```

Si la última línea aparece, tu almacén no se cayó.

---

## Qué se entrega

- Una carpeta `almacen/` con `excepciones.py`, `modelos.py`, `almacen.py`, `main.py`, `almacen_un_archivo.py`, `antes.txt` y `despues.txt`.
- Al menos un commit con un mensaje que describa el cambio. «avance», «listo» o «tarea» no cuentan.
- Un `README.md` con tres respuestas cortas:
  1. ¿Por qué `ProductoPerecedero` hereda de `Producto` y `Proveedor` no?
  2. ¿En qué clase lanzaste cada error, y por qué ahí y no en la otra?
  3. ¿Qué archivo necesitó un `import` que en clase no hizo falta, y por qué?

## Cómo sabes que terminaste

- [ ] La salida de la prueba de aceptación coincide línea por línea.
- [ ] No hay ningún `if` en el método que lista.
- [ ] El formato de la línea del producto está escrito en un solo lugar.
- [ ] `cuaderno.proveedor.contacto()` corre: guardaste el objeto, no un texto.
- [ ] La posición `-1` da aviso y no vende nada.
- [ ] Vender las 25 piezas que hay sí se registra.
- [ ] `diff antes.txt despues.txt` no imprime nada.
- [ ] El README responde las tres preguntas.

## Si te atoras

No te voy a dar código, pero sí por dónde mirar:

- **La hija truena al crearse:** cuenta cuántos datos pide el constructor del padre y cuántos le estás mandando.
- **El `mostrar()` de la hija se llama a sí mismo sin fin:** hay una palabra que llama a la versión del padre, y no es `self`.
- **La posición −1 vende algo en vez de avisar:** revisa qué números deja pasar tu validación.
- **Un error propio no lo atrapa ningún `except`:** compara el nombre del error que sale en el traceback con los que escucha tu `try`.
- **En la Etapa 2 sale un `NameError`:** cada archivo pide sus propios nombres; que otro archivo ya los haya importado no te sirve.
- **El `diff` marca líneas repetidas:** algo del programa se quedó pegado en un archivo que se importa.

## Si quieres ir más allá

1. Agrega un tercer tipo de producto, por ejemplo uno que se vende por paquete, y comprueba que el listado lo muestra bien sin tocar el método que lista.
2. Haz que el almacén te diga qué productos surte un proveedor dado.
3. Agrupa `excepciones.py`, `modelos.py` y `almacen.py` en una carpeta `papeleria/` con su `__init__.py`, y vuelve a correr el `diff`.