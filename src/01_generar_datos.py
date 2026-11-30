"""
Genera datos SINTÉTICOS de una línea de llenado y los guarda en DuckDB.
No contiene datos de ninguna empresa. Sirve de base para la práctica de SQL
y luego para el Proyecto 1 (SPC + Gage R&R + tablero).

Uso:
    pip install duckdb pandas numpy
    python 01_generar_datos.py
Crea: llenado.duckdb  (tablas: productos, lineas, pesajes)
"""
import numpy as np
import pandas as pd
import duckdb

rng = np.random.default_rng(42)

productos = pd.DataFrame({
    "producto_id": ["P01", "P02", "P03", "P04", "P05"],
    "nombre": ["Néctar durazno 330 ml", "Néctar manzana 330 ml", "Jugo naranja 1 L",
               "Bebida té limón 500 ml", "Néctar pera 1 L"],
    "peso_nominal_g": [340.0, 340.0, 1030.0, 515.0, 1030.0],
    "lie_g": [335.0, 335.0, 1020.0, 508.0, 1020.0],   # límite inferior de especificación
    "lse_g": [348.0, 348.0, 1045.0, 525.0, 1045.0],   # límite superior de especificación
    "precio_kg_usd": [1.10, 1.05, 0.95, 0.80, 1.00],
})

lineas = pd.DataFrame({
    "linea_id": ["L1", "L2", "L3"],
    "descripcion": ["Llenadora rotativa 24 válvulas", "Llenadora rotativa 16 válvulas", "Llenadora lineal"],
    "anio_instalacion": [2012, 2018, 2021],
})

# Qué productos corre cada línea y su sesgo/variación (L1 vieja: más variación y sobrellenado)
config = {
    "L1": {"productos": ["P01", "P02", "P05"], "sesgo": 2.5, "sd_factor": 1.6},
    "L2": {"productos": ["P01", "P03", "P04"], "sesgo": 1.0, "sd_factor": 1.0},
    "L3": {"productos": ["P03", "P04", "P05"], "sesgo": 0.3, "sd_factor": 0.8},
}
operadores = ["OP-01", "OP-02", "OP-03", "OP-04", "OP-05", "OP-06"]

filas = []
fechas = pd.date_range("2026-08-01", "2026-10-30", freq="D")
for fecha in fechas:
    for turno, hora_ini in [("A", 6), ("B", 14), ("C", 22)]:
        for linea, cfg in config.items():
            producto = rng.choice(cfg["productos"])
            prod = productos.set_index("producto_id").loc[producto]
            sd_base = (prod.lse_g - prod.lie_g) / 8
            operador = rng.choice(operadores)
            # deriva: en L1 el sesgo crece en octubre (desgaste de válvulas)
            deriva = 2.0 if (linea == "L1" and fecha.month == 10) else 0.0
            for muestra in range(5):  # 5 muestras por turno, cada ~90 min
                ts = fecha + pd.Timedelta(hours=hora_ini) + pd.Timedelta(minutes=90 * muestra
                     + int(rng.integers(0, 15)))
                peso = rng.normal(prod.peso_nominal_g + cfg["sesgo"] + deriva,
                                  sd_base * cfg["sd_factor"])
                filas.append((ts, linea, producto, turno, operador, muestra + 1, round(peso, 1)))

pesajes = pd.DataFrame(filas, columns=["fecha_hora", "linea_id", "producto_id", "turno",
                                       "operador", "muestra", "peso_neto_g"])
# Defectos de calidad de datos intencionales, para practicar limpieza
nulos = rng.choice(pesajes.index, size=25, replace=False)
pesajes.loc[nulos, "peso_neto_g"] = np.nan
pesajes = pd.concat([pesajes, pesajes.sample(10, random_state=1)], ignore_index=True)  # duplicados
pesajes.insert(0, "pesaje_id", range(1, len(pesajes) + 1))

con = duckdb.connect("llenado.duckdb")
for nombre, df in {"productos": productos, "lineas": lineas, "pesajes": pesajes}.items():
    con.execute(f"CREATE OR REPLACE TABLE {nombre} AS SELECT * FROM df")
print(con.execute("SELECT 'pesajes' t, COUNT(*) n FROM pesajes UNION ALL "
                  "SELECT 'productos', COUNT(*) FROM productos UNION ALL "
                  "SELECT 'lineas', COUNT(*) FROM lineas").fetchdf())
con.close()
print("Listo: llenado.duckdb")
