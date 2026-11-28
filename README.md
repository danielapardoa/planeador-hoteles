# planeador-hoteles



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



## 5. Reporte del día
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


## 6.Escenarios de ocupacion
personas_por_habitacion = num_desayunos / len(pedidos)    # promedio del día

def escenario(ocupacion):
    """Calcula todo para una ocupación (0 a 1)."""
    desayunos = round(HABITACIONES * ocupacion * personas_por_habitacion)
    factor = desayunos / num_desayunos
    insumos = {}
    for insumo, cantidad in insumos_dia.items():
        insumos[insumo] = math.ceil(cantidad * factor)
    costo = costo_de_insumos(insumos) + desayunos * OTROS_COSTOS
    ingreso = desayunos * PRECIO_DESAYUNO
    return {
        "desayunos": desayunos,
        "insumos": insumos,
        "costo": costo,
        "ingreso": ingreso,
        "ganancia": ingreso - costo,
        "faltantes": revisar_inventario(insumos, inventario),
    }

escenarios = {"Baja (30 %)": 0.3, "Media (60 %)": 0.6, "Llena (100 %)": 1.0}
resultados = {nombre: escenario(ocupacion) for nombre, ocupacion in escenarios.items()}
