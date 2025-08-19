import sys
from pathlib import Path
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox, QStackedWidget
from PyQt5 import uic
from interfaz_ui_v2 import Ui_MainWindow  # si lo usás como clase combinada, adaptá
from connection import conectar_sqlite
from paginas.stock import StockPagina
from paginas.finanzas import finanzasPagina
from paginas.pedidos import PedidosPagina
from paginas.insumos import InsumosPagina
from paginas.usuarios import UsuariosPagina

class VentanaPrincipal(QMainWindow, Ui_MainWindow,QStackedWidget):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle("Infraplux Admin App")

        
        self.setStyleSheet("""
    QWidget {
        font-family: Segoe UI;
        font-size: 12pt;
    }
    QPushButton {
        background-color: #c62828;
        color: white;
        border: none;
        padding: 5px;
        border-radius: 4px;
    }
    QPushButton:hover {
        background-color: #e53935;
    }
""")

        

        
        try:
            conectar_sqlite ()
        except Exception as e:
                QMessageBox.critical(self,"Error DB",str(e))
                sys.exit(1)  # salir si no conecta
            
     #####################      PAGINA STOCK         ######################################################       
        
        self.stock = StockPagina(self)    
        
        if hasattr(self, "btn_eliminar_prd"):
            self.btn_eliminar_prd.clicked.connect(self.stock.eliminar_stock)
       
        if hasattr(self, "btn_agregar_prd"):
            self.btn_agregar_prd.clicked.connect(self.stock.agregar_stock)

        if hasattr (self, "lineEdit_barra_busqueda_stock"):
            self.lineEdit_barra_busqueda_stock.textChanged.connect(self.stock.busqueda)
            
    #####################       PAGINA FINANZAS   ####################################################
    
        self.finanzas = finanzasPagina(self)
        
        if hasattr(self, "btn_ingresar_Dinero"):
            self.btn_ingresar_Dinero.clicked.connect(self.finanzas.agregar_ingresos)
        
        if hasattr(self, "btn_egresar_Dinero"):
            self.btn_egresar_Dinero.clicked.connect(self.finanzas.agregar_egresos)
        
        if hasattr(self, "btn_eliminar_entrada"):
            self.btn_eliminar_entrada.clicked.connect(self.finanzas.eliminar_entrada)
            
        if hasattr(self, "lineEdit_barra_buscar_finanzas"):
            self.lineEdit_barra_buscar_finanzas.textChanged.connect(self.finanzas.buscar_movimientos)
            
    ###################     PAGINA PEDIDOS    ####################################################################################################################################################       
        
        self.pedidos = PedidosPagina(self)
        
        if hasattr (self, "btn_eliminar_pedido_2"):
            self.btn_eliminar_pedido_2.clicked.connect(self.pedidos.eliminar_pedido)
            
        if hasattr (self, "btn_agregar_pedido"):
            self.btn_agregar_pedido.clicked.connect(self.pedidos.agregar_pedido)

        if hasattr (self, "lineEdit_barra_busqueda_pedido"):
            self.lineEdit_barra_busqueda_pedido.textChanged.connect(self.pedidos.busqueda)        
        
    ###############         PAGINA INSUMOS     ##############################################################################################    
        
        self.insumos = InsumosPagina(self)
        
        if hasattr(self, "btn_solicitar_nuevo_insumo"):
            self.btn_solicitar_nuevo_insumo.clicked.connect(self.insumos.agregar_insumo)
        
        if hasattr(self, "btn_eliminar_pedido_insumo"):
            self.btn_eliminar_pedido_insumo.clicked.connect(self.insumos.eliminar_insumo)
            
        if hasattr(self, "lineEdit_barra_buscar_insumos"):
            self.lineEdit_barra_buscar_insumos.textChanged.connect(self.insumos.busqueda)
        
    ###############        PAGINA USUARIOS     #############################################################################################   
        
        self.usuarios = UsuariosPagina(self)
        
        if hasattr(self, "btn_aniadir_usuario"):
            self.btn_aniadir_usuario.clicked.connect(self.usuarios.agregar_usuario)
            
        if hasattr(self, "btn_eliminar_usuario"):
            self.btn_eliminar_usuario.clicked.connect(self.usuarios.eliminar_usuario)
            
        if hasattr(self, "lineEdit_barra_buscar_usuario"):
            self.lineEdit_barra_buscar_usuario.textChanged.connect(self.usuarios.busqueda)
        
        
        
        
        
        self.btn_stock.clicked.connect(lambda:self.stackedWidget.setCurrentWidget(self.page_Stock))
        self.btn_finanzas.clicked.connect(lambda:self.stackedWidget.setCurrentWidget(self.page_finanzas))
        self.btn_pedidos.clicked.connect(lambda:self.stackedWidget.setCurrentWidget(self.page_Pedidos))
        self.btn_insumos.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_Insumos))
        self.btn_usuarios.clicked.connect(lambda:self.stackedWidget.setCurrentWidget(self.page_usuarios))
        self.btn_calendario.clicked.connect(lambda:self.stackedWidget.setCurrentWidget(self.page_calendario))
        
        
            
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec_())
