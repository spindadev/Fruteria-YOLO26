import json
from pathlib import Path

import cv2
import matplotlib.pyplot as plt
import numpy as np
import torch
from ultralytics import YOLO

from src.revision import tabla

def interpretar():
    torch.set_num_threads(4)
    base = Path("resultados_yolo26")
    metricas = json.loads((base/"metricas.json").read_text(encoding="utf-8"))
    modelo = YOLO(metricas["pesos"])
    filas = tabla(base/"predicciones.csv")
    figura, ejes = plt.subplots(3,2,figsize=(7,9))
    for i, producto in enumerate(("apple","banana","tomato")):
        fila = next(r for r in filas if r["split"] == "test" and r["producto"] == producto)
        imagen = cv2.imread(fila["ruta"])
        imagen = cv2.resize(imagen,(128,128))
        original = modelo.predict(imagen,device="cpu",imgsz=128,verbose=False)[0]
        base_pred = original.probs
        clase = base_pred.top1
        muestras = []
        for fila_parche in range(8):
            for col_parche in range(8):
                alterada = imagen.copy()
                alterada[fila_parche*16:(fila_parche+1)*16,col_parche*16:(col_parche+1)*16] = imagen.mean((0,1))
                muestras.append(alterada)
        respuestas = modelo.predict(muestras,device="cpu",imgsz=128,verbose=False)
        caida = np.array([float(base_pred.data[clase] - x.probs.data[clase]) for x in respuestas]).reshape(8,8)
        rgb = cv2.cvtColor(imagen,cv2.COLOR_BGR2RGB)
        ejes[i,0].imshow(rgb)
        ejes[i,1].imshow(rgb)
        calor = cv2.resize(np.maximum(caida,0),(128,128))
        alfa = .7 * calor / max(calor.max(),1e-8)
        ejes[i,1].imshow(calor,cmap="Reds",alpha=alfa,vmin=0,vmax=max(calor.max(),1e-8))
        ejes[i,0].set_title(f'{producto} · {fila["estado"]}')
        ejes[i,1].set_title(f'Predicción {original.names[clase]} · caída máx. {calor.max():.2f}')
    for eje in ejes.flat:
        eje.axis("off")
    figura.suptitle("Sensibilidad al cubrir un parche")
    figura.tight_layout()
    figura.savefig(base/"oclusion.png",dpi=120)
    plt.close(figura)
    return base/"oclusion.png"

if __name__ == "__main__":
    print(interpretar())
