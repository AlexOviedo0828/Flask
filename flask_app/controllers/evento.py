from flask import render_template, redirect, request, session, flash
from flask_app import app
from flask_app.models.evento import Evento
from flask_app.models.usuario import Usuario


@app.route("/eventos")
def eventos_dashboard():
    if "usuario_id" not in session:
        flash("Debes iniciar sesión primero.")
        return redirect("/")

    usuario = Usuario.get_by_id({"id": session["usuario_id"]})
    eventos = Evento.get_all_by_user({"usuario_id": session["usuario_id"]})
    return render_template("eventos.html", usuario=usuario, eventos=eventos)


# crear el evento
@app.route("/crear_evento")
def nuevo_evento():
    if "usuario_id" not in session:
        flash("Debes iniciar sesión.", "log")
        return redirect("/")
    return render_template("crear_evento.html")

# guardar el evento


@app.route("/guardar_evento", methods=["POST"])
def guardar_evento():
    if "usuario_id" not in session:
        flash("Debes iniciar sesión.", "log")
        return redirect("/")

    if not Evento.validar_evento(request.form):
        return redirect("/crear_evento")

    data = {
        "nombre_evento": request.form["nombre_evento"].strip(),
        "ubicacion": request.form["ubicacion"].strip(),
        "date": request.form["date"],
        "details": request.form["details"].strip(),
        "usuario_id": session["usuario_id"],
    }
    Evento.save(data)
    flash("Evento creado correctamente.", "ok")
    return redirect("/eventos")


# ver detalle del evento
@app.route("/ver/<int:id>")
def ver_evento(id):
    if "usuario_id" not in session:
        flash("Debes iniciar sesión.", "log")
        return redirect("/")

    evento = Evento.get_one_with_creator({"id": id})
    if not evento:
        flash("Evento no encontrado.", "event")
        return redirect("/eventos")

    return render_template("ver_evento.html", e=evento)


# editar evento
@app.route("/editar/<int:id>")
def editar_evento(id):
    if "usuario_id" not in session:
        flash("Debes iniciar sesión.", "log")
        return redirect("/")

    evento = Evento.get_by_id({"id": id})
    if not evento:
        flash("Evento no encontrado.", "event")
        return redirect("/eventos")

    if evento.usuario_id != session["usuario_id"]:
        flash("Solo el creador puede editar este evento.", "event")
        return redirect("/eventos")

    return render_template("editar_evento.html", e=evento)

# actualizar el evento


@app.route("/actualizar/<int:id>", methods=["POST"])
def actualizar_evento(id):
    if "usuario_id" not in session:
        flash("Debes iniciar sesión.", "log")
        return redirect("/")

    if not Evento.validar_evento(request.form):
        return redirect(f"/editar/{id}")

    data = {
        "id": id,
        "nombre_evento": request.form["nombre_evento"].strip(),
        "ubicacion": request.form["ubicacion"].strip(),
        "date": request.form["date"],
        "details": request.form["details"].strip(),
    }
    Evento.update(data)
    flash("Cambios guardados correctamente.", "ok")
    return redirect("/eventos")


# eliminar evento
@app.route("/borrar/<int:id>")
def borrar_evento(id):
    if "usuario_id" not in session:
        flash("Debes iniciar sesión.", "log")
        return redirect("/")

    evento = Evento.get_by_id({"id": id})
    if not evento:
        flash("Evento no encontrado.", "event")
        return redirect("/eventos")

    if evento.usuario_id != session["usuario_id"]:
        flash("Solo el creador puede borrar este evento.", "event")
        return redirect("/eventos")

    Evento.delete({"id": id})
    flash("Evento eliminado correctamente.", "ok")
    return redirect("/eventos")
