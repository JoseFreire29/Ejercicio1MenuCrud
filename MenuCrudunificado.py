import pyodbc

name_server ='JOSEDESKTOP\SQLEXPRESS'
database ='UDEMYTEST1'
username ='pythonconsultor'
password = 'UDLA'
controlador_odbc='SQL Server'

connection_string = f'DRIVER={controlador_odbc};SERVER={name_server};DATABASE={database};Trusted_Connection=yes;'

def conectar():
    return pyodbc.connect(connection_string)

def listar_cursos():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM dbo.Cursos")
    cursos = cursor.fetchall()

    print("\n--- LISTADO DE CURSOS ---")
    for curso in cursos:
        print(curso)

    conexion.close()

def insertar_curso():
    idcurso = int(input("Ingrese ID del curso: "))
    nombre = input("Ingrese nombre del curso: ")
    descripcion = input("Ingrese descripción del curso: ")
    precioxhora = float(input("Ingrese precio por hora: "))

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute(
        "INSERT INTO dbo.Cursos (IDCurso, NombreCurso, Descripcion, PrecioxHora) VALUES (?, ?, ?, ?)",
        (idcurso, nombre, descripcion, precioxhora)
    )

    conexion.commit()
    conexion.close()

    print("Curso insertado correctamente.")

def actualizar_curso():
    idcurso = int(input("Ingrese ID del curso a actualizar: "))
    nombre = input("Ingrese nuevo nombre del curso: ")
    descripcion = input("Ingrese nueva descripción del curso: ")
    precioxhora = float(input("Ingrese nuevo precio por hora: "))

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute(
        "UPDATE dbo.Cursos SET NombreCurso = ?, Descripcion = ?, PrecioxHora = ? WHERE IDCurso = ?",
        (nombre, descripcion, precioxhora, idcurso)
    )

    conexion.commit()
    conexion.close()

    print("Curso actualizado correctamente.")

def eliminar_curso():
    id_curso = int(input("Ingrese ID del curso a eliminar: "))

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute(
        "DELETE FROM dbo.Cursos WHERE IdCurso = ?",
        (id_curso,)
    )

    conexion.commit()
    conexion.close()

    print("Curso eliminado correctamente.")

def menu():
    while True:
        print("\n===== CRUD TABLA CURSOS =====")
        print("1. Listar cursos")
        print("2. Insertar curso")
        print("3. Actualizar curso")
        print("4. Eliminar curso")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            listar_cursos()
        elif opcion == "2":
            insertar_curso()
        elif opcion == "3":
            actualizar_curso()
        elif opcion == "4":
            eliminar_curso()
        elif opcion == "5":
            print("Programa finalizado.")
            break
        else:
            print("Opción incorrecta.")

menu()
