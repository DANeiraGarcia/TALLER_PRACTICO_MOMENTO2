import pandas as pd

# Cargar los datos limpios
clientes = pd.read_csv("data/clientes_limpios.csv")
ventas = pd.read_csv("data/ventas_limpias.csv")

# 1.Que categoria genera mas ingresos?
print("1. Categoría con más ingresos")
#agrupo por categoría y sumo el total de cada categoria,mostrando cual categoria genera mas ingresos.
print(ventas.groupby("categoria")["total"].sum()) 

# 2.Que canal vende mas?
print("\n2. Canal que mas vende ")
print(ventas.groupby("canal")["total"].sum()) #agrupo por canal y sumo el total de cada canal, mostrando cual canal vende mas.

# 3.Clientes con mayor salario compran mas?
print("\n3. Salario vs Total compras")
df = pd.merge(ventas, clientes, on="id_cliente")  #une las tablas ventas y clientes por la columna id_cliente.
resultado = df.groupby(["id_cliente","salario"])["total"].sum().reset_index() # agrupo por id y salario.
print(resultado.sort_values("total", ascending=False).head()) #muestro en orden ascendente.

# 4.Que metodo de pago es mas usado?
print("\n4.Metodo de pago mas usado")
#value_counts() se usa para contar la cantidad de ocurrencias
#de cada categoría en una columna, mostrando cual método de pago es más usado.
print(ventas["metodo_pago"].value_counts()) 

# 5. Top 5 clientes con mas compras
print("\n5.Top 5 clientes con más compras")
#agrupo por id_cliente y summo el total de cada cliente ordenado ascendiente mostrando solo 5.
print(ventas.groupby("id_cliente")["total"].sum().sort_values(ascending=False).head(5))