from flask_app.config.mysqlconnection import connectToMySQL
from flask import flash

DB = "eventos_db"


class Evento:
    def __init__(self, data):
        self.id = data['id']
        self.nombre_evento = data['nombre_evento']
        self.ubicacion = data['ubicacion']
        self.date = data['date']
        self.details = data['details']
        self.usuario_id = data['usuario_id']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']
        self.creator = data.get('creator')

    @classmethod
    def get_all_by_user(cls, data):
        query = """
            SELECT e.*, CONCAT(u.nombre,' ',u.apellido) AS creator
            FROM events e
            JOIN usuario u ON u.id = e.usuario_id
            WHERE e.usuario_id = %(usuario_id)s
            ORDER BY e.date DESC, e.id DESC;
        """
        rows = connectToMySQL(DB).query_db(query, data)
        eventos = []
        for r in (rows or []):
            ev = cls(r)
            ev.creator = r.get("creator")
            eventos.append(ev)
        return eventos

    @classmethod
    def get_one_with_creator(cls, data):
        query = """
            SELECT e.*, CONCAT(u.nombre,' ',u.apellido) AS creator
            FROM events e
            JOIN usuario u ON u.id = e.usuario_id
            WHERE e.id = %(id)s
            LIMIT 1;
        """
        rows = connectToMySQL(DB).query_db(query, data)
        if not rows:
            return None
        ev = cls(rows[0])
        ev.creator = rows[0].get("creator")
        return ev

    @classmethod
    def get_by_id(cls, data):
        rows = connectToMySQL(DB).query_db(
            "SELECT * FROM events WHERE id=%(id)s LIMIT 1;", data)
        return cls(rows[0]) if rows else None

    @classmethod
    def save(cls, data):
        q = """
            INSERT INTO events (nombre_evento, ubicacion, date, details, usuario_id, created_at, updated_at)
            VALUES (%(nombre_evento)s, %(ubicacion)s, %(date)s, %(details)s, %(usuario_id)s, NOW(), NOW());
        """
        return connectToMySQL(DB).query_db(q, data)

    @classmethod
    def update(cls, data):
        q = """
            UPDATE events
            SET nombre_evento=%(nombre_evento)s,
                ubicacion=%(ubicacion)s,
                date=%(date)s,
                details=%(details)s,
                updated_at=NOW()
            WHERE id=%(id)s;
        """
        return connectToMySQL(DB).query_db(q, data)

    @classmethod
    def delete(cls, data):
        return connectToMySQL(DB).query_db("DELETE FROM events WHERE id=%(id)s;", data)

    @staticmethod
    def validar_evento(form):
        ok = True
        if not (form.get("nombre_evento") or "").strip():
            flash("Debes ingresar el nombre del evento", "event")
            ok = False
        if not (form.get("ubicacion") or "").strip():
            flash("Debes ingresar la ubicación", "event")
            ok = False
        if not (form.get("date") or "").strip():
            flash("Debes ingresar la fecha del evento", "event")
            ok = False
        if not (form.get("details") or "").strip():
            flash("Debes ingresar los detalles del evento", "event")
            ok = False
        return ok
