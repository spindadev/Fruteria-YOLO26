import argparse
import time
import cv2
import numpy as np
import torch
from ultralytics import YOLO

def demo(pesos, fuente="0", umbral=.75, guardar=None, sin_ventana=False):
    torch.set_num_threads(4)
    modelo=YOLO(pesos,task="classify")
    camara=cv2.VideoCapture(int(fuente) if fuente.isdecimal() else fuente)
    if not camara.isOpened():
        raise RuntimeError(f"No se pudo abrir {fuente}")
    video, tiempos = None, []
    try:
        while True:
            inicio=time.perf_counter()
            ok, imagen=camara.read()
            if not ok:
                break
            resultado=modelo.predict(imagen,imgsz=128,device="cpu",verbose=False)[0]
            p=float(resultado.probs.top1conf)
            clase=resultado.names[resultado.probs.top1]
            etiqueta={"fresh":"Sin deterioro visible","rotten":"Deterioro visible"}[clase]
            if p<umbral:
                etiqueta="Revision manual"
            if imagen.std(axis=(0,1)).mean()<3:
                etiqueta="Encuadre una pieza"
            ms=(time.perf_counter()-inicio)*1000
            tiempos.append(ms)
            cv2.rectangle(imagen,(0,0),(imagen.shape[1],70),(20,20,20),-1)
            cv2.putText(imagen,f"{etiqueta}  {p:.0%}",(10,25),0,.65,(255,255,255),2)
            fps = 1000.0 / max(ms, 1e-6)
            cv2.putText(imagen, f"{fps:.0f} FPS ({ms:.0f} ms)  |  Umbral {umbral:.2f}", (10, 54), 0, .5, (255, 255, 255), 1)
            if guardar:
                if video is None:
                    video=cv2.VideoWriter(guardar,cv2.VideoWriter_fourcc(*"mp4v"),
                                          camara.get(cv2.CAP_PROP_FPS) or 15,
                                          (imagen.shape[1],imagen.shape[0]))
                    if not video.isOpened():
                        raise RuntimeError("No se pudo crear el video")
                video.write(imagen)
            if not sin_ventana:
                cv2.imshow("Fruteria YOLO26",imagen)
                tecla=cv2.waitKey(1)&255
                if tecla in (27,ord("q")):
                    break
                if tecla in (ord("+"),ord("="),ord("-")):
                    umbral=max(.5,min(1,umbral+(-.05 if tecla==ord("-") else .05)))
    finally:
        camara.release()
        if video:
            video.release()
        if not sin_ventana:
            cv2.destroyAllWindows()
    if not tiempos:
        raise RuntimeError("La fuente no produjo cuadros")
    return dict(cuadros=len(tiempos), mediana_ms=float(np.median(tiempos)),
                p95_ms=float(np.percentile(tiempos,95)))

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("pesos")
    parser.add_argument("--fuente",default="0")
    parser.add_argument("--umbral",type=float,default=.75)
    parser.add_argument("--guardar")
    parser.add_argument("--sin-ventana",action="store_true")
    args=parser.parse_args()
    print(demo(args.pesos,args.fuente,args.umbral,args.guardar,args.sin_ventana))
