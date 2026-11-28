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
Con los pedidos de hoy: insumos necesarios, costo por desayuno, ganancia, margen y alerta de inventario.


## 6.Escenarios de ocupacion
Supuesto: en cualquier escenario, los huéspedes piden en la misma proporción que hoy. Así, los insumos del escenario son los de hoy multiplicados por un factor (desayunos del escenario ÷ desayunos de hoy). Los insumos se redondean **hacia arriba** porque no se pueden comprar fracciones.
    }

escenarios = {"Baja (30 %)": 0.3, "Media (60 %)": 0.6, "Llena (100 %)": 1.0}
resultados = {nombre: escenario(ocupacion) for nombre, ocupacion in escenarios.items()}

## 7. Resultados y limitaciones

*Qué muestran los resultados:*

- Al pasar de ocupación baja (30 %, 12 desayunos) a ocupación llena (100 %, 40 desayunos), la ganancia diaria sube de 219.210 a 735.780 (un aumento de $516.570), manteniendo un margen cercano al 57 % en los tres escenarios.
- En ocupación baja (30 %) no hay faltantes, pero el inventario empieza a quedarse corto en ocupación media (60 %, falta 1 insumo) y aún más en ocupación llena (100 %, faltan 2 insumos).
- Los primeros insumos a reponer son los huevos (se necesitan 48 en ocupación media y 80 en ocupación llena frente a 40 disponibles hoy, faltando 8 y 40 unidades respectivamente) y las salchichas (se necesitan 40 en ocupación llena frente a 30 disponibles hoy, faltando 10 unidades).

*Limitaciones:*

- Los precios, el inventario y los pedidos son valores de referencia, no datos reales de un hotel.
- Se supone que en todos los escenarios los huéspedes piden en la misma proporción que en el día de ejemplo.
- No se consideran desperdicios, vencimientos ni variaciones de precio de los insumos.
- Todos los huéspedes de una habitación piden lo mismo.

*Cómo adaptarlo a otro hotel:* cambiar `PRECIO_DESAYUNO`, `OTROS_COSTOS`, `HABITACIONES`, `RECETAS`, `COSTOS`, `inventario` y la lista `pedidos` en las secciones 2 y 3, y volver a ejecutar todo.

## 8. Uso de inteligencia artificial

**Herramientas utilizadas:** Claude

**Para qué tareas:** Guía para la estructura del código, optimización del código y detección de errores o inconsistencias.

