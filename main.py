# ============================
# Clase Cliente
# ============================

class Cliente:
    def __init__(self, id_cliente, nombre, telefono, email, direccion):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.telefono = telefono
        self.email = email
        self.direccion = direccion

    def mostrar_cliente(self):
        print("Cliente:", self.nombre)
        print("Teléfono:", self.telefono)
        print("Email:", self.email)
        print("Dirección:", self.direccion)


# ============================
# Clase Piñata
# ============================

class Pinata:
    def __init__(self, id_pinata, nombre, precio, stock):
        self.id_pinata = id_pinata
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def mostrar_pinata(self):
        print("Piñata:", self.nombre)
        print("Precio:", self.precio)
        print("Stock disponible:", self.stock)


# ============================
# Clase DetallePedido
# ============================

class DetallePedido:
    def __init__(self, pinata, cantidad):
        self.pinata = pinata
        self.cantidad = cantidad
        self.subtotal = pinata.precio * cantidad

    def mostrar_detalle(self):
        print("Producto:", self.pinata.nombre)
        print("Cantidad:", self.cantidad)
        print("Subtotal:", self.subtotal)


# ============================
# Clase Pedido
# ============================

class Pedido:
    def __init__(self, id_pedido, cliente, fecha_pedido, fecha_entrega):
        self.id_pedido = id_pedido
        self.cliente = cliente
        self.fecha_pedido = fecha_pedido
        self.fecha_entrega = fecha_entrega
        self.detalles = []
        self.total = 0

    def agregar_detalle(self, detalle):
        self.detalles.append(detalle)
        self.total += detalle.subtotal

    def mostrar_pedido(self):
        print("\n===== PEDIDO =====")
        print("Cliente:", self.cliente.nombre)
        print("Fecha Pedido:", self.fecha_pedido)
        print("Fecha Entrega:", self.fecha_entrega)
        print("\nDetalles:")
        
        for detalle in self.detalles:
            detalle.mostrar_detalle()

        print("Total del pedido:", self.total)
        
        # ============================
# PROGRAMA PRINCIPAL=========================

# Crear cliente
cliente1 = Cliente(1, "Maria Lopez", "8112345678", "maria@email.com", "San Nicolas")

# Crear piñatas
pinata1 = Pinata(1, "Piñata Unicornio", 350, 10)
pinata2 = Pinata(2, "Piñata Spiderman", 400, 5)

# Crear pedido
pedido1 = Pedido(1, cliente1, "20/02/2026", "25/02/2026")

# Crear detalles
detalle1 = DetallePedido(pinata1, 2)
detalle2 = DetallePedido(pinata2, 1)

# Agregar detalles al pedido
pedido1.agregar_detalle(detalle1)
pedido1.agregar_detalle(detalle2)

# Mostrar pedido
pedido1.mostrar_pedido()
