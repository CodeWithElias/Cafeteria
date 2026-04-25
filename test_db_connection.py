#!/usr/bin/env python
"""
Script de diagnóstico para probar conexión a la base de datos.
Ejecutar con: python test_db_connection.py
"""
import os
import sys
import logging
from pathlib import Path

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Mysitecoffe.settings')

# Setup logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

print("\n" + "="*80)
print("DIAGNÓSTICO DE CONEXIÓN A BASE DE DATOS")
print("="*80 + "\n")

# 1. Verificar variables de entorno
print("1️⃣  VARIABLES DE ENTORNO CARGADAS:")
print("-" * 80)

from dotenv import load_dotenv
load_dotenv()

env_vars = {
    'DB_ENGINE': os.environ.get('DB_ENGINE', 'NO SET'),
    'DB_NAME': os.environ.get('DB_NAME', 'NO SET'),
    'DB_USER': os.environ.get('DB_USER', 'NO SET'),
    'DB_PASSWORD': os.environ.get('DB_PASSWORD', 'NO SET'),
    'DB_HOST': os.environ.get('DB_HOST', 'NO SET'),
    'DB_PORT': os.environ.get('DB_PORT', 'NO SET'),
}

for key, value in env_vars.items():
    if key == 'DB_PASSWORD':
        display_value = '***' * 5 if value and value != 'NO SET' else value
    else:
        display_value = value
    print(f"  {key}: {display_value}")

# 2. Verificar Django settings
print("\n2️⃣  CONFIGURACIÓN DJANGO SETTINGS:")
print("-" * 80)

import django
from django.conf import settings

django.setup()

db_config = settings.DATABASES['default']
print(f"  ENGINE: {db_config['ENGINE']}")
print(f"  NAME: {db_config['NAME']}")
print(f"  USER: {db_config['USER']}")
print(f"  PASSWORD: {'***' * 5 if db_config['PASSWORD'] else 'NO SET'}")
print(f"  HOST: {db_config['HOST']}")
print(f"  PORT: {db_config['PORT']}")
print(f"  OPTIONS: {db_config.get('OPTIONS', {})}")

# 3. Intentar conectar a la BD
print("\n3️⃣  INTENTANDO CONECTAR A LA BASE DE DATOS:")
print("-" * 80)

try:
    from django.db import connection
    
    logger.info("Intentando obtener cursor de base de datos...")
    with connection.cursor() as cursor:
        logger.info("✅ Cursor obtenido exitosamente")
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        if result:
            print("✅ CONEXIÓN EXITOSA A LA BASE DE DATOS")
            print(f"   Respuesta del servidor: {result}")
        else:
            print("⚠️  Conexión establecida pero sin respuesta esperada")
            
except Exception as e:
    print(f"❌ ERROR DE CONEXIÓN:")
    print(f"   Tipo: {type(e).__name__}")
    print(f"   Mensaje: {str(e)}")
    logger.exception("Excepción completa:")
    
    # Información adicional
    print("\n   Detalles adicionales:")
    import traceback
    traceback.print_exc()

# 4. Probar con psycopg2 directamente (si está disponible)
print("\n4️⃣  PRUEBA DIRECTA CON PSYCOPG2:")
print("-" * 80)

try:
    import psycopg2
    
    logger.info("Conectando directamente con psycopg2...")
    conn = psycopg2.connect(
        host=db_config['HOST'],
        port=db_config['PORT'],
        user=db_config['USER'],
        password=db_config['PASSWORD'],
        database=db_config['NAME'],
        sslmode='require'
    )
    
    print("✅ CONEXIÓN DIRECTA CON PSYCOPG2 EXITOSA")
    conn.close()
    
except ImportError:
    print("⚠️  psycopg2 no está instalado")
except Exception as e:
    print(f"❌ ERROR CON PSYCOPG2:")
    print(f"   Tipo: {type(e).__name__}")
    print(f"   Mensaje: {str(e)}")
    logger.exception("Excepción completa:")

print("\n" + "="*80)
print("FIN DEL DIAGNÓSTICO")
print("="*80 + "\n")
