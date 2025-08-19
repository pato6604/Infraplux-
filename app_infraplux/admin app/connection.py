import os
from PyQt5.QtSql import QSqlDatabase
from PyQt5.QtWidgets import QMessageBox

def conectar_sqlite():
    # Carpeta actual de este archivo (connection.py)
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    # Ruta hacia la base de datos (un nivel arriba -> carpeta database)
    DB_PATH = os.path.join(BASE_DIR, '..', 'database', 'tester.db')
    DB_PATH = os.path.normpath(DB_PATH)
    print("Intentando abrir base de datos en:", DB_PATH)  # <--- para debug

    db = QSqlDatabase.addDatabase("QSQLITE")
    db.setDatabaseName(DB_PATH)
    if not db.open():
        raise RuntimeError(f"Error al abrir SQLite: {db.lastError().text()}")
    return db
