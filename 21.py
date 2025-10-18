from collections import Counter, OrderedDict

# Datos de prueba
compras = [
    "Luis", "Ana", "Luis", "Carlos", "Marta", "Ana", "Sofía",
    "Elena", "Luis", "Carlos"
]

registrados = [
    "Ana", "Carlos", "Marta", "Elena"
]

# 1. Filtrar clientes nuevos
clientes_nuevos = list(set(compras) - set(registrados))

# 2. Eliminar duplicados y mantener orden
clientes_unicos = list(OrderedDict.fromkeys(compras))

# 3. Contar cuántas veces se repite cada nombre
conteo = Counter(compras)

# 4. Crear resumen personalizado (más de una compra)
resumen = {nombre: f"Ha comprado {cantidad} veces" for nombre, cantidad in conteo.items() if cantidad > 1}

# 5. Formato final
print("Clientes nuevos no registrados:")
print(clientes_nuevos)
print("\nLista de clientes únicos:")
print(clientes_unicos)
print("\nResumen por cliente frecuente (más de 1 compra):")
print(resumen)
