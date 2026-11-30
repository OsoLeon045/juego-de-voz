# 🎤 Juego de Pronunciación - Flask

Una aplicación web interactiva para practicar pronunciación en español con 3 niveles de dificultad.

## 📋 Requisitos

- Python 3.7 o superior
- pip (gestor de paquetes de Python)
- Micrófono conectado

## 🚀 Instalación

### 1. Clonar o descargar el proyecto

```bash
# Si es un repositorio
git clone <url-del-repositorio>
cd pronunciacion-game
```

### 2. Crear un entorno virtual (opcional pero recomendado)

```bash
# En Windows
python -m venv venv
venv\Scripts\activate

# En macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

## ▶️ Ejecutar la aplicación

```bash
python app.py
```

La aplicación estará disponible en:
```
http://localhost:5000
```

Abre tu navegador y accede a esa dirección.

## 🎮 Cómo jugar

1. **Presiona PLAY** para comenzar el juego
2. **Lee la palabra** que aparece en pantalla
3. **Haz clic en el micrófono** para grabar tu pronunciación
4. **Pronuncia la palabra claramente** (tienes 3 segundos)
5. El juego verificará tu pronunciación:
   - ✅ **Si es correcta (≥70% similitud)**: Avanzas al siguiente nivel
   - ❌ **Si es incorrecta**: Puedes intentar de nuevo

## 📊 Niveles

### 🟢 Nivel 1 - Fácil
Palabras simples como: gato, perro, casa, libro, mesa, agua, niño, flor, día, noche

### 🟡 Nivel 2 - Medio
Palabras más largas como: computadora, educación, medicina, tecnología, bienvenida, comunicación, refrigerador, teléfono, biblioteca, naturaleza

### 🔴 Nivel 3 - Difícil
Palabras complejas como: pronunciación, interpretación, responsabilidad, extraordinario, excelencia, sostenibilidad, diversidad, elegancia, transparencia

## 📁 Estructura del proyecto

```
pronunciacion-game/
│
├── app.py                 # Aplicación Flask principal
├── requirements.txt       # Dependencias del proyecto
├── README.md             # Este archivo
│
└── templates/
    └── index.html        # Interfaz del juego (HTML)
│
└── uploads/              # Carpeta para archivos de audio (se crea automáticamente)
```

## 🔧 Características

- ✅ Reconocimiento de voz en español
- ✅ 3 niveles progresivos de dificultad
- ✅ Interfaz web responsiva
- ✅ Feedback en tiempo real
- ✅ Barra de similitud visual
- ✅ Estadísticas finales
- ✅ Sistema de puntuación

## 🛠️ Solución de problemas

### Error: "No se encuentra módulo Flask"
```bash
pip install -r requirements.txt
```

### Error: "Permiso denegado para el micrófono"
- Asegúrate de permitir acceso al micrófono cuando el navegador lo solicite
- Verifica que otro programa no esté usando el micrófono

### Error: "No se pudo reconocer el habla"
- Verifica tu conexión a Internet (se necesita para la API de Google)
- Habla más claro y cerca del micrófono
- Reduce el ruido de fondo

### El juego no carga
- Verifica que estés accediendo a `http://localhost:5000`
- Comprueba que Flask se está ejecutando sin errores
- Recarga la página del navegador

## 📱 Tecnologías utilizadas

- **Backend**: Python, Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Reconocimiento de voz**: Speech Recognition API de Google
- **Audio**: Web Audio API

## 📝 Notas

- La aplicación requiere conexión a Internet para el reconocimiento de voz
- Los archivos de audio se guardan temporalmente en la carpeta `uploads/`
- El porcentaje de similitud requerido para pasar es del 70%

## 👨‍💻 Desarrollado por
Juego de pronunciación con Flask y Python

## 📄 Licencia
Este proyecto está disponible para uso personal y educativo.
