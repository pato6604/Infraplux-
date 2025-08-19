from PyQt5.QtSql import QSqlTableModel, QSqlDatabase
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QHeaderView, QMessageBox, QInputDialog

class StockPagina:
    def __init__(self, ui):
        self.ui = ui
        self.vista = self.ui.tabla_stock  # nombre del QTableView en tu .ui

        # Verificar que la conexión está abierta
        db = QSqlDatabase.database()
        if not db.isOpen():
            QMessageBox.critical(self.ui, "DB", f"La conexión no está abierta: {db.lastError().text()}")
            return

        # Modelo ligado a la tabla existente
        self.modelo = QSqlTableModel()
        self.modelo.setTable("Inventario")
        self.modelo.setEditStrategy(QSqlTableModel.OnFieldChange)
        self.modelo.select()
        

        # Debug: número de filas cargadas
        print("Filas en stock cargadas:", self.modelo.rowCount())
        if self.modelo.lastError().isValid():
            QMessageBox.warning(self.ui, "Stock", f"Error del modelo: {self.modelo.lastError().text()}")

        # Etiquetas legibles
        self.modelo.setHeaderData(0, Qt.Horizontal, "ID_prod")
        self.modelo.setHeaderData(1, Qt.Horizontal, "nombre")
        self.modelo.setHeaderData(2, Qt.Horizontal, "stock_cant")
        self.modelo.setHeaderData(3, Qt.Horizontal, "precio")

        # Asignar al view
        self.vista.setModel(self.modelo)

        # Ajustes visuales
        header = self.vista.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        self.vista.verticalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        self.vista.setAlternatingRowColors(True)
        self.vista.setWordWrap(True)
        self.vista.setSortingEnabled(True)

    def agregar_stock(self):
    # Pedir datos al admin
        producto, ok1 = QInputDialog.getText(self.ui, "Producto", "Nombre del producto:")
        if not ok1 or not producto.strip():
            return

        cantidad, ok2 = QInputDialog.getInt(self.ui, "Cantidad", "Cantidad:", min=0)
        if not ok2:
            return
        
        precio, ok3 = QInputDialog.getText(self.ui, "Precio", "Precio (ej: 150.00):")
        if not ok3 or not precio.strip():
            return

        # Insertar fila nueva
        fila = self.modelo.rowCount()
        self.modelo.insertRow(fila)
        
        self.modelo.setData(self.modelo.index(fila, 1), producto)
        self.modelo.setData(self.modelo.index(fila, 2), cantidad)
        self.modelo.setData(self.modelo.index(fila, 3), precio)

        if not self.modelo.submitAll():
            QMessageBox.warning(self.ui, "Error", f"No se pudo agregar: {self.modelo.lastError().text()}")
        self.modelo.select()


    def eliminar_stock(self):
        idx = self.vista.currentIndex().row()
        if idx < 0:
          return  # nada seleccionado

    # Confirmación
        resp = QMessageBox.question(
        self.ui,
        "Eliminar",
        "¿Querés eliminar el producto seleccionado?",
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
            # Búsqueda parcial en producto (case-insensitive en SQLite con COLLATE NOCASE)
            filtro = f"nombre LIKE '%{texto_escapado}%' COLLATE NOCASE"
            self.modelo.setFilter(filtro)
        self.modelo.select()