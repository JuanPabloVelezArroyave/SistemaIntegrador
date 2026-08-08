class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        """
        Inicializa la cuenta con un titular y un saldo.
        El saldo por defecto es 0.
        """
        self._titular = titular  # Atributo protegido/privado por convención

        # Usamos el setter de la propiedad para validar el saldo inicial
        # Si saldo_inicial es negativo, lanzará el ValueError automáticamente
        self.saldo = saldo_inicial

        # --- PROPIEDADES (Getters y Setters Pythonicos) ---

    @property
    def titular(self):
        """Propiedad de solo lectura para el titular."""
        return self._titular

    @property
    def saldo(self):
        """Getter para obtener el saldo actual."""
        return self._saldo

    @saldo.setter
    def saldo(self, valor):
        """Setter para modificar el saldo con validación estricta."""
        if valor < 0:
            raise ValueError("El saldo no puede ser negativo")
        self._saldo = float(valor)

    # --- MÉTODOS DE LA CLASE ---

    def depositar(self, cantidad):
        """Incrementa el saldo solo si la cantidad es positiva."""
        if cantidad > 0:
            self.saldo += cantidad  # Al usar self.saldo, podríamos pasar por el setter, pero sumamos directo al atributo por eficiencia o usamos el setter:
            # Alternativa segura usando el setter: self.saldo = self._saldo + cantidad
            self._saldo += cantidad  # Ajuste directo interno ya validado
            return True
        return False

    def retirar(self, cantidad):
        """Disminuye el saldo solo si hay suficiente dinero."""
        if cantidad > 0 and cantidad <= self._saldo:
            self._saldo -= cantidad
            return True
        return False


# Bloque de pruebas para validar en consola
def main():
    print("=== Creación de Cuentas ===")
    try:
        cuenta1 = CuentaBancaria("Juan Pablo", 1000.0)
        print(f"Cuenta creada para: {cuenta1.titular} | Saldo: ${cuenta1.saldo}")
    except ValueError as e:
        print(f"Error al crear cuenta: {e}")

    # Intentar crear una cuenta con saldo negativo (Debe fallar)
    print("\n=== Intento de creación con saldo negativo ===")
    try:
        cuenta_invalida = CuentaBancaria("Ana", -500)
    except ValueError as e:
        print(f"Error capturado correctamente: {e}")

    print("\n=== Operaciones Bancarias ===")
    # Depositar
    exito = cuenta1.depositar(500)
    print(f"Depósito de $500: {'Exitoso' if exito else 'Fallido'}. Saldo actual: ${cuenta1.saldo}")

    # Intentar depositar negativo
    exito = cuenta1.depositar(-100)
    print(f"Depósito de -$100: {'Exitoso' if exito else 'Fallido (Ignorado)'}. Saldo actual: ${cuenta1.saldo}")

    # Retirar
    exito = cuenta1.retirar(200)
    print(f"Retiro de $200: {'Exitoso' if exito else 'Fallido'}. Saldo actual: ${cuenta1.saldo}")

    # Intentar retirar más de lo disponible
    exito = cuenta1.retirar(5000)
    print(
        f"Retiro de $5000: {'Exitoso' if exito else 'Fallido (Fondos insuficientes)'}. Saldo actual: ${cuenta1.saldo}")

    print("\n=== Prueba de Encapsulación (Solo Lectura) ===")
    print(f"Titular actual: {cuenta1.titular}")
    try:
        # Esto debe lanzar un AttributeError porque no definimos @titular.setter
        cuenta1.titular = "Carlos"
    except AttributeError as e:
        print(f"Error capturado al intentar cambiar el titular: {e}")


if __name__ == "__main__":
    main()