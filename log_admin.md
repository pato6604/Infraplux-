EN ESTE ARCHIVO SE PIENSA Y/O PROYECTAN LAS IDEAS PARA LA LÓGICA DETRÁS DE LOS ARCHIVOS (_CONTROLLERS) DE app_infraplux\admin_app

data_base_controller.py ✅ (no precisa, es un conector)
stock_controller.py ✅
finanzas_controller.py ✅ 
insumos_controller.py ✅
pedidos_controller.py ✅
usuarios_controler.py ✅


# # # # # # stock_controller.py ----------------------------------------------------------------------------------

(-) CRUD COMPLETO -> funciones Create, Read (no necesita, pero aplica para el buscador), Update (modificador), Delete (elimina)
    -- [Create] -> [add_product](añade productos a la tabla---> ¿Cómo?)
                [QButton-añadir_producto] -> presenta una ventana con un formulario a completar con los campos. Una vez rellenado, clickea guardar y:
                                            if [producto] in [tabla_stock] == False:
                                                agrega producto a la tabla y su estado pasa a ser True.
                                            else:
                                                print ["Producto ya existente."]
                *¿A qué me refiero con estado pasa a ser True?*
                            -> si el producto no está en la tabla o no existe -> estado == False
                            -> si el producto está en la tabla y existe -> estado = True

    -- [Read] -> lectura o búsqueda de productos para su revisión. ¿Cómo?:
                [buscador] -> 


    # en pausa hasta confirmar 


# # # # # # finanzas_controller.py ----------------------------------------------------------------------------------
(-) linkeado con *pedidos.py(campo de "monto")\routes\intranet*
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


    -- [Ingreso] -> todo el dinero y ganancias que se genere, irá sobre esta tabla
                    ventas, instalaciones, mantenimiento, inversiones (propias o de otros), etc.
                    [QButton_añadir_ingreso] -> abre formulario para ingresar datos del dinero:
                                                cantidad -> monto (en pesos o en usd, depende)
                                                tipo -> inversión, venta, instalación, mantenimiento, otro (especificar).
                                                fecha -> cuándo ingresó.
                Se hace una sumatoria total del ingreso que aparecerá en color verde con un más. Ej: +$80.000.000,00
    
(-) Se hace una operación para mostrar el "saldo disponible" para poder ir gastando o al menos para llevar un control general del dinero
    total_gasto + ingreso_total (ganancias) = saldo_disponible (ó ganancia)


# # # # # # insumos_controller.py ----------------------------------------------------------------------------------

(-) se registran los pedidos de insumos que se realizan para mayor control y organización. 

[QButton_nuevoInsumo] -> abre una ventana con un formulario para rellenar los campos de la tabla.
                        - Debe registrarse: fecha de realización del pedido, monto, detalle del pedido, dónde debe llegar (destino), fecha en la que debe llegar, estado(pagado, entregado, etc). 
                        - No puede haber pedidos duplicados. 
                        - Puede cambiar el destino, el monto y la fecha de realización, pero si tiene todo igual, no se agrega a la tabla.

                        if [nuevoInsumo] in [tablaInsumos] == False:
                            agrega el insumo a la tabla y el estado pasa a ser True
                        else: 
                            print("Insumo ya solicitado.")
                        
                *misma lógica que stock_controller*

(-) Se puede editar la tabla para modificar algún dato del insumo solicitado para mayor control.
(-) Se recomienda solo editar: estado del pedido y su fecha de llegada. 
(-) Depende del cliente poder gestionar eso. 

# # # # # # pedidos_controller.py ----------------------------------------------------------------------------------

(-) linkeado con *pedidos.py\routes\intranet* 
(-) los pedidos y/o servicios que registren los empleados serán enviados a esta tabla en la aplicación del administrador para que el admin vea los pedidos y ventas entrantes. 
(-) [Estructura]: -> empleado agrega un pedido/servicio a la tabla
                  -> agrega a la tabla de "pedidos_intranet" 
                  -> se agrega a la tabla "pedidos_admin" para ser visualizado y editado por el administrador


# # # # # # usuarios_controller.py ----------------------------------------------------------------------------------

(-) el administrador controla quienes tienen acceso a la intranet
(-) campos: DNI, nombre, apellido, email dado x la empresa, rol (administrador, vendedor, instalador, etc) 
(-) campos ncesarios para acceso: DNI, nombre, apellido, email
(-) if [usuario] tiene los campos necesarios completados:
        estado del usurio == True *#qué quiere decir esto?*
        access_Intranet == True
(-) *#* si el estado del usuario es True, significa que está en la tabla. Si está en la tabla, tendrá acceso a la intranet.
(-) campos_usuario == completados ==> estado_usuario == True ==> accede a la Intranet

(-)if [usuario] tiene los campos necesarios completados:
        estado_usuario == True
        access_Intranet == True
    else:
        estado_usuario == False 
        access_Intranet == False