# Gestion Actas

Este proyecto es una aplicación web para la gestión de actas, compromisos y gestiones, desarrollada con Django (backend) y React (frontend).

## Repositorio

Repositorio de GitHub: [AQUÍ AGREGA EL LINK DE TU REPOSITORIO]

## Requisitos

- Python 3.10+
- Node.js 16+
- npm o yarn

## Instalación Backend (Django)

1. Clona el repositorio y entra a la carpeta del proyecto:
   ```bash
   git clone <URL_DEL_REPOSITORIO>
   cd gestion_actas
   ```
2. Crea y activa un entorno virtual:
   ```bash
   python -m venv env
   # En Windows:
   env\Scripts\activate
   # En Linux/Mac:
   source env/bin/activate
   ```
3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Realiza las migraciones:
   ```bash
   python manage.py migrate
   ```
5. Crea un superusuario (opcional):
   ```bash
   python manage.py createsuperuser
   ```
6. Inicia el servidor:
   ```bash
   python manage.py runserver
   ```

## Instalación Frontend (React)

1. En una nueva terminal, entra a la carpeta `frontend`:
   ```bash
   cd frontend
   ```
2. Instala las dependencias:
   ```bash
   npm install
   # o
   yarn install
   ```
3. Inicia el servidor de desarrollo:
   ```bash
   npm start
   # o
   yarn start
   ```

## Uso

- Accede al frontend en: http://localhost:3000
- El backend (API) corre en: http://localhost:8000
- Los archivos subidos se almacenan en la carpeta `media/` y se sirven desde `/media/`.

## Notas
- Asegúrate de que ambos servidores (backend y frontend) estén corriendo.
- Si tienes problemas con archivos media, revisa la configuración de `MEDIA_URL` y `MEDIA_ROOT` en `settings.py`.
- Personaliza los estilos en `frontend/src/components/ActaDETALLE.CSS`.

---

**Recuerda reemplazar `<URL_DEL_REPOSITORIO>` por el enlace real de tu repositorio de GitHub.**
