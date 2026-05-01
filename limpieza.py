import pandas as pd

# Cargar los datos
ventas = pd.read_csv("data/ventas.csv")
clientes = pd.read_csv("data/cliente.csv")


print("ANTES - Nulos clientes")
print(clientes.isnull().sum()) #.isnull() devuelve un df con true en la posicion de los valores nulos
                               
print("ANTES - Nulos ventas")
print(ventas.isnull().sum())  #.sum() suma los valores true por columna, dando el total de nulos por columna

# PASO 1  VALORES NULOS
clientes_sin_nulos = clientes.dropna()  # elimina filas con nulos
print("DESPUES - Nulos clientes")
print(clientes_sin_nulos.isnull().sum())

clientes["edad"] = clientes["edad"].fillna(0)  # rellena nulos con 0 celdas vacias con el valor indicado 0
print(clientes["edad"].isnull().sum())  
print(clientes["edad"])  # muestra la columna completa con el 0 reemplazado en fila 3 que antes era vacia/nulo.

# PASO 2 DUPLICADOS
print("ANTES - Duplicados")
print(clientes.duplicated().sum()) #nota: existe un duplicado en Clientes pero cambia puntuacion en salario


clientes = clientes.drop_duplicates()
print("DESPUES  Duplicados")
print(clientes.duplicated().sum())  

#Paso 3 CORRECCION DE TIPOS

print("ANTES - Tipos de datos")
print(clientes[["edad", "salario"]].dtypes)

clientes["edad"] = pd.to_numeric(clientes["edad"], errors="coerce")
clientes["salario"] = pd.to_numeric(clientes["salario"], errors="coerce")

print("DESPUES - Tipos de datos ")
print(clientes[["edad", "salario"]].dtypes)

#paso 4 LIMPIEZA DE TEXTO
print("ANTES - Texto letras mayusculas, minusculas, espacios")
print(clientes[["ciudad", "activo"]].head(10))

clientes["ciudad"] = clientes["ciudad"].str.strip().str.title()
clientes["activo"] = clientes["activo"].str.upper()

print(" DESPUES - Texto corregido SI NO, primeras 10 filas")
print(clientes[["ciudad", "activo"]].head(10))

# PASO 5 FECHAS
print("ANTES - Tipo de fecha ")
print(clientes["fecha_registro"].dtype)
print(ventas["fecha_venta"].dtype)

clientes["fecha_registro"] = pd.to_datetime(clientes["fecha_registro"],errors="coerce")  # convierte a formato fecha, si no puede convertir deja un valor nulo (NaT)
ventas["fecha_venta"] = pd.to_datetime(ventas["fecha_venta"],errors="coerce")  # convierte a formato fecha, si no puede convertir deja un valor nulo (NaT)

print("DESPUES - Tipo de fecha pasa de texto a formato fecha")
print(clientes["fecha_registro"].dtype)
print(ventas["fecha_venta"].dtype)
print(clientes["fecha_registro"].head(10)) # muestra las primeras 10 filas de la columna fecha_registro con el nuevo formato de fecha.

#se genera un nuevo archivo csv con los datos limpios, sin el indice original de cada tabla.
clientes.to_csv("data/clientes_limpios.csv", index=False)
ventas.to_csv("data/ventas_limpias.csv", index=False)
print("Archivos limpios guardados en carpeta data")