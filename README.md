# 🎯 Detector de Rostros - AI Vision

Un sistema de detección de rostros en tiempo real construido con Flask y OpenCV, con una interfaz web moderna y atractiva.

## ✨ Características

- 🔍 **Detección en tiempo real**: Detecta rostros usando la cámara web
- 📸 **Captura de fotos**: Toma instantáneas con detección automática
- 📁 **Subida de imágenes**: Procesa imágenes subidas por el usuario
- 📊 **Estadísticas en vivo**: Muestra FPS, resolución y estado del sistema
- 🎨 **Interfaz moderna**: Diseño responsive con gradientes y animaciones
- 📱 **Compatible móvil**: Funciona perfectamente en dispositivos móviles

## 🚀 Instalación

### Prerrequisitos

- Python 3.7 o superior
- Cámara web (para detección en tiempo real)

### Desarrollo Local

1. **Clona o descarga el proyecto**
   ```bash
   git clone <url-del-repositorio>
   cd detector-rostro
   ```

2. **Instala las dependencias**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ejecuta la aplicación**
   ```bash
   python app.py
   # O usa el script de inicio:
   python run.py
   ```

4. **Abre tu navegador**
   - Ve a `http://localhost:5000`
   - ¡Disfruta de la detección de rostros!

### 🚀 Deploy en Render (Producción)

Para desplegar en Render, sigue la guía completa en [DEPLOY.md](DEPLOY.md):

1. **Sube tu código a GitHub**
2. **Conecta tu repositorio en Render**
3. **Configura el servicio web**
4. **¡Tu app estará disponible en producción!**

**URL de ejemplo:** `https://tu-app-name.onrender.com`

## 🎮 Cómo usar

### Detección en Tiempo Real
1. Haz clic en **"Iniciar Detección"**
2. Permite el acceso a la cámara cuando el navegador lo solicite
3. Los rostros detectados se marcarán con rectángulos verdes
4. Haz clic en **"Detener Detección"** para parar

### Captura de Fotos
1. Haz clic en **"Capturar Foto"**
2. La imagen se procesará automáticamente
3. Verás el resultado con los rostros marcados

### Subir Imágenes
1. Haz clic en **"Seleccionar Imagen"**
2. Elige una imagen de tu dispositivo
3. La imagen se procesará y mostrará los rostros detectados

### Estadísticas
1. Haz clic en **"Ver Estadísticas"**
2. Observa información en tiempo real sobre:
   - FPS (Frames por segundo)
   - Resolución de la cámara
   - Estado de la detección

## 🛠️ Tecnologías utilizadas

- **Backend**: Flask (Python)
- **Computer Vision**: OpenCV
- **Frontend**: HTML5, CSS3, JavaScript
- **UI/UX**: Font Awesome, Gradientes CSS, Animaciones

## 📁 Estructura del proyecto

```
detector-rostro/
├── app.py                 # Aplicación principal Flask
├── config.py             # Configuración del sistema
├── run.py                # Script de inicio amigable
├── requirements.txt      # Dependencias de Python
├── Procfile             # Configuración para Render
├── runtime.txt          # Versión de Python
├── render.yaml          # Configuración de Render
├── DEPLOY.md            # Guía de deploy en Render
├── README.md            # Este archivo
├── .gitignore           # Archivos a ignorar
└── templates/
    └── index.html       # Interfaz web principal
```

## 🔧 Configuración avanzada

### Cambiar puerto
Edita la última línea en `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5000)  # Cambia 5000 por tu puerto
```

### Ajustar sensibilidad de detección
En `app.py`, modifica los parámetros en la función `detect_faces`:
```python
faces = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,    # Factor de escala (1.1 = más sensible)
    minNeighbors=5,     # Vecinos mínimos (menos = más detecciones)
    minSize=(30, 30)    # Tamaño mínimo del rostro
)
```

## 🐛 Solución de problemas

### La cámara no funciona
- Verifica que tu cámara web esté conectada y funcionando
- Asegúrate de permitir el acceso a la cámara en tu navegador
- Prueba con diferentes navegadores (Chrome, Firefox, Edge)

### Error de dependencias
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### Detección lenta
- Reduce la resolución de la cámara en `app.py`
- Aumenta `minNeighbors` para menos detecciones pero más rápidas
- Cierra otras aplicaciones que usen la cámara

## 🤝 Contribuir

¡Las contribuciones son bienvenidas! Para contribuir:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 🙏 Agradecimientos

- OpenCV por las herramientas de computer vision
- Flask por el framework web
- Font Awesome por los iconos
- La comunidad de Python por el soporte

---

**¡Disfruta detectando rostros! 🎉** 