
# TAREA 3 ESCENARIO 2: Giroscopio e Inclinómetro MPU6050
# Colección corregida

registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },

    "0x3D": {
        "register_name": "ACCEL_YOUT_L",
        "bit_mask": 0xE0,
        "sampling_rate": 1000
    },

    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100
    }
}

# Mostrar los registros corregidos
print("MAPA DE REGISTROS MPU6050 CORREGIDO")
print("-----------------------------------")

for direccion, datos in registro_mpu.items():
    print(f"Direccion: {direccion}")
    print(f"Nombre del registro: {datos['register_name']}")
    print(f"Bit mask: {hex(datos['bit_mask'])}")
    print(f"Sampling rate: {datos['sampling_rate']}")
    print("-----------------------------------")
