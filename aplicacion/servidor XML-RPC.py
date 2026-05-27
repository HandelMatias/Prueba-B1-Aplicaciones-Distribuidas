from xmlrpc.server import SimpleXMLRPCServer, SimpleXMLRPCRequestHandler


class RequestHandler(SimpleXMLRPCRequestHandler):
    def do_GET(self):
        self.send_response(404)
        self.end_headers()


servidor = SimpleXMLRPCServer(("0.0.0.0", 8000), requestHandler=RequestHandler)

print("Servidor XML-RPC ejecutándose...")

peliculas = {
    1: {"titulo": "Inception", "director": "Christopher Nolan", "año": 2010},
    2: {"titulo": "The Matrix", "director": "Lana Wachowski, Lilly Wachowski", "año": 1999},
    3: {"titulo": "Interstellar", "director": "Christopher Nolan", "año": 2014},
    4: {"titulo": "The Godfather", "director": "Francis Ford Coppola", "año": 1972},
    5: {"titulo": "Pulp Fiction", "director": "Quentin Tarantino", "año": 1994},
    6: {"titulo": "The Shawshank Redemption", "director": "Frank Darabont", "año": 1994},
    7: {"titulo": "The Dark Knight", "director": "Christopher Nolan", "año": 2008},
    8: {"titulo": "Fight Club", "director": "David Fincher", "año": 1999},
    9: {"titulo": "Forrest Gump", "director": "Robert Zemeckis", "año": 1994},
    10: {"titulo": "The Lord of the Rings: The Fellowship of the Ring", "director": "Peter Jackson", "año": 2001}
}

def listar_pelicula(id):
    return peliculas.get(id, {"error": "Película no encontrada"})

def crear_pelicula(titulo, director,año):
    id = len(peliculas) + 1
    peliculas[id] = {"titulo": titulo, "director": director, "año": año}
    return {"id": id, "mensaje": "Película creada exitosamente"}

def actualizar_pelicula(id, titulo, director, año):
    if id in peliculas:
        peliculas[id] = {"titulo": titulo, "director": director, "año": año}
        return { "mensaje": "Película actualizada exitosamente"}
    else:
        return {"error": "Película no encontrada"}  
    
def eliminar_pelicula(id):
    if id in peliculas:
        del peliculas[id]
        return {"mensaje": "Película eliminada exitosamente"}
    else:
        return {"error": "Película no encontrada"}
    
servidor.register_function(listar_pelicula, "listar_pelicula")
servidor.register_function(crear_pelicula, "crear_pelicula")
servidor.register_function(actualizar_pelicula, "actualizar_pelicula")
servidor.register_function(eliminar_pelicula, "eliminar_pelicula")  
servidor.serve_forever()
