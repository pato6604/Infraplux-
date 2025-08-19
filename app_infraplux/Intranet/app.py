'''
ARRANCA LA WEB
'''
import sys
import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash, session
from app_infraplux.admin_app.controllers.usuarios_controller import verificar_usuario

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'app_infraplux')))

app = Flask(__name__)
app.secret_key = "clave_secreta" # sesiones y mensajes flash

@app.route('/')
def inicio(): # NO TOCAR, NO BORRAR
    return render_template('login.html')

@app.route('/login', methods =['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        dni = request.form['dni']

        usuario = verificar_usuario(email, dni)

        if usuario:
            session['usuario'] = {
                'nombre': usuario['nombre'],
                'apellido': usuario['apellido'],
                'email': usuario['email']
            }
            print("Usuario autenticado: ", usuario)

            return redirect(url_for('pagina_principal'))
        else:
            flash("Credenciales incorrectas o usuario no registrado")
        
    return render_template('login.html')


@app.route('/Intranet') # incia la pagina principal solo si se inicia la sesión
def pagina_principal():
    if 'usuario' in session:
        print("Ingresando con: ", session.get('usuario'))
        return render_template("index.html", usuario=session['usuario'])
    else:
        print("]No hay sesion, redirigiendo...")
        return redirect(url_for('login'))


def verificar_usuario(email, dni):
    conn = sqlite3.connect('app_infraplux/database/tester.db')
    cursor = conn.cursor()

    cursor.execute("SELECT nombre, apellido, email FROM usuarios WHERE email = ? AND dni = ?", (email, dni))
    resultado = cursor.fetchone()

    conn.close()

    if resultado:
        nombre, apellido, email = resultado
        return {
            'nombre': nombre,
            'apellido': apellido,
            'email': email
        }
    else:
        return None


@app.route('/logout') # cierre de sesión
def logout(): 
    session.pop('usuario', None)
    flash("Sesión cerrada con éxito.")
    return redirect(url_for('login'))
# --------------------------------------------------------------

#------------------------------PEDIDOS ---------------------------------------------------------#

def obtener_pedidos():
    conn = sqlite3.connect('app_infraplux/database/tester.db')
    conn.row_factory = sqlite3.Row # accede como diccionario
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Pedidos")
    pedidos = cursor.fetchall()
    conn.close()
    return pedidos

@app.route('/pedidos') # carga pantalla pedidos
def pedidos():
    busqueda = request.args.get('busqueda', '').strip()
    conn = sqlite3.connect('app_infraplux/database/tester.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    if busqueda:
        cursor.execute(
            """
            SELECT * FROM Pedidos
            WHERE Cliente LIKE ? OR Estado LIKE ? OR Encargado_envio LIKE ?
            """, (f'%{busqueda}%',f'%{busqueda}%', f'%{busqueda}%')
            )
    else:
        cursor.execute("SELECT * FROM Pedidos")

    
    conn.close()
    datos = obtener_pedidos()
    return render_template('pedidos.html', datos = datos)

@app.route('/crear_pedido', methods = ['POST'])
def crear_pedido():
    realizado = request.form.get('realizado')
    fecha = request.form['fecha']
    tipo = request.form['tipo']
    cliente = request.form['cliente']
    monto = request.form['monto']
    metodo_pago = request.form['metodo_pago']
    detalle = request.form['detalle']
    encargado_envio = request.form.get('encargado_envio')
    estado = request.form['estado']

    with sqlite3.connect('app_infraplux/database/tester.db') as conn:
        conn = sqlite3.connect('app_infraplux/database/tester.db')
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO pedidos (realizado, fecha, tipo, cliente, monto, metodo_pago, detalle, encargado_envio, estado) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, (realizado, fecha, tipo, cliente, monto, metodo_pago, detalle, encargado_envio, estado))

        
        cursor.execute("""
            INSERT INTO ingresos (monto, detalle, tipo, fecha)
            VALUES (?, ?, ?, ?)
                """, (monto, detalle, tipo, fecha))


    conn.commit()
    conn.close()

    return redirect(url_for('mostrar_pedidos'))

@app.route('/pedidos')
def mostrar_pedidos():
    conn = sqlite3.connect('app_infraplux/database/tester.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM pedidos')
    pedidos = cursor.fetchall()
    conn.close()

    return render_template('pedidos.html', pedidos=pedidos)

# --------------------------------------------------------------
#------------------------------INSUMOS ---------------------------------------------------------#

def obtener_insumos():
    conn = sqlite3.connect('app_infraplux/database/tester.db')
    conn.row_factory = sqlite3.Row  # permite acceder a las columnas como diccionario
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Insumos")
    insumos = cursor.fetchall()
    conn.close()
    return insumos

# Ruta principal para visualizar insumos (con o sin búsqueda)
@app.route('/insumos')
def insumos():
    busqueda = request.args.get('busqueda', '').strip()
    conn = sqlite3.connect('app_infraplux/database/tester.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    if busqueda:
        cursor.execute(
            """
            SELECT * FROM Insumos
            WHERE proveedor LIKE ? OR producto LIKE ? OR contacto LIKE ?
            """, (f'%{busqueda}%', f'%{busqueda}%', f'%{busqueda}%')
        )
        insumos = cursor.fetchall()
        conn.close()
    else:
        conn.close()
        insumos = obtener_insumos()

    return render_template('insumos.html', insumos=insumos)



# --------------------------------------------------------------

@app.route('/invenario') #pantalla inventario
def inventario():
    return render_template('inventario.html')


# --------------------------------------------------------------

@app.route('/calculadora') #pantalla calcuadora de presupuesto
def calcuadora():
    return render_template('calculadora.html')














if __name__ == '__main__':
    app.run(debug=True, port=5000)
                    