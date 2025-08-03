EN ESTE ARCHIVO SE PIENSA Y/O PROYECTAN LAS IDEAS PARA LA LÓGICA DETRÁS DE LOS ARCHIVOS (routes) DE app_infraplux\Intranet\routes

auth.py ✅ 
pedidos.py ✅ 
insumos.py ✅
historial.py ❔(a confirmar agregado)
stock.py ❔(a confirmar agregado)


# # # # # # auth.py ----------------------------------------------------------------------------------
(-) linkeado con *usuarios_controller.py\controllers\admin_app*
(-) inicio de sesión, autenticación
(-) ¿Cómo puede acceder un usuario a la Intranet?
    [usuario] == email 
    [contraseña] == DNI
(-) if estado_usuario == True:
        access_intranet == True
    else:
        access_intranet == False
        print("Acceso denegado, consultar con administrador.")

(-) casos de acceso denegado:
    # mala introducción de datos:
        if [usuario] and [contraseña] != [email] or [dni]:
            access_intranet == False
        else [usuario] and [contraseña] == [email] and [dni]:
            access_intranet == True
    # no está en la tabla de usuarios:
        if [email] and [dni] not in tabla_usuarios:
            access_intranet == False
        else: 
           if [email] and [dni] in tabla_usuarios:
                access_intranet == True



# # # # # # pedidos.py ----------------------------------------------------------------------------------
(-) linkeado con *pedidos_controller.py\ontrollers\admin_app* 
(-) una vez accede el usuario a la intranet, puede ver la tabla con sus pedidos 
(-) interacciones:
            [QButton_ingresarPedido] -> abre una ventana con un formulario para rellenar los campos requeridos.
                                     -> es obligatorio rellenar (casi) todos los campos 
                                     -> con el botón [Ingresar nuevo pedido] se añade a la tabla "pedidos_intranet" y "pedidos_admin".
                                     -> una vez añadido, el estado del pedido pasa a ser True.

# # # # # # insumos.py ----------------------------------------------------------------------------------
(-) linkeado con *insumos_controller.py\controllers\admin_app*
(-) solo visualización de la tabla de solicitud de insumos 
(-) solo el administrador puede modificar dicha tabla