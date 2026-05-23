# Función para clasificar el compromiso del cliente
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# Matriz de datos
datos = [
    [101, 200, 10],
    [102, 50, 2],
    [103, 120, 5],
    [104, 300, 15],
    [105, 80, 1]
]

print("INFORME DE COMPROMISO DE CLIENTES")
print("----------------------------------")

# Recorrer la matriz
for cliente in datos:
    id_cliente = cliente[0]
    duracion = cliente[1]
    clics = cliente[2]

    resultado = clasificar_compromiso(duracion, clics)

    print("Cliente", id_cliente, "->", resultado)
    