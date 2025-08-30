# Taller Mecánico - Proyecto Django

Proyecto de gestión para un taller mecánico.

## Instalación y Puesta en Marcha

1.  **Clonar el repositorio y crear entorno virtual:**
    ```bash
    git clone <url-del-repositorio>
    cd taller_mecanico
    python -m venv .venv
    ```

2.  **Activar el entorno virtual:**
    - En Windows (PowerShell):
      ```ps1
      .\.venv\Scripts\Activate.ps1
      ```
    - En macOS/Linux:
      ```bash
      source .venv/bin/activate
      ```

3.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Aplicar las migraciones:**
    ```bash
    python manage.py migrate
    ```

5.  **Crear un superusuario (interactivo):**
    Sigue las instrucciones en tu terminal para crear un administrador.
    ```bash
    python manage.py createsuperuser
    ```

6.  **Ejecutar el servidor de desarrollo:**
    ```bash
    python manage.py runserver
    ```

7.  Accede a la aplicación en `http://127.0.0.1:8000/` y al panel de administración en `http://127.0.0.1:8000/admin/`.