#!/usr/bin/env python3
"""
SCRIPT DE VERIFICACIÓN - Cafetería
Verifica que todo está correctamente instalado y configurado
Ejecutar con: python verify_setup.py
"""

import os
import sys
import subprocess

def check_file_exists(filepath, description):
    """Verifica si un archivo existe"""
    if os.path.exists(filepath):
        print(f"✅ {description}")
        return True
    else:
        print(f"❌ {description} - FALTA")
        return False

def main():
    print("\n" + "="*80)
    print("VERIFICACIÓN DE INSTALACIÓN - SISTEMA CAFETERÍA")
    print("="*80 + "\n")
    
    checks = []
    
    # 1. Verificar archivos de configuración
    print("📋 ARCHIVOS DE CONFIGURACIÓN:")
    checks.append(check_file_exists('.env', 'Archivo .env'))
    checks.append(check_file_exists('manage.py', 'manage.py (Django)'))
    checks.append(check_file_exists('requirements.txt', 'requirements.txt'))
    
    print("\n🎨 ARCHIVOS DE DISEÑO:")
    checks.append(check_file_exists('static/css/styles.css', 'CSS principal'))
    checks.append(check_file_exists('static/js/main.js', 'JavaScript principal'))
    
    print("\n📄 TEMPLATES:")
    checks.append(check_file_exists('templates/base.html', 'Template base'))
    checks.append(check_file_exists('templates/personas/login.html', 'Template login'))
    checks.append(check_file_exists('templates/personas/dashboard.html', 'Template dashboard'))
    
    print("\n📦 APPS DE DJANGO:")
    checks.append(os.path.isdir('personas'))
    print('✅ App personas' if os.path.isdir('personas') else '❌ App personas')
    checks.append(os.path.isdir('menu'))
    print('✅ App menu' if os.path.isdir('menu') else '❌ App menu')
    checks.append(os.path.isdir('operaciones'))
    print('✅ App operaciones' if os.path.isdir('operaciones') else '❌ App operaciones')
    checks.append(os.path.isdir('categoria'))
    print('✅ App categoria' if os.path.isdir('categoria') else '❌ App categoria')
    checks.append(os.path.isdir('auditoria'))
    print('✅ App auditoria' if os.path.isdir('auditoria') else '❌ App auditoria')
    
    print("\n" + "="*80)
    
    # Resumen
    total_checks = len([c for c in checks if isinstance(c, bool)])
    passed = sum([c for c in checks if isinstance(c, bool)])
    
    print(f"\n📊 RESUMEN: {passed}/{total_checks} verificaciones pasadas\n")
    
    if passed == total_checks:
        print("✅ ¡TODO ESTÁ CORRECTO! Puedes iniciar el servidor:\n")
        print("   python manage.py runserver\n")
        print("   Accede a: http://127.0.0.1:8000\n")
    else:
        print("⚠️  Algunos archivos faltan. Verifica tu instalación.\n")
    
    print("="*80 + "\n")

if __name__ == '__main__':
    main()
