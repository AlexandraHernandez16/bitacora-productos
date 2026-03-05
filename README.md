# Sistema de Gestión de Productos con JWT y Bitácora

Sistema Django REST Framework con autenticación JWT, CRUD de productos y auditoría automática.

---

##  Instalación Rápida

### 1. Instalar Dependencias
```bash
cd GestionProductos
pip install -r ../requirements.txt
```

### 2. Ejecutar Migraciones
```bash
python manage.py migrate
```

### 3. Iniciar Servidor
```bash
python manage.py runserver
```

Servidor en: **http://localhost:8000**

---

## 📚 Documentación Interactiva - Swagger UI

### Acceder a Swagger
- **URL:** http://localhost:8000/api/docs/

### Autenticarse en Swagger

Registra un nuevo usuario:
1. Busca el endpoint **`POST /api/usuarios/`**
2. Haz clic en **"Try it out"**

**Body:**
```json
{
  "username": "nuevouser",
  "email": "user@example.com",
  "password": "MiPassword123!",
  "password_confirm": "MiPassword123!",
  "first_name": "Juan",
  "last_name": "Pérez"
}
```

Iniciar sesión para obtener token:
1. Busca el endpoint **`POST /api/auth/login/`**
2. Haz clic en **"Try it out"**
3. Completa el body:
   ```json
   {
     "username": "nuevouser",
     "password": "MiPassword123!"
   }
   ```
4. Haz clic en **"Execute"**
5. **Copia el valor del token `access`**
6. Haz clic en el botón **"Authorize"** (arriba a la derecha)
7. Pega: `Bearer {tu_token_aqui}`
8. Haz clic en **"Authorize"** y luego **"Close"**

¡Listo! Todos los endpoints ahora usarán tu token automáticamente.

---

## 🔌 Endpoints de la API

### **AUTENTICACIÓN**

#### POST `/api/auth/login/`
**Body:**
```json
{
  "username": "admin",
  "password": "admin123"
}
```
**Response:**
```json
{
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "username": "admin",
  "email": "admin@localhost.com"
}
```

#### POST `/api/auth/refresh/`
**Body:**
```json
{
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```
**Response:**
```json
{
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

---

### **USUARIOS**

#### POST `/api/usuarios/` (Registrar)
**Body:**
```json
{
  "username": "nuevouser",
  "email": "user@example.com",
  "password": "MiPassword123!",
  "password_confirm": "MiPassword123!",
  "first_name": "Juan",
  "last_name": "Pérez"
}
```

#### GET `/api/usuarios/` (Listar - Requiere Token)
**Query Parameters:**
- `search`: Buscar por username, email o nombre
- `ordering`: Ordenar por campo (ej: `-fecha_creacion`)

#### GET `/api/usuarios/perfil/` (Mi Perfil - Requiere Token)

#### GET `/api/usuarios/{id}/` (Obtener Usuario - Requiere Token)

#### PUT `/api/usuarios/{id}/` (Actualizar - Requiere Token)
**Body:**
```json
{
  "first_name": "Juan",
  "last_name": "García Pérez"
}
```

#### DELETE `/api/usuarios/{id}/` (Eliminar - Requiere Token)

---

### **PRODUCTOS**

#### POST `/api/productos/` (Crear - Requiere Token)
**Body:**
```json
{
  "nombre": "Laptop Dell XPS",
  "precio": 999.99,
  "stock": 10,
  "categoria": "Computadoras",
  "descripcion": "Laptop de alto rendimiento"
}
```

#### GET `/api/productos/` (Listar - Requiere Token)
**Query Parameters:**
- `search`: Buscar por nombre, descripción o categoría
- `categoria`: Filtrar por categoría
- `ordering`: Ordenar (ej: `-precio`, `nombre`)

#### GET `/api/productos/{id}/` (Obtener Producto - Requiere Token)

#### PUT `/api/productos/{id}/` (Actualizar - Requiere Token)
**Body:**
```json
{
  "nombre": "Laptop Premium",
  "precio": 1299.99,
  "stock": 5
}
```

#### DELETE `/api/productos/{id}/` (Eliminar - Requiere Token)

---

### **BITÁCORA**

#### GET `/api/bitacora/` (Listar - Requiere Token)
**Query Parameters:**
- `search`: Buscar en descripción y tabla_afectada
- `usuario`: Filtrar por ID de usuario
- `accion`: Filtrar por acción (CREATE, READ, UPDATE, DELETE, LOGIN)
- `resultado`: Filtrar por resultado (éxito, fallo)
- `ordering`: Ordenar (ej: `-fecha` para más reciente)

**Response:**
```json
[
  {
    "id": 1,
    "usuario": 1,
    "usuario_username": "admin",
    "accion": "LOGIN",
    "tabla_afectada": "auth",
    "descripcion": "Usuario admin inició sesión",
    "fecha": "2026-03-05T10:00:00Z",
    "ip": "127.0.0.1",
    "resultado": "éxito"
  }
]
```

---

## 🎯 Flujo Completo en Swagger

1. **Registrar Usuario** → `POST /api/usuarios/`
2. **Iniciar Sesión** → `POST /api/auth/login/` (Copiar token `access`)
3. **Autorizarse** → Click en "Authorize" botón superior derecho
4. **Crear Producto** → `POST /api/productos/`
5. **Listar Productos** → `GET /api/productos/`
6. **Ver Bitácora** → `GET /api/bitacora/`
7. **Actualizar Producto** → `PUT /api/productos/{id}/`
8. **Eliminar Producto** → `DELETE /api/productos/{id}/`

---

## 🔗 URLs Útiles

| Descripción | URL |
|---|---|
| **API REST** | http://localhost:8000/api/ |
| **Swagger (Pruebas Interactivas)** | http://localhost:8000/api/docs/ |
| **ReDoc (Documentación)** | http://localhost:8000/api/redoc/ |
| **Admin Panel** | http://localhost:8000/admin/ |
| **Esquema OpenAPI (JSON)** | http://localhost:8000/api/schema/ |

---

## 🔒 Tipos de Acciones Registradas en Bitácora

| Acción | Descripción |
|--------|------------|
| **LOGIN** | Usuario inicia sesión |
| **LOGOUT** | Usuario cierra sesión |
| **CREATE** | Se crea un registro |
| **READ** | Se consulta un registro |
| **UPDATE** | Se actualiza un registro |
| **DELETE** | Se elimina un registro |

---

## 📝 Ejemplos con curl

### Registrar Usuario
```bash
curl -X POST http://localhost:8000/api/usuarios/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "juan",
    "email": "juan@example.com",
    "password": "Pass123!",
    "password_confirm": "Pass123!",
    "first_name": "Juan",
    "last_name": "Pérez"
  }'
```

### Iniciar Sesión
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "juan", "password": "Pass123!"}'
```

### Crear Producto (con token)
```bash
curl -X POST http://localhost:8000/api/productos/ \
  -H "Authorization: Bearer {tu_token_aqui}" \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Mouse",
    "precio": 25.99,
    "stock": 50,
    "categoria": "Accesorios",
    "descripcion": "Mouse inalámbrico"
  }'
```

### Listar Productos
```bash
curl -X GET http://localhost:8000/api/productos/ \
  -H "Authorization: Bearer {tu_token_aqui}"
```

### Ver Bitácora
```bash
curl -X GET http://localhost:8000/api/bitacora/ \
  -H "Authorization: Bearer {tu_token_aqui}"
```

---

## ⚠️ Errores Comunes

### "Invalid token" o "Token expired"
El token JWT expira cada hora. Obtén uno nuevo:
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

### "Permission denied" o "Not authenticated"
Incluye el header de autorización:
```bash
-H "Authorization: Bearer {token}"
```

### "User with this username already exists"
Usa un nombre de usuario diferente (no existente).

### Puerto 8000 en uso
```bash
python manage.py runserver 8001
```

### Base de datos corrupta
```bash
# Eliminar BD (Windows)
del db.sqlite3

# Eliminar BD (Linux/Mac)
rm db.sqlite3

# Recrear
python manage.py migrate
```

