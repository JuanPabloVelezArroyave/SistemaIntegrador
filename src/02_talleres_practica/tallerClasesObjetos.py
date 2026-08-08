class Libro:
    def __init__(self, titulo, autor, paginas):
        """
        Constructor de la clase Libro
        Args:
            titulo (str): Título del libro
            autor (str): Autor del libro
            paginas (int): Número total de páginas
        """
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.disponible = True  # Inicialmente siempre está disponible

    def prestar(self):
        """Cambia el estado a no disponible si está disponible."""
        if self.disponible:
            self.disponible = False
            return f"El libro '{self.titulo}' ha sido prestado con éxito."
        else:
            return f"Lo sentimos, el libro '{self.titulo}' no está disponible actualmente."

    def devolver(self):
        """Cambia el estado a disponible si estaba prestado."""
        if not self.disponible:
            self.disponible = True
            return f"El libro '{self.titulo}' ha sido devuelto a la biblioteca."
        else:
            return f"El libro '{self.titulo}' ya se encontraba en la biblioteca."

    def informacion(self):
        """Devuelve una cadena con toda la información del libro y su estado."""
        estado = "Disponible" if self.disponible else "Prestado"
        return f"[{estado}] '{self.titulo}' por {self.autor} ({self.paginas} páginas)"


# Prueba de la clase Libro (Basado en tu plantilla)
def main():
    # Crear dos objetos libro diferentes
    libro1 = Libro("Don Quijote de la Mancha", "Miguel de Cervantes", 863)
    libro2 = Libro("Cien años de soledad", "Gabriel García Márquez", 471)

    # Mostrar información inicial de los libros
    print("=== Información inicial de los libros ===")
    print(libro1.informacion())
    print("\n")
    print(libro2.informacion())
    print("\n")

    # Prestar los libros
    print("=== Préstamo de libros ===")
    print(libro1.prestar())
    print(libro2.prestar())
    print("\n")

    # Intentar prestar un libro ya prestado
    print("=== Intento de préstamo de libros ya prestados ===")
    print(libro1.prestar())
    print("\n")

    # Mostrar información después del préstamo
    print("=== Información después del préstamo ===")
    print(libro1.informacion())
    print("\n")

    # Devolver un libro
    print("=== Devolución de libros ===")
    print(libro1.devolver())
    print("\n")

    # Intentar devolver un libro ya disponible
    print("=== Intento de devolución de libros ya disponibles ===")
    print(libro1.devolver())
    print("\n")

    # Mostrar información final
    print("=== Información final de los libros ===")
    print(libro1.informacion())
    print("\n")
    print(libro2.informacion())

if __name__ == "__main__":
    main()