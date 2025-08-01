EN ESTE ARCHIVO SE PIENSA Y/O PROYECTAN LAS IDEAS PARA LA LÓGICA DETRÁS DE LOS ARCHIVOS (_CONTROLLERS) DE app_infraplux\admin_app

# # # # # # stock_controller.py ----------------------------------------------------------------------------------

(-) CRUD COMPLETO -> funciones Create, Read (no necesita, pero aplica para el buscador), Update (modificador), Delete (elimina)
    -- [Create] -> [add_product](añade productos a la tabla---> ¿Cómo?)
                [QButton-añadir_producto] -> presenta una ventana con un formulario a completar con los campos. Una vez rellenado, clickea guardar y:
                                            if [producto] in [tabla_stock] == False:
                                                agrega producto a la tabla y su estado pasa a ser True.
                                            else:
                                                print ["Producto ya existente."]
                ¿A qué me refiero con estado pasa a ser True?
                            -> si el producto no está en la tabla o no existe -> estado == False
                            -> si el producto está en la tabla y existe -> estado = True

    -- [Read] -> lectura o búsqueda de productos para su revisión. ¿Cómo?:
                [buscador] -> 
    # en pausa hasta confirmar 


# # # # # # finanzas_controller.py ----------------------------------------------------------------------------------

(-) administrador de finanzas y control de gastos
    2 tablas -> egresos & ingresos
    -- [Egresos] -> todo el dinero que se gaste irá sobre esta tabla
                    sueldos, servicios, pedidos de insumos, aduanas, envíos, etc.
                    [QButton_añadir_egreso] -> abre formulario para ingresar datos del dinero egresado:
                                                cantidad -> monto (en pesos o en usd, depende)
                                                tipo -> sueldo, servicios, pedidos de insumos, aduanas, envíos, otro (especificar).
                                                fecha -> cuándo se realizó el egreso.
                Se hace una sumatoria total del gasto que aparecerá en color rojo con un menos. Ej: -$60.000.000,00
                Puede estar linkeado con otras tablas relacionadas a las finanzas (tabla de pedidos entrantes/ventas concretadas)


    -- [Ingreso] -> todo el dinero que ingrese irá sobre esta tabla
                    ventas, instalaciones, mantenimiento, inversiones (propias o de otros), etc.
                    [QButton_añadir_ingreso] -> abre formulario para ingresar datos del dinero:
                                                cantidad -> monto (en pesos o en usd, depende)
                                                tipo -> inversión, venta, instalación, mantenimiento, otro (especificar).
                                                fecha -> cuándo ingresó.
                Se hace una sumatoria total del ingreso que aparecerá en color verde con un más. Ej: +$80.000.000,00
    
    Se hace una operación para mostrar el "saldo disponible" para poder ir gastanto