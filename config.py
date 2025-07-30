# Configuración del Detector de Rostros
# Modifica estos valores según tus necesidades

import os

# Configuración de la cámara
CAMERA_CONFIG = {
    'width': 640,
    'height': 480,
    'fps': 30
}

# Configuración de detección de rostros
FACE_DETECTION_CONFIG = {
    'scale_factor': 1.1,      # Factor de escala (1.1 = más sensible, 1.2 = menos sensible)
    'min_neighbors': 5,       # Vecinos mínimos (menos = más detecciones, más = menos falsos positivos)
    'min_size': (30, 30),     # Tamaño mínimo del rostro detectado
    'max_size': (0, 0)        # Tamaño máximo (0, 0 = sin límite)
}

# Configuración de la aplicación Flask
FLASK_CONFIG = {
    'host': os.environ.get('HOST', '0.0.0.0'),
    'port': int(os.environ.get('PORT', 5000)),
    'debug': os.environ.get('DEBUG', 'False').lower() == 'true'
}

# Configuración de colores para la detección
DETECTION_COLORS = {
    'face_rectangle': (0, 255, 0),    # Verde para rectángulos de rostros
    'text_color': (0, 255, 0),        # Verde para texto
    'text_thickness': 2,
    'rectangle_thickness': 2
}

# Configuración de archivos
FILE_CONFIG = {
    'allowed_extensions': {'.jpg', '.jpeg', '.png', '.bmp', '.tiff'},
    'max_file_size': 10 * 1024 * 1024  # 10MB máximo
}

# Configuración de logging
LOGGING_CONFIG = {
    'level': os.environ.get('LOG_LEVEL', 'INFO'),
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
} 