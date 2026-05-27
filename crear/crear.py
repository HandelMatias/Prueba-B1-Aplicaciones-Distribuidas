from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/crear_pelicula', methods=['POST'])
def crear_pelicula():
    data = request.get_json()
    # Aquí iría la lógica para crear la pelí
    
    return jsonify({"message": "Película creada exitosamente"})