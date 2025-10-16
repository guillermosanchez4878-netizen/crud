from flask import Flask, render_template, request, redirect, url_for
from db_setup import db
import controllers
from models import Juego

app = Flask(__name__)


app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:memo123.@localhost/juegos'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db.init_app(app)

with app.app_context():
    db.create_all()




@app.route("/")
@app.route("/juegos")
def juegos():
    juegos = controllers.obtener_juegos()
    return render_template("juegos.html", juegos=juegos)

@app.route("/agregar_juego", methods=["GET", "POST"])
def agregar():
    if request.method == "POST":
        controllers.insertar_juego(
            request.form["nombre"], 
            request.form["descripcion"], 
            request.form["precio"]
        )
        return redirect(url_for("juegos"))
    return render_template("agregar_juego.html")

@app.route("/formulario_editar_juego/<int:id>", methods=["GET", "POST"])
def editar(id):
    juego = controllers.obtener_juego_por_id(id)
    if request.method == "POST":
        controllers.actualizar_juego(
            request.form["nombre"], 
            request.form["descripcion"], 
            request.form["precio"], 
            id
        )
        return redirect(url_for("juegos"))
    return render_template("editar_juego.html", juego=juego)

@app.route("/eliminar_juego", methods=["POST"])
def eliminar():
    controllers.eliminar_juego(request.form["id"])
    return redirect(url_for("juegos"))

if __name__ == "__main__":
    app.run(port=8000, debug=True)
