# Anime Tracker v0.1
animes = []

def mostrar_menu():
    print("\n🌸 Anime Tracker 🌸")
    print("1. Agregar anime")
    print("2. Ver animes")
    print("3. Salir")

def agregar_anime():
    nombre = input("Nombre del anime: ")
    estado = input("Estado (viendo / terminado / pendiente): ")
    personaje = input("Personaje favorito: ")
    nota = input("Nota personal: ")

    anime = {
        "nombre": nombre,
        "estado": estado,
        "personaje": personaje,
        "nota": nota
    }

    animes.append(anime)
    print("Anime agregado correctamente")

def ver_animes():
    if len(animes) == 0:
        print("No hay animes guardados aún")
        return

    print("\n Lista de animes:")
    for i, anime in enumerate(animes, start=1):
        print(f"\n{i}. {anime['nombre']}")
        print(f"   Estado: {anime['estado']}")
        print(f"   Personaje favorito: {anime['personaje']}")
        print(f"   Nota: {anime['nota']}")

while True:
    mostrar_menu()
    opcion = input("Elige una opción: ")

    if opcion == "1":
        agregar_anime()
    elif opcion == "2":
        ver_animes()
    elif opcion == "3":
        print("Hasta luego, Alice")
        break
    else:
        print("Opción inválida")
