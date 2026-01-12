import tkinter as tk 
from frame.mysql_connection import connectToMySQL

class GestorBD:
    def guardar_agencia(self, nombre): 
        print(f"Guardando a {nombre} en MySQL...")
        from mysql_connection import BaseDeDatos
class Agencia_espacial_bd:
    def __init__(self,data):
        self.idagencia_espacial=data['idagencia_espacial']
        self.nombre=data['nombre']
        self.pais_de_origen=data['pais_de_origen']
        self.fecha_de_creacion_unica=data['fecha_de_creacion_unica']

    @classmethod
    def create(cls,data):
        query='INSERT INTO agencia_espacial(nombre,pais_de_origen,fecha_de_creacion_unica)values(%(nombre)s,%(pais_de_origen)s,%(fecha_de_creacion_unica)s);'
        resultado = connectToMySQL().query_db(query, data)
        return resultado

    @classmethod
    def read_agencia_espacial_lista(cls):
        query = 'SELECT * FROM agencia_espacial;'
        resultados = connectToMySQL().query_db(query)
        agencias = []
        for resultado in resultados:
            agencias.append(cls(resultado))
        return agencias

    @classmethod
    def read_agencia_espacial(cls, data):
        query = 'SELECT * FROM agencias_espacial WHERE id=%(id)s;'
        resultados = connectToMySQL().query_db(query, data)
        agencia = cls(resultados[0])
        return agencia

    @classmethod
    def update(cls, data):
        query = 'UPDATE agencia_espacial SET nombre=%(nombre)s, pais_de_origen=%(pais_de_origen)s,fecha_de_creacion_unica=%(fecha_de_creacion_unica)s WHERE idagencia_espacial=%(id)s ;'
        resultado = connectToMySQL().query_db(query, data)
        return resultado

    @classmethod
    def delete(cls, data):
        query = 'DELETE FROM agencia_espacial WHERE idagencia_espacial=%(id)s;'
        resultado = connectToMySQL().query_db(query, data)
        return resultado