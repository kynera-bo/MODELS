#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys
import cv2
from pathlib import Path
from ultralytics import YOLO

sys.path.append(str(Path(__file__).parent.parent.parent))

def detect_objects_in_image(image_path, output_dir=None, conf_threshold=0.25):
    # Cambia a un modelo que funciona: yolo11n.pt
    model = YOLO("yolo11n.pt")   # <--- CAMBIO AQUÍ

    results = model(image_path, conf=conf_threshold)

    for result in results:
        boxes = result.boxes
        if boxes is not None:
            print(f"Se encontraron {len(boxes)} objetos:")
            for box in boxes:
                cls = int(box.cls[0])
                label = model.names[cls]
                confidence = float(box.conf[0])
                print(f"  - {label} ({confidence:.2f})")
        else:
            print("No se detectaron objetos.")

    if output_dir:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        for i, result in enumerate(results):
            img_with_boxes = result.plot()
            output_path = output_dir / f"detection_{Path(image_path).stem}_{i}.jpg"
            cv2.imwrite(str(output_path), img_with_boxes)
            print(f"Imagen guardada en: {output_path}")

    return results

def real_time_detection(model_name="yolo11n.pt", conf_threshold=0.5):   # <--- CAMBIO AQUÍ
    model = YOLO(model_name)
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: No se pudo acceder a la cámara.")
        return
    print("Iniciando detección en tiempo real. Presiona 'q' para salir.")
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        results = model(frame, conf=conf_threshold, verbose=False)
        annotated_frame = results[0].plot()
        cv2.imshow("YOLO Detección en Tiempo Real", annotated_frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Detección de objetos con YOLO")
    parser.add_argument("--image", type=str, help="Ruta a una imagen para detectar")
    parser.add_argument("--output", type=str, default=None, help="Carpeta de salida para guardar resultados")
    parser.add_argument("--conf", type=float, default=0.5, help="Umbral de confianza")
    parser.add_argument("--realtime", action="store_true", help="Ejecutar detección en tiempo real con cámara")
    args = parser.parse_args()

    if args.realtime:
        real_time_detection(conf_threshold=args.conf)
    elif args.image:
        detect_objects_in_image(args.image, args.output, args.conf)
    else:
        print("Debes proporcionar --image o --realtime. Usa --help para más información.")