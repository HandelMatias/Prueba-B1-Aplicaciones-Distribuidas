import xmlrpc.client
servidor = xmlrpc.client.ServerProxy("http://localhost:8000/")

while True:
    print("\n--------------Bienvenidos--------------")
    print("1. Listar película")
    print("2. Crear película")
    print("3. Actualizar película")
    print("4. Eliminar película")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        id = int(input("Ingrese el ID de la película: "))
        print(servidor.listar_pelicula(id))
    elif opcion == "2":
        titulo = input("Ingrese el título de la película: ")
        director = input("Ingrese el director de la película: ")
        año = int(input("Ingrese el año de la película: "))
        print(servidor.crear_pelicula(titulo, director, año))
    elif opcion == "3":
        id = int(input("Ingrese el ID de la película: "))
        titulo = input("Ingrese el nuevo título de la película: ")
        director = input("Ingrese el nuevo director de la película: ")
        año = int(input("Ingrese el nuevo año de la película: "))
        print(servidor.actualizar_pelicula(id, titulo, director, año))
    elif opcion == "4":
        id = int(input("Ingrese el ID de la película: "))
        print(servidor.eliminar_pelicula(id))
    elif opcion == "5":
        break
    else:
        print("Opción no válida.")
