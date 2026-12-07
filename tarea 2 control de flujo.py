# ==============================================================================
# ESCENARIO 4: Control de Flujo en Destiladora de Bioetanol
# Simulador de Control para Flujómetro Electromagnético
# ==============================================================================

# Condición inicial: Caudal por debajo del límite óptimo (8.0 L/min)
caudal = 8.0  

print("--- INICIO DE SIMULACIÓN DE CONTROL DE FLUJO ---")
print(f"Caudal Inicial: {caudal} L/min\n")

for ciclo in range(1, 51):  # 50 iteraciones máximas por lote
    print(f"Iteración {ciclo:02d} | Caudal actual: {caudal:.1f} L/min -> ", end="")
    
    # 1. Límite de seguridad crítica
    if caudal > 25:
        print("VALIDACIÓN: Lote descartado por turbulencia destructiva")
        break
    
    # 2. Caudal insuficiente (Aumento de apertura de electroválvula)
    elif caudal < 12:
        print("Ajuste: Abriendo electroválvula de entrada (+1.5 L/min)")
        caudal += 1.5
        
    # 3. Zona óptima de destilación
    elif caudal >= 12 and caudal <= 18:
        print("Ajuste: Caudal de destilación en zona óptima (+0.1 L/min)")
        caudal += 0.1
        
    # 4. Exceso de flujo (Cierre parcial de compuerta)
    else:
        print("Ajuste: Cerrando compuerta por exceso de flujo (-2.0 L/min)")
        caudal -= 2.0

print("\n--- FIN DE LA SIMULACIÓN ---")