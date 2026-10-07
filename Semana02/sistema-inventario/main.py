from inventario import Inventario

centro = Inventario("Centro")
centro.agregar_producto("Teclado", 450, 10)
centro.agregar_producto("Mouse", 250, 4)
centro.listar_productos()

centro.vender("Mouse", 3)
centro.vender("Monitor", 1)
print("---")
centro.listar_productos()