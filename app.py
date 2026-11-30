from flask import Flask, render_template, request, jsonify
import speech_recognition as sr
import os
from difflib import SequenceMatcher
import random
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB máximo

# Crear carpeta de uploads si no existe
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Diccionario de palabras por nivel
palabras_juego = {
    "facil": [
        "gato", "perro", "casa", "libro", "mesa",
        "agua", "niño", "flor", "día", "noche"
    ],
    "medio": [
        "computadora", "educación", "medicina", "tecnología", "bienvenida",
        "comunicación", "refrigerador", "teléfono", "biblioteca", "naturaleza"
    ],
    "dificil": [
        "pronunciación", "interpretación", "responsabilidad", "extraordinario",
        "excelencia", "sostenibilidad", "diversidad", "elegancia", "transparencia"
    ]
}

# Almacenar estado del juego en sesión (en producción usar base de datos)
juego_estado = {
    "nivel_actual": 0,
    "palabra_actual": "",
    "intentos": 0,
    "palabras_acertadas": 0
}

def calcular_similitud(texto1, texto2):
    """Calcula el porcentaje de similitud entre dos textos"""
    texto1 = texto1.lower().strip()
    texto2 = texto2.lower().strip()
    return SequenceMatcher(None, texto1, texto2).ratio()

def obtener_palabra_nivel():
    """Obtiene una palabra del nivel actual"""
    niveles = ["facil", "medio", "dificil"]
    nivel = niveles[juego_estado["nivel_actual"]]
    palabra = random.choice(palabras_juego[nivel])
    return palabra

@app.route('/')
def index():
    """Página principal del juego"""
    return render_template('index.html')

@app.route('/api/iniciar-juego', methods=['POST'])
def iniciar_juego():
    """Inicia un nuevo juego"""
    global juego_estado
    juego_estado = {
        "nivel_actual": 0,
        "palabra_actual": obtener_palabra_nivel(),
        "intentos": 0,
        "palabras_acertadas": 0
    }
    
    niveles = ["facil", "medio", "dificil"]
    nivel = niveles[juego_estado["nivel_actual"]]
    
    return jsonify({
        "exito": True,
        "palabra": juego_estado["palabra_actual"],
        "nivel": nivel,
        "nivel_numero": juego_estado["nivel_actual"] + 1
    })

@app.route('/api/nueva-palabra', methods=['POST'])
def nueva_palabra():
    """Obtiene una nueva palabra del nivel actual"""
    juego_estado["palabra_actual"] = obtener_palabra_nivel()
    
    niveles = ["facil", "medio", "dificil"]
    nivel = niveles[juego_estado["nivel_actual"]]
    
    return jsonify({
        "exito": True,
        "palabra": juego_estado["palabra_actual"],
        "nivel": nivel,
        "nivel_numero": juego_estado["nivel_actual"] + 1
    })

@app.route('/api/procesar-audio', methods=['POST'])
def procesar_audio():
    """Procesa el audio grabado y verifica la pronunciación"""
    try:
        # Verificar que hay archivo
        if 'audio' not in request.files:
            return jsonify({"exito": False, "mensaje": "No se encontró archivo de audio"}), 400
        
        archivo = request.files['audio']
        
        if archivo.filename == '':
            return jsonify({"exito": False, "mensaje": "Archivo vacío"}), 400
        
        # Guardar archivo temporalmente
        filename = secure_filename('temp_audio.wav')
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        archivo.save(filepath)
        
        # Reconocer habla
        recognizer = sr.Recognizer()
        
        try:
            with sr.AudioFile(filepath) as source:
                audio = recognizer.record(source)
            
            texto_reconocido = recognizer.recognize_google(audio, language="es-ES")
            
            # Calcular similitud
            similitud = calcular_similitud(texto_reconocido, juego_estado["palabra_actual"])
            juego_estado["intentos"] += 1
            
            resultado = {
                "exito": True,
                "texto_reconocido": texto_reconocido,
                "palabra_correcta": juego_estado["palabra_actual"],
                "similitud": round(similitud * 100, 1)
            }
            
            # Verificar si es correcto (70% de similitud)
            if similitud >= 0.7:
                resultado["correcto"] = True
                juego_estado["palabras_acertadas"] += 1
                
                # Verificar si avanzó de nivel
                if juego_estado["nivel_actual"] < 2:  # Hay 3 niveles (0, 1, 2)
                    juego_estado["nivel_actual"] += 1
                    resultado["proximo_nivel"] = True
                    resultado["mensaje"] = "¡Nivel completado! Avanzando al siguiente..."
                else:
                    resultado["juego_completado"] = True
                    resultado["mensaje"] = "¡¡¡GANASTE EL JUEGO!!!"
            else:
                resultado["correcto"] = False
                resultado["mensaje"] = "Pronunciación incorrecta. Necesitas al menos 70% de similitud."
            
            # Limpiar archivo
            os.remove(filepath)
            
            return jsonify(resultado)
        
        except sr.UnknownValueError:
            os.remove(filepath)
            return jsonify({
                "exito": False,
                "mensaje": "No se pudo reconocer el habla. Intenta de nuevo."
            }), 400
        
        except sr.RequestError as e:
            os.remove(filepath)
            return jsonify({
                "exito": False,
                "mensaje": f"Error del servicio: {str(e)}"
            }), 400
    
    except Exception as e:
        return jsonify({
            "exito": False,
            "mensaje": f"Error al procesar audio: {str(e)}"
        }), 500

@app.route('/api/estado-juego', methods=['GET'])
def estado_juego():
    """Obtiene el estado actual del juego"""
    niveles = ["facil", "medio", "dificil"]
    nivel = niveles[juego_estado["nivel_actual"]]
    
    return jsonify({
        "nivel": nivel,
        "nivel_numero": juego_estado["nivel_actual"] + 1,
        "palabra": juego_estado["palabra_actual"],
        "intentos": juego_estado["intentos"],
        "palabras_acertadas": juego_estado["palabras_acertadas"]
    })

@app.route('/api/estadisticas', methods=['GET'])
def estadisticas():
    """Devuelve las estadísticas finales"""
    if juego_estado["intentos"] > 0:
        precision = (juego_estado["palabras_acertadas"] / juego_estado["intentos"]) * 100
    else:
        precision = 0
    
    return jsonify({
        "intentos": juego_estado["intentos"],
        "palabras_acertadas": juego_estado["palabras_acertadas"],
        "precision": round(precision, 1)
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)