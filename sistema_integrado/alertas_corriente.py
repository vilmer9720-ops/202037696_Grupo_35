"""Alertas por sobrecorriente en una subestación eléctrica."""

import configuracion as cfg

historial_lecturas_corriente_a = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000
lecturas_unicas_a = frozenset(historial_lecturas_corriente_a)


def existe_valor_critico(valor_a):
    """Indica si el valor está en el historial y alerta si es excesivo."""
    existe = valor_a in lecturas_unicas_a
    if existe and valor_a > cfg.LIMITE_SOBRECORRIENTE_A:
        print("ALERTA DE SOBRECORRIENTE DETECTADA EN LA SUBESTACIÓN: "
              "EL VALOR SUPERA LOS LÍMITES")
    return existe
