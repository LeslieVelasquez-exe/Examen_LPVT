def  conectar_bd () :
    import mysql.connector

    conexion = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "123456789",
        database = "restaurante"
    )

    cursor = conexion.cursor()

    return cursor, conexion