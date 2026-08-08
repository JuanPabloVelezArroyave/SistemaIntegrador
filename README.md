# GA1-220501093-04-AA1-EV04 | Fundamentos de Python: Clases, Objetos y Encapsulación

## 📋 Descripción del Proyecto

Este repositorio contiene la solución completa a la actividad de aprendizaje sobre **Fundamentos de Programación Orientada a Objetos (POO)** en Python, donde se aplican los conceptos de clases, objetos, encapsulación, y gestión de colecciones (listas y diccionarios).

El proyecto principal es un **Sistema de Préstamos de Equipos** que permite gestionar el inventario, los préstamos y las devoluciones de equipos de cómputo dentro de una institución, implementando buenas prácticas de POO con encapsulación mediante atributos privados y propiedades (`@property`).

## 📁 Estructura del Repositorio

```Markdown
ProyectoIntegrador/
││src
│├──screenshots/ # Capturas de pantalla de la consola
│├── 01_ejemplos_replicados/
││ ├── clasesObjetos.py # Ejemplos básicos de clases y objetos
││ └── encapsulacion.py # Ejemplos de encapsulación con @property
││
│├── 02_talleres_practica/
││ ├── tallerClasesObjetos.py # Taller: Clase Libro con métodos
││ └── tallerEncapsulacion.py # Taller: Clase CuentaBancaria con encapsulación
││
│├── 03_reto_integrador/
││ └── prestamosEquipos.py # Sistema completo de préstamos con POO
││
├── README.md # Este archivo
└── 
```



## 🏗️ Diseño de Clases y Encapsulación

### Conceptos Aplicados

| Concepto | Implementación en el Proyecto |
|----------|-------------------------------|
| **Clases** | `Equipo`, `Usuario`, `Prestamo` |
| **Objetos** | Instancias de cada clase para gestionar entidades reales |
| **Encapsulación** | Atributos privados (`__`) y propiedades (`@property`) |
| **Listas** | Historial de préstamos por equipo |
| **Tuplas** | Registros inmutables `(usuario, fecha_prestamo, fecha_devolucion)` |
| **Diccionarios** | Inventario anidado de equipos con estado y préstamos |

### Clase `Equipo`

Modela un equipo de cómputo con estado de disponibilidad encapsulado.

```python
class Equipo:
    def __init__(self, nombre):
        self.__nombre = nombre
        self.__disponible = True  # Atributo privado
        self.__historial = []     # Lista de tuplas inmutables

    @property
    def disponible(self):
        return self.__disponible

```
Decisión de diseño: El atributo __disponible es privado para evitar modificaciones directas desde fuera de la clase. Solo se modifica a través de los métodos prestar() y devolver(), garantizando la integridad del estado. 

### Clase `Usuario`

Representa al usuario que solicita un préstamo.

``` Python
class Usuario:
    def __init__(self, nombre):
        self.__nombre = nombre

    @property
    def nombre(self):
        return self.__nombre

```
### Clase `Prestamo`

Clase transaccional que genera el registro inmutable del préstamo.

```python
class Prestamo:
    def generar_registro(self):
        """Devuelve la tupla inmutable (usuario, fecha_prestamo, fecha_devolucion)."""
        return (self.usuario, self.fecha, None)
```
Decisión de diseño: Se utilizan tuplas para garantizar la inmutabilidad 
de los registros históricos. Cuando un equipo se devuelve, no se modifica la tupla existente, 
sino que se crea una nueva con la fecha de devolución. 

### Gestión con Diccionario Anidado

```python
inventario_equipos = {
    "Laptop Dell Latitude": {
        "objeto": Equipo("Laptop Dell Latitude"),
        "disponible": True,
        "prestamos": []  # Lista de tuplas
    }
}
```
Esta estructura permite acceder rápidamente al estado y al historial 
de cada equipo usando el nombre como clave.

### 🖥️ Ejemplos de Ejecución

Taller 1: Clase Libro

$ python tallerClasesObjetos.py

Salida esperada:

```Markdown
=== Información inicial de los libros ===
[Disponible] 'Don Quijote de la Mancha' por Miguel de Cervantes (863 páginas)

[Cien años de soledad] 'Cien años de soledad' por Gabriel García Márquez (471 páginas)

=== Préstamo de libros ===
El libro 'Don Quijote de la Mancha' ha sido prestado con éxito.
El libro 'Cien años de soledad' ha sido prestado con éxito.

=== Intento de préstamo de libros ya prestados ===
Lo sentimos, el libro 'Don Quijote de la Mancha' no está disponible actualmente.

=== Información después del préstamo ===
[Prestado] 'Don Quijote de la Mancha' por Miguel de Cervantes (863 páginas)

=== Devolución de libros ===
El libro 'Don Quijote de la Mancha' ha sido devuelto a la biblioteca.

=== Intento de devolución de libros ya disponibles ===
El libro 'Don Quijote de la Mancha' ya se encontraba en la biblioteca.

=== Información final de los libros ===
[Disponible] 'Don Quijote de la Mancha' por Miguel de Cervantes (863 páginas)

[Prestado] 'Cien años de soledad' por Gabriel García Márquez (471 páginas)
```

Taller 2: Clase CuentaBancaria (Encapsulación)

$ python tallerEncapsulacion.py

Salida esperada:

```Markdown
=== Creación de Cuentas ===
Cuenta creada para: Juan Pablo | Saldo: $1000.0

=== Intento de creación con saldo negativo ===
Error capturado correctamente: El saldo no puede ser negativo

=== Operaciones Bancarias ===
Depósito de $500: Exitoso. Saldo actual: $1500.0
Depósito de -$100: Fallido (Ignorado). Saldo actual: $1500.0
Retiro de $200: Exitoso. Saldo actual: $1300.0
Retiro de $5000: Fallido (Fondos insuficientes). Saldo actual: $1300.0

=== Prueba de Encapsulación (Solo Lectura) ===
Titular actual: Juan Pablo
Error capturado al intentar cambiar el titular: can't set attribute 'titular'
```

Reto Integrador: Sistema de Préstamos de Equipos

$ python prestamosEquipos.py

Menú principal:

```Markdown
========================================
 SISTEMA DE PRÉSTAMOS DE EQUIPOS 
========================================
1. Ver equipos disponibles
2. Registrar préstamo
3. Devolver equipo
4. Ver historial de préstamos
5. Agregar nuevo equipo
6. Salir del programa
Seleccione una opción (1-6):
```
Ejemplo de flujo completo:
```Markdown
--- REGISTRAR PRÉSTAMO ---
Equipos disponibles:
- Laptop Dell Latitude
- Proyector Epson
Ingrese el nombre exacto del equipo a prestar: Laptop Dell Latitude
Ingrese el nombre del usuario que realiza el préstamo: Juan Pablo
✅ Préstamo registrado exitosamente: Laptop Dell Latitude -> Juan Pablo (15/06/2025 10:30)

--- DEVOLVER EQUIPO ---
Equipos prestados:
- Laptop Dell Latitude
Ingrese el nombre exacto del equipo a devolver: Laptop Dell Latitude
✅ Equipo 'Laptop Dell Latitude' devuelto exitosamente por Juan Pablo el 15/06/2025 14:45.

--- HISTORIAL DE PRÉSTAMOS ---
Equipo: Laptop Dell Latitude
  -> Usuario: Juan Pablo
     Fecha de préstamo: 15/06/2025 10:30
     Fecha de devolución: 15/06/2025 14:45
```
📸 Nota:`Las capturas de pantalla reales de la consola se encuentran en la 
carpeta screenshots/ del repositorio.`

### 🔧 Requisitos y Ejecución

Python 3.8 o superior instalado
No se requieren librerías externas (solo se usa el módulo estándar datetime)

### Cómo ejecutar
```Markdown
# Clonar el repositorio
git clone https://github.com/JuanPabloVelezArroyave/SistemaPrestamosEquipos.git

# Navegar al directorio del proyecto
cd GA1-220501093-04-AA1-EV04-Fundamentos-Python

# Ejecutar los talleres
python 02_talleres_practica/taller_clases.py
python 02_talleres_practica/taller_encapsulacion.py

# Ejecutar el reto integrador
python 03_reto_integrador/prestamos_equipos.py
```

### 🧠 Reflexión Personal sobre el Aprendizaje

### Retos Superados

Uno de los principales retos que enfrenté fue comprender la diferencia entre la encapsulación tradicional (getters y setters) y el enfoque pythónico con el decorador @property. Inicialmente intenté usar métodos get_saldo() y set_saldo(), pero al estudiar el material didáctico descubrí que Python ofrece una forma más elegante de lograr el mismo resultado manteniendo una sintaxis limpia.

Otro desafío fue implementar la inmutabilidad de las tuplas en el historial de préstamos. Como las tuplas no pueden modificarse una vez creadas, tuve que diseñar una estrategia donde al devolver un equipo, se crea una nueva tupla con la fecha de devolución y se reemplaza la anterior en la lista. Esto mantiene la integridad de los datos y evita modificaciones accidentales.

### Conceptos Consolidados
#### Clases y Objetos:
Comprendí que una clase es un plano o plantilla, mientras que un objeto es una instancia concreta de esa clase. Esto me permitió modelar entidades del mundo real (equipos, usuarios, préstamos) de manera intuitiva.
#### Encapsulación: 
Aprendí a proteger atributos sensibles usando __ (name mangling) y a controlar el acceso mediante @property. Esto es fundamental para mantener la integridad de los datos y aplicar reglas de negocio.
#### Colecciones: 
Reforcé el uso de diccionarios anidados para gestionar inventarios con acceso rápido por clave, listas para historiales ordenados, y tuplas para registros que no deben modificarse.


### Aplicación Futura
Los conceptos de POO aplicados en este proyecto son la base para desarrollar sistemas más complejos. La encapsulación, en particular, es esencial para crear APIs limpias y mantener el código protegido contra usos incorrectos. Planeo aplicar estos conocimientos en el desarrollo de aplicaciones web con frameworks como Django o Flask, donde la modelación de datos mediante clases es fundamental.

# 👨‍💻 Autor
#### Programador Juan Pablo
#### Actividad de aprendizaje: GA1-220501093-04-AA1-EV04
#### Fundamentos de Python: Clases, Objetos y Encapsulación

## 📚 Referencias
### Material didáctico:
Fundamentos de Python - Clases, Objetos y Encapsulación (SENA)
Documentación oficial de Python: docs.python.org