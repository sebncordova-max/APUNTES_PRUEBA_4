def validar_nombre_mascota(nombre_mascota_ingresado):
    return (
        nombre_mascota_ingresado.replace(" ", "") != ""
        and " " not in nombre_mascota_ingresado
    )


def validar_edad_mascota(edad_mascota_ingresada):
    return edad_mascota_ingresada > 0


def validar_peso_mascota(peso_mascota_ingresado):
    return peso_mascota_ingresado > 0.0


def mostrar_menu_principal():
    print(
        "\n========== MENÚ PRINCIPAL ==========\n1. Agregar mascota\n2. Buscar mascota\n3. Eliminar mascota\n4. Actualizar estado\n5. Mostrar mascotas\n6. Salir\n====================================="
    )


def leer_opcion_menu():
    numero_opcion_elegida = 0
    while numero_opcion_elegida < 1 or numero_opcion_elegida > 6:
        try:
            numero_opcion_elegida = int(input("Seleccione una opción (1-6): "))
            if numero_opcion_elegida < 1 or numero_opcion_elegida > 6:
                print("Error: Opción fuera de rango (1-6).")
        except ValueError:
            print("Error: Ingrese un número entero válido.")
    return numero_opcion_elegida


def agregar_mascota_refugio(lista_mascotas_refugio):
    nombre_mascota_nuevo = input("Nombre de la mascota: ")
    edad_leida_valida, peso_leido_valido = False, False
    while not edad_leida_valida:
        try:
            edad_mascota_nueva = int(input("Edad de la mascota: "))
            edad_leida_valida = True
        except ValueError:
            print("Error: La edad debe ser un número entero.")
    while not peso_leido_valido:
        try:
            peso_mascota_nuevo = float(input("Peso de la mascota: "))
            peso_leido_valido = True
        except ValueError:
            print("Error: El peso debe ser un número decimal.")

    nombre_es_valido = validar_nombre_mascota(nombre_mascota_nuevo)
    edad_es_valida = validar_edad_mascota(edad_mascota_nueva)
    peso_es_valido = validar_peso_mascota(peso_mascota_nuevo)

    if not nombre_es_valido:
        print("Error: El nombre no puede estar vacío ni tener espacios.")
    if not edad_es_valida:
        print("Error: La edad debe ser mayor que cero.")
    if not peso_es_valido:
        print("Error: El peso debe ser mayor que cero.")

    if nombre_es_valido and edad_es_valida and peso_es_valido:
        lista_mascotas_refugio.append({
            "nombre": nombre_mascota_nuevo,
            "edad": edad_mascota_nueva,
            "peso": peso_mascota_nuevo,
            "adoptado": False,
        })
        print(f"Mascota '{nombre_mascota_nuevo}' registrada con éxito.")


def buscar_mascota_por_nombre(
    lista_mascotas_refugio, nombre_mascota_buscada
):
    indice_recorrido_lista, posicion_mascota_hallada = 0, -1
    while (
        indice_recorrido_lista < len(lista_mascotas_refugio)
        and posicion_mascota_hallada == -1
    ):
        if (
            lista_mascotas_refugio[indice_recorrido_lista]["nombre"]
            == nombre_mascota_buscada
        ):
            posicion_mascota_hallada = indice_recorrido_lista
        indice_recorrido_lista += 1
    return posicion_mascota_hallada


def eliminar_mascota_refugio(lista_mascotas_refugio):
    nombre_mascota_eliminar = input(
        "Ingrese el nombre de la mascota a eliminar: "
    )
    posicion_mascota_eliminar = buscar_mascota_por_nombre(
        lista_mascotas_refugio, nombre_mascota_eliminar
    )
    if posicion_mascota_eliminar != -1:
        lista_mascotas_refugio.pop(posicion_mascota_eliminar)
        print(
            f"La mascota '{nombre_mascota_eliminar}' ha sido eliminada de la posición {posicion_mascota_eliminar}."
        )
    else:
        print(
            f"La mascota '{nombre_mascota_eliminar}' no se encuentra registrada."
        )


def actualizar_estado_mascotas(lista_mascotas_refugio):
    indice_actualizacion_lista = 0
    while indice_actualizacion_lista < len(lista_mascotas_refugio):
        lista_mascotas_refugio[indice_actualizacion_lista]["adoptado"] = (
            lista_mascotas_refugio[indice_actualizacion_lista]["peso"] <= 15.0
        )
        indice_actualizacion_lista += 1


def mostrar_lista_mascotas(lista_mascotas_refugio):
    actualizar_estado_mascotas(lista_mascotas_refugio)
    print("\n=== LISTA DE MASCOTAS ===")
    indice_impresion_lista = 0
    while indice_impresion_lista < len(lista_mascotas_refugio):
        mascota_actual = lista_mascotas_refugio[indice_impresion_lista]
        estado_texto = (
            "ADOPTADO" if mascota_actual["adoptado"] else "EN ADOPCION"
        )
        print(
            f"Nombre: {mascota_actual['nombre']}\nEdad: {mascota_actual['edad']}\nPeso: {mascota_actual['peso']}\nEstado: {estado_texto}\n********************************************"
        )
        indice_impresion_lista += 1


lista_mascotas_refugio = []
opcion_menu_elegida = 0

while opcion_menu_elegida != 6:
    mostrar_menu_principal()
    opcion_menu_elegida = leer_opcion_menu()
    match opcion_menu_elegida:
        case 1:
            agregar_mascota_refugio(lista_mascotas_refugio)
        case 2:
            nombre_mascota_consulta = input(
                "Ingrese el nombre de la mascota a buscar: "
            )
            indice_mascota_hallada = buscar_mascota_por_nombre(
                lista_mascotas_refugio, nombre_mascota_consulta
            )
            if indice_mascota_hallada != -1:
                mascota_hallada = lista_mascotas_refugio[indice_mascota_hallada]
                estado_hallado = (
                    "ADOPTADO" if mascota_hallada["adoptado"] else "EN ADOPCION"
                )
                print(
                    f"Posición {indice_mascota_hallada} -> Nombre: {mascota_hallada['nombre']}, Edad: {mascota_hallada['edad']}, Peso: {mascota_hallada['peso']}, Estado: {estado_hallado}"
                )
            else:
                print(
                    f"La mascota '{nombre_mascota_consulta}' no se encuentra registrada."
                )
        case 3:
            eliminar_mascota_refugio(lista_mascotas_refugio)
        case 4:
            actualizar_estado_mascotas(lista_mascotas_refugio)
            print("Estado de adopción actualizado.")
        case 5:
            mostrar_lista_mascotas(lista_mascotas_refugio)
        case 6:
            print("Gracias por usar el sistema. Vuelva Pronto")