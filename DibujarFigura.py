def main():
    while True:
        try:
            altura = input("Introduce la altura del árbol (un número entero positivo): ")
            altura = int(altura)
            if altura > 0:
                break
            else:
                print("Por favor, introduce un número positivo.")
        except ValueError:
            print("Entrada no válida. Por favor, introduce un número entero.")

    print("\n¡Dibujando tu árbol de Navidad!")

    ancho_total = 2 * altura - 1

    for i in range(1, altura + 1):
        estrellas = '*' * (2 * i - 1)
        print(estrellas.center(ancho_total))

    tronco = '#' * 3
    print(tronco.center(ancho_total))
    

    print("\n¡Que tengas unas maravillosas fiestas y un próspero año nuevo!")


if __name__ == "__main__":
    main()