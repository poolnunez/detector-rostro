from flask import Flask, render_template, Response, jsonify, request
import cv2
import numpy as np
import os
import base64
from datetime import datetime
import logging
from config import *

import utils.transport
import utils.session
# Configurar logging
logging.basicConfig(
    level=getattr(logging, LOGGING_CONFIG['level']),
    format=LOGGING_CONFIG['format']
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Cargar el clasificador de rostros de OpenCV
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Variable global para el estado de la cámara
camera = None
is_detecting = False

def get_camera():
    """Obtener la cámara web"""
    global camera
    if camera is None:
        camera = cv2.VideoCapture(0)
        camera.set(cv2.CAP_PROP_FRAME_WIDTH, CAMERA_CONFIG['width'])
        camera.set(cv2.CAP_PROP_FRAME_HEIGHT, CAMERA_CONFIG['height'])
        camera.set(cv2.CAP_PROP_FPS, CAMERA_CONFIG['fps'])
        logger.info(f"Cámara inicializada: {CAMERA_CONFIG['width']}x{CAMERA_CONFIG['height']} @ {CAMERA_CONFIG['fps']}fps")
    return camera

def detect_faces(frame):
    """Detectar rostros en un frame"""
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=FACE_DETECTION_CONFIG['scale_factor'],
        minNeighbors=FACE_DETECTION_CONFIG['min_neighbors'],
        minSize=FACE_DETECTION_CONFIG['min_size'],
        maxSize=FACE_DETECTION_CONFIG['max_size']
    )
    
    # Dibujar rectángulos alrededor de los rostros detectados
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), DETECTION_COLORS['face_rectangle'], DETECTION_COLORS['rectangle_thickness'])
        cv2.putText(frame, 'Rostro', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, DETECTION_COLORS['text_color'], DETECTION_COLORS['text_thickness'])
    
    return frame, len(faces)

def generate_frames():
    """Generar frames para streaming de video"""
    global is_detecting
    camera = get_camera()
    
    while is_detecting:
        success, frame = camera.read()
        if not success:
            break
        
        # Detectar rostros si está habilitado
        if is_detecting:
            frame, face_count = detect_faces(frame)
        
        # Convertir frame a JPEG
        ret, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/')
def index():
    """Página principal"""
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    """Stream de video para detección de rostros"""
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/start_detection')
def start_detection():
    """Iniciar detección de rostros"""
    global is_detecting
    is_detecting = True
    return jsonify({'status': 'success', 'message': 'Detección iniciada'})

@app.route('/stop_detection')
def stop_detection():
    """Detener detección de rostros"""
    global is_detecting
    is_detecting = False
    return jsonify({'status': 'success', 'message': 'Detección detenida'})

@app.route('/capture_photo')
def capture_photo():
    """Capturar una foto con detección de rostros"""
    camera = get_camera()
    success, frame = camera.read()
    
    if success:
        # Detectar rostros en la foto
        frame_with_faces, face_count = detect_faces(frame)
        
        # Convertir a base64 para enviar al frontend
        ret, buffer = cv2.imencode('.jpg', frame_with_faces)
        img_base64 = base64.b64encode(buffer).decode('utf-8')
        
        return jsonify({
            'status': 'success',
            'image': img_base64,
            'face_count': face_count,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
    
    return jsonify({'status': 'error', 'message': 'No se pudo capturar la imagen'})

@app.route('/upload_image', methods=['POST'])
def upload_image():
    """Procesar imagen subida por el usuario"""
    if 'image' not in request.files:
        return jsonify({'status': 'error', 'message': 'No se encontró imagen'})
    
    file = request.files['image']
    if file.filename == '':
        return jsonify({'status': 'error', 'message': 'No se seleccionó archivo'})
    
    # Leer la imagen
    file_bytes = file.read()
    nparr = np.frombuffer(file_bytes, np.uint8)
    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    if frame is None:
        return jsonify({'status': 'error', 'message': 'No se pudo procesar la imagen'})
    
    # Detectar rostros
    frame_with_faces, face_count = detect_faces(frame)
    
    # Convertir a base64
    ret, buffer = cv2.imencode('.jpg', frame_with_faces)
    img_base64 = base64.b64encode(buffer).decode('utf-8')
    
    return jsonify({
        'status': 'success',
        'image': img_base64,
        'face_count': face_count,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    })

@app.route('/stats')
def get_stats():
    """Obtener estadísticas del sistema"""
    camera = get_camera()
    if camera is not None:
        fps = camera.get(cv2.CAP_PROP_FPS)
        width = camera.get(cv2.CAP_PROP_FRAME_WIDTH)
        height = camera.get(cv2.CAP_PROP_FRAME_HEIGHT)
    else:
        fps = width = height = 0
    
    return jsonify({
        'fps': fps,
        'resolution': f'{int(width)}x{int(height)}',
        'is_detecting': is_detecting
    })

@app.route('/health')
def health_check():
    """Endpoint de salud para Render"""
    return jsonify({
        'status': 'healthy',
        'message': 'Detector de Rostros funcionando correctamente',
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    # Configuración para producción
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '0.0.0.0')
    debug = os.environ.get('DEBUG', 'False').lower() == 'true'
    
    logger.info("Iniciando aplicación de detección de rostros...")
    logger.info(f"Puerto: {port}, Host: {host}, Debug: {debug}")
    
    app.run(
        debug=debug, 
        host=host, 
        port=port
    ) 