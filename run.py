#!/usr/bin/env python3
"""
Script de inicio para el Detector de Rostros
Proporciona una interfaz de línea de comandos amigable
"""

import sys
import os
import subprocess
import time

def check_python_version():
    """Verificar que la versión de Python sea compatible"""
    if sys.version_info < (3, 7):
        print("❌ Error: Se requiere Python 3.7 o superior")
        print(f"   Versión actual: {sys.version}")
        return False
    print(f"✅ Python {sys.version.split()[0]} detectado")
    return True

def check_dependencies():
    """Verificar que las dependencias estén instaladas"""
    required_packages = ['flask', 'opencv-python', 'numpy', 'pillow']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package} instalado")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} no encontrado")
    
    if missing_packages:
        print("\n📦 Instalando dependencias faltantes...")
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
            print("✅ Dependencias instaladas correctamente")
            return True
        except subprocess.CalledProcessError:
            print("❌ Error al instalar dependencias")
            print("   Ejecuta manualmente: pip install -r requirements.txt")
            return False
    
    return True

def check_camera():
    """Verificar que la cámara esté disponible"""
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            cap.release()
            print("✅ Cámara web detectada")
            return True
        else:
            print("⚠️  Cámara web no disponible")
            print("   La aplicación funcionará pero sin detección en tiempo real")
            return True
    except Exception as e:
        print(f"⚠️  Error al verificar cámara: {e}")
        return True

def show_banner():
    """Mostrar banner de bienvenida"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                    🎯 DETECTOR DE ROSTROS                    ║
    ║                        AI Vision                             ║
    ║                                                              ║
    ║  Un sistema de detección de rostros en tiempo real          ║
    ║  construido con Flask y OpenCV                               ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def show_instructions():
    """Mostrar instrucciones de uso"""
    instructions = """
    🚀 INSTRUCCIONES:
    
    1. La aplicación se abrirá en tu navegador automáticamente
    2. Si no se abre, ve a: http://localhost:5000
    3. Haz clic en "Iniciar Detección" para comenzar
    4. Permite el acceso a la cámara cuando se solicite
    5. ¡Disfruta detectando rostros!
    
    📱 FUNCIONES DISPONIBLES:
    • Detección en tiempo real
    • Captura de fotos
    • Subida de imágenes
    • Estadísticas del sistema
    
    🛑 Para detener la aplicación: Ctrl+C
    """
    print(instructions)

def main():
    """Función principal"""
    show_banner()
    
    print("🔍 Verificando requisitos del sistema...")
    
    # Verificar versión de Python
    if not check_python_version():
        sys.exit(1)
    
    # Verificar dependencias
    if not check_dependencies():
        sys.exit(1)
    
    # Verificar cámara
    check_camera()
    
    print("\n" + "="*60)
    show_instructions()
    print("="*60)
    
    # Contar regresivamente
    print("\n🚀 Iniciando aplicación en:")
    for i in range(3, 0, -1):
        print(f"   {i}...")
        time.sleep(1)
    print("   ¡Vamos! 🎉\n")
    
    # Ejecutar la aplicación
    try:
        from app import app
        print("✅ Aplicación iniciada correctamente")
        print("🌐 Abriendo navegador...")
        
        # Intentar abrir el navegador automáticamente
        import webbrowser
        webbrowser.open('http://localhost:5000')
        
        app.run(debug=False, host='0.0.0.0', port=5000)
        
    except KeyboardInterrupt:
        print("\n\n👋 ¡Hasta luego! Gracias por usar el Detector de Rostros")
    except Exception as e:
        print(f"\n❌ Error al iniciar la aplicación: {e}")
        print("   Verifica que el puerto 5000 esté disponible")
        sys.exit(1)

if __name__ == '__main__':
    main() 