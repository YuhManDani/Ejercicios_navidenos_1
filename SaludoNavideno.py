import datetime

def main():
    
    nombre = input("Escribe tu nombre para un saludo navideño: ")

    fecha_actual = datetime.datetime.now()

    mensaje = f"¡Feliz Navidad, {nombre}!"

    print(mensaje)

if __name__ == "__main__":
    main()