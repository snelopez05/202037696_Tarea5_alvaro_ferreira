# ESCENARIO 2: Dosificación de presión en red de gas natural

presion = 1.5  # Presión inicial de prueba

for lectura in range(10):

    print(f"\nLectura {lectura + 1}: {presion:.2f} bar")

    if presion >= 6.0:
        print("CRÍTICO: Presión peligrosa. Abortar operación.")
        break

    elif presion < 2.0:
        print("Acción: Inyectando presión a la red")
        presion += 0.5

    elif presion <= 4.5:
        print("Acción: Flujo nominal estabilizado")
        presion += 0.1

    else:
        print("Acción: Purga de emergencia abierta")
        presion -= 0.8

else:
    print("\nFin del ciclo: Se completaron las 10 lecturas.")
    
