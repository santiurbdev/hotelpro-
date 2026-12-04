# 🏨 HotelPro — README (US / ES)

## 🇺🇸 English Version (US)

**HotelPro** is a console-based hotel management system built in **Python** following the **Model-View-Controller (MVC)** architecture and backed by **MySQL** using **stored procedures** and environment-based configuration.

### ✨ Key Features
* **MVC Architecture:** Clear separation between data access (`models/`), business/application flow (`controllers/`), and user interaction (`views/`).
* **Stored Procedure Driven:** Database operations are encapsulated in MySQL stored procedures, including client queries (`sp_GetAllClientes`, `sp_GetClienteById`), reservations, check-in/check-out workflows, and CRUD routines.
* **Portable Configuration:** Uses `python-dotenv` and `.env.example` so database credentials stay out of version control while making setup straightforward on any machine.
* **Clean SQL Scripts:** Organizes database schema definitions and routines/views under `sql/` for repeatable setup.

### 📁 Project Structure
* `controllers/` — Application controllers (e.g., `MainController`)
* `models/` — Data access layer calling MySQL stored procedures
* `views/` — Console interface and user prompts
* `utils/` — Shared helper utilities
* `sql/` — `01_schema.sql` (database and table definitions) and `03_routines_views.sql` (stored procedures, routines, and views)
* `.env.example` — Environment variable template (safe to commit)
* `.gitignore` — Ignored local, virtual environment, and secret files
* `config.py` — Loads environment variables and builds `DB_CONFIG`
* `main.py` — Application entry point
* `requirements.txt` — Python package dependencies

### 🛠️ Tech Stack
* **Language:** Python 3
* **Database:** MySQL
* **Connector & Config:** `mysql-connector-python`, `python-dotenv`
* **IDE / Tools:** PyCharm, DataGrip, Git & GitHub

### 🚀 Getting Started
1. **Clone & Enter:** `git clone <your-repository-url>` and `cd hotelpro`
2. **Virtual Environment:** `python -m venv .venv` and activate it (`.venv\Scripts\activate` on Windows PowerShell/CMD; `source .venv/bin/activate` on macOS/Linux)
3. **Install Dependencies:** `pip install -r requirements.txt`
4. **Environment Variables:** Copy `.env.example` to `.env` (`cp .env.example .env` or `copy .env.example .env`) and set your local MySQL credentials
5. **Initialize Database:** Run `sql/01_schema.sql` first, then `sql/03_routines_views.sql`
6. **Run App:** `python main.py`

### 🔒 Security & Version Control
* Real credentials live in `.env`, which is excluded via `.gitignore`.
* Virtual environments (`.venv/`), IDE metadata (`.idea/`), and Python cache files (`__pycache__/`, `*.pyc`) are ignored to keep the repository clean.

### 👤 Author

* **Name:** Santiago Uribe Restrepo
* **Role:** Backend Software Analysis and Programming Student

---

## 🇪🇸 Versión en Español (ES)

**HotelPro** es un sistema de gestión hotelera por consola desarrollado en **Python** bajo la arquitectura **Modelo-Vista-Controlador (MVC)**, conectado a **MySQL** mediante **procedimientos almacenados** y configuración por variables de entorno.

### ✨ Características Principales
* **Arquitectura MVC:** Separación clara entre el acceso a datos (`models/`), el flujo de control (`controllers/`) y la interacción con el usuario (`views/`).
* **Basado en Procedimientos Almacenados:** Las operaciones de base de datos se gestionan a través de stored procedures en MySQL (como `sp_GetAllClientes`, `sp_GetClienteById`, reservas, check-in/check-out y operaciones CRUD).
* **Configuración Portable:** Emplea `python-dotenv` y `.env.example` para mantener las credenciales fuera del control de versiones y facilitar el despliegue en cualquier equipo.
* **Scripts SQL Organizados:** Agrupa la estructura de tablas y las rutinas/vistas dentro de `sql/` para replicar la base de datos de forma ordenada.

### 📁 Estructura del Proyecto
* `controllers/` — Controladores de la aplicación (ej. `MainController`)
* `models/` — Capa de acceso a datos que invoca stored procedures
* `views/` — Interfaz y menús de consola
* `utils/` — Utilidades y funciones auxiliares
* `sql/` — `01_schema.sql` (definición de tablas y estructura de BD) y `03_routines_views.sql` (procedimientos almacenados, rutinas y vistas)
* `.env.example` — Plantilla de variables de entorno (segura para subir)
* `.gitignore` — Archivos locales, entorno virtual y secretos ignorados
* `config.py` — Carga variables de entorno y expone `DB_CONFIG`
* `main.py` — Puntos de entrada principal y por consola
* `requirements.txt` — Dependencias de Python del proyecto

### 🛠️ Tecnologías Utilizadas
* **Lenguaje:** Python 3
* **Base de Datos:** MySQL
* **Conector y Configuración:** `mysql-connector-python`, `python-dotenv`
* **Herramientas:** PyCharm, DataGrip, Git y GitHub

### 🚀 Instalación y Ejecución
1. **Clonar y Entrar:** `git clone <url-de-tu-repositorio>` y `cd hotelpro`
2. **Entorno Virtual:** `python -m venv .venv` y actívalo (`.venv\Scripts\activate` en Windows PowerShell/CMD; `source .venv/bin/activate` en macOS/Linux)
3. **Instalar Dependencias:** `pip install -r requirements.txt`
4. **Variables de Entorno:** Copia `.env.example` como `.env` (`cp .env.example .env` o `copy .env.example .env`) y completa tus datos locales de conexión a MySQL
5. **Crear Base de Datos:** Ejecuta primero `sql/01_schema.sql` y luego `sql/03_routines_views.sql`
6. **Ejecutar App:** `python main.py`

### 🔒 Seguridad y Control de Versiones
* Las credenciales reales se guardan en `.env`, excluido mediante `.gitignore`.
* El entorno virtual (`.venv/`), la carpeta del IDE (`.idea/`) y los archivos compilados (`__pycache__/`, `*.pyc`) se ignoran para mantener el repositorio limpio.

### 👤 Autor

* **Nombre:** Santiago Uribe Restrepo
* **Rol:** Estudiante de análisis y programación de software Backend
