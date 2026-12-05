# Calculadora de consumo de energía y agua

Aplicación de tres capas: **Angular** (frontend) + **Python/FastAPI** (backend) + **MySQL** (base de datos).

## Estructura

```
consumo-app/
├── consumo_db.sql        Base de datos (tablas tarifas y consumos)
├── backend/              API REST con FastAPI
└── frontend/             App Angular
```

## Puesta en marcha

### 1. Base de datos

Ejecutar `consumo_db.sql` en phpMyAdmin, MySQL Workbench o la consola:

```bash
mysql -u root -p < consumo_db.sql
```

Si tu usuario root tiene clave, editar `backend/.env`.

### 2. Backend (puerto 8000)

```bash
cd backend
python -m venv venv
venv\Scripts\activate            # Windows
source venv/bin/activate         # Linux/macOS
pip install fastapi "uvicorn[standard]" mysql-connector-python python-dotenv
uvicorn main:app --reload
```

Probar en http://localhost:8000/docs

### 3. Frontend (puerto 4200)

```bash
cd frontend
npm install
ng serve
```

Abrir http://localhost:4200

## Fórmulas

- Consumo = lectura actual − lectura anterior
- Total a pagar = consumo × tarifa por unidad + cargo fijo
