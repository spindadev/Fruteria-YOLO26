import json
import time
from pathlib import Path

import cv2
import numpy as np
import torch
from ultralytics import YOLO

def exportar():
    torch.set_num_threads(4)
    carpeta = Path("resultados_yolo26")
    reporte = json.loads((carpeta / "metricas.json").read_text(encoding="utf-8"))
    modelo = YOLO(reporte["pesos"])
    ruta = modelo.export(format="torchscript", imgsz=128, device="cpu")
    candidato = YOLO(ruta, task="classify")
    img = next(Path("yolo_datos/val").rglob("*.jpg"))
    muestra = cv2.imread(str(img))
    tiempos = {}
    for nombre, red in (("PyTorch", modelo), ("TorchScript", candidato)):
        for _ in range(8):
            red.predict(muestra, device="cpu", imgsz=128, verbose=False)
        medidas = []
        for _ in range(40):
            inicio = time.perf_counter()
            red.predict(muestra, device="cpu", imgsz=128, verbose=False)
            medidas.append((time.perf_counter() - inicio) * 1000)
        tiempos[nombre] = {"mediana_ms":float(np.median(medidas)), "p95_ms":float(np.percentile(medidas,95))}
    pred_original = modelo.predict(muestra, device="cpu", imgsz=128, verbose=False)[0].probs.data.cpu().numpy()
    pred_exportada = candidato.predict(muestra, device="cpu", imgsz=128, verbose=False)[0].probs.data.cpu().numpy()
    np.testing.assert_allclose(pred_original, pred_exportada, rtol=1e-4, atol=1e-5)
    datos = {"pesos":str(ruta), "cpu_hilos":4, "latencia":tiempos}
    (carpeta/"exportacion.json").write_text(json.dumps(datos,indent=2),encoding="utf-8")
    return datos

if __name__=="__main__":
    print(exportar())
