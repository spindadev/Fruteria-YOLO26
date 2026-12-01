import csv
import json
from pathlib import Path

import cv2
from app.demo import demo

def respaldo(pesos):
    with open("manifiesto_yolo.csv", encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    muestra = []
    for producto in ("apple", "banana", "tomato"):
        for estado in ("fresh", "rotten"):
            grupo = [r for r in filas if r["producto"] == producto
                     and r["estado"] == estado and r["split"] == "test"]
            muestra.extend(grupo[:5])
    carpeta = Path("resultados_yolo26")
    entrada = carpeta / "secuencia.mp4"
    video = cv2.VideoWriter(str(entrada), cv2.VideoWriter_fourcc(*"mp4v"), 10, (480,360))
    if not video.isOpened():
        raise RuntimeError("No se pudo crear la secuencia")
    try:
        for fila in muestra:
            imagen = cv2.resize(cv2.imread(fila["ruta"]), (264,264))
            cuadro = cv2.copyMakeBorder(imagen, 70, 26, 108, 108, cv2.BORDER_CONSTANT)
            cv2.putText(cuadro, f'{fila["producto"]} | etiqueta: {fila["estado"]}',
                        (10,350),0,.55,(255,255,255),1)
            for _ in range(20):
                video.write(cuadro)
    finally:
        video.release()
    return demo(pesos,str(entrada),guardar=str(carpeta/"demo_yolo.mp4"),sin_ventana=True)

if __name__ == "__main__":
    exportacion = json.loads(Path("resultados_yolo26/exportacion.json").read_text(encoding="utf-8"))
    mediciones = respaldo(exportacion["pesos"])
    Path("resultados_yolo26/demo.json").write_text(json.dumps(mediciones,indent=2),encoding="utf-8")
    print(mediciones)
