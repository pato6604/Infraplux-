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



if __name__ == '__main__':
    app.run(debug=True, port=5000)
                    