# conexión con la base de datos SQLITE3

import sqlite3
import os

DB_PATH = os.path.join("database", "DB_tester.db")

def conectar():
    try:
        conn = sqlite3.connect(DB_PATH)
        return conn
    except Exception as e:
        print("❌ Error al conectar con la base de datos, inténtelo de nuevo o consulte el error:", e)
        return None
    
