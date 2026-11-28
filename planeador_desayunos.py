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




Andres Nohra an-hora 202617590

## 2. Datos de entrada (valores de referencia: se pueden modificar)
- `PRECIO_DESAYUNO`: lo que paga el huésped por desayuno.
- `OTROS_COSTOS`: costo por desayuno que no son ingredientes (mano de obra, gas, servicios).
- `HABITACIONES`: habitaciones del hotel.
- `RECETAS`: qué insumos y cuánta cantidad lleva cada opción del menú, por persona.
- `COSTOS`: costo unitario de cada insumo.
- `inventario`: lo que hay en bodega hoy.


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


## 3. Pedidos del día
Cada pedido es un diccionario (una habitación). Todas las personas de la habitación piden lo mismo.


pedidos = [
    {"habitacion": 101, "personas": 2, "huevos": "revueltos", "acompanamiento": "arepa",    "proteina": "tocino",    "bebida": "cafe"},
    {"habitacion": 102, "personas": 1, "huevos": "fritos",    "acompanamiento": "pan",      "proteina": "jamon",     "bebida": "jugo"},
    {"habitacion": 203, "personas": 3, "huevos": "pochados",  "acompanamiento": "pancakes", "proteina": "salchicha", "bebida": "chocolate"},
    {"habitacion": 204, "personas": 2, "huevos": "revueltos", "acompanamiento": "arepa",    "proteina": "salchicha", "bebida": "cafe"},
    {"habitacion": 305, "personas": 2, "huevos": "fritos",    "acompanamiento": "pancakes", "proteina": "tocino",    "bebida": "jugo"},
]
print("Pedidos registrados:", len(pedidos))


## 4. Funciones
- `insumos_de_pedidos`: recorre los pedidos con un ciclo `for` y suma los insumos de cada categoría.
- `costo_de_insumos`: convierte las cantidades de insumos en pesos.
- `revisar_inventario`: compara lo necesario con lo que hay y devuelve lo que falta (condicional).
- `pesos`: da formato de pesos a un número, solo para mostrar.

def insumos_de_pedidos(lista_pedidos):
    """Suma los insumos necesarios para una lista de pedidos."""
    total = {}
    for pedido in lista_pedidos:
        for categoria in ["huevos", "acompanamiento", "proteina", "bebida"]:
            opcion = pedido[categoria]                      # ej. "arepa"
            receta = RECETAS[categoria][opcion]             # ej. {"arepas": 1}
            for insumo, cantidad in receta.items():
                total[insumo] = total.get(insumo, 0) + cantidad * pedido["personas"]
    return total


def costo_de_insumos(insumos):
    """Costo en pesos de un diccionario de insumos."""
    costo = 0
    for insumo, cantidad in insumos.items():
        costo += cantidad * COSTOS[insumo]
    return costo


def revisar_inventario(insumos, stock):
    """Devuelve un diccionario con lo que falta (vacío si todo alcanza)."""
    faltantes = {}
    for insumo, cantidad in insumos.items():
        if cantidad > stock.get(insumo, 0):
            faltantes[insumo] = cantidad - stock.get(insumo, 0)
    return faltantes


def pesos(valor):
    """Formato de pesos: 1234567 -> $1.234.567"""
    return "$" + f"{valor:,.0f}".replace(",", ".")

## 5. Reporte del día
Con los pedidos de hoy: insumos necesarios, costo por desayuno, ganancia, margen y alerta de inventario.



    


num_desayunos = sum(p["personas"] for p in pedidos)
insumos_dia = insumos_de_pedidos(pedidos)
costo_dia = costo_de_insumos(insumos_dia) + num_desayunos * OTROS_COSTOS
ingreso_dia = num_desayunos * PRECIO_DESAYUNO
ganancia_dia = ingreso_dia - costo_dia

print("=== REPORTE DEL DÍA ===")
print("Desayunos a servir:", num_desayunos)
print("\nInsumos necesarios:")
for insumo, cantidad in insumos_dia.items():
    print(f"  {insumo}: {cantidad}")

print(f"\nCosto por desayuno: {pesos(costo_dia / num_desayunos)}")
print(f"Ingreso: {pesos(ingreso_dia)} | Costo: {pesos(costo_dia)} | Ganancia: {pesos(ganancia_dia)}")
print(f"Margen: {ganancia_dia / ingreso_dia * 100:.1f} %")
faltan = revisar_inventario(insumos_dia, inventario)
if faltan:
    print("\n⚠ ALERTA: el inventario NO alcanza:")
    for insumo, falta in faltan.items():
        print(f"  Faltan {falta} de {insumo}")
else:
    print("\n✔ El inventario alcanza para todos los pedidos.")
