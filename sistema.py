import sqlite3
from flask import Flask, render_template, request, redirect

Biblioteca = Flask(__name__)

def inicializar_base_datos():
    conexion = sqlite3.connect("libros_db.db")
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS libros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            autor TEXT NOT NULL,
            genero TEXT NOT NULL,
            anio INTEGER NOT NULL
        )
    """)
    conexion.commit()
    conexion.close()

@Biblioteca.route("/")
def index():
    conexion = sqlite3.connect("libros_db.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT id, titulo, autor, genero, anio FROM libros")
    todos_los_libros = cursor.fetchall()
    conexion.close()

    filas_html = ""
    for libro in todos_los_libros:
        filas_html += f"""
        <tr>
            <td align="left">{libro[0]}</td>
            <td align="left">{libro[1]}</td>
            <td align="left">{libro[2]}</td>
            <td align="left">{libro[3]}</td>
            <td align="left">{libro[4]}</td>
        </tr>
        """

    if not todos_los_libros:
        filas_html = '<tr><td colspan="5" align="center">No hay libros registrados aún.</td></tr>'

    return render_template("index.html", tabla_libros=filas_html)

@Biblioteca.route("/registrar", methods=["POST"])
def registrar():
    titulo = request.form.get("titulo").strip()
    autor = request.form.get("autor").strip()
    genero = request.form.get("genero").strip()
    anio = request.form.get("anio").strip()

    conexion = sqlite3.connect("libros_db.db")
    cursor = conexion.cursor()
    cursor.execute("INSERT INTO libros (titulo, autor, genero, anio) VALUES (?, ?, ?, ?)", 
                   (titulo, autor, genero, anio))
    conexion.commit()
    conexion.close()

    return redirect("/")

if __name__ == "__main__":
    inicializar_base_datos()
    Biblioteca.run(debug=True)

