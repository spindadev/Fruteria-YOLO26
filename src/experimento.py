import csv
import json
from pathlib import Path
import numpy as np
import torch
from ultralytics import YOLO

TAMANO = 128
MODELOS = ("yolo26n-cls", "yolo26s-cls")
RESULTADOS = Path("resultados_yolo26")

def metricas(filas):
    clases = ["fresh", "rotten"]
    matriz = np.zeros((2, 2), dtype=int)
    for fila in filas:
        matriz[clases.index(fila["estado"]), clases.index(fila["prediccion"])] += 1
    den = matriz.sum(0) + matriz.sum(1)
    f1 = np.divide(2 * matriz.diagonal(), den, out=np.zeros(2), where=den != 0)
    return dict(n=len(filas), f1_macro=float(f1.mean()), matriz=matriz.tolist())

def predecir(modelo, filas, device):
    registros = []
    for inicio in range(0, len(filas), 32):
        lote = filas[inicio:inicio+32]
        salidas = modelo.predict([r["ruta"] for r in lote], imgsz=TAMANO, device=device, verbose=False)
        for fila, salida in zip(lote, salidas, strict=True):
            registros.append(dict(**fila, prediccion=salida.names[salida.probs.top1],
                                  confianza=float(salida.probs.top1conf)))
    return registros

def entrenar(epocas=8):
    torch.set_num_threads(4)
    device = 0 if torch.cuda.is_available() else "cpu"
    with open("manifiesto_yolo.csv", encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    proyecto = RESULTADOS.resolve()
    proyecto.mkdir(exist_ok=True)
    val = [f for f in filas if f["split"] == "val"]
    resultados = {"validacion": {}, "epocas_maximas": epocas}
    pesos_por_nombre = {}
    for nombre in MODELOS:
        model = YOLO(nombre + ".pt")
        model.train(data=str(Path("yolo_datos").resolve()), epochs=epocas, imgsz=TAMANO,
                    batch=32, workers=0, seed=42, deterministic=True, patience=4,
                    device=device, project=str(proyecto), name=nombre, exist_ok=True, amp=False,
                    plots=False, optimizer='AdamW', lr0=0.001667, warmup_bias_lr=0.0)
        pesos = proyecto / nombre / "weights/best.pt"
        pesos_por_nombre[nombre] = pesos
        resultados["validacion"][nombre] = metricas(predecir(YOLO(str(pesos)), val, device))
    ganador = max(MODELOS, key=lambda n: resultados["validacion"][n]["f1_macro"])
    pesos = pesos_por_nombre[ganador]
    resultados["ganador"] = ganador
    modelo = YOLO(str(pesos))
    todas = []
    for split in ("test", "externo"):
        predicciones = predecir(modelo, [f for f in filas if f["split"] == split], device)
        resumen = metricas(predicciones)
        resumen["productos"] = {
            prod: metricas([f for f in predicciones if f["producto"] == prod])
            for prod in sorted({f["producto"] for f in predicciones})
        }
        resultados[split] = resumen
        todas.extend(predicciones)
    with (proyecto / "predicciones.csv").open("w", newline="", encoding="utf-8") as archivo:
        writer = csv.DictWriter(archivo, fieldnames=list(todas[0]))
        writer.writeheader()
        writer.writerows(todas)
    resultados["pesos"] = pesos.relative_to(Path.cwd()).as_posix()
    (proyecto / "metricas.json").write_text(json.dumps(resultados, indent=2), encoding="utf-8")
    return resultados

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--epocas", type=int, default=8)
    args = parser.parse_args()
    print(json.dumps(entrenar(args.epocas), indent=2))
