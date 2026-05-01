import pandas as pd


# Cargar los datos limpios
clientes = pd.read_csv("data/clientes_limpios.csv")
ventas = pd.read_csv("data/ventas_limpias.csv")

#Paso 1 .loc y .iloc
#:loc se usa para seleccionar filas y columnas por etiquetas.
print("LOC- primeras 5 filas columnas producto y total")
print(ventas.loc[0:5, ["producto", "total"]])

#:iloc se usa para seleccionar filas y columnas por posición.
print("\nILOC - primeras 5 filas, primeras 3 columnas")
print(ventas.iloc[0:5, 0:3])

#PASO 2 groupby()
#gropuby agrupa por categoria y luego suma el total de cada categoria
print("\nVentas por categoria")
print(ventas.groupby("categoria")["total"].sum())  


# PASO 3 Split y Combine
#split() se usa para dividir una cadena en partes. groupby()
#combine() se usa para combinar partes en una cadena. get_group()
grupo = ventas.groupby("canal")
ventas_online = grupo.get_group("Online") #trae solo las ventas del canal online.
print("\nVentas canal Online")
print(ventas_online.shape) #muestra 35 ventas online y 10 columnas de la tabla siguen iguales


# PASO 4 merge()
#merge() se usa para combinar dos DataFrames en función de una columna común.
df = pd.merge(ventas, clientes, on="id_cliente")
print("\nMerge ventas + clientes") # muestra nueva tabla unida por id_cliente.
print(df.shape) # muestra 68 filas de ventas Y 20 columnas sin duplicar ID clientes.
print(df.head()) # muestra primeras 5 filas de la nueva tabla unida con 20 columas de dos tablas.

# PASO 5 concat()
# concat() #se una para apilar DataFrames verticalmente (uno debajo del otro) o horizontalmente (uno al lado del otro).
# no se concatena ventas con clientes porque el nombre de la columna no coincide. saldria NaN.
df_total = pd.concat([ventas, ventas]) # ventas con ventas, concatena la tabla de ventas con ella misma, duplicando las filas.
print("\nConcat (ventas duplicado)")
print(df_total.shape) # muestra 136 filas de ventas con sus 10 columnas.
