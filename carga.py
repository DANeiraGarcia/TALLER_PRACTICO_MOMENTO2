import pandas as pd


# Paso 2 Leer los archivos CSV como DataFrames
ventas = pd.read_csv("data/ventas.csv")        # ventas es un DataFrame que contiene los datos de ventas
print(ventas)                                 # Imprime el DataFrame de ventas para verificar su contenido
clientes = pd.read_csv("data/cliente.csv")     

# Paso 3 Leer solo columnas específicas con usecols
ventas_reducido = pd.read_csv("data/ventas.csv", usecols=["producto", "total"]) # ventas_reducido es un DataFrame que contiene solo las columnas "producto" y "total" del archivo ventas.csv
print(ventas_reducido)

# Paso 4 Explorar estructura de los DataFrames
#.shape devuelve cantidad de filas y columnas en una tupla (filas, columnas)
print("Ventas:", ventas.shape)  

# info() se usa para obtener información sobre el DataFrame, 
# como el número de filas, columnas, tipos de datos y memoria utilizada.
print(clientes.info())

#describe()se usa para obtener estadísticas descriptivas de las columnas numéricas del DataFrame, 
#como la media, desviación estándar, valores mínimos y máximos.
print(ventas.describe())

# Paso 5 Acceso a las Columnas
print(ventas.total)
print(clientes.edad)

# Paso 6 indexacion
ventas.index = ventas.id_venta