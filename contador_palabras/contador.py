# 1. Pirle al usuario la ruta de un archivo de texto
#2. Leer el contenido del archivo
#3. Separar en palabras
#4. Contar el total de palabras
#5. (Opcional) Mostrar las 10 palabras más frecuentes y su conteo

archivo = input("Ingrese la ruta del archivo: ")
import re
from collections import Counter

try:
    with open(archivo, 'r', encoding='utf-8') as file:
        texto = file.read()
except FileNotFoundError:
    print(f"Error: el archivo {archivo} no fue encontrado")
    exit(1)

# Separar el contenido en palabras (usando solo caracteres alfanuméricos como palabras)
palabras = re.findall(r'\w+', texto.lower())
total_palabras = len(palabras)
print(f"Total de palabras: {total_palabras}")

contador = Counter(palabras)
mas_comunes = contador.most_common(10)
print("\nLas palabras más frecuentes:")
for palabra, conteo in mas_comunes:
    print(f"{palabra}: {conteo}")
