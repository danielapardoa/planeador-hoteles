"""Planeador de desayunos para hoteles
Costos, inventario y escenarios de ocupación · Programación ADMI 1301 · Proyecto final (Opción A)

Integrantes: Daniela Pardo 202322488, Andres Nohra 202617590, Juliana Gomez 202617280, Silvana Rodriguez 202620895

1. ¿Para quién es y qué problema resuelve?
Para quién: administradores y encargados de cocina de hoteles pequeños y medianos que ofrecen desayuno a sus huéspedes.

Problema: cada día hay que decidir cuántos insumos comprar (huevos, arepas, pancakes, café, naranjas…) sin saber con exactitud qué pedirá cada huésped. Si se compra menos de lo necesario, no se logra atender todos los pedidos. Si se compra de más, se desperdician alimentos y se pierde dinero.

Qué hace esta aplicación: a partir de los pedidos del día

calcula los insumos necesarios,
calcula el costo por desayuno y el margen frente al precio de venta,
avisa si el inventario no alcanza,
compara escenarios de ocupación baja, media y llena (cuánto comprar y cuánta ganancia deja cada uno).
Cómo ejecutarlo: menú Entorno de ejecución → Ejecutar todo. No necesita archivos externos: los datos de referencia están en la sección 2 y se pueden cambiar por los de cualquier hotel.

Los precios, el inventario, los pedidos y la cantidad de habitaciones son valores de referencia (inspirados en un hotel pequeño de Bogotá, pero no son datos reales de ese hotel).
"""


# Librerías que usa el proyecto
import math
import pandas as pd
import matplotlib.pyplot as plt

PRECIO_DESAYUNO = 32000     # pesos por desayuno
OTROS_COSTOS = 8000         # pesos por desayuno (mano de obra, gas, servicios) - valor de referencia
HABITACIONES = 20           # habitaciones del hotel

# Qué insumos usa cada opción del menú, por persona
RECETAS = {
    "huevos": {
        "revueltos": {"huevos": 2},
        "fritos":    {"huevos": 2},
        "pochados":  {"huevos": 2},
    },
    "acompanamiento": {
        "arepa":    {"arepas": 1},
        "pancakes": {"mezcla_pancakes_g": 80},
        "pan":      {"pan_unidades": 2},
    },
    "proteina": {
        "tocino":    {"tocino_lonjas": 3},
        "salchicha": {"salchichas": 2},
        "jamon":     {"jamon_lonjas": 2},
    },
    "bebida": {
        "cafe":      {"cafe_g": 12},
        "jugo":      {"naranjas": 3},
        "chocolate": {"chocolate_g": 25},
    },
}

# Costo de cada insumo (pesos por unidad o por gramo)
COSTOS = {
    "huevos": 700, "arepas": 800, "mezcla_pancakes_g": 12,
    "pan_unidades": 500, "tocino_lonjas": 900, "salchichas": 1100,
    "jamon_lonjas": 700, "cafe_g": 60, "naranjas": 400, "chocolate_g": 45,
}

# Inventario disponible hoy
inventario = {
    "huevos": 40, "arepas": 25, "mezcla_pancakes_g": 3000,
    "pan_unidades": 30, "tocino_lonjas": 60, "salchichas": 30,
    "jamon_lonjas": 40, "cafe_g": 400, "naranjas": 60, "chocolate_g": 500,
}


pedidos = [
    {"habitacion": 101, "personas": 2, "huevos": "revueltos", "acompanamiento": "arepa",    "proteina": "tocino",    "bebida": "cafe"},
    {"habitacion": 102, "personas": 1, "huevos": "fritos",    "acompanamiento": "pan",      "proteina": "jamon",     "bebida": "jugo"},
    {"habitacion": 203, "personas": 3, "huevos": "pochados",  "acompanamiento": "pancakes", "proteina": "salchicha", "bebida": "chocolate"},
    {"habitacion": 204, "personas": 2, "huevos": "revueltos", "acompanamiento": "arepa",    "proteina": "salchicha", "bebida": "cafe"},
    {"habitacion": 305, "personas": 2, "huevos": "fritos",    "acompanamiento": "pancakes", "proteina": "tocino",    "bebida": "jugo"},
]
print("Pedidos registrados:", len(pedidos))
