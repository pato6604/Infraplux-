from PyQt5.QtSql import QSqlTableModel, QSqlDatabase
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QHeaderView, QMessageBox, QInputDialog



class finanzasPagina:
    def __init__(self,ui):
        self.ui = ui
        self.vista_ingresos = self.ui.tabla_Ingresos 
        self.vista_egresos = self.ui.tabla_egresos
        
        
        db = QSqlDatabase.database()
        if not db.isOpen():
            QMessageBox.critical(self.ui, "DB", f"La conexión no está abierta: {db.lastError().text()}")
            return
    # MODELADO QSQLTABLEMODEL PARA TABLA INGRESOS
        self.modelo_ingresos = QSqlTableModel()
        self.modelo_ingresos.setTable("Ingresos")
        self.modelo_ingresos.setEditStrategy(QSqlTableModel.OnFieldChange)
        if not self.modelo_ingresos.select():
            QMessageBox.warning(self.ui, "Modelo Ingresos", f"Error al cargar: {self.modelo_ingresos.lastError().text()}")
        
        
    # MODELADO QSQLTABLEMODEL PARA TABLA EGRESOS
        self.modelo_egresos = QSqlTableModel()
        self.modelo_egresos.setTable("Egresos")
        self.modelo_egresos.setEditStrategy(QSqlTableModel.OnFieldChange)
        if not self.modelo_egresos.select():
            QMessageBox.warning(self.ui, "Modelo Egresos", f"Error al cargar: {self.modelo_egresos.lastError().text()}")
        
    
    # MOSTRAR TABLA INGRESOS 
    
        self.modelo_ingresos.setHeaderData(0, Qt.Horizontal, "Monto")
        self.modelo_ingresos.setHeaderData(1, Qt.Horizontal, "Tipo")
        self.modelo_ingresos.setHeaderData(2, Qt.Horizontal, "Detalle")
        self.modelo_ingresos.setHeaderData(3, Qt.Horizontal, "Fecha")
    
    # MOSTRAR TABLA EGRESOS
        
        self.modelo_egresos.setHeaderData(0, Qt.Horizontal, "Monto")
        self.modelo_egresos.setHeaderData(1, Qt.Horizontal, "Tipo")
        self.modelo_egresos.setHeaderData(2, Qt.Horizontal, "Detalle")
        self.modelo_egresos.setHeaderData(3, Qt.Horizontal, "Fecha")
    
    # ASIGNAMOS A CADA MODELO SU TABLA RESPECTIVA
    
        self.vista_ingresos.setModel(self.modelo_ingresos)
        self.vista_egresos.setModel(self.modelo_egresos)
    
    # AJUSTES VISUALES PARA LAS TABLAS
        # Ingresos
        
        header_ingresos = self.vista_ingresos.horizontalHeader()
        header_ingresos.setSectionResizeMode(QHeaderView.Stretch)
        self.vista_ingresos.verticalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        self.vista_ingresos.setAlternatingRowColors(True)
        self.vista_ingresos.setWordWrap(True)
        self.vista_ingresos.setSortingEnabled(True)
        
        # Egresos 
        
        header_egresos = self.vista_egresos.horizontalHeader()
        header_egresos.setSectionResizeMode(QHeaderView.Stretch)
        self.vista_egresos.verticalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        self.vista_egresos.setAlternatingRowColors(True)
        self.vista_egresos.setWordWrap(True)
        self.vista_egresos.setSortingEnabled(True)
        
        
        #print("Tablas disponibles:", db.tables("stock"))
    
    def agregar_ingresos(self):
    # Pedir datos al admin
        monto_ingreso, ok1 = QInputDialog.getText(self.ui, "Monto", "Monto:")
        if not ok1 or not monto_ingreso.strip():
            return

        tipo_ingreso, ok2 = QInputDialog.getText(self.ui, "Tipo", "Tipo:")
        if not ok2 or not tipo_ingreso.strip():
            return

        detalle_ingreso, ok3 = QInputDialog.getText(self.ui, "Detalle", "Detalle:")
        if not ok3 or not detalle_ingreso.strip():
             return
         
        fecha_ingreso, ok4 = QInputDialog.getText(self.ui, "Fecha", "Fecha (YYYY-MM-DD):")
        if not ok4 or not fecha_ingreso.strip():
            return

        # Insertar fila nueva
        fila = self.modelo_ingresos.rowCount()
        self.modelo_ingresos.insertRow(fila)
        
        self.modelo_ingresos.setData(self.modelo_ingresos.index(fila, 0), monto_ingreso)
        self.modelo_ingresos.setData(self.modelo_ingresos.index(fila, 1), tipo_ingreso)
        self.modelo_ingresos.setData(self.modelo_ingresos.index(fila, 2), detalle_ingreso)
        self.modelo_ingresos.setData(self.modelo_ingresos.index(fila, 3), fecha_ingreso)

        
        if not self.modelo_ingresos.submitAll():
            QMessageBox.warning(self.ui, "Error", f"No se pudo agregar: {self.modelo_ingresos.lastError().text()}")
        self.modelo_ingresos.select()
        
        
    def agregar_egresos(self):
    # Pedir datos al admin
        monto_egreso, ok1 = QInputDialog.getText(self.ui, "Monto", "Monto:")
        if not ok1 or not monto_egreso.strip():
            return

        tipo_egreso, ok2 = QInputDialog.getText(self.ui, "Tipo", "Tipo:")
        if not ok2 or not tipo_egreso.strip():
            return

        detalle_egreso, ok3 = QInputDialog.getText(self.ui, "Detalle", "Detalle:")
        if not ok3 or not detalle_egreso.strip():
             return

        fecha_egreso, ok4 = QInputDialog.getText(self.ui, "Fecha", "Fecha (YYYY-MM-DD):")
        if not ok4 or not fecha_egreso.strip():
            return
        
        
        # Insertar fila nueva
        fila = self.modelo_egresos.rowCount()
        self.modelo_egresos.insertRow(fila)
        
        self.modelo_egresos.setData(self.modelo_egresos.index(fila, 0), monto_egreso)
        self.modelo_egresos.setData(self.modelo_egresos.index(fila, 1), tipo_egreso)
        self.modelo_egresos.setData(self.modelo_egresos.index(fila, 2), detalle_egreso)
        self.modelo_egresos.setData(self.modelo_egresos.index(fila, 3), fecha_egreso)
        
        
        if not self.modelo_egresos.submitAll():
            QMessageBox.warning(self.ui, "Error", f"No se pudo agregar: {self.modelo_egresos.lastError().text()}")
        self.modelo_egresos.select()
        
        
        
        
    def eliminar_entrada(self):
        vista_activa = None
        modelo_activo = None
        
        if self.vista_ingresos.selectionModel().hasSelection():
            vista_activa = self.vista_ingresos
            modelo_activo = self.modelo_ingresos    
        
        elif self.vista_egresos.selectionModel().hasSelection():
            vista_activa = self.vista_egresos
            modelo_activo = self.modelo_egresos
        
        else:
            QMessageBox.warning(self.ui, "Eliminar", "Seleccione una entrada para eliminar")
            return
        
        fila = vista_activa.currentIndex().row()
        if fila >= 0:
            confirmar = QMessageBox.question(self.ui, "Confirmar Eliminacion", "¿Querés eliminar esta entrada?", QMessageBox.Yes | QMessageBox.No)
            if confirmar == QMessageBox.Yes:
                modelo_activo.removeRow(fila)
                if not modelo_activo.submitAll():
                    QMessageBox.warning(self.ui, "Error", f"No se pudo eliminar: {modelo_activo.lastError().text()}")
                
            else:
                QMessageBox.warning(self.ui, "Eliminar", "No hay fila seleccionada.")
                
        modelo_activo.select()

    def buscar_movimientos(self):
        termino = self.ui.lineEdit_barra_buscar_finanzas.text().strip()
        like_termino = f"%{termino}%"

        filtro = (
        f"monto LIKE '{like_termino}' OR "
        f"tipo LIKE '{like_termino}' OR "
        f"detalle LIKE '{like_termino}' OR "
        f"fecha LIKE '{like_termino}'"
        )

        # Aplicar el mismo filtro a ambos modelos
        self.modelo_ingresos.setFilter(filtro)
        self.modelo_egresos.setFilter(filtro)

        self.modelo_ingresos.select()
        self.modelo_egresos.select()
