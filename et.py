
def mostrar_menu():
    print("========== MENU PRINCIPAL ==========")
    print("1. Stock por categoria")
    print("2. Busqueda de medicamentos por rango de precio")
    print("3. Actualizar precio de un medicamento")
    print("4. Agregar medicamento")
    print("5. Eliminar medicamento")
    print("6. Salir")
    print("=====================================")
def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opcion: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opcion valida")
        except ValueError:
            print("Debe seleccionar una opcion valida")
def stock_categoria(medicamentos, inventario, categoria):
    total = 0
    for codigo in medicamentos:
        cat_actual = medicamentos[codigo][2]
        if cat_actual.lower() == categoria.lower():
            total += inventario[codigo][1]
    print(f"Stock total en '{categoria}': {total}")
def busqueda_precio(medicamentos, inventario, p_min, p_max):
    resultados = []
    for codigo in inventario:
        precio = inventario[codigo][0]
        stock = inventario[codigo][1]
        if p_min <= precio <= p_max and stock != 0:
            nombre = medicamentos[codigo][0]
            resultados.append(f"{nombre}--{codigo}")
    resultados.sort()
    if resultados:
        for item in resultados:
            print(item)
    else:
        print("No hay coincidencias")
def buscar_codigo(diccionario, codigo):
    return codigo in diccionario
def actualizar_precio(inventario, codigo, nuevo_precio):
    if buscar_codigo(inventario, codigo):
        inventario[codigo][0] = nuevo_precio
        return True
    else:
        return False
def validar_texto(valor):
    return valor.strip() != ""
def validar_receta(receta):
    return receta in ("L", "R", "C")
def validar_refrigerado(valor):
    return valor.lower() in ("s", "n")
def validar_entero_positivo(valor):
    return valor.isdigit() and int(valor) > 0
def validar_entero_no_negativo(valor):
    return valor.isdigit()
def agregar_medicamento(medicamentos, inventario, codigo, nombre, laboratorio,
                        categoria, receta, refrigerado, proveedor, precio, stock):
    if codigo in medicamentos:
        return False
    medicamentos[codigo] = [nombre, laboratorio, categoria, receta, refrigerado, proveedor]
    inventario[codigo] = [precio, stock]
    return True
def eliminar_medicamento(medicamentos, inventario, codigo):
    if buscar_codigo(medicamentos, codigo):
        del medicamentos[codigo]
        del inventario[codigo]
        return True
    else:
        return False
medicamentos = {
    "M001": ["Paracetamol 500", "GenLab", "analgesico", "L", False, "DistribSur"],
    "M002": ["Amoxicilina 750", "BioFarma", "antibiotico", "R", False, "NorteMed"],
    "M003": ["Insulina NPH", "VidaCorp", "hormonal", "C", True, "FrioPharma"],
}

inventario = {
    "M001": [1290, 40],
    "M002": [5990, 0],
    "M003": [18990, 6],
}

opcion = 0
while opcion != 6:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        categoria = input("Ingrese la categoria: ")
        stock_categoria(medicamentos, inventario, categoria)

    elif opcion == 2:
        try:
            p_min = int(input("Ingrese precio minimo: "))
            p_max = int(input("Ingrese precio maximo: "))
            busqueda_precio(medicamentos, inventario, p_min, p_max)
        except ValueError:
            print("Debe ingresar valores enteros")

    elif opcion == 3:
        continuar = "s"
        while continuar == "s":
            codigo = input("Ingrese codigo: ").upper()
            try:
                nuevo_precio = int(input("Ingrese nuevo precio: "))
                if nuevo_precio <= 0:
                    print("El precio debe ser un entero positivo")
                elif actualizar_precio(inventario, codigo, nuevo_precio):
                    print("Precio actualizado")
                else:
                    print("El codigo no existe")
            except ValueError:
                print("Debe ingresar un numero entero")
            continuar = input("Desea actualizar otro precio (s/n)? ").lower()

    elif opcion == 4:
        codigo = input("Codigo: ").upper()
        if codigo in medicamentos:
            print("El codigo ya existe")
        else:
            nombre = input("Nombre: ")
            laboratorio = input("Laboratorio: ")
            categoria = input("Categoria: ")
            receta = input("Receta (L/R/C): ").upper()
            refrig_txt = input("Refrigerado? (s/n): ")
            proveedor = input("Proveedor: ")
            precio_txt = input("Precio: ")
            stock_txt = input("Stock: ")

            if not validar_texto(nombre):
                print("El nombre no puede estar vacio")
            elif not validar_texto(laboratorio):
                print("El laboratorio no puede estar vacio")
            elif not validar_texto(categoria):
                print("La categoria no puede estar vacia")
            elif not validar_receta(receta):
                print("La receta debe ser L, R o C")
            elif not validar_refrigerado(refrig_txt):
                print("Refrigerado debe ser s o n")
            elif not validar_texto(proveedor):
                print("El proveedor no puede estar vacio")
            elif not validar_entero_positivo(precio_txt):
                print("El precio debe ser un entero mayor que cero")
            elif not validar_entero_no_negativo(stock_txt):
                print("El stock debe ser un entero mayor o igual a cero")
            else:
                refrigerado = refrig_txt.lower() == "s"
                agregar_medicamento(medicamentos, inventario, codigo, nombre,
                                    laboratorio, categoria, receta, refrigerado,
                                    proveedor, int(precio_txt), int(stock_txt))
                print("Medicamento agregado")

    elif opcion == 5:
        codigo = input("Codigo a eliminar: ").upper()
        if eliminar_medicamento(medicamentos, inventario, codigo):
            print("Medicamento eliminado")
        else:
            print("El codigo no existe")

    elif opcion == 6:
        print("Hasta luego!")