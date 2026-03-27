#Calcular estadisticas simples: media, mediana, moda, desviacion estandar de cada columna
#Generar una grafica de dispersion para cada columna vs. la otra (usando matplotlib)


import os
import pandas as pd
import matplotlib.pyplot as plt

# Usar la ruta absoluta para asegurar que encuentre el archivo dentro de la carpeta actual
ruta_archivo = os.path.join(os.path.dirname(__file__), "datos.csv")

try:
    datos = pd.read_csv(ruta_archivo)
except FileNotFoundError:
    print(f"Error: No se encontró el archivo en {ruta_archivo}")
    exit(1)

print("Estadísticas simples:")
print(datos.describe(include='all'))

print("\nGráfica de dispersión:")

# Para poder graficar de manera numérica, codificamos columnas categóricas
import seaborn as sns

# Ejemplo: vs. 'id' (que es numérica)
columnas = ['telefono', 'fecha_creacion', 'estatus']

for col in columnas:
    plt.figure()
    if datos[col].dtype == object:
        # Si la columna es texto/categoría, convertir a categorías
        sns.scatterplot(x=datos['id'], y=pd.factorize(datos[col])[0])
        plt.yticks(
            range(len(pd.unique(datos[col]))),
            pd.unique(datos[col])
        )
        plt.ylabel(col)
    else:
        plt.scatter(datos['id'], datos[col])
        plt.xlabel('id')
        plt.ylabel(col)
    plt.title(f'Dispersión: id vs {col}')
    plt.show()