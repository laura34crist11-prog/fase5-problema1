# Matriz con formato: [ID Cliente, Duración (segundos), Eventos Clics]
sesiones = [
    ["C001", 250, 12],
    ["C002", 45,  2],
    ["C003", 130, 5],
    ["C004", 200, 3],
    ["C005", 55,  10],
    ["C006", 310, 15],
    ["C007", 90,  1],
]
 
# --- MÓDULO (FUNCIÓN) DE CLASIFICACIÓN ---
def clasificar_compromiso(duracion, clics):
    """
    Clasifica el nivel de compromiso de una sesión según su duración y clics.
 
    Parámetros:
        duracion (int): Duración de la sesión en segundos.
        clics    (int): Cantidad de eventos clic registrados.
 
    Retorna:
        str: "Alto", "Bajo" o "Medio" según las reglas de negocio.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"
 
 
# --- FUNCIÓN PRINCIPAL: GENERAR INFORME ---
def generar_informe(matriz):
    """
    Recorre la matriz de sesiones, clasifica cada una y muestra el informe.
 
    Parámetro:
        matriz (list): Lista de listas con datos de sesiones.
    """
    print("=" * 50)
    print("  INFORME DE NIVEL DE COMPROMISO POR SESIÓN")
    print("=" * 50)
    print(f"{'ID Cliente':<12} {'Duración (s)':<15} {'Clics':<8} {'Nivel'}")
    print("-" * 50)
 
    for fila in matriz:
        id_cliente = fila[0]
        duracion   = fila[1]
        clics      = fila[2]
        nivel      = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12} {duracion:<15} {clics:<8} {nivel}")
 
    print("=" * 50)
    print("Fin del informe.")
 
 
# --- PUNTO DE ENTRADA ---
generar_informe(sesiones)
