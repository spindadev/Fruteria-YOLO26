import csv
import json
from pathlib import Path

import matplotlib.pyplot as plt
from PIL import Image

def tabla(ruta):
    with open(ruta, encoding="utf-8") as f:
        return list(csv.DictReader(f))

def mosaico(filas, columnas, nombre, errores=False):
    if not filas:
        return
    alto = (len(filas) + columnas - 1) // columnas
    figura, ejes = plt.subplots(alto, columnas, figsize=(3*columnas, 2.75*alto), squeeze=False)
    for eje in ejes.flat:
        eje.axis("off")
    for eje, fila in zip(ejes.flat, filas):
        with Image.open(fila["ruta"]) as imagen:
            eje.imshow(imagen)
        titulo = f'{fila["producto"]} · {fila["estado"]} · {fila["fila"]}'
        if errores:
            titulo += f'\nPredicción: {fila["prediccion"]} ({float(fila["confianza"]):.0%})'
        eje.set_title(titulo, fontsize=9)
    figura.tight_layout()
    figura.savefig(nombre,dpi=105)
    plt.close(figura)

def revision():
    filas = tabla("manifiesto_yolo.csv")
    carpeta = Path("resultados_yolo26")
    carpeta.mkdir(exist_ok=True)
    muestra = []
    for producto in ("apple","banana","tomato"):
        for estado in ("fresh","rotten"):
            grupo = [f for f in filas if f["split"]=="train" and f["producto"]==producto and f["estado"]==estado]
            muestra.extend(grupo[:4])
    mosaico(muestra,4,carpeta/"auditoria_24.png")
    predicciones = carpeta/"predicciones.csv"
    if predicciones.is_file():
        for modelo in ("yolo26n-cls", "yolo26s-cls"):
            historial = tabla(carpeta/modelo/"results.csv")
            epocas = [int(r["epoch"]) for r in historial]
            fig, eje = plt.subplots(figsize=(7,4))
            for columna, etiqueta in (("train/loss","Entrenamiento"), ("val/loss","Validación")):
                eje.plot(epocas,[float(r[columna]) for r in historial], marker="o",label=etiqueta)
            eje.set(xlabel="Época",ylabel="Pérdida",title=modelo)
            eje.legend()
            fig.tight_layout()
            fig.savefig(carpeta/modelo/"results.png",dpi=110)
            plt.close(fig)
        errores = [f for f in tabla(predicciones) if f["estado"]!=f["prediccion"]]
        internos = [f for f in errores if f["split"]=="test"]
        externos = [f for f in errores if f["split"]=="externo"]
        mosaico(internos[:8],4,carpeta/"errores.png",errores=True)
        mosaico(externos[:8],4,carpeta/"errores_externos.png",errores=True)

if __name__=="__main__":
    revision()
