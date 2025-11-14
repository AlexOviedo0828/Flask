# flask_app/controllers/usuario.py
from flask import Flask, render_template, redirect, request, session, flash, url_for
from flask_app import app
from flask_bcrypt import Bcrypt
from flask_app.models.usuario import Usuario

bcrypt = Bcrypt(app)


@app.route("/")
def index():
    return render_template("login.html")


@app.route("/registro")
def registro():
    if "usuario_id" in session:
        return redirect(url_for("eventos_dashboard"))
    return render_template("registro.html")

# crear usurio


@app.route("/crear_usuario", methods=["POST"])
def crear_usuario():
    nombre = (request.form.get("nombre") or "").strip()
    apellido = (request.form.get("apellido") or "").strip()
    email = (request.form.get("email") or "").strip().lower()
    password = request.form.get("password") or ""

    # validación  conhelper
    if not Usuario.validar_usuario({"email": email}):
        flash("E-mail inválido.", "reg")
        return redirect(url_for("registro"))

    if Usuario.get_by_email({"email": email}):
        flash("El e-mail ya está registrado.", "reg")
        return redirect(url_for("registro"))

    pass_hasheado = bcrypt.generate_password_hash(password)
    datos = {
        "nombre": nombre,
        "apellido": apellido,
        "email": email,
        "password": pass_hasheado,
    }

    nuevo_id = Usuario.save(datos)
    session["usuario_id"] = nuevo_id
    flash("Registro exitoso. ¡Bienvenido!", "ok")
    #
    return redirect(url_for("eventos_dashboard"))

# login


@app.route("/login", methods=["POST"])
def login():
    email = (request.form.get("email") or "").strip().lower()
    password = request.form.get("password") or ""

    usuario_en_bd = Usuario.get_by_email({"email": email})
    if not usuario_en_bd:
        flash("Email no registrado.", "log")
        return redirect(url_for("index"))

    if not bcrypt.check_password_hash(usuario_en_bd.password, password):
        flash("Contraseña incorrecta.", "log")
        return redirect(url_for("index"))

    session["usuario_id"] = usuario_en_bd.id

    return redirect(url_for("eventos_dashboard"))

# cerrar session logout


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

# editar


@app.route("/usuario/editar/<int:id>")
def cargar_editar(id):
    usuario = Usuario.get_by_id({"id": id})
    return render_template("editar.html", un_usuario=usuario)

# actualizar


@app.route("/usuario/actualizar/<int:id>", methods=["POST"])
def actualizar_usuario(id):
    datos = {
        "id": id,
        "nombre": request.form.get("nombre"),
        "apellido": request.form.get("apellido"),
        "email": (request.form.get("email") or "").strip().lower(),
    }
    Usuario.update(datos)
    return redirect(url_for("nuevo"))

# eliminar


@app.route("/usuario/eliminar/<int:id>")
def borrar_usuario(id):
    Usuario.delete({"id": id})
    return redirect(url_for("nuevo"))
