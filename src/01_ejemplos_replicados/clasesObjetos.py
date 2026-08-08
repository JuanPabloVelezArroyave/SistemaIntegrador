"""
01_ejemplos_replicados/clases_y_objetos.py

Ejemplos básicos de clases y objetos, replicando el material de estudio:
- Definición de clases
- Método constructor __init__
- Uso de self
- Creación de objetos
- Atributos de instancia
- Métodos de instancia
"""


class Persona:
    """
    Ejemplo básico de clase para representar una persona.
    """

    def __init__(self, nombre, edad):
        """
        Constructor de la clase Persona.

        Args:
            nombre (str): Nombre de la persona.
            edad (int): Edad de la persona.
        """
        self.nombre = nombre
        self.edad = edad

    def presentarse(self):
        """
        Método que devuelve una presentación simple de la persona.
        """
        return f"Hola, soy {self.nombre} y tengo {self.edad} años."


class Libro:
    """
    Ejemplo de clase Libro tomado como referencia del material de estudio.
    Permite simular el estado de lectura de un libro.
    """

    def __init__(self, titulo, autor, paginas):
        """
        Constructor de la clase Libro.

        Args:
            titulo (str): Título del libro.
            autor (str): Autor del libro.
            paginas (int): Número total de páginas.
        """
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.pagina_actual = 0
        self.abierto = False

    def abrir(self):
        """
        Abre el libro para permitir la lectura.
        """
        if self.abierto:
            return f"{self.titulo} ya está abierto"

        self.abierto = True
        return f"{self.titulo} ha sido abierto"

    def cerrar(self):
        """
        Cierra el libro.
        """
        if not self.abierto:
            return f"{self.titulo} ya está cerrado"

        self.abierto = False
        return f"{self.titulo} ha sido cerrado"

    def leer(self, num_paginas):
        """
        Simula la lectura de una cantidad de páginas.

        Args:
            num_paginas (int): Cantidad de páginas que se desean leer.
        """
        if not self.abierto:
            return f"No puedes leer: {self.titulo} está cerrado"

        if self.pagina_actual >= self.paginas:
            return f"Ya has terminado de leer {self.titulo}"

        paginas_restantes = self.paginas - self.pagina_actual
        paginas_a_leer = min(num_paginas, paginas_restantes)

        self.pagina_actual += paginas_a_leer

        if self.pagina_actual >= self.paginas:
            return f"Has leído {paginas_a_leer} páginas y has terminado {self.titulo}"

        return (
            f"Has leído {paginas_a_leer} páginas. "
            f"Estás en la página {self.pagina_actual} de {self.paginas}"
        )

    def __str__(self):
        """
        Representación en texto del objeto Libro.
        """
        estado = "abierto" if self.abierto else "cerrado"
        progreso = f"{self.pagina_actual}/{self.paginas} páginas"
        return f"{self.titulo} por {self.autor} - {progreso} - {estado}"


def main():
    """
    Función principal para probar los ejemplos de clases y objetos.
    """
    print("=== Ejemplo 1: Clase Persona ===")

    ana = Persona("Ana García", 28)
    juan = Persona("Juan López", 35)

    print(ana.presentarse())
    print(juan.presentarse())

    print("\n=== Ejemplo 2: Clase Libro ===")

    libro = Libro("El Quijote", "Miguel de Cervantes", 863)

    print(libro)
    print(libro.leer(50))
    print(libro.abrir())
    print(libro.leer(50))
    print(libro.leer(100))
    print(libro.cerrar())
    print(libro.abrir())
    print(libro.leer(713))
    print(libro)


if __name__ == "__main__":
    main()