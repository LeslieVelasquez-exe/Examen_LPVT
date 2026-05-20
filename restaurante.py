import conexion_BD #Se importa la conexión
cursor, conexion = conexion_BD.conectar_bd() #Se llaman al cursor y la conexion de la función

while True : #Bucle
    print("-------------------RESTAURANTE-----------LPVT--------------") #Título decorativo
    print("1. Agregar un plato. ") #Se imprime el menú
    print("2. Eliminar un plato. ") #profe ya me aburrí
    print("3. Mostrar menú.") #se imprime menú
    print("4. Salir.") #Opción salir
    print("-------------------------------------------------------") #El de la izquierda metió usb (de la A)
    op = int(input("Ingrese el número de la opción.     "))#se pide la opción al usuario

    if op == 1:                                                              
        print("-------------AGREGAR UN PLATO--------------") #titulo 2
        plato = input("Ingrese el nombre del plato para agregar.    ").strip() #se pide el nombre del plato

        if plato : #si metieron plato
            sql = "INSERT INTO Platos (Nombre) VALUES (%s)" #se insertan los platos que ingrese el usuario
            values = (plato,) #profe tengo hambre

            cursor.execute(sql, values)
            conexion.commit() 

            print(f"EL plato '{plato}' se agregó correctamente al menú.")
        else : #Si está el campo vacío
            print("Debe ingresar el nombre de un plato.")
    #Opción 2
    elif op == 2 :
        print("---------------ELIMINAR PLATO-----------------")
        plato = input("Ingrese el nombre del plato para eliminar.   ").strip()

        sql = "DELETE FROM Platos WHERE Nombre = %s"
        values = (plato,)

        cursor.execute(sql, values)
        conexion.commit()

        if cursor.rowcount > 0 :
            print(f"El plato {plato} se eliminó del menú.")
        else : 
            print(f"El plato {plato} no existe dentro del menú.")
    #Opción 3
    elif op == 3 :
        print("--------------MOSTRAR MENÚ-----------------")

        cursor.execute("SELECT ID, Nombre FROM Platos") #se ejecuta la instrucción sql

        platos = cursor.fetchall()

        if len(platos) == 0 : #si no hay nada
            print("EL menú está vacío. Agregue un plato para mostrar.") #si al llamar con fetchall está vacío
        else : #si sí hay algo
            for plato in platos :
                print(f"{plato[0]}. {plato[1]}\n") #se imprime el menú
    #Opción 4
    elif op == 4 :
        print("---------------SALIR-----------------")#opción salir
        print("Saliendo...") #saliendo

        break #Se rompe el bucle
    else :
        print("OPcioón inválida. Escoja un número del 1 al 4.")  #si ingresan otra cosa
