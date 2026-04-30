# Chatbot con Voz e Imagenes - Gemini 2.5

Chatbot de consola que combina reconocimiento de voz y analisis
de imagenes usando la API de Gemini 2.5 Flash.

## Funcionalidades
- Chat por texto normal
- Reconocimiento de voz por microfono
- Analisis de imagenes
- Memoria de conversacion

## Tecnologias
- Python
- Google GenAI SDK (Gemini 2.5 Flash)
- SpeechRecognition
- Sounddevice
- Pillow

## Instalacion
1. Clonar el repositorio
2. Instalar dependencias:
pip install google-genai python-dotenv SpeechRecognition sounddevice soundfile numpy Pillow

3. Crear archivo .env con tu API key:
GEMINI_API_KEY=tu_api_key_aqui

4. Ejecutar:
python chatbot.py

## Uso
- Escribi tu mensaje normalmente para chatear
- Escribi 'voz' para hablar por microfono
- Escribi 'imagen' para analizar una imagen
- Escribi 'salir' para cerrar