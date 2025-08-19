from PyQt5.QtSql import QSqlTableModel, QSqlDatabase
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QHeaderView, QMessageBox, QInputDialog

class PedidosPagina:
    def __init__(self, ui):
        self.ui = ui
        self.vista = self.ui.tabla_pedidos  # nombre del QTableView en tu .ui

        # Verificar que la conexión está abierta
        db = QSqlDatabase.database()
        if not db.isOpen():
            QMessageBox.critical(self.ui, "DB", f"La conexión no está abierta: {db.lastError().text()}")
            return

        # Modelo ligado a la tabla existente
        self.modelo = QSqlTableModel()
        self.modelo.setTable("Pedidos")
        self.modelo.setEditStrategy(QSqlTableModel.OnFieldChange)
        self.modelo.select()
        

        # Debug: número de filas cargadas
        print("Filas en Pedidos cargadas:", self.modelo.rowCount())
        if self.modelo.lastError().isValid():
            QMessageBox.warning(self.ui, "Pedidos", f"Error del modelo: {self.modelo.lastError().text()}")

        # Etiquetas legibles
        self.modelo.setHeaderData(0, Qt.Horizontal, "ID")
        self.modelo.setHeaderData(1, Qt.Horizontal, "Realizado")
        self.modelo.setHeaderData(2, Qt.Horizontal, "Fecha")
        self.modelo.setHeaderData(3, Qt.Horizontal, "Tipo")
        self.modelo.setHeaderData(4, Qt.Horizontal, "Cliente")
        self.modelo.setHeaderData(5, Qt.Horizontal, "Monto")
        self.modelo.setHeaderData(6,Qt.Horizontal, "Metodo_pago")
        self.modelo.setHeaderData(7, Qt.Horizontal, "Detalle")
        self.modelo.setHeaderData(8, Qt.Horizontal, "Encargado_envio")
        self.modelo.setHeaderData(9, Qt.Horizontal, "Estado")

        # Asignar al view
        self.vista.setModel(self.modelo)

        # Ajustes visuales
        header = self.vista.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        self.vista.verticalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        self.vista.setAlternatingRowColors(True)
        self.vista.setWordWrap(True)
        self.vista.setSortingEnabled(True)

    def agregar_pedido(self):
    # Pedir datos al admin
        realizado, ok1 = QInputDialog.getText(self.ui, "Realizado por", "Nombre:")
        if not ok1 or not realizado.strip():
            return

        fecha, ok2 = QInputDialog.getInt(self.ui, "Fecha", "Fecha (YYYY-MM-DD):")
        if not ok2 or not fecha.strip():
            return
        
        tipo, ok3 = QInputDialog.getText(self.ui, "Tipo", "Tipo (ej: Venta):")
        if not ok3 or not tipo.strip():
            return

        cliente, ok4 = QInputDialog.getText(self.ui, "Cliente", "Cliente:")
        if not ok4 or not cliente.strip():
            return

        monto, ok5 = QInputDialog.getText(self.ui, "Monto", "Monto:")
        if not ok5 or not monto.strip():
            return
        
        metodo_pago, ok6 = QInputDialog.getText(self.ui, "Metodo de Pago", "Metodo de Pago (ej: Transferencia):")       
        if not ok6 or not metodo_pago.strip():
            return
        
        detalle, ok7 = QInputDialog.getText(self.ui, "Detalle", "Detalle:")
        if not ok7 or not detalle.strip():
            return
        
        encargado_envio, ok8 = QInputDialog.getText(self.ui, "Encargado del Envio", "Encargado del envio (ej:Andreani):")
        if not ok8 or not encargado_envio.strip():
            return
        
        estado_envio, ok9 = QInputDialog.getText(self.ui, "Estado del envio", "Estado del envio:")
        if not ok9 or not estado_envio.strip():
            return
        
        
        
        
        
        # Insertar fila nueva
        fila = self.modelo.rowCount()
        self.modelo.insertRow(fila)
        
        self.modelo.setData(self.modelo.index(fila, 1), realizado)
        self.modelo.setData(self.modelo.index(fila, 2), fecha)
        self.modelo.setData(self.modelo.index(fila, 3), tipo)
        self.modelo.setData(self.modelo.index(fila, 4), cliente)
        self.modelo.setData(self.modelo.index(fila, 5), monto)
        self.modelo.setData(self.modelo.index(fila, 6), metodo_pago)
        self.modelo.setData(self.modelo.index(fila, 7), detalle)
        self.modelo.setData(self.modelo.index(fila, 8), encargado_envio)
        self.modelo.setData(self.modelo.index(fila, 9), estado_envio)
        

        if not self.modelo.submitAll():
            QMessageBox.warning(self.ui, "Error", f"No se pudo agregar: {self.modelo.lastError().text()}")
        self.modelo.select()


    def eliminar_pedido(self):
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
            filtro = f"ID LIKE '%{texto_escapado}%' COLLATE NOCASE"
            self.modelo.setFilter(filtro)
        self.modelo.select()