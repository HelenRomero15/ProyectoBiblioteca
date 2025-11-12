from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "dev"
import sqlite3


def get_conn():
    c = sqlite3.connect("demo.db")
    c.row_factory = sqlite3.Row
    return c


def init_db():
    with get_conn() as c:
        c.execute(
            """CREATE TABLE IF NOT EXISTS est (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT, 
            grado TEXT, 
            edad INTEGER,
            asistencia TEXT
        )"""
        )


@app.route("/")
def home():
    with get_conn() as c:
        data = c.execute(
            "SELECT id, nombre, grado, edad, asistencia FROM est"
        ).fetchall()
    return render_template("index.html", est=data)


@app.route("/crear", methods=["POST", "GET"])
def crear():
    if request.method == "POST":
        n = request.form["nombre"]
        g = request.form["grado"]
        e = int(request.form["edad"])
        a = request.form["asistencia"]
        with get_conn() as c:
            c.execute(
                "INSERT INTO est(nombre, grado, edad, asistencia) VALUES(?,?,?,?)",
                (n, g, e, a),
            )
        flash("Estudiante creado exitosamente", "success")
        return redirect(url_for("home"))
    return render_template("crear.html")


@app.route("/editar/<int:id>", methods=["POST", "GET"])
def editar(id):
    with get_conn() as c:
        est = c.execute(
            "SELECT id, nombre, grado, edad, asistencia FROM est WHERE id=?", (id,)
        ).fetchone()

    if request.method == "POST":
        n = request.form["nombre"]
        g = request.form["grado"]
        e = int(request.form["edad"])
        a = request.form["asistencia"]
        with get_conn() as c:
            c.execute(
                "UPDATE est SET nombre=?, grado=?, edad=?, asistencia=? WHERE id=?",
                (n, g, e, a, id),
            )
        flash("Datos del estudiante actualizados", "info")
        return redirect(url_for("home"))

    return render_template("editar.html", est=est)


@app.route("/eliminar/<int:id>", methods=["GET", "POST"])
def eliminar(id):
    with get_conn() as c:
        est = c.execute(
            "SELECT id, nombre, grado, edad, asistencia FROM est WHERE id=?", (id,)
        ).fetchone()

    if request.method == "POST":
        with get_conn() as c:
            c.execute("DELETE FROM est WHERE id=?", (id,))
        flash("Estudiante eliminado correctamente.", "success")
        return redirect(url_for("home"))  # 👈 vuelve al inicio después de eliminar

    return render_template("eliminar.html", est=est)


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
