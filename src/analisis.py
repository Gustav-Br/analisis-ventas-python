"""
Análisis de Ventas
Script para analizar datos de ventas desde un archivo CSV
"""

import pandas as pd
import matplotlib.pyplot as plt


# 1. Cargar datos del CSV

def cargar_datos(archivo_csv="data/ventas.csv"):
    """
    Carga los datos de ventas desde un archivo CSV

    Args:
        archivo_csv (str): Ruta al archivo CSV con los datos de ventas

    Returns:
        pd.DataFrame: DataFrame con los datos de ventas
    """

    try:
        df = pd.read_csv(archivo_csv)
        print(f"✓ Datos cargados exitosamente desde '{archivo_csv}'")
        print(f"  Total de registros: {len(df)}")
        print(f"  Columnas: {', '.join(df.columns.tolist())}")
        return df
    except FileNotFoundError:
        print(f"✗ Error: No se encontró el archivo '{archivo_csv}'")
        return None
    except (pd.errors.EmptyDataError, UnicodeDecodeError, ValueError) as e:
        print(f"✗ Error al cargar el archivo: {e}")
        return None


# 2. Calcular ventas totales por mes
def calcular_ventas_por_mes(df):
    """
    Calcula las ventas totales agrupadas por mes

    Args:
        df (pd.DataFrame): DataFrame con los datos de ventas

    Returns:
        pd.DataFrame: DataFrame con las ventas totales por mes
    """
    if df is None or df.empty:
        print("✗ Error: No hay datos para analizar")
        return None

    try:
        # Crear una copia para no modificar el DataFrame original
        df_copy = df.copy()

        # Convertir la columna fecha a datetime
        df_copy['fecha'] = pd.to_datetime(df_copy['fecha'])

        # Calcular el total de ventas (cantidad * precio) para cada fila
        df_copy['venta_total'] = df_copy['cantidad'] * df_copy['precio']

        # Agrupar por mes y año, y sumar las ventas totales
        df_copy['mes'] = df_copy['fecha'].dt.to_period('M')
        ventas_por_mes = df_copy.groupby(
            'mes')['venta_total'].sum().reset_index()
        ventas_por_mes.columns = ['mes', 'ventas_totales']

        # Formatear el mes para mejor visualización
        ventas_por_mes['mes'] = ventas_por_mes['mes'].astype(str)

        print("\n✓ Ventas totales por mes calculadas exitosamente")
        return ventas_por_mes

    except (KeyError, ValueError, TypeError) as e:
        print(f"✗ Error al calcular ventas por mes: {e}")
        return None


# 3. Determinar producto más vendido y con mayor ingresos
def producto_mas_vendido_y_mayor_ingresos(df):
    """
    Determina el producto más vendido (por cantidad) y el producto con mayor ingresos

    Args:
        df (pd.DataFrame): DataFrame con los datos de ventas

    Returns:
        dict: Diccionario con información del producto más vendido y con mayor ingresos
    """
    if df is None or df.empty:
        print("✗ Error: No hay datos para analizar")
        return None

    try:
        # Crear una copia para no modificar el DataFrame original
        df_copy = df.copy()

        # Calcular el total de ventas (cantidad * precio) para cada fila
        df_copy['venta_total'] = df_copy['cantidad'] * df_copy['precio']

        # Agrupar por producto y calcular métricas
        resumen_productos = df_copy.groupby('producto').agg({
            'cantidad': 'sum',  # Total de unidades vendidas
            'venta_total': 'sum'  # Total de ingresos
        }).reset_index()

        resumen_productos.columns = ['producto',
                                     'cantidad_total', 'ingresos_totales']

        # Producto más vendido (por cantidad)
        producto_mas_vendido = resumen_productos.loc[
            resumen_productos['cantidad_total'].idxmax()
        ]

        # Producto con mayor ingresos
        producto_mayor_ingresos = resumen_productos.loc[
            resumen_productos['ingresos_totales'].idxmax()
        ]

        resultado = {
            'mas_vendido': {
                'producto': producto_mas_vendido['producto'],
                'cantidad_total': int(producto_mas_vendido['cantidad_total']),
                'ingresos': round(producto_mas_vendido['ingresos_totales'], 2)
            },
            'mayor_ingresos': {
                'producto': producto_mayor_ingresos['producto'],
                'cantidad_total': int(producto_mayor_ingresos['cantidad_total']),
                'ingresos': round(producto_mayor_ingresos['ingresos_totales'], 2)
            }
        }

        print("\n✓ Análisis de productos completado exitosamente")
        return resultado

    except (KeyError, ValueError, TypeError) as e:
        print(f"✗ Error al analizar productos: {e}")
        return None


# 4. Graficar ventas por mes
def graficar_ventas_por_mes(ventas_por_mes, guardar=True):
    """
    Grafica las ventas totales por mes

    Args:
        ventas_por_mes (pd.DataFrame): DataFrame con columnas ['mes', 'ventas_totales']
    """
    if ventas_por_mes is None or ventas_por_mes.empty:
        return None

    plt.figure(figsize=(5, 3))
    plt.plot(
        ventas_por_mes['mes'],
        ventas_por_mes['ventas_totales'],
        marker='o'
    )

    plt.title("Ventas Totales por Mes")
    plt.xlabel("Mes")
    plt.ylabel("Ventas ($)")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()

    ruta = "outputs/ventas_por_mes.png"
    if guardar:
        plt.savefig(ruta)
        print(f"✓ Gráfico guardado: {ruta}")

    plt.show()
    return ruta


# Graficar top 5 productos por ingresos
def top_5_productos_por_ingresos(df):
    """
    Calcula el Top 5 de productos por ingresos

    Args:
        df (pd.DataFrame): DataFrame con los datos de ventas

    Returns:
        pd.DataFrame: DataFrame con los 5 productos con mayores ingresos
    """
    if df is None or df.empty:
        print("✗ No hay datos para analizar")
        return None

    df_copy = df.copy()
    df_copy['venta_total'] = df_copy['cantidad'] * df_copy['precio']

    top_5 = (
        df_copy
        .groupby('producto')['venta_total']
        .sum()
        .sort_values(ascending=False)
        .head(5)
        .reset_index()
    )

    return top_5


def graficar_top_5_productos(top_5, guardar=True):
    """
    Grafica el Top 5 de productos por ingresos
    """
    if top_5 is None or top_5.empty:
        return None

    plt.figure(figsize=(5, 3))
    plt.bar(top_5['producto'], top_5['venta_total'])

    plt.title("Top 5 Productos por Ingresos")
    plt.xlabel("Producto")
    plt.ylabel("Ingresos ($)")
    plt.xticks(rotation=30)
    plt.tight_layout()

    ruta = "outputs/top_5_productos.png"
    if guardar:
        plt.savefig(ruta)
        print(f"✓ Gráfico guardado: {ruta}")

    plt.show()
    return ruta


def generar_informe_txt(ventas_mes, productos_analisis, top_5):
    with open("reports/informe.txt", "w", encoding="utf-8") as f:
        f.write("INFORME DE ANÁLISIS DE VENTAS\n")
        f.write("=" * 40 + "\n\n")

        f.write("Ventas totales por mes:\n")
        for _, row in ventas_mes.iterrows():
            f.write(f"- {row['mes']}: ${row['ventas_totales']:.2f}\n")

        f.write("\nProducto más vendido (por cantidad):\n")
        f.write(
            f"- {productos_analisis['mas_vendido']['producto']} | "
            f"{productos_analisis['mas_vendido']['cantidad_total']} unidades | "
            f"${productos_analisis['mas_vendido']['ingresos']:.2f}\n\n"
        )

        f.write("Producto con mayor ingresos:\n")
        f.write(
            f"- {productos_analisis['mayor_ingresos']['producto']} | "
            f"{productos_analisis['mayor_ingresos']['cantidad_total']} unidades | "
            f"${productos_analisis['mayor_ingresos']['ingresos']:.2f}\n\n"
        )

        f.write("Top 5 productos por ingresos:\n")
        for _, row in top_5.iterrows():
            f.write(f"- {row['producto']}: ${row['venta_total']:.2f}\n")

    print("\n✓ Informe TXT generado en la carpeta 'reports/': informe.txt")


def generar_informe_html(ventas_mes, productos_analisis):
    html = f"""
    <html>
    <head>
        <meta charset="utf-8">
        <title>Informe de Ventas</title>
        <style>
            body {{ font-family: Arial; margin: 40px; }}
            h1 {{ color: #2c3e50; }}
            table {{ border-collapse: collapse; }}
            th, td {{ border: 1px solid #ccc; padding: 8px; }}
            th {{ background: #f2f2f2; }}
            img {{ max-width: 600px; margin: 20px 0; }}
        </style>
    </head>
    <body>

    <h1>Informe de Análisis de Ventas</h1>

    <h2>Ventas por Mes</h2>
    <table>
        <tr><th>Mes</th><th>Ventas</th></tr>
    """

    for _, row in ventas_mes.iterrows():
        html += f"<tr><td>{row['mes']}</td><td>${row['ventas_totales']:.2f}</td></tr>"

    html += f"""
    </table>

    <img src="ventas_por_mes.png">

    <h2>Producto más vendido</h2>
    <p>
        <b>{productos_analisis['mas_vendido']['producto']}</b><br>
        Cantidad: {productos_analisis['mas_vendido']['cantidad_total']}<br>
        Ingresos: ${productos_analisis['mas_vendido']['ingresos']:.2f}
    </p>

    <h2>Producto con mayor ingresos</h2>
    <p>
        <b>{productos_analisis['mayor_ingresos']['producto']}</b><br>
        Cantidad: {productos_analisis['mayor_ingresos']['cantidad_total']}<br>
        Ingresos: ${productos_analisis['mayor_ingresos']['ingresos']:.2f}
    </p>

    <img src="top_5_productos.png">

    </body>
    </html>
    """

    with open("reports/informe.html", "w", encoding="utf-8") as f:
        f.write(html)

    print("✓ Informe HTML generado en la carpeta 'reports/': informe.html")


def ejecutar_analisis():
    # Cargar los datos
    df_ventas = cargar_datos()

    if df_ventas is not None:
        # Mostrar información básica del DataFrame
        print("\n" + "="*50)
        print("Vista previa de los datos:")
        print("="*50)
        print(df_ventas.head())
        print("\n" + "="*50)
        print("Información del DataFrame:")
        print("="*50)
        print(df_ventas.info())

        # Calcular y mostrar ventas por mes
        ventas_mes = calcular_ventas_por_mes(df_ventas)
        if ventas_mes is not None:
            print("\n" + "="*50)
            print("Ventas totales por mes:")
            print("="*50)
            print(ventas_mes.to_string(index=False))

        # Determinar producto más vendido y con mayor ingresos
        productos_analisis = producto_mas_vendido_y_mayor_ingresos(df_ventas)
        if productos_analisis is not None:
            print("\n" + "="*50)
            print("Análisis de Productos:")
            print("="*50)
            print(f"\nProducto más vendido (por cantidad):")
            print(
                f"  - Producto: {productos_analisis['mas_vendido']['producto']}")
            print(
                f"  - Cantidad total: {productos_analisis['mas_vendido']['cantidad_total']} unidades")
            print(
                f"  - Ingresos: ${productos_analisis['mas_vendido']['ingresos']:.2f}")
            print(f"\nProducto con mayor ingresos:")
            print(
                f"  - Producto: {productos_analisis['mayor_ingresos']['producto']}")
            print(
                f"  - Cantidad total: {productos_analisis['mayor_ingresos']['cantidad_total']} unidades")
            print(
                f"  - Ingresos: ${productos_analisis['mayor_ingresos']['ingresos']:.2f}")

    print("\n" + "="*50)
    print("Generando gráficos...")
    print("="*50)

    # graficar_ventas_por_mes(ventas_mes)
    img_mes = graficar_ventas_por_mes(ventas_mes)
    top_5 = top_5_productos_por_ingresos(df_ventas)
    img_top = graficar_top_5_productos(top_5)

    generar_informe_txt(ventas_mes, productos_analisis, top_5)
    generar_informe_html(ventas_mes, productos_analisis)


if __name__ == "__main__":
    ejecutar_analisis()
