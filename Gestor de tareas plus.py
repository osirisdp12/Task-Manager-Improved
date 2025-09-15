tareas = []

def mostrar_menu():
    print("Lista de Tareas")
    print("1. Ver Tareas")
    print("2. Agregar Tarea")
    print("3. Eliminar Tarea")
    print("4. Marcar Tarea como Completada")
    print("5. Ver Solo Tareas Completadas")
    print("6. Ver Solo Tareas Pendientes")
    print("7. Salir")

def ver_tareas(filtrar=None):
    if not tareas:
        print("No hay tareas.")
        return

    print("\nTareas:")
    for i, tarea in enumerate(tareas, start=1):
        if filtrar == "completadas" and not tarea["completada"]:
            continue
        elif filtrar == "pendientes" and tarea["completada"]:
            continue
        estado = "✅" if tarea["completada"] else "❌"
        print(f"{i}. {tarea['descripcion']} [{estado}]")

def agregar_tarea():
    nueva = input("Escribe la nueva tarea: ")
    tareas.append({"descripcion": nueva, "completada": False})
    print("Tarea agregada.")

def eliminar_tarea():
    ver_tareas()
    try:
        num = int(input("Número de tarea a eliminar: "))
        if 1 <= num <= len(tareas):
            eliminada = tareas.pop(num - 1)
            print(f"Tarea '{eliminada['descripcion']}' eliminada.")
        else:
            print("Número inválido.")
    except ValueError:
        print("Por favor ingresa un número válido.")

def marcar_completada():
    ver_tareas(filtrar="pendientes")
    try:
        num = int(input("Número de tarea a marcar como completada: "))
        if 1 <= num <= len(tareas):
            tareas[num - 1]["completada"] = True
            print("Tarea marcada como completada.")
        else:
            print("Número inválido.")
    except ValueError:
        print("Por favor ingresa un número válido.")

# Bucle principal
while True:
    mostrar_menu()
    opcion = input("Elige una opción (1-7): ")

    if opcion == "1":
        ver_tareas()
    elif opcion == "2":
        agregar_tarea()
    elif opcion == "3":
        eliminar_tarea()
    elif opcion == "4":
        marcar_completada()
    elif opcion == "5":
        ver_tareas(filtrar="completadas")
    elif opcion == "6":
        ver_tareas(filtrar="pendientes")
    elif opcion == "7":
        print("¡Hasta luego!")
        break
    else:
        print("Opción no válida. Intenta de nuevo.")