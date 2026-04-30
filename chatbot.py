import os
import io
import numpy as np
import sounddevice as sd
import soundfile as sf
import speech_recognition as sr
from dotenv import load_dotenv
from google import genai
from PIL import Image

# Cargar API key
load_dotenv()
cliente = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

recognizer = sr.Recognizer()

def escuchar_microfono():
    """Graba voz y la convierte a texto"""
    print("Escuchando... (hablá por 5 segundos)")
    samplerate = 16000
    duracion = 5

    audio = sd.rec(
        int(duracion * samplerate),
        samplerate=samplerate,
        channels=1,
        dtype="int16"
    )
    sd.wait()
    print("Procesando voz...")

    # Convertir a formato que entiende SpeechRecognition
    buffer = io.BytesIO()
    sf.write(buffer, audio, samplerate, format="WAV")
    buffer.seek(0)

    with sr.AudioFile(buffer) as source:
        audio_data = recognizer.record(source)
        try:
            texto = recognizer.recognize_google(audio_data, language="es-ES")
            print(f"Vos dijiste: {texto}")
            return texto
        except sr.UnknownValueError:
            print("No se entendio lo que dijiste.")
            return None

def cargar_imagen(ruta):
    """Carga una imagen desde una ruta"""
    try:
        imagen = Image.open(ruta)
        buffer = io.BytesIO()
        imagen.save(buffer, format="PNG")
        return buffer.getvalue()
    except Exception as e:
        print(f"Error cargando imagen: {e}")
        return None

def chat_con_gemini(historial, imagen_bytes=None):
    """Envia el historial a Gemini y retorna la respuesta"""
    if imagen_bytes:
        ultimo_mensaje = historial[-1]["parts"][0]["text"]
        imagen_pil = Image.open(io.BytesIO(imagen_bytes))
        respuesta = cliente.models.generate_content(
            model="gemini-2.5-flash",
            contents=[imagen_pil, ultimo_mensaje]
        )
    else:
        respuesta = cliente.models.generate_content(
            model="gemini-2.5-flash",
            contents=historial
        )
    return respuesta.text
# Historial de conversacion
historial = []

print("=== Chatbot con Voz e Imagenes - Gemini 2.5 ===")
print("Comandos:")
print("  'voz'    -> para hablar por microfono")
print("  'imagen' -> para analizar una imagen")
print("  'salir'  -> para cerrar el chatbot")
print("  O simplemente escribi tu mensaje\n")

while True:
    entrada = input("Vos: ").strip().lower()

    if entrada == "salir":
        print("Bot: Hasta luego!")
        break

    imagen_bytes = None
    mensaje_usuario = None

    if entrada == "voz":
        mensaje_usuario = escuchar_microfono()
        if not mensaje_usuario:
            continue

    elif entrada == "imagen":
        ruta = input("Ruta de la imagen (ej: C:/Users/foto.jpg): ").strip()
        imagen_bytes = cargar_imagen(ruta)
        if not imagen_bytes:
            continue
        mensaje_usuario = input("Que queres saber de la imagen?: ").strip()

    else:
        mensaje_usuario = entrada

    if not mensaje_usuario:
        continue

    historial.append({
        "role": "user",
        "parts": [{"text": mensaje_usuario}]
    })

    print("Bot: pensando...")
    respuesta = chat_con_gemini(historial, imagen_bytes)

    historial.append({
        "role": "model",
        "parts": [{"text": respuesta}]
    })

    print(f"Bot: {respuesta}\n")