def main():
    lista_deseos = []
    
    print("--- CREACIÓN DE LA LISTA DE DESEOS NAVIDEÑOS ---")
    print("Introduce tus deseos uno a uno. Escribe 'fin' para terminar.")
    
    while True:
        deseo = input("Introduce un deseo: ").strip()
        
        if deseo.lower() == 'fin':
            break
        

        if deseo:
            lista_deseos.append(deseo)
            
    lista_deseos.sort()
    
    print("\n--- RESUMEN DE LA LISTA DE DESEOS ---")
    
    if not lista_deseos:
        print("No se introdujo ningún deseo.")
    else:
        print(f"Total de deseos introducidos: {len(lista_deseos)}")
        print("Deseos ordenados alfabéticamente:")
        
        for i, deseo in enumerate(lista_deseos, 1):
            print(f"  {i}. {deseo}")

if __name__ == "__main__":
    main()