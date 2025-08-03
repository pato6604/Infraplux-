'''
ARRANCA LA WEB
'''
import sys
import os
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

        resultado = verificar_usuario(email, dni)
        
        if resultado == "acceso_permitido":
            session['usuario'] = email
            return redirect(url_for('index'))
        elif resultado == "acceso_denegado":
            flash("Acceso denegado. Consultar con el administrador.")
        else:
            flash("Credenciales incorrectas o usuario no registrado")
    return render_template('login.html')

@app.route('/Intranet') # incia la pagina principal solo si se inicia la sesión
def pagina_principal():
    if 'usuario' in session:
        return render_template("index.html", usuario=session['usuario'])
    else:
        return redirect(url_for('login'))

@app.route('/index')
def index():
    return render_template('index.html')


@app.route('/logout') # cierre de sesión
def logout(): 
    session.pop('usuario', None)
    flash("Sesión cerrada con éxito.")
    return redirect(url_for('login'))



if __name__ == '__main__':
    app.run(debug=True, port=5000)
                    