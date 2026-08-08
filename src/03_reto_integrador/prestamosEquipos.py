from datetime import datetime


# ==========================================================
# 1. MODELO POO: Clases, Objetos y Encapsulación
# ==========================================================

class Usuario:
    """Clase para modelar al usuario que solicita el préstamo."""

    def __init__(self, nombre):
        self.__nombre = nombre  # Atributo privado

    @property
    def nombre(self):
        """Getter para acceder al nombre del usuario."""
        return self.__nombre


class Equipo:
    """Clase para modelar el equipo de cómputo con estado encapsulado."""

    def __init__(self, nombre):
        self.__nombre = nombre
        self.__disponible = True  # Atributo sensible encapsulado
        self.__historial = []  # Lista para almacenar tuplas inmutables

    @property
    def nombre(self):
        return self.__nombre

    @property
    def disponible(self):
        return self.__disponible

    @property
    def historial(self):
        """Retorna una copia del historial para evitar modificaciones directas externas."""
        return self.__historial.copy()

    def prestar(self, usuario, fecha):
        """Registra un nuevo préstamo como tupla inmutable con fecha de devolución pendiente (None)."""
        if self.__disponible:
            # Tupla extendida: (usuario, fecha_prestamo, fecha_devolucion)
            registro = (usuario, fecha, None)
            self.__historial.append(registro)
            self.__disponible = False
            return True
        return False

    def devolver(self):
        """Marca el equipo como devuelto y registra la fecha/hora de devolución en la última tupla."""
        if not self.__disponible:
            self.__disponible = True

            # Buscar la última tupla del historial (que debe ser el préstamo activo)
            if self.__historial:
                ultimo_indice = len(self.__historial) - 1
                usuario, fecha_prestamo, _ = self.__historial[ultimo_indice]
                fecha_devolucion = datetime.now().strftime("%d/%m/%Y %H:%M")

                # Reemplazar la tupla por una nueva con la fecha de devolución
                # Esto mantiene la inutabilidad: no modificamos la tupla, creamos una nueva
                self.__historial[ultimo_indice] = (usuario, fecha_prestamo, fecha_devolucion)

            return True
        return False


class Prestamo:
    """Clase transaccional que gestiona la creación del registro inmutable."""

    def __init__(self, usuario_obj, fecha_str):
        self.__usuario = usuario_obj
        self.__fecha = fecha_str

    @property
    def usuario(self):
        return self.__usuario.nombre

    @property
    def fecha(self):
        return self.__fecha

    def generar_registro(self):
        """Devuelve la tupla inmutable (usuario, fecha_prestamo, fecha_devolucion=None)."""
        return (self.usuario, self.fecha, None)


# ==========================================================
# 2. GESTIÓN DE COLECCIONES: Diccionario Anidado Principal
# ==========================================================

# Diccionario anidado que actúa como base de datos del sistema.
# Cumple con el requisito de almacenar el estado y los préstamos de cada equipo.
inventario_equipos = {
    "Laptop Dell Latitude": {
        "objeto": Equipo("Laptop Dell Latitude"),
        "disponible": True,
        "prestamos": []  # Lista que almacenará tuplas inmutables (usuario, fecha_prestamo, fecha_devolucion)
    },
    "Proyector Epson": {
        "objeto": Equipo("Proyector Epson"),
        "disponible": True,
        "prestamos": []
    }
}


# ==========================================================
# 3. FUNCIONES MODULARES DEL SISTEMA
# ==========================================================

def mostrar_equipos():
    """Muestra en pantalla todos los equipos registrados y su estado."""
    print("\n--- INVENTARIO DE EQUIPOS ---")
    if not inventario_equipos:
        print("No hay equipos registrados en el sistema.")
        return

    for nombre, datos in inventario_equipos.items():
        estado = "DISPONIBLE" if datos["disponible"] else "PRESTADO"
        print(f"- {nombre}: [{estado}]")


def registrar_prestamo():
    """Permite registrar un nuevo préstamo de un equipo."""
    print("\n--- REGISTRAR PRÉSTAMO ---")

    # Mostrar solo equipos disponibles para facilitar la elección
    disponibles = [nombre for nombre, datos in inventario_equipos.items() if datos["disponible"]]

    if not disponibles:
        print("⚠️ No hay equipos disponibles para prestar.")
        return

    print("Equipos disponibles:")
    for eq in disponibles:
        print(f"- {eq}")

    nombre_equipo = input("Ingrese el nombre exacto del equipo a prestar: ").strip()

    # Validar existencia y disponibilidad en el diccionario anidado
    if nombre_equipo not in inventario_equipos:
        print("❌ Error: El equipo no existe en el sistema.")
        return

    if not inventario_equipos[nombre_equipo]["disponible"]:
        print("❌ Error: El equipo ya está prestado.")
        return

    nombre_usuario = input("Ingrese el nombre del usuario que realiza el préstamo: ").strip()
    if not nombre_usuario:
        print("❌ Error: El nombre del usuario no puede estar vacío.")
        return

    # Obtener fecha actual
    fecha_actual = datetime.now().strftime("%d/%m/%Y %H:%M")

    # Aplicar POO: Crear objetos y usar métodos encapsulados
    usuario = Usuario(nombre_usuario)
    prestamo = Prestamo(usuario, fecha_actual)
    tupla_registro = prestamo.generar_registro()

    # Actualizar el diccionario anidado y el objeto Equipo
    inventario_equipos[nombre_equipo]["prestamos"].append(tupla_registro)
    inventario_equipos[nombre_equipo]["disponible"] = False

    # Sincronizar el estado interno del objeto encapsulado
    inventario_equipos[nombre_equipo]["objeto"].prestar(nombre_usuario, fecha_actual)

    print(f"✅ Préstamo registrado exitosamente: {nombre_equipo} -> {nombre_usuario} ({fecha_actual})")


def devolver_equipo():
    """Permite marcar un equipo como devuelto y registra la fecha/hora de devolución."""
    print("\n--- DEVOLVER EQUIPO ---")

    prestados = [nombre for nombre, datos in inventario_equipos.items() if not datos["disponible"]]

    if not prestados:
        print("⚠️ No hay equipos prestados actualmente.")
        return

    print("Equipos prestados:")
    for eq in prestados:
        print(f"- {eq}")

    nombre_equipo = input("Ingrese el nombre exacto del equipo a devolver: ").strip()

    if nombre_equipo not in inventario_equipos:
        print("❌ Error: El equipo no existe en el sistema.")
        return

    if inventario_equipos[nombre_equipo]["disponible"]:
        print("❌ Error: El equipo ya estaba disponible.")
        return

    # Obtener fecha y hora de devolución
    fecha_devolucion = datetime.now().strftime("%d/%m/%Y %H:%M")

    # Actualizar la tupla del préstamo activo en el diccionario anidado
    # Buscar la última tupla (que es el préstamo activo) y reemplazarla
    prestamos = inventario_equipos[nombre_equipo]["prestamos"]
    if prestamos:
        ultimo_indice = len(prestamos) - 1
        usuario, fecha_prestamo, _ = prestamos[ultimo_indice]
        # Reemplazar la tupla por una nueva con la fecha de devolución
        prestamos[ultimo_indice] = (usuario, fecha_prestamo, fecha_devolucion)

    # Actualizar el diccionario anidado y el objeto Equipo
    inventario_equipos[nombre_equipo]["disponible"] = True
    inventario_equipos[nombre_equipo]["objeto"].devolver()

    print(f"✅ Equipo '{nombre_equipo}' devuelto exitosamente por {usuario} el {fecha_devolucion}.")


def ver_historial():
    """Muestra el historial completo de préstamos registrados en el sistema."""
    print("\n--- HISTORIAL DE PRÉSTAMOS ---")

    hay_historial_global = False

    for nombre, datos in inventario_equipos.items():
        print(f"\nEquipo: {nombre}")
        if datos["prestamos"]:
            hay_historial_global = True
            for usuario, fecha_prestamo, fecha_devolucion in datos["prestamos"]:
                print(f"  -> Usuario: {usuario}")
                print(f"     Fecha de préstamo: {fecha_prestamo}")
                if fecha_devolucion:
                    print(f"     Fecha de devolución: {fecha_devolucion}")
                else:
                    print(f"     Estado: ACTIVO (sin devolver)")
                print()  # Línea en blanco entre registros
        else:
            print("  -> Sin préstamos registrados.")

    if not hay_historial_global:
        print("El sistema no registra préstamos en este momento.")


def agregar_equipo():
    """Permite agregar nuevos equipos al inventario."""
    print("\n--- AGREGAR NUEVO EQUIPO ---")

    nombre = input("Ingrese el nombre del nuevo equipo: ").strip()

    if not nombre:
        print("❌ Error: El nombre no puede estar vacío.")
        return

    if nombre in inventario_equipos:
        print("❌ Error: El equipo ya existe en el inventario.")
        return

    # Crear nuevo objeto Equipo y agregarlo al diccionario anidado
    nuevo_equipo = Equipo(nombre)
    inventario_equipos[nombre] = {
        "objeto": nuevo_equipo,
        "disponible": True,
        "prestamos": []
    }

    print(f"✅ Equipo '{nombre}' agregado exitosamente al inventario.")


# ==========================================================
# 4. MENÚ INTERACTIVO
# ==========================================================

def menu():
    """Función principal que muestra el menú interactivo."""
    while True:
        print("\n" + "=" * 40)
        print(" SISTEMA DE PRÉSTAMOS DE EQUIPOS ".center(40))
        print("=" * 40)
        print("1. Ver equipos disponibles")
        print("2. Registrar préstamo")
        print("3. Devolver equipo")
        print("4. Ver historial de préstamos")
        print("5. Agregar nuevo equipo")
        print("6. Salir del programa")

        opcion = input("Seleccione una opción (1-6): ").strip()

        if opcion == '1':
            mostrar_equipos()
        elif opcion == '2':
            registrar_prestamo()
        elif opcion == '3':
            devolver_equipo()
        elif opcion == '4':
            ver_historial()
        elif opcion == '5':
            agregar_equipo()
        elif opcion == '6':
            print("Saliendo del sistema. ¡Hasta pronto!")
            break
        else:
            print("❌ Opción inválida. Por favor intente de nuevo.")


# Ejecución principal
if __name__ == "__main__":
    menu()