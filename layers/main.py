# main.py
# Punto de entrada principal para la aplicación.

# Se importa el módulo 'presentation' desde el paquete 'presentacion'.
# El if __name__ == "__main__": dentro de presentation.py ya no se ejecutará
# directamente, por lo que llamamos a su función main() desde aquí.
from presentacion import presentation

if __name__ == "__main__":
    try:
        presentation.main()
    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido por el usuario. Adiós.")
