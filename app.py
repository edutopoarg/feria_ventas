# ============================================================
# app.py - Backend principal de la aplicación
# Feria del Usado - Registro de Ventas
# ============================================================
# Para ejecutar: python app.py
# Luego abrir en el celular: http://<IP_DE_TU_PC>:5000
# ============================================================

from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime, date

# Creamos la aplicación Flask
app = Flask(__name__)

# Nombre del archivo de base de datos SQLite
DATABASE = "ventas.db"


# ============================================================
# FUNCIONES DE BASE DE DATOS
# ============================================================

def get_db():
    """Abre una conexión a la base de datos SQLite."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # Permite acceder a columnas por nombre
    return conn


def init_db():
    """Crea la tabla de ventas si no existe todavía."""
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS ventas (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            monto      REAL    NOT NULL,
            categoria  TEXT    NOT NULL,
            medio_pago TEXT    NOT NULL DEFAULT 'Efectivo',
            fecha      TEXT    NOT NULL
        )
    """)
    # Agregar columna medio_pago si la base ya existía sin ella (compatibilidad)
    try:
        conn.execute("ALTER TABLE ventas ADD COLUMN medio_pago TEXT NOT NULL DEFAULT 'Efectivo'")
    except Exception:
        pass  # Ya existe, ignorar
    conn.commit()
    conn.close()


# ============================================================
# RUTAS (ENDPOINTS)
# ============================================================

@app.route("/")
def index():
    """Muestra la página principal."""
    return render_template("index.html")


@app.route("/api/ventas", methods=["GET"])
def obtener_ventas():
    """
    Devuelve la lista de ventas.
    Si se pasa ?fecha=YYYY-MM-DD filtra por ese día.
    Si no se pasa fecha, devuelve las ventas de HOY.
    """
    fecha_filtro = request.args.get("fecha", date.today().isoformat())

    conn = get_db()

    # Traer ventas del día solicitado, ordenadas de más nueva a más vieja
    ventas = conn.execute(
        "SELECT * FROM ventas WHERE fecha = ? ORDER BY id DESC",
        (fecha_filtro,)
    ).fetchall()

    # Calcular totales por categoría
    totales = conn.execute(
        """
        SELECT categoria, SUM(monto) as total
        FROM ventas
        WHERE fecha = ?
        GROUP BY categoria
        """,
        (fecha_filtro,)
    ).fetchall()

    # Calcular totales por medio de pago
    medios = conn.execute(
        """
        SELECT medio_pago, SUM(monto) as total
        FROM ventas
        WHERE fecha = ?
        GROUP BY medio_pago
        """,
        (fecha_filtro,)
    ).fetchall()

    conn.close()

    # Convertir los totales a diccionarios simples
    totales_dict = {row["categoria"]: row["total"] for row in totales}
    medios_dict  = {row["medio_pago"]: row["total"] for row in medios}

    return jsonify({
        "ventas": [
            {
                "id":         v["id"],
                "monto":      v["monto"],
                "categoria":  v["categoria"],
                "medio_pago": v["medio_pago"],
                "fecha":      v["fecha"]
            }
            for v in ventas
        ],
        "totales": {
            "Ropa":   totales_dict.get("Ropa",   0),
            "Bazar":  totales_dict.get("Bazar",  0),
            "Electro": totales_dict.get("Electro", 0),
        },
        "medios": {
            "Efectivo":      medios_dict.get("Efectivo",      0),
            "Transferencia": medios_dict.get("Transferencia", 0),
        }
    })


@app.route("/api/ventas", methods=["POST"])
def registrar_venta():
    """
    Registra una nueva venta.
    Espera JSON con: { "monto": 500, "categoria": "Ropa" }
    """
    data = request.get_json()

    # Validar que vengan los datos necesarios
    if not data or "monto" not in data or "categoria" not in data:
        return jsonify({"error": "Faltan datos (monto y categoría son obligatorios)"}), 400

    monto      = float(data["monto"])
    categoria  = data["categoria"]
    medio_pago = data.get("medio_pago", "Efectivo")
    fecha      = date.today().isoformat()  # Fecha de hoy automáticamente

    # Validar que la categoría sea una de las permitidas
    if categoria not in ("Ropa", "Bazar", "Electro"):
        return jsonify({"error": "Categoría inválida"}), 400

    # Validar medio de pago
    if medio_pago not in ("Efectivo", "Transferencia"):
        return jsonify({"error": "Medio de pago inválido"}), 400

    # Validar que el monto sea positivo
    if monto <= 0:
        return jsonify({"error": "El monto debe ser mayor a cero"}), 400

    conn = get_db()
    conn.execute(
        "INSERT INTO ventas (monto, categoria, medio_pago, fecha) VALUES (?, ?, ?, ?)",
        (monto, categoria, medio_pago, fecha)
    )
    conn.commit()
    conn.close()

    return jsonify({"mensaje": "Venta registrada correctamente"}), 201


@app.route("/api/ventas/<int:venta_id>", methods=["DELETE"])
def eliminar_venta(venta_id):
    """Elimina una venta por su ID."""
    conn = get_db()
    conn.execute("DELETE FROM ventas WHERE id = ?", (venta_id,))
    conn.commit()
    conn.close()

    return jsonify({"mensaje": "Venta eliminada"}), 200


@app.route("/api/fechas", methods=["GET"])
def obtener_fechas():
    """Devuelve todas las fechas que tienen ventas registradas (para el filtro)."""
    conn = get_db()
    fechas = conn.execute(
        "SELECT DISTINCT fecha FROM ventas ORDER BY fecha DESC"
    ).fetchall()
    conn.close()

    return jsonify({"fechas": [f["fecha"] for f in fechas]})


# ============================================================
# INICIO DE LA APLICACIÓN
# ============================================================

if __name__ == "__main__":
    init_db()   # Crear la base de datos si no existe
    print("=" * 50)
    print("  Feria del Usado - Registro de Ventas")
    print("  Abrí en el navegador: http://localhost:5000")
    print("  Desde el celular (misma red WiFi):")
    print("  Buscá tu IP con 'ipconfig' y abrí http://<TU_IP>:5000")
    print("=" * 50)
    # host="0.0.0.0" permite acceso desde otros dispositivos de la red
    app.run(host="0.0.0.0", port=5000, debug=True)
