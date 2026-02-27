from flask import Flask, render_template, request, redirect
from inventario import Inventario

app = Flask(__name__)
inventario = Inventario()

@app.route("/inventario")
def inventario_view():
    productos = inventario.mostrar_todos()
    return render_template("inventario.html", productos=productos)

@app.route("/agregar", methods=["POST"])
def agregar():
    nombre = request.form["nombre"]
    cantidad = int(request.form["cantidad"])
    precio = float(request.form["precio"])
    inventario.agregar_producto(nombre, cantidad, precio)
    return redirect("/inventario")

@app.route("/eliminar/<int:id>")
def eliminar(id):
    inventario.eliminar_producto(id)
    return redirect("/inventario")

@app.route("/actualizar/<int:id>", methods=["POST"])
def actualizar(id):
    cantidad = int(request.form["cantidad"])
    precio = float(request.form["precio"])
    inventario.actualizar_producto(id, cantidad, precio)
    return redirect("/inventario")