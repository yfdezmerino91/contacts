# model.py
import json
from dataclasses import dataclass, field
from typing import List, Dict, Any

@dataclass
class Contact:
    """Representa un contacto con datos complejos."""
    id: int
    name: str
    phones: List[str] = field(default_factory=list)
    addresses: List[Dict[str, str]] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        """Convierte el objeto Contact a un diccionario para JSON."""
        return {
            "id": self.id,
            "name": self.name,
            "phones": self.phones,
            "addresses": self.addresses
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Contact':
        """Crea un objeto Contact desde un diccionario."""
        return cls(
            id=data["id"],
            name=data["name"],
            phones=data.get("phones", []),
            addresses=data.get("addresses", [])
        )

class ContactModel:
    """Gestiona todas las operaciones de datos de los contactos."""
    
    def __init__(self, file_path: str = 'contacts.json'):
        self.file_path = file_path
        self.contacts: List[Contact] = []
        self._next_id = 1
        self.load_contacts()

    def _generate_id(self) -> int:
        """Genera un nuevo ID único para un contacto."""
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def load_contacts(self):
        """Carga los contactos desde el fichero JSON."""
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.contacts = [Contact.from_dict(c) for c in data]
                if self.contacts:
                    self._next_id = max(c.id for c in self.contacts) + 1
        except FileNotFoundError:
            self.contacts = [] # El fichero no existe, empezamos con una lista vacía
        except json.JSONDecodeError:
            # El fichero está corrupto o vacío, empezamos de nuevo
            self.contacts = []
            print(f"Advertencia: El fichero {self.file_path} está corrupto o vacío. Se iniciará con una lista vacía.")

    def save_contacts(self):
        """Guarda la lista de contactos en el fichero JSON."""
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump([c.to_dict() for c in self.contacts], f, indent=4, ensure_ascii=False)

    def _validate_contact_data(self, name: str, phones: List[str]) -> None:
        """Valida los datos de un contacto antes de guardarlo."""
        if not name or not name.strip():
            raise ValueError("El nombre del contacto es obligatorio.")
        if not phones or not any(p.strip() for p in phones):
            raise ValueError("Al menos un número de teléfono es obligatorio.")

    def add_contact(self, name: str, phones: List[str], addresses: List[Dict[str, str]]) -> Contact:
        """Añade un nuevo contacto después de validarlo."""
        self._validate_contact_data(name, phones)
        
        new_contact = Contact(
            id=self._generate_id(),
            name=name.strip(),
            phones=[p.strip() for p in phones if p.strip()],
            addresses=[{k: v.strip() for k, v in addr.items() if v.strip()} for addr in addresses]
        )
        self.contacts.append(new_contact)
        self.save_contacts()
        return new_contact

    def update_contact(self, contact_id: int, name: str, phones: List[str], addresses: List[Dict[str, str]]) -> bool:
        """Actualiza un contacto existente."""
        self._validate_contact_data(name, phones)
        
        for contact in self.contacts:
            if contact.id == contact_id:
                contact.name = name.strip()
                contact.phones = [p.strip() for p in phones if p.strip()]
                contact.addresses = [{k: v.strip() for k, v in addr.items() if v.strip()} for addr in addresses]
                self.save_contacts()
                return True
        return False

    def delete_contact(self, contact_id: int) -> bool:
        """Elimina un contacto por su ID."""
        contact_to_delete = next((c for c in self.contacts if c.id == contact_id), None)
        if contact_to_delete:
            self.contacts.remove(contact_to_delete)
            self.save_contacts()
            return True
        return False

    def get_contact_by_id(self, contact_id: int) -> Contact | None:
        """Busca un contacto por su ID."""
        return next((c for c in self.contacts if c.id == contact_id), None)

    def search_contacts(self, query: str) -> List[Contact]:
        """Busca contactos por nombre, teléfono o dirección."""
        if not query:
            return self.contacts
        
        query_lower = query.lower()
        results = []
        for contact in self.contacts:
            if (query_lower in contact.name.lower() or
                any(query_lower in phone for phone in contact.phones) or
                any(query_lower in ' '.join(addr.values()).lower() for addr in contact.addresses)):
                results.append(contact)
        return results

    def get_all_contacts(self) -> List[Contact]:
        """Devuelve todos los contactos."""
        return self.contacts