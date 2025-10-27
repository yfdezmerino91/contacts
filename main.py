# main.py
from model import ContactModel
from view import ContactView
from controller import ContactController

def main():
    """Función principal para ejecutar la aplicación."""
    # 1. Crear el Modelo
    model = ContactModel()
    
    # 2. Crear la Vista
    view = ContactView()
    
    # 3. Crear el Controlador y conectarlo con el Modelo y la Vista
    controller = ContactController(model, view)
    
    # 4. Iniciar el bucle principal de la interfaz gráfica
    view.mainloop()

if __name__ == "__main__":
    main()