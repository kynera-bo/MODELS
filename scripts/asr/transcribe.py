#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
import sys
import json
import wave
from pathlib import Path

# Añadir la raíz del proyecto al path para poder hacer imports de otros módulos si es necesario
sys.path.append(str(Path(__file__).parent.parent.parent))

from vosk import Model, KaldiRecognizer

def main():
    # --- Configuración de rutas (similar al script de TTS) ---
    PROJECT_ROOT = Path(__file__).parent.parent.parent
    DATA_DIR = PROJECT_ROOT / "data"
    MODELS_DIR = PROJECT_ROOT / "models"
    OUTPUT_DIR = PROJECT_ROOT / "outputs"

    # Asegurar que las carpetas existen
    DATA_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)

    # --- Parámetros editables por el usuario ---
    # Ruta al archivo de audio de entrada
    audio_file = DATA_DIR / "audio.wav"
    # Después (modelo grande)
    model_path = MODELS_DIR / "vosk-model-es-0.42"
    # Archivo de salida para la transcripción
    output_txt = OUTPUT_DIR / "transcripcion.txt"

    # --- Verificaciones iniciales ---
    if not audio_file.exists():
        print(f"❌ Error: No se encontró el archivo de audio en {audio_file}")
        print("Por favor, coloca un archivo .wav en la carpeta 'data/'")
        return

    if not model_path.exists():
        print(f"❌ Error: No se encontró el modelo de Vosk en {model_path}")
        print("Por favor, descarga el modelo de voz desde https://alphacephei.com/vosk/models")
        return

    print(f"🔊 Procesando archivo: {audio_file}")
    print(f"🧠 Usando modelo: {model_path.name}")

    # --- Cargar el modelo Vosk ---
    print("Cargando el modelo (esto puede tardar un poco)...")
    try:
        model = Model(str(model_path))
    except Exception as e:
        print(f"❌ Error al cargar el modelo: {e}")
        print("Asegúrate de que la ruta del modelo es correcta y que has descargado el archivo completo.")
        return

    # --- Configurar el reconocedor ---
    # Abrir el archivo de audio WAV
    try:
        wf = wave.open(str(audio_file), "rb")
    except Exception as e:
        print(f"❌ Error al abrir el archivo de audio: {e}")
        return

    # Verificar si el formato de audio es compatible (mono y 16-bit)
    if wf.getnchannels() != 1 or wf.getsampwidth() != 2:
        print(f"❌ Advertencia: El formato del audio puede no ser compatible. Se espera mono (1 canal) y 16-bit PCM.")
        print(f"   Tiene {wf.getnchannels()} canales y un ancho de muestra de {wf.getsampwidth()} bytes.")
        print("   Considera convertirlo con: ffmpeg -i entrada.wav -ac 1 -ar 16000 salida.wav")
        # No detenemos el script, solo advertimos.

    # Inicializar el reconocedor con la frecuencia de muestreo del archivo
    rec = KaldiRecognizer(model, wf.getframerate())
    # Opcional: Para que Vosk intente recuperar palabras aunque no esté seguro
    rec.SetWords(True)

    # --- Procesar el audio en fragmentos (el corazón de tu código original) ---
    print("Transcribiendo...")
    texto_completo = ""

    while True:
        data = wf.readframes(4000)  # Leer 4000 frames
        if len(data) == 0:
            break

        # Si se reconoce un fragmento final (ej. una frase completa)
        if rec.AcceptWaveform(data):
            result = json.loads(rec.Result())
            parte = result.get("text", "")
            if parte:
                texto_completo += parte + " "
                # Mostrar progreso en tiempo real
                print(f"📝 Parcial: {parte}")

    # Obtener el resultado final (lo que pudo quedar en el buffer)
    final_result = json.loads(rec.FinalResult())
    texto_final = final_result.get("text", "")
    if texto_final:
        texto_completo += texto_final
        print(f"✅ Final: {texto_final}")

    wf.close()  # Cerrar el archivo de audio

    # --- Guardar y mostrar el resultado final ---
    texto_completo = texto_completo.strip()
    if texto_completo:
        print(f"\n🎉 Transcripción completada.")
        print(f"📄 Resultado: {texto_completo}")

        # Guardar en un archivo de texto
        with open(output_txt, "w", encoding="utf-8") as f:
            f.write(texto_completo)
        print(f"💾 Transcripción guardada en: {output_txt}")
    else:
        print("⚠️ No se reconoció ninguna palabra en el audio.")

if __name__ == "__main__":
    main()