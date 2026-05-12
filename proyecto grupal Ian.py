# -*- coding: iso-8859-15 -*-

#Datos de los autores:

#Nombres de los estudiantes:Ian Andrés Rubio Cabrera, JESSICA ALEXANDRA VERA ORTEGA
#Grupo: 326
#Programa: 213023
#Codigo Fuente: autoria propia

#---------------------------------------------------------------------------------------------------------------------------------
#

#librerias:
from abc import abstractmethod
from abc import ABCMeta


#classes abstractas:

class entidad_g_del_s(ABCMeta):
    def __init__():
        pass

class servicios(entidad_g_del_s)
    def __init__():
        pass
    def calcular_costos():
        pass
    def describir_servicios():
        pass
    def validar_parámetros():
        pass

#classes

    #clase cliente:
class cliente(entidad_g_del_s):
    def __init__():
        pass
    def calcular_volumen():

    #3 clases que hereden de la clase servicios:
    # los tiempos son en horas:
class reservas_de_salas(servicios):
    def calcular_costos(tiempo):
        total = tiempo * 10000
        print(total)
    def describir_servicios():
        print("Renta de salas por horas a costo fijo")
        

class alquiler_de_equipos(servicios):
    def calcular_costos(tiempo):
        total = tiempo * 50000
        print(total)
    def describir_servicios():
        print()

class asesorías_especializadas(servicios):
    def calcular_costos(tipo,duracion,costos_adicionales):
        total = (tipo * duracion)+costos_adicionales
        print(total)
    def describir_servicios():
        print("Asesorias especializadas de software y hardware varian en coste por tipo(harware(50000$)"+
        ", sofware(100000$)), duracion y costos adicionales")
#Sistema de reservas de salas

#Sistema de alquiler de equipos 

#Sistema de asesorías especializadas