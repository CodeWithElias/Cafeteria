import logging
from django.core.management.base import BaseCommand
from django.db import connection
from django.conf import settings
import psycopg2
import os

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = 'Diagnostica la conexión a la base de datos'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('\n' + '='*80))
        self.stdout.write(self.style.SUCCESS('DIAGNÓSTICO DE CONEXIÓN A BASE DE DATOS'))
        self.stdout.write(self.style.SUCCESS('='*80 + '\n'))

        # 1. Variables de entorno
        self.stdout.write(self.style.WARNING('1️⃣  VARIABLES DE ENTORNO CARGADAS:'))
        self.stdout.write('-' * 80)
        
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
            self.stdout.write(f"  {key}: {display_value}")

        # 2. Django settings
        self.stdout.write('\n' + self.style.WARNING('2️⃣  CONFIGURACIÓN DJANGO SETTINGS:'))
        self.stdout.write('-' * 80)
        
        db_config = settings.DATABASES['default']
        self.stdout.write(f"  ENGINE: {db_config['ENGINE']}")
        self.stdout.write(f"  NAME: {db_config['NAME']}")
        self.stdout.write(f"  USER: {db_config['USER']}")
        self.stdout.write(f"  PASSWORD: {'***' * 5 if db_config['PASSWORD'] else 'NO SET'}")
        self.stdout.write(f"  HOST: {db_config['HOST']}")
        self.stdout.write(f"  PORT: {db_config['PORT']}")
        self.stdout.write(f"  OPTIONS: {db_config.get('OPTIONS', {})}")

        # 3. Intentar conectar con Django
        self.stdout.write('\n' + self.style.WARNING('3️⃣  INTENTANDO CONECTAR CON DJANGO:'))
        self.stdout.write('-' * 80)
        
        try:
            logger.info("Intentando obtener cursor de base de datos...")
            with connection.cursor() as cursor:
                logger.info("✅ Cursor obtenido exitosamente")
                cursor.execute("SELECT 1")
                result = cursor.fetchone()
                if result:
                    self.stdout.write(self.style.SUCCESS("✅ CONEXIÓN EXITOSA CON DJANGO"))
                    self.stdout.write(f"   Respuesta del servidor: {result}")
                else:
                    self.stdout.write(self.style.WARNING("⚠️  Conexión establecida pero sin respuesta esperada"))
                    
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"❌ ERROR DE CONEXIÓN:"))
            self.stdout.write(f"   Tipo: {type(e).__name__}")
            self.stdout.write(f"   Mensaje: {str(e)}")
            logger.exception("Excepción completa:")

        # 4. Prueba con psycopg2
        self.stdout.write('\n' + self.style.WARNING('4️⃣  PRUEBA DIRECTA CON PSYCOPG2:'))
        self.stdout.write('-' * 80)
        
        try:
            logger.info("Conectando directamente con psycopg2...")
            
            # Determinar si usar sslmode='require' o no
            sslmode = db_config.get('OPTIONS', {}).get('sslmode', 'require')
            
            conn = psycopg2.connect(
                host=db_config['HOST'],
                port=db_config['PORT'],
                user=db_config['USER'],
                password=db_config['PASSWORD'],
                database=db_config['NAME'],
                sslmode=sslmode
            )
            
            self.stdout.write(self.style.SUCCESS("✅ CONEXIÓN DIRECTA CON PSYCOPG2 EXITOSA"))
            conn.close()
            
        except ImportError:
            self.stdout.write(self.style.WARNING("⚠️  psycopg2 no está instalado"))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"❌ ERROR CON PSYCOPG2:"))
            self.stdout.write(f"   Tipo: {type(e).__name__}")
            self.stdout.write(f"   Mensaje: {str(e)}")
            logger.exception("Excepción completa:")

        self.stdout.write('\n' + self.style.SUCCESS('='*80))
        self.stdout.write(self.style.SUCCESS('FIN DEL DIAGNÓSTICO'))
        self.stdout.write(self.style.SUCCESS('='*80 + '\n'))
