#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
import sys
import torch
from pathlib import Path

# Añadir raíz del proyecto
sys.path.append(str(Path(__file__).parent.parent.parent))

from TTS.api import TTS

def main():
    PROJECT_ROOT = Path(__file__).parent.parent.parent
    DATA_DIR = PROJECT_ROOT / "data"
    OUTPUT_DIR = PROJECT_ROOT / "outputs"
    OUTPUT_DIR.mkdir(exist_ok=True)
    DATA_DIR.mkdir(exist_ok=True)

    reference_wav = DATA_DIR / "speaker_reference.wav"

    if not reference_wav.exists():
        print("❌ No se encontró el archivo de referencia de voz.")
        print(f"Debes colocar un archivo WAV (mono, 16 kHz) en: {reference_wav}")
        sys.exit(1)

    output_wav = OUTPUT_DIR / "voz_generada.wav"

    # Forzar CPU para evitar limitaciones de MPS
    device = "cpu"
    print(f"Usando dispositivo: {device} (forzado para evitar errores de MPS)")

    # Cargar modelo
    print("Cargando modelo xtts_v2...")
    tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")
    # Si usas CPU, no es necesario moverlo, pero por si acaso:
    if device != "cpu":
        tts.to(device)

    # Generar audio
    print("Generando audio... (puede tomar varios minutos en CPU)")
    tts.tts_to_file(
        text="Hola, este es un ejemplo de síntesis de voz con clonación usando mi propia voz.",
        speaker_wav=str(reference_wav),
        language="es",
        file_path=str(output_wav)
    )

    print(f"✅ Audio generado: {output_wav}")
    print("Puedes reproducirlo con:")
    print(f"  afplay {output_wav}   # en macOS")

if __name__ == "__main__":
    main()