# 🚀 Guía de Deploy en Render

Esta guía te ayudará a desplegar el Detector de Rostros en Render de manera fácil y rápida.

## 📋 Prerrequisitos

- Una cuenta en [Render](https://render.com)
- Un repositorio Git con el código del proyecto
- Python 3.12 o superior

## 🔧 Pasos para el Deploy

### 1. Preparar el Repositorio

Asegúrate de que tu repositorio contenga todos estos archivos:

```
detector-rostro/
├── app.py                 # Aplicación principal
├── config.py             # Configuración
├── requirements.txt      # Dependencias
├── Procfile             # Configuración para Render
├── runtime.txt          # Versión de Python
├── render.yaml          # Configuración de Render (opcional)
├── templates/
│   └── index.html       # Interfaz web
└── README.md            # Documentación
```

### 2. Crear una Cuenta en Render

1. Ve a [render.com](https://render.com)
2. Regístrate con tu cuenta de GitHub
3. Conecta tu repositorio

### 3. Desplegar la Aplicación

#### Opción A: Usando render.yaml (Recomendado)

1. **Conecta tu repositorio** en Render
2. **Selecciona "New Web Service"**
3. **Conecta tu repositorio de GitHub**
4. **Render detectará automáticamente** la configuración del `render.yaml`
5. **Haz clic en "Create Web Service"**

#### Opción B: Configuración Manual

1. **Conecta tu repositorio** en Render
2. **Selecciona "New Web Service"**
3. **Configura los siguientes parámetros:**

```
Name: detector-rostro
Environment: Python
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app
```

4. **Variables de entorno (opcionales):**
   - `DEBUG`: `False`
   - `LOG_LEVEL`: `INFO`

5. **Haz clic en "Create Web Service"**

### 4. Configuración Avanzada

#### Variables de Entorno Recomendadas

```bash
DEBUG=False
LOG_LEVEL=INFO
HOST=0.0.0.0
```

#### Configuración de Escalado

- **Plan Free**: Ideal para pruebas y desarrollo
- **Plan Starter**: Para uso en producción con tráfico moderado
- **Plan Standard**: Para aplicaciones con alto tráfico

## 🌐 Acceso a la Aplicación

Una vez desplegada, tu aplicación estará disponible en:

```
https://tu-app-name.onrender.com
```

## 🔍 Verificación del Deploy

### 1. Health Check

Visita: `https://tu-app-name.onrender.com/health`

Deberías ver:
```json
{
  "status": "healthy",
  "message": "Detector de Rostros funcionando correctamente",
  "timestamp": "2024-01-01T12:00:00"
}
```

### 2. Página Principal

Visita: `https://tu-app-name.onrender.com`

Deberías ver la interfaz del detector de rostros.

## ⚠️ Limitaciones en Render

### Funciones que NO funcionarán en Render:

1. **Detección en tiempo real con cámara web**
   - Los servidores de Render no tienen acceso a cámaras web
   - Esta función solo funciona en desarrollo local

2. **Captura de fotos desde cámara**
   - Por la misma razón, no hay acceso a hardware de cámara

### Funciones que SÍ funcionarán:

1. **Subida de imágenes** ✅
2. **Detección de rostros en imágenes subidas** ✅
3. **Estadísticas del sistema** ✅
4. **Health checks** ✅
5. **Interfaz web completa** ✅

## 🛠️ Solución de Problemas

### Error: "Build failed"

**Solución:**
1. Verifica que `requirements.txt` esté correcto
2. Asegúrate de que `runtime.txt` especifique Python 3.12
3. Revisa los logs de build en Render

### Error: "Application failed to start"

**Solución:**
1. Verifica que `Procfile` esté presente y correcto
2. Asegúrate de que `app.py` tenga la configuración correcta
3. Revisa los logs de la aplicación

### Error: "Module not found"

**Solución:**
1. Verifica que todas las dependencias estén en `requirements.txt`
2. Asegúrate de que las versiones sean compatibles
3. Intenta con versiones más recientes de las dependencias

## 📊 Monitoreo

### Logs en Render

1. Ve a tu servicio en Render
2. Haz clic en "Logs"
3. Monitorea los logs en tiempo real

### Métricas

Render proporciona métricas básicas:
- Uptime
- Response time
- Error rate

## 🔄 Actualizaciones

Para actualizar tu aplicación:

1. **Haz push** de los cambios a tu repositorio
2. **Render detectará automáticamente** los cambios
3. **Iniciará un nuevo deploy** automáticamente
4. **La aplicación se actualizará** sin tiempo de inactividad

## 💡 Consejos para Producción

1. **Usa HTTPS**: Render proporciona SSL automáticamente
2. **Configura variables de entorno**: Para configuraciones sensibles
3. **Monitorea los logs**: Para detectar problemas rápidamente
4. **Usa un plan pagado**: Para mejor rendimiento y soporte
5. **Configura alertas**: Para ser notificado de problemas

## 🆘 Soporte

Si tienes problemas:

1. **Revisa los logs** en Render
2. **Verifica la documentación** de Render
3. **Consulta los issues** del repositorio
4. **Contacta al soporte** de Render

---

**¡Tu Detector de Rostros estará listo para usar en producción! 🎉** 