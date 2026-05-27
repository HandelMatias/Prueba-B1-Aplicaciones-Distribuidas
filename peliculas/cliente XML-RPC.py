import os
import xmlrpc.client

SERVER_URL = os.getenv('XMLRPC_SERVER', 'http://servidor:8000/')

def get_server_proxy():
    return xmlrpc.client.ServerProxy(SERVER_URL)

def call_remote(func, *args):
    try:
        return func(*args)
    except Exception as e:
        print("Error de conexión con el servidor RPC:", e)
        print("Asegúrate de que el servicio `servidor` esté en ejecución (docker-compose up servidor).")
        return None


servidor = get_server_proxy()

while True:
    print("\n--------------Bienvenidos--------------")
    print("1. Listar película")
    print("2. Crear película")
    print("3. Actualizar película")
    print("4. Eliminar película")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        try:
            id = int(input("Ingrese el ID de la película: "))
        except ValueError:
            print("ID inválido.")
            continue
        result = call_remote(servidor.listar_pelicula, id)
        if result is not None:
            print(result)
    elif opcion == "2":
        titulo = input("Ingrese el título de la película: ")
        director = input("Ingrese el director de la película: ")
        try:
            año = int(input("Ingrese el año de la película: "))
        except ValueError:
            print("Año inválido.")
            continue
        result = call_remote(servidor.crear_pelicula, titulo, director, año)
        if result is not None:
            print(result)
    elif opcion == "3":
        try:
            id = int(input("Ingrese el ID de la película: "))
        except ValueError:
            print("ID inválido.")
            continue
        titulo = input("Ingrese el nuevo título de la película: ")
        director = input("Ingrese el nuevo director de la película: ")
        try:
            año = int(input("Ingrese el nuevo año de la película: "))
        except ValueError:
            print("Año inválido.")
            continue
        result = call_remote(servidor.actualizar_pelicula, id, titulo, director, año)
        if result is not None:
            print(result)
    elif opcion == "4":
        try:
            id = int(input("Ingrese el ID de la película: "))
        except ValueError:
            print("ID inválido.")
            continue
        result = call_remote(servidor.eliminar_pelicula, id)
        if result is not None:
            print(result)
    elif opcion == "5":
        break
    else:
        print("Opción no válida.")
