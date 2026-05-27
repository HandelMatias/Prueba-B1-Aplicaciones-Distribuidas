from flask import Flask, request, jsonify
import xmlrpc.client

app = Flask(__name__)
@app.route('/listar_pelicula/<int:id>', methods=['GET'])
def listar_pelicula(id): 
    servidor = xmlrpc.client.ServerProxy("http://0.0.0.0:8000/")
    resultado = servidor.listar_pelicula(id)
    return jsonify(resultado)
