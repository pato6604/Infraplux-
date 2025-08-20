import sqlite3

def verificar_usuario (email, dni):
    conn = sqlite3.connect("app_infraplux/database/tester.db")
    cursor =conn.cursor()

    query = """
    SELECT user_state FROM Usuarios
    WHERE email = ? AND DNI = ?
    """
    cursor.execute(query, (email, dni))
    resultado = cursor.fetchone()

    conn.close()

    if resultado is None:
        return "no_encontrado"
    elif resultado[0] == 1:
        return "acceso_permitido"
    else:
        return "acceso_denegado"