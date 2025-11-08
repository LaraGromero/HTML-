from flask import Flask, request, jsonify, send_file
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime

app = Flask(__name__)

# Configuración de la conexión a la base de datos
DB_CONFIG = {
    "host": "localhost",
    "database": "formularioM",
    "user": "postgres",
    "password": "123456"
}

def conectar():
    try:
        conexion = psycopg2.connect(**DB_CONFIG)
        return conexion
    except Exception as e:
        print("Error al conectar a la base de datos:", e)
        return None

@app.route('/')
def inicio():
    return send_file('template/index.html')

@app.route('/submit', methods=['POST', 'GET'])
def registro():
    conn = conectar()
    if not conn:
        return jsonify({"error": "No se pudo conectar a la base de datos"}), 500

    try:
        nombre = request.form['nombre']
        apellido = request.form['apellido']
        direccion = request.form['direccion']
        telefono = request.form['telefono']
        correo = request.form['correo']
        mensaje = request.form['mensaje']

        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO usuarios (nombre, apellido, direccion, telefono, correo, mensaje)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING id;
        """, (nombre, apellido, direccion, telefono, correo, mensaje))
        
        usuario_id = cursor.fetchone()[0]
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({"mensaje": "Usuario registrado correctamente", "id": usuario_id})

    except Exception as e:
        print("Error al registrar:", e)
        return jsonify({"error": str(e)}), 400 #str(e) convierte el error (el objeto Exception) en texto legible.

if __name__ == '__main__':
    print("Iniciando la aplicación Flask...")
    app.run(debug=True)
