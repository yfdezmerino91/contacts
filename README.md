# Aplicación de Gestión de Contactos

Proyecto desarrollado en Python con Tkinter, utilizando un fichero JSON para el almacenamiento de datos y con la asistencia de la inteligencia artificial **Z.ai** (https://chat.z.ai).

## Requisitos y Especificaciones

A continuación se detallan los requisitos y las iteraciones de mejora del proyecto:

### 1. Funcionalidad Base y Arquitectura

- Crear una aplicación de gestión de contactos en Python y Tkinter.
- Utilizar un **fichero JSON** como base de datos.
- Ofrecer una interfaz clara para gestionar datos complejos:
  - Múltiples teléfonos por contacto.
  - Múltiples direcciones por contacto.
- **Validación de datos**:
  - El **nombre** es obligatorio.
  - Al menos un **teléfono** es obligatorio.
- Implementar un sistema de **búsquedas**.
- Aplicar una **arquitectura limpia y desacoplada (MVC)**.
- Manejo de errores.

### 2. Preguntas a la inteligencia

- Necesito crear una aplicación de gestión de contactos en Python y Tkinter utilizando como base de datos un fichero JSON, que ofrezca una experiencia de usuario excepcional con una interfaz clara para gestionar datos complejos y estructurados como múltiples teléfonos y direcciones, que se validen las entradas de datos como nombre y al menos un teléfono que sea bligatorio y que me permita hacer búsquedas. Implementar una arquitectura de código limpia y desacoplada (como MVC) para separar la lógica de la presentación, y manejar errores de forma preactiva.
- No me gustó el diseño mostrado ni me filtraba por los teléfonos por lo que le especifiqué: Quisiera que el diseño de la ventana sea diferente; que el formulario se encuentre en la parte superior y en la parte inferior una tabla para mostrar los contactos. Que encima de la tabla esté el buscador (que me permita filtrar también por los teléfonos)
- Haciendo pruebas me di cuenta que no podía editar/eliminar teléfonos/direcciones existentes por lo que le digo: Necesito poder editar/eliminar los telefonos así como las direcciones

## Probar aplicación

- Descargar la aplicación
- Acceder a la carpeta raíz contacts
- Abrir consola y ejecutar "python main.py"

## Resultados

Se obtiene una aplicación donde puedo gestionar los contactos
