# CRUD API con FastAPI + MongoDB

**Autora:** Lau Montironi

---

## 📌 Descripción del proyecto

Este proyecto consiste en una API REST desarrollada con **FastAPI** conectada a una base de datos **MongoDB**, implementando un CRUD completo para la gestión de usuarios y tarjetas (cards) tipo Kanban.

Incluye además:

- Autenticación con JWT
- Protección de rutas mediante dependencias
- Validación de permisos (owner o admin)
- Hasheo seguro de contraseñas
- Arquitectura modular y escalable

El objetivo del ejercicio es aplicar los conceptos aprendidos sobre MongoDB, autenticación y desarrollo de APIs asíncronas en Python.

---

## 🧱 Arquitectura del proyecto

```
CRUD_MONGODB/
│
├── main.py
├── .env
├── requirements.txt
│
├── db/
│   └── mongo.py
│
├── model/
│   ├── user_model.py
│   └── card_model.py
│
├── controller/
│   ├── user_controller.py
│   ├── cards_controller.py
│   └── auth_controller.py
│
├── routes/
│   ├── users_routes.py
│   ├── card_routes.py
│   └── auth_routes.py
│
└── core/
    ├── security.py
    └── dependencies.py
```

Esta estructura separa claramente:

- **Routes:** recepción de peticiones HTTP
- **Controllers:** lógica de negocio
- **Models:** validación con Pydantic
- **DB:** conexión a MongoDB
- **Core:** seguridad y autenticación

---

## 🚀 Tecnologías utilizadas

| Tecnología       | Uso                             |
| ---------------- | ------------------------------- |
| FastAPI          | Framework de API                |
| MongoDB          | Base de datos NoSQL             |
| Motor            | Cliente asíncrono de Mongo      |
| Passlib + Argon2 | Hasheo de contraseñas           |
| Python-Jose      | Generación y validación de JWT  |
| Uvicorn          | Servidor ASGI                   |
| Python-dotenv    | Gestión de variables de entorno |

---

## 🔧 Instalación

### 1️⃣ Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd CRUD_MONGODB
```

### 2️⃣ Crear entorno virtual

```bash
python -m venv .venv
source .venv/Scripts/activate
```

### 3️⃣ Instalar dependencias

```bash
pip install "fastapi[standard]"
pip install motor
pip install python-dotenv
pip install "passlib[argon2]"
pip install "python-jose[cryptography]"
```

---

## ⚙️ Configuración (.env)

Crear un archivo `.env` con:

```
MONGO_URL=mongodb://localhost:27017
MONGO_DB=Kanban_db

SECRET_KEY=clave_super_segura
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

## 🗄️ Base de datos

La aplicación trabaja con dos colecciones:

- **users**
- **card**

MongoDB se conecta de forma asíncrona mediante Motor:

```python
client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URL)
db = client[MONGO_DB_NAME]

users_collection = db['users']
card_collection = db['card']
```

---

## 🔐 Seguridad

Se implementa:

- Hasheo de contraseñas con Argon2
- Login con generación de JWT
- Validación de token mediante OAuth2
- Dependencias para proteger rutas

### Flujo de autenticación

1. Registro → contraseña hasheada
2. Login → verificación + generación de token
3. Acceso a rutas protegidas → Bearer Token
4. Autorización → owner o admin

---

## 🛠 Endpoints principales

### 🔑 Autenticación

| Método | Ruta        | Descripción                    |
| ------ | ----------- | ------------------------------ |
| POST   | /auth/login | Iniciar sesión y obtener token |

---

### 👤 Usuarios

| Método | Ruta        | Descripción        |
| ------ | ----------- | ------------------ |
| GET    | /users      | Obtener usuarios   |
| GET    | /users/{id} | Usuario por ID     |
| POST   | /users      | Crear usuario      |
| PUT    | /users/{id} | Actualizar usuario |
| DELETE | /users/{id} | Eliminar usuario   |

---

### 🗂 Cards

| Método | Ruta       | Descripción             |
| ------ | ---------- | ----------------------- |
| GET    | /card      | Obtener todas           |
| GET    | /card/{id} | Card por ID (protegida) |
| POST   | /card      | Crear card              |
| PUT    | /card/{id} | Actualizar card         |
| DELETE | /card/{id} | Eliminar card           |

Las rutas sensibles están protegidas con:

```python
user = Depends(get_current_user)
```

y validación de propietario:

```python
get_card_owner_or_admin
```

---

## 🧪 Ejemplo de petición autenticada

```http
GET http://localhost:8000/card/123
Authorization: Bearer <token>
```

---

## 🧠 Conceptos clave aplicados

- Conversión de BSON → JSON mediante helpers
- Uso de `model_dump()` para insertar/actualizar
- Validación de `ObjectId`
- Métodos Mongo:

  - `find_one`
  - `insert_one`
  - `update_one` con `$set`
  - `delete_one`

- Diferencia entre:

  - `matched_count`
  - `modified_count`

---

## ▶️ Ejecutar la aplicación

```bash
uvicorn main:app --reload
```

Abrir en el navegador:

```
http://localhost:8000/docs
```

---

## 📌 Conclusión

Este proyecto demuestra cómo construir una API moderna y segura utilizando FastAPI y MongoDB, aplicando buenas prácticas de arquitectura, seguridad y manejo de datos asíncronos.

Es un ejercicio completo que integra:

- Backend
- Base de datos NoSQL
- Autenticación
- Control de permisos

---

**Proyecto desarrollado con fines educativos.**
