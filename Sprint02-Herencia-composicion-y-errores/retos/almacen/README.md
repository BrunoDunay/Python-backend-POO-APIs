# El almacén de la papelería

## 1. ¿Por qué `ProductoPerecedero` hereda de `Producto` y `Proveedor` no?

Porque la relación es distinta. Un producto perecedero **es un** producto: tiene nombre,
existencias y precio, se vende igual y se muestra casi igual. Lo único que añade es la
fecha de caducidad, así que hereda todo lo demás y solo reescribe `mostrar()` llamando a
`super().mostrar()`.

Un proveedor, en cambio, no es un producto: no tiene existencias ni precio ni se vende.
La relación ahí es de composición: el producto **tiene un** proveedor adentro, guardado
como objeto en el atributo `proveedor`. Por eso `cuaderno.proveedor.contacto()` funciona.

## 2. ¿En qué clase lanzaste cada error, y por qué ahí y no en la otra?

- `ProductoNoEncontradoError` se lanza en **`Almacen`** (en el método privado `_buscar`),
  porque el almacén es el único que conoce la colección y por lo tanto el único que sabe
  cuántas posiciones válidas hay. Un `Producto` no tiene idea de en qué índice está ni de
  cuántos productos existen, así que no podría decidirlo.
- `ExistenciasInsuficientesError` se lanza en **`Producto.vender()`**, porque las
  existencias son un dato del producto. El producto es el que sabe cuántas piezas tiene y
  si alcanzan. Además así la validación vive junto al dato que protege: no se puede
  descontar de más ni llamando a `vender()` directamente, sin pasar por el almacén.

En los dos casos la regla es la misma: el error lo lanza quien tiene el dato para decidir.
`Almacen.vender()` solo encadena las dos operaciones y deja que cada error suba.

## 3. ¿Qué archivo necesitó un `import` que en clase no hizo falta, y por qué?

`modelos.py`, con `from excepciones import ExistenciasInsuficientesError`.

En la Etapa 1 todo vivía en `almacen_un_archivo.py`, así que la clase de la excepción ya
estaba definida en el mismo archivo y `Producto.vender()` podía usar el nombre sin más. Al
separar en cuatro archivos, cada módulo solo ve los nombres que él mismo importa: que
`almacen.py` o `main.py` ya hayan importado la excepción no le sirve a `modelos.py`. Sin
ese `import`, `vender()` truena con `NameError` en el momento de lanzar el error.
