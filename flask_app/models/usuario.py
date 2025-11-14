from flask_app.config.mysqlconnection import connectToMySQL
import re
from flask import flash

EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+.[a-zA-Z]+$')


class Usuario:
    def __init__(self, data):
        self.id = data['id']
        self.nombre = data['nombre']
        self.apellido = data['apellido']
        self.email = data['email']
        self.password = data['password']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']

    @classmethod
    def get_all(cls):
        query = "SELECT * FROM usuario;"
        resultados = connectToMySQL('eventos_db').query_db(query)
        usuarios = []
        for usuario in resultados:
            usuarios.append(cls(usuario))
        return usuarios

    @classmethod
    def get_by_id(cls, data):
        query = "SELECT * FROM usuario WHERE id = %(id)s;"
        resultado = connectToMySQL('eventos_db').query_db(query, data)
        if len(resultado) < 1:
            return False
        return cls(resultado[0])

    @classmethod
    def delete(cls, data):
        query = "DELETE FROM usuario WHERE id = %(id)s;"
        return connectToMySQL('eventos_db').query_db(query, data)

    @classmethod
    def update(cls, data):
        query = "UPDATE usuario SET nombre = %(nombre)s, apellido = %(apellido)s, email = %(email)s, updated_at = NOW() WHERE id = %(id)s;"
        return connectToMySQL('eventos_db').query_db(query, data)

    @classmethod
    def save(cls, data):
        query = "INSERT INTO usuario ( nombre , apellido , email , password , created_at, updated_at ) VALUES ( %(nombre)s , %(apellido)s , %(email)s , %(password)s , NOW() , NOW() );"
        return connectToMySQL('eventos_db').query_db(query, data)

    @staticmethod
    def validar_usuario(usuario):
        es_valido = True
        if not EMAIL_REGEX.match(usuario['email']):
            flash("E-mail inválido")
            es_valido = False
        return es_valido

    @classmethod
    def get_by_email(cls, data):
        query = "SELECT * FROM usuario WHERE email = %(email)s;"
        resultado = connectToMySQL('eventos_db').query_db(query, data)
        if len(resultado) < 1:
            return False
        return cls(resultado[0])
