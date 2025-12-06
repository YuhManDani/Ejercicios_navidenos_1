def obtener_villancicos():
    villancicos = {
        '1': {
            'nombre': 'Campana sobre Campana',
            'letra': """
Campana sobre campana,
Y sobre campana una,
Asómate a la ventana,
Verás al Niño en la cuna.
"""
        },
        '2': {
            'nombre': 'Blanca Navidad',
            'letra': """
Oh, blanca Navidad,
Sueño, y con la nieve alrededor
Blanca es mi pena, blanco es mi amor.
"""
        },
        '3': {
            'nombre': 'Los Peces en el Río',
            'letra': """
Pero mira cómo beben los peces en el río,
Pero mira cómo beben por ver a Dios nacido.
Beben y beben y vuelven a beber,
Los peces en el río por ver a Dios nacer.
"""
        },
        '4': {
            'nombre': 'Noche de Paz',
            'letra': """
Noche de paz, noche de amor.
Todo duerme alrededor.
Entre sus astros que esparcen su luz
Bella anunciando al Niño Jesús.
"""
        }
    }
    return villancicos

def main():
    villancicos = obtener_villancicos()
    opcion_salir = 'SALIR'

    while True:
        print("\n--- MENÚ DE VILLANCICOS NAVIDEÑOS ---")
        for num, info in villancicos.items():
            print(f"[{num}] {info['nombre']}")
        print(f"[{opcion_salir}] Salir del programa")
        print("-------------------------------------")

        eleccion = input("Elige una opción (1-4) o escribe SALIR: ").strip().upper()

        if eleccion == opcion_salir:
            print("\n¡Adiós! Que tengas unas Felices Fiestas.")
            break
        
        if eleccion in villancicos:
            info_villancico = villancicos[eleccion]
            print(f"\n--- Letra de: {info_villancico['nombre']} ---")
            print(info_villancico['letra'])
            print("-------------------------------------")
            input("Pulsa ENTER para volver al menú...")
        else:
            print("\nERROR: Opción no válida. Por favor, elige un número del menú o escribe SALIR.")

if __name__ == "__main__":
    main()