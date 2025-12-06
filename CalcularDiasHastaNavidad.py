import datetime

def main():

    hoy = datetime.date.today()
    
    try:
        navidad = datetime.date(hoy.year, 12, 25)
    except ValueError:
        
        return "Error al establecer la fecha de Navidad."

 
    if navidad < hoy:
        
        navidad = datetime.date(hoy.year + 1, 12, 25)
        print(f"La Navidad de este año ya pasó. Calculando días hasta {navidad.year}.")
    

    diferencia = navidad - hoy
    

    print(f"\nFaltan {diferencia.days} días para la próxima Navidad ({navidad.strftime('%d/%m/%Y')}).")


if __name__ == "__main__":
    main()