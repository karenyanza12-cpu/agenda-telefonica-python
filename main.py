
# Agenda Telefonica
# Practica 1 - Estructura de Datos

# Primera clase: datos de cada contacto
class Contacto:
    def __init__(self, nombre, telefono, correo, categoria, edad, favorito):
        self.__nombre = nombre
        self.__telefono = telefono
        self.__correo = correo
        self.__categoria = categoria
        self.__edad = edad
        self.__favorito = favorito

    # Metodos para consultar los datos
    def obtener_nombre(self):
        return self.__nombre

    def obtener_telefono(self):
        return self.__telefono

    def obtener_correo(self):
        return self.__correo

    def obtener_categoria(self):
        return self.__categoria

    def obtener_edad(self):
        return self.__edad

    def obtener_favorito(self):
        return self.__favorito


# Segunda clase: administracion de la agenda
class AgendaTelefonica:
    def __init__(self):
        # Vector para guardar los contactos
        self.__contactos = []

    # Registrar un nuevo contacto
    def registrar(self):
        print("\n--- REGISTRAR CONTACTO ---")

        nombre = input("Ingrese los nombres: ").strip()

        if nombre == "":
            print("El nombre no puede estar vacio.")
            return

        telefono = input("Ingrese el telefono: ").strip()

        if not telefono.isdigit():
            print("El telefono debe contener solo numeros.")
            return

        correo = input("Ingrese el correo: ").strip()

        if "@" not in correo or "." not in correo:
            print("Ingrese un correo valido.")
            return

        print("\nCategorias:")
        print("F - Familia")
        print("T - Trabajo")
        print("O - Otro")

        categoria = input("Seleccione la categoria: ").strip().upper()

        if categoria not in ["F", "T", "O"]:
            print("Categoria no valida.")
            return

        try:
            edad = int(input("Ingrese la edad: "))

            if edad <= 0 or edad > 120:
                print("Ingrese una edad valida.")
                return

        except ValueError:
            print("La edad debe ser un numero entero.")
            return

        respuesta = input("¿Es un contacto favorito? (S/N): ").strip().upper()

        if respuesta not in ["S", "N"]:
            print("Respuesta no valida.")
            return

        favorito = respuesta == "S"

        contacto = Contacto(
            nombre, telefono, correo, categoria, edad, favorito
        )

        self.__contactos.append(contacto)

        print("\nContacto registrado correctamente.")

    # Mostrar todos los contactos
    def visualizar(self):
        print("\n--- LISTA DE CONTACTOS ---")

        if len(self.__contactos) == 0:
            print("No existen contactos registrados.")
            return

        for i, contacto in enumerate(self.__contactos, start=1):
            print("\nContacto:", i)
            print("Nombre:", contacto.obtener_nombre())
            print("Telefono:", contacto.obtener_telefono())
            print("Correo:", contacto.obtener_correo())
            print("Categoria:", contacto.obtener_categoria())
            print("Edad:", contacto.obtener_edad())
            print("Favorito:", contacto.obtener_favorito())

    # Buscar un contacto por su nombre
    def consultar(self):
        print("\n--- CONSULTAR CONTACTO ---")

        nombre = input("Ingrese el nombre que desea buscar: ").strip().lower()

        encontrado = False

        for contacto in self.__contactos:
            if nombre in contacto.obtener_nombre().lower():
                print("\nContacto encontrado:")
                print("Nombre:", contacto.obtener_nombre())
                print("Telefono:", contacto.obtener_telefono())
                print("Correo:", contacto.obtener_correo())
                print("Categoria:", contacto.obtener_categoria())
                print("Edad:", contacto.obtener_edad())
                print("Favorito:", contacto.obtener_favorito())

                encontrado = True

        if not encontrado:
            print("No se encontro el contacto.")

    # Mostrar el reporte utilizando una matriz
    def reporte(self):
        print("\n--- REPORTE DE CONTACTOS ---")

        categorias = ["F", "T", "O"]

        # Matriz: filas para categorias y columnas para favoritos
        # Columna 0: No favoritos
        # Columna 1: Favoritos
        matriz = [
            [0, 0],
            [0, 0],
            [0, 0]
        ]

        for contacto in self.__contactos:
            fila = categorias.index(contacto.obtener_categoria())

            if contacto.obtener_favorito():
                columna = 1
            else:
                columna = 0

            matriz[fila][columna] += 1

        print("\nCategoria       No favoritos    Favoritos")

        nombres = ["Familia", "Trabajo", "Otro"]

        for i in range(3):
            print(
                nombres[i], "          ",
                matriz[i][0], "              ",
                matriz[i][1]
            )

        total = len(self.__contactos)
        favoritos = sum(fila[1] for fila in matriz)

        if total > 0:
            porcentaje = float((favoritos / total) * 100)
        else:
            porcentaje = 0.0

        print("\nTotal de contactos:", total)
        print("Contactos favoritos:", favoritos)
        print("Porcentaje de favoritos:", round(porcentaje, 2), "%")


# Programa principal
def menu():
    agenda = AgendaTelefonica()

    while True:
        print("\n================================")
        print("       AGENDA TELEFONICA")
        print("================================")
        print("1. Registrar contacto")
        print("2. Visualizar contactos")
        print("3. Consultar contacto")
        print("4. Mostrar reporte")
        print("5. Salir")
        print("================================")

        try:
            opcion = int(input("Seleccione una opcion: "))

            if opcion == 1:
                agenda.registrar()

            elif opcion == 2:
                agenda.visualizar()

            elif opcion == 3:
                agenda.consultar()

            elif opcion == 4:
                agenda.reporte()

            elif opcion == 5:
                print("Gracias por utilizar la agenda telefonica.")
                break

            else:
                print("Opcion no valida. Intente nuevamente.")

        except ValueError:
            print("Debe ingresar un numero entero.")


# Ejecutar el programa
if __name__ == "__main__":
    menu()
