# 🔍 GUÍA DE DIAGNÓSTICO - CONEXIÓN A BASE DE DATOS

He agregado **3 herramientas** para diagnosticar el problema de conexión a Supabase:

## 📋 Herramientas de Diagnóstico

### 1️⃣ **Script independiente** (Sin dependencia de Django)
```bash
python test_db_connection.py
```

**Ventajas:**
- Se ejecuta independientemente
- Muestra todos los logs en tiempo real
- Crea archivo `django_debug.log` con historial completo

---

### 2️⃣ **Comando Django personalizado** (Recomendado)
```bash
python manage.py check_db
```

**Ventajas:**
- Usa la configuración de Django
- Mejor integración con el proyecto
- Salida formateada y colorizada

---

### 3️⃣ **Archivo de logs**
Se generarán dos archivos de log:

- **`django_debug.log`** - Logs generales del proyecto
- **`database_connection.log`** - Logs específicos de conexión a BD

Para verlos en tiempo real:
```bash
tail -f django_debug.log
tail -f database_connection.log
```

---

## 🚀 PASOS PARA DIAGNOSTICAR

### Paso 1: Ejecuta el comando de diagnóstico
```bash
python manage.py check_db
```

Este comando te mostrará:
- ✅ Variables de entorno cargadas
- ✅ Configuración de Django
- ✅ Intentos de conexión con detalles
- ✅ Logs detallados de errores

### Paso 2: Revisa la salida
Busca estas secciones:
1. **VARIABLES DE ENTORNO** - ¿Se cargan correctamente?
2. **CONFIGURACIÓN DJANGO** - ¿Los valores son correctos?
3. **CONEXIÓN CON DJANGO** - ¿Puede conectar?
4. **PSYCOPG2** - ¿La conexión directa funciona?

### Paso 3: Interpreta los resultados

**Si ves ✅ en todas:**
→ El problema NO es la conexión, es otra cosa

**Si ves ❌ en algunas:**
→ Revisa el mensaje de error específico

---

## 🔐 SEGURIDAD IMPORTANTE

⚠️ **Tu contraseña de Supabase está expuesta en el chat**

Cámbiala inmediatamente en:
1. Dashboard de Supabase → Settings → Database
2. Genera una nueva contraseña
3. Actualiza tu archivo `.env`

---

## 📝 INFORMACIÓN QUE VAS A VER

Cuando ejecutes `python manage.py check_db`, verás algo como:

```
================================================================================
DIAGNÓSTICO DE CONEXIÓN A BASE DE DATOS
================================================================================

1️⃣  VARIABLES DE ENTORNO CARGADAS:
--------------------------------------------------------------------------------
  DB_ENGINE: django.db.backends.postgresql
  DB_NAME: postgres
  DB_USER: postgres.qfqhbugctuiyunmmwiux
  DB_PASSWORD: *******************
  DB_HOST: db.qfqhbugctuiyunmmwiux.supabase.co
  DB_PORT: 5432

2️⃣  CONFIGURACIÓN DJANGO SETTINGS:
  ENGINE: django.db.backends.postgresql
  NAME: postgres
  USER: postgres.qfqhbugctuiyunmmwiux
  PASSWORD: *******************
  HOST: db.qfqhbugctuiyunmmwiux.supabase.co
  PORT: 5432
  OPTIONS: {'sslmode': 'require'}

3️⃣  INTENTANDO CONECTAR CON DJANGO:
  ✅ CONEXIÓN EXITOSA CON DJANGO

4️⃣  PRUEBA DIRECTA CON PSYCOPG2:
  ✅ CONEXIÓN DIRECTA CON PSYCOPG2 EXITOSA
```

---

## ❓ PREGUNTAS FRECUENTES

**P: ¿Por qué sigo teniendo timeout?**
R: Puede ser:
- Firewall bloqueando puerto 5432
- Credenciales incorrectas
- Host incorrecto
- Supabase no accesible desde tu red

**P: ¿Qué significa "Connection timed out"?**
R: Tu máquina no puede alcanzar el servidor. Verifica:
- ¿Tu ISP bloquea conexiones externas?
- ¿Firewall de Windows está bloqueando?
- ¿El host está correcto?

**P: ¿Cómo sé si es un problema de red?**
R: Intenta con otro dispositivo o VPN. Si funciona en otro lugar, es un problema de red local.

---

## 💡 PRÓXIMOS PASOS

1. Ejecuta: `python manage.py check_db`
2. Comparte la salida del diagnóstico
3. Veremos exactamente dónde está el problema
