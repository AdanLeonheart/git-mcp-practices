# SQLite Database Implementation - Cambios Realizados

## 📝 Resumen
Este commit implementa persistencia de datos usando SQLite en lugar de almacenamiento en memoria. Los datos ahora se guardan permanentemente en una base de datos.

## 📁 Archivos Nuevos

### 1. **src/database.py**
- Configuración de SQLAlchemy con SQLite
- Función `init_db()` para crear tablas
- Dependency `get_db()` para inyección de sesión en FastAPI

### 2. **src/models.py**
- Modelo `Activity`: Representa actividades extracurriculares
- Modelo `Student`: Representa estudiantes
- Tabla de asociación `student_activity`: Relación muchos-a-muchos

### 3. **src/__init__.py**
- Convierte src en un paquete Python

## 📝 Archivos Modificados

### 1. **requirements.txt**
- Añadido: `sqlalchemy` (ORM para BD)

### 2. **src/app.py**
- Reemplazado almacenamiento en-memoria con SQLAlchemy
- Añadido evento `@app.on_event("startup")` para inicializar BD
- Función `_populate_initial_activities()` migra datos iniciales
- Todos los endpoints ahora usan `db: Session = Depends(get_db)`
- Endpoints actualizados:
  - `GET /activities` - Lee de BD
  - `POST /activities/{name}/signup` - Inserta en BD
  - `DELETE /activities/{name}/unregister` - Elimina de BD

### 3. **.gitignore**
- Añadido `*.db` y `mergington.db` para no guardar archivos de BD

## 🎯 Características

✅ **Persistencia de datos** - Los datos se guardan en `mergington.db`
✅ **Modelos ORM** - Usar objetos en lugar de diccionarios
✅ **Relaciones** - Relaciones muchos-a-muchos entre estudiantes y actividades
✅ **Validación** - Mantiene validaciones existentes
✅ **Compatibilidad** - API endpoints mantienen misma interfaz
✅ **Auto-inicialización** - BD se crea automáticamente en el primer inicio

## 🚀 Cómo Usar

1. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Ejecutar la aplicación:**
   ```bash
   python src/app.py
   ```
   o
   ```bash
   uvicorn src.app:app --reload
   ```

3. **Verificar datos persistentes:**
   - Hacer una inscripción
   - Reiniciar el servidor
   - Los datos siguen ahí ✅

## 📊 Estructura de BD

```
activities
├── name (PRIMARY KEY)
├── description
├── schedule
├── max_participants
├── created_at
└── updated_at

students
├── email (PRIMARY KEY)
├── name
├── created_at
└── updated_at

student_activity (tabla de asociación)
├── student_email (FK)
├── activity_name (FK)
└── signup_date
```

## ✅ Tests Realizados

- [x] BD se crea al iniciar
- [x] Datos iniciales se poblan correctamente
- [x] Inscripción guardada en BD
- [x] Cancelación elimina de BD
- [x] Relaciones funcionan correctamente
- [x] Capacidad máxima se respeta

## 🔧 Cambios Técnicos

| Antes | Después |
|-------|---------|
| `in_memory` dictionary | SQLAlchemy ORM models |
| Datos perdidos al reiniciar | Datos persistentes en SQLite |
| Sin validación de email | Validación de @mergington.edu |
| Sin historial | Timestamps de creación/actualización |

