# controller.py
from model import ContactModel

class ContactController:
    """Conecta la Vista y el Modelo."""

    def __init__(self, model: ContactModel, view):
        self.model = model
        self.view = view
        self.current_contact_id = None
        self.view.set_controller(self)
        self._load_initial_contacts()

    def _load_initial_contacts(self):
        contacts = self.model.get_all_contacts()
        self.view.update_contact_list(contacts)

    def on_contact_selected(self):
        """Maneja la selección de un contacto en la lista."""
        self.current_contact_id = self.view.get_selected_contact_id()
        if self.current_contact_id:
            contact = self.model.get_contact_by_id(self.current_contact_id)
            if contact:
                self.view.populate_form(contact)
                self.view.set_status(f"Viendo contacto: {contact.name}")

    def on_new_contact(self):
        """Prepara la vista para crear un nuevo contacto."""
        self.current_contact_id = None
        self.view.clear_form()
        self.view.enable_form_buttons() # Permitir guardar un nuevo contacto
        self.view.name_entry.focus_set()
        self.view.set_status("Creando un nuevo contacto...")

    def on_save_contact(self):
        """Guarda el contacto actual (nuevo o editado)."""
        try:
            name, phones, addresses = self.view.get_form_data()
            
            if self.current_contact_id is None:
                # Es un nuevo contacto
                self.model.add_contact(name, phones, addresses)
                self.view.show_info("Éxito", "Contacto añadido correctamente.")
                self.view.set_status("Contacto añadido.")
            else:
                # Es una edición
                if self.model.update_contact(self.current_contact_id, name, phones, addresses):
                    self.view.show_info("Éxito", "Contacto actualizado correctamente.")
                    self.view.set_status("Contacto actualizado.")
                else:
                    self.view.show_error("Error", "No se pudo encontrar el contacto para actualizar.")
            
            self._load_initial_contacts()
            self.view.clear_form()
            self.view.disable_form_buttons()
            self.current_contact_id = None

        except ValueError as e:
            self.view.show_error("Error de Validación", str(e))
        except Exception as e:
            self.view.show_error("Error Inesperado", f"Ocurrió un error al guardar: {e}")

    def on_delete_contact(self):
        """Elimina el contacto seleccionado."""
        if self.current_contact_id is None:
            return

        contact = self.model.get_contact_by_id(self.current_contact_id)
        if not contact:
            return
            
        if self.view.ask_confirmation("Confirmar Eliminación", f"¿Está seguro de que desea eliminar a '{contact.name}'?"):
            if self.model.delete_contact(self.current_contact_id):
                self.view.show_info("Éxito", "Contacto eliminado.")
                self.view.set_status("Contacto eliminado.")
                self._load_initial_contacts()
                self.view.clear_form()
                self.view.disable_form_buttons()
                self.current_contact_id = None
            else:
                self.view.show_error("Error", "No se pudo eliminar el contacto.")

    def on_search(self, query: str):
        """Realiza una búsqueda y actualiza la lista."""
        results = self.model.search_contacts(query)
        self.view.update_contact_list(results)
        if query:
            self.view.set_status(f"Resultados de búsqueda para '{query}': {len(results)} contacto(s).")
        else:
            self.view.set_status("Mostrando todos los contactos.")
