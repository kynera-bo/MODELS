models/
├── .venv/                      # entorno virtual (no se sube al repo)
├── data/                       # archivos de entrada (audios, imágenes, videos)
│   └── speaker_reference.wav   # voz de referencia para clonar (lo descargaremos)
├── models/                     # modelos descargados manualmente (opcional)
│   └── xtts_v2/                # si decides clonar el modelo manualmente
├── outputs/                    # resultados generados
│   └── voz_generada.wav
├── scripts/                    # scripts organizados por tarea
│   ├── tts/
│   │   └── generate_tts.py
│   ├── asr/                    # para reconocimiento (futuro)
│   └── vision/                 # para imágenes/video (futuro)
├── requirements/               # archivos de dependencias separados
│   ├── base.txt
│   ├── tts.txt
│   └── dev.txt                 # extras para desarrollo
├── config/                     # configuraciones centralizadas
│   └── settings.yaml           (opcional)
├── .gitignore
└── README.md