juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
}
inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
}
def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1.Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")

# ---Funciones de Validacion---
def validar_vacio_(dato): return len(dato.strip()) > 0
def validar_clasificacion(dato): return dato.upper() in ['E','T','M']
def validar_precio(p): return isinstance(p, int) and p < 0
def validar_stock(s): return  isinstance(s, int) and s >=0

#----Funciones de Logica---
def stock_por_plataforma(plataforma):
    total=0
    for codigo, datos in juegos.items():
        if datos[1].lower() == plataforma.lower():
            total+= inventario[codigo][1]
    print(f"El total de stock disponible es: {total}")
def busqueda_precio(p_min, p_max):
    resultados = []
    for codigo, datos in inventario.items():
        precio = datos[0]
        stock = datos[1]
        if (p_min <= precio <= p_max):
            resultados = []
            for codigo, datos in inventario.items():
                precio = datos [0]
                stock = datos [1]
                if p_min <= precio <= p_max and stock > 0:
                    titulo = juegos[codigo][0]
                    resultados.append(f"{titulo}--{codigo}")
    if not resultados:
        print("No hay juegos en ese rango de precios.")
    else:
        print("Los juegos encontrados son:", sorted(resultados))
def actualizar_precio(codigo, nuevo_precio):
    codigo = codigo.upper()
    if codigo in inventario:
        inventario[codigo][0] = nuevo_precio
        return True
    return False
def eliminar_juego(codigo):
    codigo = codigo.upper()
    if codigo in juegos:
        del juegos[codigo]
        del inventario[codigo]
        return True
    return False

#---Programa principal---
def menu():
    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Stock por plataforma\n2. Busqueda de juegos por rango de precio\n3. Actualizar precio de juego\n4. Agregar juegos\n5. Eliminar juego\n6. Salir")
        op = input("Ingrese opcion:")
        if op == '1':
            plat = input("Ingrese plataforma a consultar:")
            stock_por_plataforma(plat)
        elif op == '2':
            try:
                p1 = int(input("Ingrese precio minimo:"))
                p2 = int(input("Ingrese precio maximo:"))
                busqueda_precio(p1, p2)
            except ValueError:
                print("Debe ingresar valores enteros")
        elif op == '3':
            while True:
                cod = input("Ingrese codigo del juego:")
                try:
                    nuevo_p = int(input("Ingrese nuevo precio:"))
                    if actualizar_precio(cod, nuevo_p):
                        print("Precio actualizado")
                    else:
                        print("El codigo no existe")
                except:
                    print("Error en el precio")
                if input("Desea actualizar otro precio s/n?:").lower() != 's': break
                elif op == '4':
#---Implementacion abreviada de ingreso y validacion---
                    cod = input("Codigo: ").upper()
                    if cod in juegos: print("El codigo ya existe")
                    else:
                        titulo = input("Titulo:")
                    if validar_vacio_(titulo):
# (Aqui continuaras solicitando el resto y validando con las funciones...)
                        print("Juego agregado")
                    elif op == '5':
                        cod = input("Ingrese codigo:")
                    if eliminar_juego(cod): print("Juego eliminado")  
                    else: print("El codigo no existe")
                elif op == '6':
                    print("Programa finalizado.")
        break
    else:
        print("Debe seleccionar una opcion valida")
if __name__== "__main__":
    menu()