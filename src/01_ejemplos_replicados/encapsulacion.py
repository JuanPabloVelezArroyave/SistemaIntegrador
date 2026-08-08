"""
01_ejemplos_replicados/encapsulacion.py

Ejemplos de encapsulación replicados del material de estudio:
- Atributos protegidos con un guion bajo: _atributo
- Atributos privados con doble guion bajo: __atributo
- Name mangling
- Getters y setters modernos usando @property
- Validación de datos mediante propiedades
"""


class CuentaBancaria:
    """
    Ejemplo básico de encapsulación usando atributos protegidos y privados.
    """

    def __init__(self, titular, saldo_inicial, pin):
        """
        Constructor de la clase CuentaBancaria.

        Args:
            titular (str): Nombre del titular de la cuenta.
            saldo_inicial (float): Saldo inicial de la cuenta.
            pin (str): PIN secreto para validar operaciones.
        """
        self._titular = titular
        self._saldo = saldo_inicial
        self.__pin = pin  # Atributo privado con name mangling

    def validar_pin(self, pin_ingresado):
        """
        Valida si el PIN ingresado coincide con el PIN privado.

        Args:
            pin_ingresado (str): PIN digitado por el usuario.

        Returns:
            bool: True si el PIN es correcto, False en caso contrario.
        """
        return self.__pin == pin_ingresado

    def consultar_saldo(self):
        """
        Devuelve el saldo actual de la cuenta.
        """
        return f"Saldo de {self._titular}: ${self._saldo}"


class Temperatura:
    """
    Ejemplo de encapsulación usando propiedades @property.
    Permite controlar la asignación de temperaturas y calcular conversiones.
    """

    def __init__(self, celsius=0):
        """
        Constructor de la clase Temperatura.

        Args:
            celsius (float): Temperatura inicial en grados Celsius.
        """
        # Se asigna mediante la propiedad para que pase por la validación
        self.celsius = celsius

    @property
    def celsius(self):
        """
        Getter para obtener la temperatura en grados Celsius.
        """
        return self._celsius

    @celsius.setter
    def celsius(self, valor):
        """
        Setter para modificar la temperatura en grados Celsius.
        Valida que no sea menor al cero absoluto.
        """
        if valor < -273.15:
            raise ValueError("La temperatura no puede ser menor que el cero absoluto")

        self._celsius = valor

    @property
    def fahrenheit(self):
        """
        Propiedad calculada para obtener la temperatura en Fahrenheit.
        """
        return self._celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, valor):
        """
        Setter para modificar la temperatura usando grados Fahrenheit.
        Internamente convierte el valor a Celsius.
        """
        self.celsius = (valor - 32) * 5 / 9


def main():
    """
    Función principal para probar los ejemplos de encapsulación.
    """
    print("=== Ejemplo 1: Atributos privados ===")

    cuenta = CuentaBancaria("Ana García", 1000, "1234")

    print(cuenta.consultar_saldo())
    print(f"¿PIN correcto? {cuenta.validar_pin('1234')}")
    print(f"¿PIN incorrecto? {cuenta.validar_pin('0000')}")

    # Esto no se debe hacer directamente, pero muestra el concepto de atributo protegido
    print(f"Acceso controlado al titular: {cuenta._titular}")

    print("\n=== Ejemplo 2: Propiedades con @property ===")

    temperatura = Temperatura(25)

    print(f"Temperatura inicial: {temperatura.celsius}°C")
    print(f"Equivalente en Fahrenheit: {temperatura.fahrenheit}°F")

    temperatura.celsius = 30
    print(f"\nDespués de cambiar Celsius a 30:")
    print(f"{temperatura.celsius}°C = {temperatura.fahrenheit}°F")

    temperatura.fahrenheit = 68
    print(f"\nDespués de cambiar Fahrenheit a 68:")
    print(f"{temperatura.celsius}°C = {temperatura.fahrenheit}°F")

    print("\n=== Ejemplo 3: Validación con propiedades ===")

    try:
        temperatura.celsius = -300
    except ValueError as error:
        print(f"Error capturado: {error}")


if __name__ == "__main__":
    main()