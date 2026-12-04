# Tarea 3 - Lenguajes Interpretados (202037696)
# Escenario 4: Analizador de redes electricas trifasicas Eastron SDM630
# Script de consulta segura con .get() sobre un diccionario anidado

# DICCIONARIO ANIDADO CORREGIDO
# Mapa de registros SDM630 (Modbus, FC04)
power_sdm = {
    # Voltaje L1 (registro 30001)
    "0x00": {
        "phase": "L1",              # fase medida
        "data_format": "Float32", # IEEE 754
        "alarm_threshold": 250      # alarma (V)
    },
    # Corriente L1 (registro 30007)
    "0x06": {
        "phase": "L1",              # fase medida
        "data_format": "Float32", # IEEE 754
        "alarm_threshold": 100      # alarma (A)
    },
    # Frecuencia de red (registro 30071)
    "0x46": {
        "phase": "System",          # del sistema
        "data_format": "Float32", # IEEE 754
        "alarm_threshold": 52       # alarma (Hz)
    }
}

# Nombre de cada registro (segun la tabla de memoria del informe)
nombres_registro = {
    "0x00": "Voltaje L1",
    "0x06": "Corriente L1",
    "0x46": "Frecuencia de red"
}

MAX_CONSULTAS = 5   # control numerico: limite de iteraciones del ciclo


def normalizar_direccion(texto):
    """Convierte entradas como '6', '0x6' o '0X06' en el formato '0x06'."""
    try:
        return f"0x{int(texto, 16):02x}"
    except ValueError:
        return None


def buscar_por_nombre(texto):
    """Devuelve la direccion cuyo nombre coincide con el texto escrito."""
    for direccion, nombre in nombres_registro.items():
        if nombre.lower() == texto.lower():
            return direccion
    return None


print("=== Consulta de registros SDM630 ===")
print("Escribe una direccion hexadecimal (ej. 0x06) o un nombre de registro")
print("(ej. Corriente L1). Escribe 'salir' para terminar.\n")

for consulta in range(1, MAX_CONSULTAS + 1):
    entrada = input(f"Consulta {consulta} de {MAX_CONSULTAS}: ").strip()

    if entrada.lower() == "salir":
        break
    # 1) Se intenta como direccion hexadecimal; .get() devuelve {} si no existe
    direccion = normalizar_direccion(entrada)
    registro = power_sdm.get(direccion, {})

    # 2) Si no era una direccion valida, se intenta como nombre de registro
    if not registro:
        direccion = buscar_por_nombre(entrada)
        registro = power_sdm.get(direccion, {})

    if registro:
        print(f"\nRegistro {direccion} - {nombres_registro.get(direccion, '')}")
        for campo, valor in registro.items():
            print(f" {campo}: {valor}")
        print()
    else:
        print(f"Registro '{entrada}' no encontrado. Revisa la direccion o el nombre.\n")
else:
    print("Se alcanzo el limite de consultas.")

print("Fin del programa.")
