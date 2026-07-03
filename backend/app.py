from flask import Flask, jsonify
import mysql.connector
import os

app = Flask(__name__)

# Configuración de la conexión a MySQL usando Variables de Entorno (se definirán en el Compose)
def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get('DB_HOST', 'database'),
        user=os.environ.get('DB_USER', 'root'),
        password=os.environ.get('DB_PASSWORD', '123456'),
        database=os.environ.get('DB_NAME', 'festival_db')
    )

@app.route('/api/concierto', methods=['GET'])
def obtener_concierto():
    # Estructura de datos requerida por el escenario del proyecto
    info_concierto = {
        "festival": "Pacific DevOps Music Fest",
        "fecha": "Sábado 14 de Noviembre, 2026",
        "lugar": "Estadio DevOps Central",
        "artistas": [
            "The Containers", 
            "Flask & The Routes", 
            "Microservices Echo", 
            "Persistent Volume"
        ],
        "estado_tickets": "Disponibles"
    }
    return jsonify(info_concierto)

if __name__ == '__main__':
    # Escuchamos en el puerto 5000 y permitimos conexiones externas (0.0.0.0)
    app.run(host='0.0.0.0', port=5000, debug=True)