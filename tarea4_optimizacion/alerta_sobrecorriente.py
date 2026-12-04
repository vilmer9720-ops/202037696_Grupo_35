"""Procesamiento de alertas por sobrecorriente en una subestación."""

LIMITE_SOBRECORRIENTE_A = 25.0

historial_lecturas_corriente_a = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000
lecturas_unicas_a = frozenset(historial_lecturas_corriente_a)


def existe_valor_critico(valor):
    """Indica si el valor está en el historial de lecturas.

    Emite una alerta si, además, supera el límite de sobrecorriente.
    """
    existe = valor in lecturas_unicas_a
    if existe and valor > LIMITE_SOBRECORRIENTE_A:
        print("ALERTA DE SOBRECORRIENTE DETECTADA EN LA SUBESTACIÓN: "
              "EL VALOR SUPERA LOS LÍMITES")
    return existe
