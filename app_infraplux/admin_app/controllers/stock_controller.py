'''
*) CAMPOS 
    -) ID = Primary Key/NotNull/AutoIncrement/1000 - identificador de producto para barra de búsqueda
    -) PRODUCTO = TEXT - nombre del  producto - ej: "Balde Pintura Blanca 50L"
    -) CANTIDAD = NUMERIC/NotNull/0 - cant. disponible  
    -) MARCA = TEXT - (marca xd)
    -) TIPO = TEXT - categoría (pintura, barniz, cobertura, maquinaria, etc.)
    -) PRECIO = NotNull/NotNull/
    -) OTRO = ... 
    conectar con tabla 
'''
from data_base_controller import conectar

# -----CRUD

def add_product (self): #create
    pass

def read_product (self): #read
    pass

def update_product (self): #update
    pass

def delete_product (self): #delete
    pass

#------extra

def search_product (self):
    pass

