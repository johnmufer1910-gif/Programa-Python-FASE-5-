# RESTAURANTE JM
# =========================
# MENU DE RESTAURANTE
# =========================

# Matriz
# ==================================
# MENU DEL RESTAURANTE
# [Nombre, Categoria, Precio Base]
# ==================================

munu = [
    ["Empanada", "Comida Rapida", 2500],
    ["Ensalada de Frutas", "Comida Rapida", 22000],
    ["Carne a la LLanera", "Ejecutivos", 45000],
    ["Pechuga a la Plancha", "Ejecutivos", 38000],
    ["Cazuela de Mariscos", "Especial", 58000],
    ["Almuezo del Dia", "Corriente", 16000]
]

# Modulo de funciones
# ======================================
# FUNCION PARA CALCULAR EL PRECIO FINAL
# ======================================

def calcular_precio_final(categoria_producto, precio_base, categoria_objetivo, umbral):
    """
    Aplicar 15% de descuneto si:
    - El producto pertenece a la categoria objetivo
    -El precio es mayor al umbral
    """

    if categoria_producto == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return round(precio_final, 2)

# Logica de negocio
# =====================================
# CONFIGURACION DE LA PROMOCION
# =====================================

categoria_objetivo = "Ejecutivos"
umbral_precio = 35000

# Salida
# =====================================
# MOSTRAR RESULTADOS
# =====================================

print("====MENU DEL RESTAURANTE JM====\n")

for producto in munu:
    
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(
        categoria, 
        precio_base,
        categoria_objetivo,
        umbral_precio
        )
    
    print(f"Producto: {nombre}")
    print(f"Categoria: {categoria}")
    print(f"Precio Base: ${precio_base}")
    print(f"Precio Final: ${precio_final}")
    print("-------------------------------")
