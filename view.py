# view.py
import tkinter as tk
from tkinter import ttk, messagebox

class ContactView(tk.Tk):
    """Interfaz de usuario de la aplicación de contactos (Con Edición)."""

    def __init__(self):
        super().__init__()
        self.title("Gestor de Contactos Avanzado")
        self.geometry("1000x700") # Un poco más de alto para los nuevos botones
        self.style = ttk.Style(self)
        self.style.theme_use('clam')

        # Variables temporales para el formulario
        self.temp_phones = []
        self.temp_addresses = []

        self.setup_ui()

    def setup_ui(self):
        """Crea y organiza todos los widgets de la interfaz."""
        
        # --- Panel Superior: Formulario de Contacto ---
        form_frame = ttk.LabelFrame(self, text="Formulario de Contacto", padding=10)
        form_frame.pack(fill=tk.X, padx=10, pady=5)

        # Nombre
        ttk.Label(form_frame, text="Nombre:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.name_entry = ttk.Entry(form_frame, width=50)
        self.name_entry.grid(row=0, column=1, columnspan=3, sticky=tk.EW, pady=2)

        # --- Sección de Teléfonos ---
        ttk.Label(form_frame, text="Teléfonos:").grid(row=1, column=0, sticky=tk.NW, pady=2)
        
        # Frame para la entrada y botones de teléfono
        phone_action_frame = ttk.Frame(form_frame)
        phone_action_frame.grid(row=1, column=1, columnspan=3, sticky=tk.EW, pady=2)
        self.phone_entry = ttk.Entry(phone_action_frame)
        self.phone_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.add_phone_button = ttk.Button(phone_action_frame, text="Añadir", command=self.on_add_phone)
        self.add_phone_button.pack(side=tk.RIGHT, padx=(5,0))
        
        # Frame para el listbox y botones de edición de teléfono
        phone_list_frame = ttk.Frame(form_frame)
        phone_list_frame.grid(row=2, column=1, columnspan=3, sticky=tk.NSEW, pady=2)
        self.phones_listbox = tk.Listbox(phone_list_frame, height=3, exportselection=False)
        self.phones_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.phones_listbox.bind('<<ListboxSelect>>', self._on_phone_select)

        phone_button_frame = ttk.Frame(phone_list_frame)
        phone_button_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=(5,0))
        self.edit_phone_button = ttk.Button(phone_button_frame, text="Editar", command=self.on_edit_phone, state=tk.DISABLED)
        self.edit_phone_button.pack(fill=tk.X, pady=2)
        self.delete_phone_button = ttk.Button(phone_button_frame, text="Eliminar", command=self.on_delete_phone, state=tk.DISABLED)
        self.delete_phone_button.pack(fill=tk.X, pady=2)

        # --- Sección de Direcciones ---
        ttk.Label(form_frame, text="Direcciones:").grid(row=3, column=0, sticky=tk.NW, pady=2)
        
        # Frame para la entrada y botones de dirección
        addr_action_frame = ttk.Frame(form_frame)
        addr_action_frame.grid(row=3, column=1, columnspan=3, sticky=tk.EW, pady=2)
        self.addr_entry = ttk.Entry(addr_action_frame)
        self.addr_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.add_addr_button = ttk.Button(addr_action_frame, text="Añadir", command=self.on_add_address)
        self.add_addr_button.pack(side=tk.RIGHT, padx=(5,0))

        # Frame para el listbox y botones de edición de dirección
        addr_list_frame = ttk.Frame(form_frame)
        addr_list_frame.grid(row=4, column=1, columnspan=3, sticky=tk.NSEW, pady=2)
        self.addresses_listbox = tk.Listbox(addr_list_frame, height=3, exportselection=False)
        self.addresses_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.addresses_listbox.bind('<<ListboxSelect>>', self._on_address_select)

        addr_button_frame = ttk.Frame(addr_list_frame)
        addr_button_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=(5,0))
        self.edit_addr_button = ttk.Button(addr_button_frame, text="Editar", command=self.on_edit_address, state=tk.DISABLED)
        self.edit_addr_button.pack(fill=tk.X, pady=2)
        self.delete_addr_button = ttk.Button(addr_button_frame, text="Eliminar", command=self.on_delete_address, state=tk.DISABLED)
        self.delete_addr_button.pack(fill=tk.X, pady=2)

        # Botones de acción del formulario
        button_form_frame = ttk.Frame(form_frame)
        button_form_frame.grid(row=5, column=0, columnspan=4, pady=10, sticky=tk.EW)
        
        self.new_button = ttk.Button(button_form_frame, text="Nuevo", command=self.on_new_button_click)
        self.new_button.pack(side=tk.LEFT, padx=5)
        
        self.save_button = ttk.Button(button_form_frame, text="Guardar", state=tk.DISABLED, command=self.on_save_button_click)
        self.save_button.pack(side=tk.LEFT, padx=5)
        
        self.delete_button = ttk.Button(button_form_frame, text="Eliminar Contacto", state=tk.DISABLED, command=self.on_delete_button_click)
        self.delete_button.pack(side=tk.LEFT, padx=5)

        form_frame.columnconfigure(1, weight=1)
        form_frame.rowconfigure(2, weight=1)
        form_frame.rowconfigure(4, weight=1)

        # --- Panel Inferior: Búsqueda y Tabla de Contactos (sin cambios) ---
        bottom_frame = ttk.Frame(self)
        bottom_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        search_frame = ttk.Frame(bottom_frame)
        search_frame.pack(fill=tk.X, pady=(0, 5))
        ttk.Label(search_frame, text="Buscar por Nombre o Teléfono:").pack(side=tk.LEFT, padx=(0, 5))
        self.search_entry = ttk.Entry(search_frame)
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.search_entry.bind('<KeyRelease>', lambda e: self.on_search_entry_change())

        table_frame = ttk.Frame(bottom_frame)
        table_frame.pack(fill=tk.BOTH, expand=True)

        self.contact_tree = ttk.Treeview(table_frame, columns=('ID', 'Nombre', 'Teléfonos', 'Direcciones'), show='headings')
        self.contact_tree.heading('ID', text='ID')
        self.contact_tree.heading('Nombre', text='Nombre')
        self.contact_tree.heading('Teléfonos', text='Teléfonos')
        self.contact_tree.heading('Direcciones', text='Direcciones')
        self.contact_tree.column('ID', width=50, anchor='w')
        self.contact_tree.column('Nombre', width=200, anchor='w')
        self.contact_tree.column('Teléfonos', width=250, anchor='w')
        self.contact_tree.column('Direcciones', width=400, anchor='w')

        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.contact_tree.yview)
        self.contact_tree.configure(yscroll=scrollbar.set)
        self.contact_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.contact_tree.bind('<<TreeviewSelect>>', self.on_contact_select)

        # --- Barra de estado ---
        self.status_var = tk.StringVar()
        self.status_var.set("Listo")
        status_bar = ttk.Label(self, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    # --- Métodos para que el Controlador interactúe (sin cambios) ---
    def set_controller(self, controller): self.controller = controller
    def update_contact_list(self, contacts):
        for i in self.contact_tree.get_children(): self.contact_tree.delete(i)
        for contact in contacts:
            phones_str = ", ".join(contact.phones)
            addresses_str = ", ".join([", ".join(d.values()) for d in contact.addresses])
            self.contact_tree.insert('', tk.END, values=(contact.id, contact.name, phones_str, addresses_str))
        self.status_var.set(f"{len(contacts)} contacto(s) encontrado(s).")
    def get_selected_contact_id(self):
        selected_item = self.contact_tree.focus()
        if selected_item: return int(self.contact_tree.item(selected_item)['values'][0])
        return None
    def clear_form(self):
        self.name_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.phones_listbox.delete(0, tk.END)
        self.addr_entry.delete(0, tk.END)
        self.addresses_listbox.delete(0, tk.END)
        self.temp_phones = []
        self.temp_addresses = []
        self._disable_list_buttons()
    def populate_form(self, contact):
        self.clear_form()
        self.name_entry.insert(0, contact.name)
        for phone in contact.phones:
            self.phones_listbox.insert(tk.END, phone)
            self.temp_phones.append(phone)
        for addr in contact.addresses:
            addr_str = ", ".join(f"{k}: {v}" for k, v in addr.items() if v)
            self.addresses_listbox.insert(tk.END, addr_str)
            self.temp_addresses.append({"linea": addr_str}) # Guardamos como un diccionario simple
        self.enable_form_buttons()
    def get_form_data(self):
        name = self.name_entry.get()
        phones = self.temp_phones
        addresses = self.temp_addresses
        return name, phones, addresses
    def show_error(self, title, message): messagebox.showerror(title, message)
    def show_info(self, title, message): messagebox.showinfo(title, message)
    def ask_confirmation(self, title, message): return messagebox.askyesno(title, message)
    def set_status(self, message): self.status_var.set(message)
    def enable_form_buttons(self):
        self.save_button.config(state=tk.NORMAL)
        self.delete_button.config(state=tk.NORMAL)
    def disable_form_buttons(self):
        self.save_button.config(state=tk.DISABLED)
        self.delete_button.config(state=tk.DISABLED)

    # --- Handlers de eventos internos de la vista (NUEVOS Y MODIFICADOS) ---
    
    def _on_phone_select(self, event):
        """Habilita/deshabilita botones de edición de teléfono según la selección."""
        if self.phones_listbox.curselection():
            self.edit_phone_button.config(state=tk.NORMAL)
            self.delete_phone_button.config(state=tk.NORMAL)
        else:
            self._disable_phone_buttons()

    def _on_address_select(self, event):
        """Habilita/deshabilita botones de edición de dirección según la selección."""
        if self.addresses_listbox.curselection():
            self.edit_addr_button.config(state=tk.NORMAL)
            self.delete_addr_button.config(state=tk.NORMAL)
        else:
            self._disable_address_buttons()

    def _disable_list_buttons(self):
        self._disable_phone_buttons()
        self._disable_address_buttons()

    def _disable_phone_buttons(self):
        self.edit_phone_button.config(state=tk.DISABLED)
        self.delete_phone_button.config(state=tk.DISABLED)

    def _disable_address_buttons(self):
        self.edit_addr_button.config(state=tk.DISABLED)
        self.delete_addr_button.config(state=tk.DISABLED)

    def on_add_phone(self):
        phone = self.phone_entry.get().strip()
        if phone and phone not in self.temp_phones:
            self.phones_listbox.insert(tk.END, phone)
            self.temp_phones.append(phone)
            self.phone_entry.delete(0, tk.END)

    def on_edit_phone(self):
        """Pone el teléfono seleccionado en el campo de entrada para ser editado."""
        selection = self.phones_listbox.curselection()
        if selection:
            index = selection[0]
            current_phone = self.phones_listbox.get(index)
            self.phone_entry.delete(0, tk.END)
            self.phone_entry.insert(0, current_phone)
            # Eliminar el antiguo para que el usuario lo re-añada con los cambios
            self.on_delete_phone()
            self.phone_entry.focus_set()

    def on_delete_phone(self):
        """Elimina el teléfono seleccionado de la lista temporal y del Listbox."""
        selection = self.phones_listbox.curselection()
        if selection:
            index = selection[0]
            self.phones_listbox.delete(index)
            del self.temp_phones[index]
            self._disable_phone_buttons()

    def on_add_address(self):
        addr_str = self.addr_entry.get().strip()
        if addr_str:
            self.addresses_listbox.insert(tk.END, addr_str)
            self.temp_addresses.append({"linea": addr_str})
            self.addr_entry.delete(0, tk.END)

    def on_edit_address(self):
        """Pone la dirección seleccionada en el campo de entrada para ser editada."""
        selection = self.addresses_listbox.curselection()
        if selection:
            index = selection[0]
            current_addr = self.addresses_listbox.get(index)
            self.addr_entry.delete(0, tk.END)
            self.addr_entry.insert(0, current_addr)
            self.on_delete_address()
            self.addr_entry.focus_set()

    def on_delete_address(self):
        """Elimina la dirección seleccionada de la lista temporal y del Listbox."""
        selection = self.addresses_listbox.curselection()
        if selection:
            index = selection[0]
            self.addresses_listbox.delete(index)
            del self.temp_addresses[index]
            self._disable_address_buttons()

    # --- Eventos que el controlador debe manejar (sin cambios) ---
    def on_contact_select(self, event):
        if hasattr(self, 'controller'): self.controller.on_contact_selected()
    def on_new_button_click(self):
        if hasattr(self, 'controller'): self.controller.on_new_contact()
    def on_save_button_click(self):
        if hasattr(self, 'controller'): self.controller.on_save_contact()
    def on_delete_button_click(self):
        if hasattr(self, 'controller'): self.controller.on_delete_contact()
    def on_search_entry_change(self):
        if hasattr(self, 'controller'): self.controller.on_search(self.search_entry.get())