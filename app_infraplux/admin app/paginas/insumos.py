from PyQt5.QtSql import QSqlTableModel, QSqlDatabase
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QHeaderView, QMessageBox, QInputDialog

class InsumosPagina:
    def __init__(self, ui):
        self.ui = ui
        self.vista = self.ui.tabla_insumos  # nombre del QTableView en tu .ui

        # Verificar que la conexión está abierta
        db = QSqlDatabase.database()
        if not db.isOpen():
            QMessageBox.critical(self.ui, "DB", f"La conexión no está abierta: {db.lastError().text()}")
            return

        # Modelo ligado a la tabla existente
        self.modelo = QSqlTableModel()
        self.modelo.setTable("Insumos")
        self.modelo.setEditStrategy(QSqlTableModel.OnFieldChange)
        self.modelo.select()
        

        # Debug: número de filas cargadas
        print("Filas en Insumos cargadas:", self.modelo.rowCount())
        if self.modelo.lastError().isValid():
            QMessageBox.warning(self.ui, "Stock", f"Error del modelo: {self.modelo.lastError().text()}")

        # Etiquetas legibles
        self.modelo.setHeaderData(0, Qt.Horizontal, "Proveedor")
        self.modelo.setHeaderData(1, Qt.Horizontal, "Producto")
        self.modelo.setHeaderData(2, Qt.Horizontal, "Cantidad")
        self.modelo.setHeaderData(3, Qt.Horizontal, "Contacto")
        self.modelo.setHeaderData(4, Qt.Horizontal, "Fecha Realizado")
        self.modelo.setHeaderData(5, Qt.Horizontal, "Llegada Estimada")
        self.modelo.setHeaderData(6, Qt.Horizontal, "Monto")

        # Asignar al view
        self.vista.setModel(self.modelo)

        # Ajustes visuales
        header = self.vista.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        self.vista.verticalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        self.vista.setAlternatingRowColors(True)
        self.vista.setWordWrap(True)
        self.vista.setSortingEnabled(True)

    def agregar_insumo(self):
    # Pedir datos al admin
        proveedor, ok1 = QInputDialog.getText(self.ui, "Proveedor", "Nombre del proveedor:")
        if not ok1 or not proveedor.strip():
            return

        producto, ok2 = QInputDialog.getText(self.ui, "Producto", "Nombre del producto:")
        if not ok2 or not producto.strip():
            return
        
        cantidad, ok3 = QInputDialog.getInt(self.ui, "Cantidad", "Cantidad:", min=0)
        if not ok3:
            return
    
        
        contacto, ok4 = QInputDialog.getText(self.ui, "Contacto", "Contacto:")
        if not ok4 or not contacto.strip():
            return
        
        fecha_realizado, ok5 = QInputDialog.getText(self.ui, "Fecha Realizado", "Fecha Realizado (YYY-MM-DD):")
        if not ok5 or not fecha_realizado.strip():
            return       
        
        llegada_estimada, ok6 = QInputDialog.getText(self.ui, "Llegada Estimada", "Llegada estimada(YYY-MM-DD):")
        if not ok6 or not llegada_estimada.strip():
            return
        
        monto, ok7 = QInputDialog.getDouble(self.ui, "Monto", "Monto:", decimals = 3)
        if not ok7:
            return
        
        # Insertar fila nueva
        fila = self.modelo.rowCount()
        self.modelo.insertRow(fila)
        
        self.modelo.setData(self.modelo.index(fila, 0), proveedor)
        self.modelo.setData(self.modelo.index(fila, 1), producto)
        self.modelo.setData(self.modelo.index(fila, 2), cantidad)
        self.modelo.setData(self.modelo.index(fila, 3), contacto)
        self.modelo.setData(self.modelo.index(fila, 4), fecha_realizado)
        self.modelo.setData(self.modelo.index(fila, 5), llegada_estimada)
        self.modelo.setData(self.modelo.index(fila, 6), monto)

        if not self.modelo.submitAll():
            QMessageBox.warning(self.ui, "Error", f"No se pudo agregar: {self.modelo.lastError().text()}")
        self.modelo.select()


    def eliminar_insumo(self):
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
        # Búsqueda parcial en varias columnas
            filtro = (
            f"producto LIKE '%{texto_escapado}%' OR "
            f"llegada_estimada LIKE '%{texto_escapado}%' OR "
            f"fecha_realizado LIKE '%{texto_escapado}%' OR "
            f"proveedor LIKE '%{texto_escapado}%'"
            )
            self.modelo.setFilter(filtro)
        self.modelo.select()
