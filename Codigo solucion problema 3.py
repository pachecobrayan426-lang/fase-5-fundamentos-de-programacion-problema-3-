# =====================================================================
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
# Problema Seleccionado: Problema 3 - Auditoría de Inventario
# Enfoque: Programación Estructurada
# =====================================================================

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Módulo (función) encargado de calcular la cantidad exacta a pedir 
    para un artículo basándose en la lógica de negocio.
    """
    # Lógica de Negocio:
    # Si el Stock Actual es menor al Stock Mínimo, se pide la diferencia
    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    # Si el Stock Actual es suficiente (mayor o igual), la cantidad es cero
    else:
        cantidad_a_pedir = 0
        
    return cantidad_a_pedir


def generar_informe_auditoria(matriz_inventario):
    """
    Módulo principal encargado de recorrer la matriz de datos,
    invocar la lógica de cálculo e imprimir los resultados en pantalla.
    """
    print("=" * 60)
    print("        INFORME DE AUDITORÍA Y PEDIDOS DE REABASTECIMIENTO")
    print("=" * 60)
    print(f"{'Artículo':<25}{'Stock Act.':<12}{'Stock Mín.':<12}{'Cantidad a Pedir'}")
    print("-" * 60)
    
    # Recorrer la matriz fila por fila (artículo por artículo)
    for articulo in matriz_inventario:
        # Extraer los datos de las columnas según el formato:
        # [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        
        # Invocar la función que procesa la lógica de negocio
        cantidad_solicitada = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        
        # Mostrar el formato de salida requerido
        print(f"{nombre:<25}{stock_actual:<12}{stock_minimo:<12}{cantidad_solicitada}")
        
    print("=" * 60)


def main():
    """
    Función de control de inicio del programa. 
    Define los datos iniciales y arranca el proceso.
    """
    # REQ-01: Inicializar la matriz con al menos 5 artículos
    # Formato de sublistas: [Código, Nombre, Stock Actual, Stock Mínimo]
    inventario = [
        ["ART01", "Arroz Diana 1kg", 15, 50],
        ["ART02", "Aceite Gourmet 1L", 42, 30],
        ["ART03", "Pasta Doria 500g", 8, 25],
        ["ART04", "Leche Alquería 1L", 60, 40],
        ["ART05", "Azúcar Incauca 1kg", 5, 20]
    ]
    
    # Ejecutar la auditoría de la matriz
    generar_informe_auditoria(inventario)


# Punto de entrada estándar para la ejecución estructurada en Python
if __name__ == "__main__":
    main()