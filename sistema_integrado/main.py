"""Punto de entrada del sistema integrado de monitoreo industrial."""

from alertas_corriente import existe_valor_critico
from consulta_registros import consultar_registros
from control_presion import controlar_presion


def main():
    """Ejecuta los tres módulos del sistema en orden."""
    print("--- 1. Control de presión ---")
    controlar_presion()
    print("--- 2. Alertas de sobrecorriente ---")
    for valor_a in (12.8, 30.2, 99.9):
        print(f"{valor_a} A en historial: {existe_valor_critico(valor_a)}")
    print("--- 3. Registros del analizador ---")
    consultar_registros()
    print("Fin del programa.")


if __name__ == "__main__":
    main()
