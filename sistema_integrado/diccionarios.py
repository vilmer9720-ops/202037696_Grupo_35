"""Mapa de registros Modbus del analizador Eastron SDM630."""

REGISTROS_SDM630 = {
    "0x00": {  # registro 30001
        "nombre": "Voltaje L1",
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,  # V
    },
    "0x06": {  # registro 30007
        "nombre": "Corriente L1",
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,  # A
    },
    "0x46": {  # registro 30071
        "nombre": "Frecuencia de red",
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52,  # Hz
    },
}
