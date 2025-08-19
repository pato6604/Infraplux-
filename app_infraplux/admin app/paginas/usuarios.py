from PyQt5.QtSql import QSqlTableModel, QSqlDatabase
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QHeaderView, QMessageBox, QInputDialog

class UsuariosPagina:
    def __init__(self, ui):
        self.ui = ui
        self.vista = self.ui.tabla_Usuario  # nombre del QTableView en tu .ui

        # Verificar que la conexión está abierta
        db = QSqlDatabase.database()
        if not db.isOpen():
            QMessageBox.critical(self.ui, "DB", f"La conexión no está abierta: {db.lastError().text()}")
            return

        # Modelo ligado a la tabla existente
        self.modelo = QSqlTableModel()
        self.modelo.setTable("Usuarios")
        self.modelo.setEditStrategy(QSqlTableModel.OnFieldChange)
        self.modelo.select()

        # Debug: número de filas cargadas
        print("Filas en Usuarios cargadas:", self.modelo.rowCount())
        if self.modelo.lastError().isValid():
            QMessageBox.warning(self.ui, "Usuarios", f"Error del modelo: {self.modelo.lastError().text()}")

        # Etiquetas legibles (ajustar según columnas reales de tu tabla Usuarios)
        self.modelo.setHeaderData(0, Qt.Horizontal, "ID_Usuarios")
        self.modelo.setHeaderData(1, Qt.Horizontal, "Nombre")
        self.modelo.setHeaderData(2, Qt.Horizontal, "Apellido")
        self.modelo.setHeaderData(3, Qt.Horizontal, "DNI")
        self.modelo.setHeaderData(4, Qt.Horizontal, "Email")
        self.modelo.setHeaderData(5, Qt.Horizontal, "Sector")
        self.modelo.setHeaderData(6, Qt.Horizontal, "Contraseña")

        # Asignar al view
        self.vista.setModel(self.modelo)

        # Ajustes visuales
        header = self.vista.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        self.vista.verticalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        self.vista.setAlternatingRowColors(True)
        self.vista.setWordWrap(True)
        self.vista.setSortingEnabled(True)

    def agregar_usuario(self):
        # Pedir datos al admin
        nombre, ok1 = QInputDialog.getText(self.ui, "Nombre", "Nombre:")
        if not ok1 or not nombre.strip():
            return

        apellido, ok2 = QInputDialog.getText(self.ui, "Apellido", "Apellido:")
        if not ok2 or not apellido.strip():
            return

        dni, ok3 = QInputDialog.getText(self.ui, "DNI", "DNI:")
        if not ok3 or not dni.strip():
            return

        email, ok4 = QInputDialog.getText(self.ui, "Email", "Correo electrónico:")
        if not ok4 or not email.strip():
            return
        
        sector, ok5 = QInputDialog.getText(self.ui,"Sector", "Sector:")
        if not ok5 or not sector.strip():
            return

        contrasenia, ok6 = QInputDialog.getText(self.ui, "Contraseña", "Contraseña:")
        if not ok6 or not contrasenia.strip():
            return
        
        #user_state, ok7 = 
        #ESTADO USUARIO AGREGAR (0 Ó 1)
        
        
        # Insertar fila nueva
        fila = self.modelo.rowCount()
        self.modelo.insertRow(fila)

        self.modelo.setData(self.modelo.index(fila, 1), nombre)
        self.modelo.setData(self.modelo.index(fila, 2), apellido)
        self.modelo.setData(self.modelo.index(fila, 3), dni)
        self.modelo.setData(self.modelo.index(fila, 4), email)
        self.modelo.setData(self.modelo.index(fila, 5), sector)
        self.modelo.setData(self.modelo.index(fila, 6), contrasenia)
        

        if not self.modelo.submitAll():
            QMessageBox.warning(self.ui, "Error", f"No se pudo agregar: {self.modelo.lastError().text()}")
        self.modelo.select()

    def eliminar_usuario(self):
        idx = self.vista.currentIndex().row()
        if idx < 0:
            return  # nada seleccionado

        # Confirmación
        resp = QMessageBox.question(
            self.ui,
            "Eliminar",
            "¿Querés eliminar el usuario seleccionado?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if resp != QMessageBox.Yes:
            return

        self.modelo.removeRow(idx)
        if not self.modelo.submitAll():
            QMessageBox.warning(self.ui, "Error", f"No se pudo eliminar: {self.modelo.lastError().text()}")
        self.modelo.select()

    def busqueda(self, texto: str):
        texto_escapado = texto.replace("'", "''")
        if texto_escapado.strip() == "":
            self.modelo.setFilter("")  # sin filtro
        else:
            # Búsqueda parcial en varias columnas
            filtro = (
                f"Nombre LIKE '%{texto_escapado}%' COLLATE NOCASE OR "
                f"Sector LIKE '%{texto_escapado}%' COLLATE NOCASE OR "
                f"DNI LIKE '%{texto_escapado}%' COLLATE NOCASE"
            )
            self.modelo.setFilter(filtro)
        self.modelo.select()
