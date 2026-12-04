"""Control de presión de una red de gas natural."""

import configuracion as cfg


def controlar_presion(presion_bar=cfg.PRESION_INICIAL_BAR):
    """Simula el ciclo de control y devuelve la presión final en Bar."""
    for _ in range(cfg.MAX_LECTURAS_PRESION):
        if presion_bar >= cfg.PRESION_CRITICA_BAR:
            print("CRÍTICO: Ruptura inminente. Abortar.")
            break
        if presion_bar < cfg.PRESION_MINIMA_BAR:
            print("Acción: Inyectando presión a la red")
            presion_bar += 0.5
        elif presion_bar <= cfg.PRESION_MAXIMA_BAR:
            print("Acción: Flujo nominal estabilizado")
            presion_bar += 0.1
        else:
            print("Acción: Purga de emergencia abierta")
            presion_bar -= 0.8
    return presion_bar
