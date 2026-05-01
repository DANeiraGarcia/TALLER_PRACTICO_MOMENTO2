import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Cargar datos limpios
clientes = pd.read_csv("data/clientes_limpios.csv")
ventas = pd.read_csv("data/ventas_limpias.csv")

# GRAFICO 1 Ventas por categoría (matplotlib)
# agrupa por categoria y suma el total de cada categoria, luego lo grafica con un grafico de barras.
ventas.groupby("categoria")["total"].sum().plot(kind="bar") 
plt.title("Ventas por categoría")                     # pone el titulo del grafico
plt.tight_layout()                                    # ajusta margen para no cortar etiquetas.
plt.show()                                            # muestra el grafico



# GRAFICO 2 Método de pago (seaborn)
#countplot() se usa para contar la cantidad de ocurrencias de cada categoría en una columna
# y graficarlo como un gráfico de barras.
sns.countplot(data=ventas, x="metodo_pago")                         
plt.show()                                 #muestra la imagen.
                             

# GRAFICO 3 Salario vs Puntaje (seaborn)
#scatterplot() se usa para crear un gráfico de dispersión que muestra 
#la relación entre dos variables numéricas(salario y puntaje).
sns.scatterplot(data=clientes, x="salario", y="puntaje")
plt.title("Relación salario vs puntaje")                 # pone el titulo del grafico
plt.show()                                               # muestra el grafico