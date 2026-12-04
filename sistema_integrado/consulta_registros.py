"""Consulta segura de registros del analizador SDM630."""

import configuracion as cfg
from diccionarios import REGISTROS_SDM630


def buscar_direccion(entrada):
    """Devuelve la dirección según el código hexadecimal o el nombre.

    Si no encuentra coincidencias, devuelve None.
    """
    try:
        direccion = f"0x{int(entrada, 16):02x}"
    except ValueError:
        direccion = None
    if direccion in REGISTROS_SDM630:
        return direccion
    for clave, registro in REGISTROS_SDM630.items():
        if registro.get("nombre", "").lower() == entrada.lower():
            return clave
    return None


def consultar_registros():
    """Atiende las consultas del operario hasta el límite definido."""
    print("=== Consulta de registros SDM630 ===")
    print("Escribe una dirección (ej. 0x06) o un nombre (ej. Corriente L1).")
    print("Escribe 'salir' para terminar.")
    for numero in range(1, cfg.MAX_CONSULTAS + 1):
        entrada = input(f"Consulta {numero} de {cfg.MAX_CONSULTAS}: ")
        entrada = entrada.strip()
        if entrada.lower() == "salir":
            break
        direccion = buscar_direccion(entrada)
        registro = REGISTROS_SDM630.get(direccion, {})
        if not registro:
            print(f"Registro '{entrada}' no encontrado.")
            continue
        print(f"Registro {direccion}")
        for campo, valor in registro.items():
            print(f"  {campo}: {valor}")
    else:
        print("Se alcanzó el límite de consultas.")
