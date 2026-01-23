"""
Script para generar un archivo CSV de muestra con datos de ventas
"""

import csv
import random
from datetime import datetime, timedelta

# Lista de productos de ejemplo
productos = [
    "Laptop", "Mouse", "Teclado", "Monitor", "Auriculares",
    "Webcam", "Tablet", "Smartphone", "Impresora", "Router",
    "Disco Duro", "Memoria USB", "Cable HDMI", "Adaptador", "Cargador"
]

def generar_fecha_aleatoria():
    """Genera una fecha aleatoria en los últimos 90 días"""
    fecha_inicio = datetime.now() - timedelta(days=90)
    dias_aleatorios = random.randint(0, 90)
    fecha = fecha_inicio + timedelta(days=dias_aleatorios)
    return fecha.strftime("%Y-%m-%d")

def generar_precio(producto):
    """Genera un precio realista según el producto"""
    precios_base = {
        "Laptop": (500, 2000),
        "Mouse": (10, 50),
        "Teclado": (20, 150),
        "Monitor": (100, 500),
        "Auriculares": (15, 200),
        "Webcam": (30, 150),
        "Tablet": (200, 800),
        "Smartphone": (300, 1200),
        "Impresora": (80, 400),
        "Router": (40, 200),
        "Disco Duro": (50, 300),
        "Memoria USB": (5, 50),
        "Cable HDMI": (5, 30),
        "Adaptador": (10, 40),
        "Cargador": (8, 35)
    }
    
    if producto in precios_base:
        min_precio, max_precio = precios_base[producto]
    else:
        min_precio, max_precio = (10, 100)
    
    return round(random.uniform(min_precio, max_precio), 2)

def generar_csv_ventas(nombre_archivo="ventas_muestra.csv", num_filas=40):
    """Genera un archivo CSV con datos de ventas de muestra"""
    
    with open(nombre_archivo, 'w', newline='', encoding='utf-8') as archivo:
        writer = csv.writer(archivo)
        
        # Escribir encabezados
        writer.writerow(['fecha', 'producto', 'cantidad', 'precio'])
        
        # Generar filas de datos
        for _ in range(num_filas):
            producto = random.choice(productos)
            cantidad = random.randint(1, 5)
            precio = generar_precio(producto)
            fecha = generar_fecha_aleatoria()
            
            writer.writerow([fecha, producto, cantidad, precio])
    
    print(f"✓ Archivo '{nombre_archivo}' generado exitosamente con {num_filas} filas de datos.")

if __name__ == "__main__":
    generar_csv_ventas("ventas_muestra.csv", 40)

