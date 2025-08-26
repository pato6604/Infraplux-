import random, string, sqlite3

def generar_codigo_envio():
    return "PED-" + ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))

def crear_pedido(realizado, tipo, cliente, metodo_pago, detalle, encargado_envio, estado = "Procesando"):
    conn = sqlite3.connect("database/tester.db")
    cursor = conn.cursor

    codigo = generar_codigo_envio()

    cursor.execute("""
    INSERT INTO Pedidos
        realizado, fecha, tipo, cliente, monto, metodo_pago, detalle, encargado_envio, estado, codigo_envio)
        VALUES (?, date('now'), ?, ?, ?, ?, ?, ?, ?, ?)
        """, (realizado, tipo, cliente, metodo_pago, detalle, encargado_envio, estado, codigo))
    
    conn.commit()
    conn.close()

    return codigo