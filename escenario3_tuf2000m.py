# Tarea 3 - Lenguajes Interpretados
# Escenario 3: Medidor de flujo ultrasónico TUF-2000M

modbus_tuf = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}

print("Mapa de registros del medidor TUF-2000M")

for direccion, datos in modbus_tuf.items():
    print(direccion, datos)

    
# Consulta segura de registros

nombres_registros = {
    "caudal instantaneo": "0x01",
    "velocidad del fluido": "0x03",
    "totalizador positivo": "0x09"
}

max_intentos = 3
intento = 0

while intento < max_intentos:
    consulta = input(
        "\nIngrese una direccion hexadecimal "
        "o nombre de registro: "
    ).strip().lower()

    # Buscar primero por direccion y luego por nombre
    direccion = consulta

    if consulta in nombres_registros:
        direccion = nombres_registros.get(consulta)

    datos = modbus_tuf.get(direccion)

    if datos is not None:
        print("\nRegistro encontrado:")
        print("Direccion:", direccion)
        print("Unidad:", datos.get("unit", "No disponible"))
        print("Multiplicador:", datos.get("multiplier", "No disponible"))
        print("Tipo:", datos.get("modbus_type", "No disponible"))
        break
    else:
        intento += 1
        print("Registro no encontrado.")
        print("Intentos restantes:", max_intentos - intento)

if intento == max_intentos:
    print("Se alcanzo el limite de intentos.")
