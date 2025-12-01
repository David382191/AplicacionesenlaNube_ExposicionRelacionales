from flask import Flask, request, jsonify, render_template
import mysql.connector
from werkzeug.security import generate_password_hash

app = Flask(__name__)

# -------------------------------
# CONEXIÓN A MYSQL
# -------------------------------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        port="3307",
        user="root",
        password="12345",
        database="bd_relacional"
    )

# -------------------------------
# RENDER HTML
# -------------------------------
@app.route("/")
def index():
    return render_template("index.html")   # tu archivo HTML

# -------------------------------
# LISTAR
# -------------------------------
@app.route("/listar")
def listar():
    conn = get_connection()
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT * FROM ADMIN_SECRETARIA")
    data = cur.fetchall()

    cur.close()
    conn.close()

    return jsonify(data)

# -------------------------------
# CREAR
# -------------------------------
@app.route("/crear", methods=["POST"])
def crear_secretaria():

    data = request.get_json()

    conn = get_connection()
    cur = conn.cursor()

    sql = """
        INSERT INTO ADMIN_SECRETARIA (CEDULA, Nombre, Apellido, Usuario, Contrasena_hash, Telefono)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    valores = (
        data["cedula"],
        data["nombre"],
        data["apellido"],
        data["usuario"],
        generate_password_hash(data["contrasena"]),
        data["telefono"]
    )

    cur.execute(sql, valores)
    conn.commit()

    cur.close()
    conn.close()

    return jsonify({"mensaje": "Secretaria creada"})

# -------------------------------
# OBTENER POR CÉDULA
# -------------------------------
@app.route("/obtener/<cedula>")
def obtener(cedula):
    conn = get_connection()
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT * FROM ADMIN_SECRETARIA WHERE CEDULA = %s", (cedula,))
    data = cur.fetchone()

    cur.close()
    conn.close()

    return jsonify(data)

# -------------------------------
# ELIMINAR
# -------------------------------
@app.route("/eliminar/<cedula>", methods=["DELETE"])
def eliminar(cedula):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM ADMIN_SECRETARIA WHERE CEDULA = %s", (cedula,))
    conn.commit()

    cur.close()
    conn.close()

    return jsonify({"mensaje": "Eliminada"})

# -------------------------------
# MAIN
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)
