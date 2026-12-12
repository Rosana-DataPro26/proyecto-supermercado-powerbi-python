import numpy as np
import pandas as pd

np.random.seed(42)

# 1. MAESTRO DE PRODUCTOS (Con las 14 categorías exactas)
categorias = [
    "Frescos",
    "Frutas y verduras",
    "Carnicería",
    "Almacén",
    "Bebidas",
    "Desayuno",
    "Congelados",
    "Limpieza",
    "Perfumería",
    "Bebés y niños",
    "Mascotas",
    "Deco para el hogar",
    "Electro Hogar",
    "Jardín",
]

sucursales = [
    "SUC-01 Centro",
    "SUC-02 Norte",
    "SUC-03 Oeste",
    "SUC-04 Sur",
]

productos = []
for i in range(1, 141):  # 10 productos por cada una de las 14 categorías
  cat = categorias[(i - 1) // 10]
  costo = round(np.random.uniform(500, 45000), 2)
  # Electro Hogar y Deco tienen precios más altos; Frescos/Almacén rotación más alta
  if cat in ["Electro Hogar", "Deco para el hogar", "Jardín"]:
    costo = round(np.random.uniform(15000, 180000), 2)
  precio = round(costo * np.random.uniform(1.25, 1.65), 2)
  stock_min = np.random.randint(15, 60)

  productos.append({
      "id_producto": f"PROD-{i:03d}",
      "nombre_producto": f"Artículo {cat[:4].upper()}-{i:03d}",
      "categoria": cat,
      "costo_unitario": costo,
      "precio_venta": precio,
      "stock_minimo_gondola": stock_min,
  })

df_productos = pd.DataFrame(productos)
df_productos.to_csv("maestro_productos.csv", index=False, encoding="utf-8-sig")

# Fechas de operación (3 meses: Septiembre a Noviembre 2026)
fechas = pd.date_range(start="2026-09-01", end="2026-11-30", freq="D")

# 2. LOGÍSTICA Y DESPACHOS (Centro de Distribución -> Sucursales)
despachos = []
transportistas = ["TransRuta SA", "LogiExpress", "FrioSur Logística", "NorteCargo"]

for idx in range(1, 2501):
  f_pedido = np.random.choice(fechas)
  f_pedido_dt = pd.to_datetime(f_pedido)
  f_pactada = f_pedido_dt + pd.Timedelta(days=2)
  # Simular entregas a tiempo (0 días extra) y retrasos (1 a 4 días extra)
  retraso = np.random.choice([0, 0, 0, 1, 2, 4], p=[0.55, 0.15, 0.10, 0.10, 0.06, 0.04])
  f_real = f_pactada + pd.Timedelta(days=int(retraso))

  prod = df_productos.sample(1).iloc[0]
  cant_pedida = np.random.randint(20, 150)
  # Simular entregas incompletas en un 15% de los casos
  cant_entregada = (
      cant_pedida
      if np.random.rand() > 0.15
      else int(cant_pedida * np.random.uniform(0.6, 0.9))
  )

  # Introducir "suciedad" realista para limpiar en Power Query:
  # - Formatos de fecha mezclados
  f_real_str = (
      f_real.strftime("%Y-%m-%d")
      if idx % 2 == 0
      else f_real.strftime("%d/%m/%Y")
  )
  # - Espacios en blanco y mayúsculas desprolijas en sucursal
  suc = np.random.choice(sucursales)
  if idx % 7 == 0:
    suc = f"  {suc.lower()} "

  despachos.append({
      "id_despacho": f"DESP-{idx:05d}",
      "fecha_pedido": f_pedido_dt.strftime("%Y-%m-%d"),
      "fecha_entrega_pactada": f_pactada.strftime("%Y-%m-%d"),
      "fecha_entrega_real": f_real_str,
      "sucursal": suc,
      "transportista": np.random.choice(transportistas),
      "id_producto": prod["id_producto"],
      "unidades_pedidas": cant_pedida,
      "unidades_entregadas": cant_entregada,
      "costo_flete": round(np.random.uniform(1200, 8500), 2),
  })

df_despachos = pd.DataFrame(despachos)
# Agregar 35 filas duplicadas intencionales
df_despachos = pd.concat(
    [df_despachos, df_despachos.sample(35)], ignore_index=True
)
df_despachos.to_csv("logistica_despachos.csv", index=False, encoding="utf-8-sig")

# 3. VENTAS POS Y STOCK EN GÓNDOLA (Excel con errores de sistema)
ventas = []
for idx in range(1, 4501):
  f_venta = pd.to_datetime(np.random.choice(fechas))
  prod = df_productos.sample(1).iloc[0]
  suc = np.random.choice(sucursales)

  # Dar más volumen de ventas a Bebidas, Almacén y Frescos para que lideren
  if prod["categoria"] in ["Bebidas", "Almacén", "Frescos", "Carnicería"]:
    u_vendidas = np.random.randint(5, 45)
  else:
    u_vendidas = np.random.randint(1, 20)

  # Simular escenarios de stock en góndola: faltante (0 o < mínimo), normal o sobrestock (>120)
  escenario_stock = np.random.choice(
      ["faltante", "normal", "sobrestock"], p=[0.22, 0.53, 0.25]
  )
  if escenario_stock == "faltante":
    stock_gondola = np.random.randint(0, prod["stock_minimo_gondola"])
  elif escenario_stock == "sobrestock":
    stock_gondola = np.random.randint(120, 300)
  else:
    stock_gondola = np.random.randint(prod["stock_minimo_gondola"], 119)

  # Introducir "suciedad" realista para Power Query:
  # - Stock negativo por error de caja (-3, -1)
  if idx % 45 == 0:
    stock_gondola = -np.random.randint(1, 5)
  # - Nulos en unidades vendidas
  if idx % 60 == 0:
    u_vendidas = np.nan
  # - Categoría escrita sin tilde o con espacios en la tabla transaccional
  cat_sucia = prod["categoria"]
  if idx % 10 == 0:
    cat_sucia = cat_sucia.replace("é", "e").replace("í", "i").upper()

  ventas.append({
      "id_ticket": f"TKT-{idx:06d}",
      "fecha_venta": f_venta.strftime("%Y-%m-%d"),
      "sucursal": suc,
      "id_producto": prod["id_producto"],
      "categoria_reportada": cat_sucia,
      "unidades_vendidas": u_vendidas,
      "stock_final_gondola": stock_gondola,
  })

df_ventas = pd.DataFrame(ventas)
df_ventas.to_excel("ventas_pos_gondola.xlsx", index=False, sheet_name="POS_Raw")

print("¡Archivos crudos generados con éxito!")
print("1. maestro_productos.csv")
print("2. logistica_despachos.csv")
print("3. ventas_pos_gondola.xlsx")