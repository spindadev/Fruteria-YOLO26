import io
import csv
import random
import time
import shutil
from urllib.request import urlopen
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageOps

RAIZ = Path("yolo_datos")
CACHE = Path(".fotos")
FUENTES = [
    ("fresh_rotten_fruit_classification", "fruit_type", {"apple", "banana"}, False, 4, ("fresh", "rotten")),
    ("tomato_quality_classification", None, {"tomato"}, False, 1, ("fresh", "rotten")),
    ("FruitVision_quality_classification", "fruit", {"apple", "banana"}, True, 2, ("formalin-mixed", "fresh", "rotten")),
]

def parquet(fuente, indice):
    destino = CACHE / f"{fuente}_{indice}.parquet"
    if not destino.exists():
        url = f"https://huggingface.co/datasets/Project-AgML/{fuente}/resolve/refs%2Fconvert%2Fparquet/raw/train/{indice:04}.parquet"
        temporal = destino.with_suffix(".partial")
        for intento in range(3):
            try:
                with urlopen(url, timeout=120) as respuesta, temporal.open("wb") as archivo:
                    shutil.copyfileobj(respuesta, archivo, length=1024*1024)
                temporal.replace(destino)
                break
            except OSError:
                if intento == 2:
                    raise
                time.sleep(2 ** intento)
    return destino

def inventario(fuente, campo, productos, total, nombres):
    import pyarrow.parquet as pq
    grupos = defaultdict(list)
    with ThreadPoolExecutor(4) as pool:
        rutas = list(pool.map(lambda i: parquet(fuente, i), range(total)))
    idx = 0
    for ruta in rutas:
        for lote in pq.ParquetFile(ruta).iter_batches(batch_size=16):
            for fila in lote.to_pylist():
                producto = fila[campo].strip().lower() if campo else "tomato"
                estado = nombres[fila["label"]]
                if producto in productos and estado in {"fresh", "rotten"}:
                    grupos[producto, estado].append((idx, guardar(fuente, idx, fila["image"]["bytes"])))
                idx += 1
    return grupos

def guardar(fuente, idx, contenido):
    ruta = CACHE / f"raw_{fuente}_{idx}.jpg"
    if not ruta.exists():
        with Image.open(io.BytesIO(contenido)) as original:
            imagen = ImageOps.exif_transpose(original).convert("RGB")
            imagen.thumbnail((256, 256))
            imagen.save(ruta, quality=90)
    return ruta

def huella(ruta):
    with Image.open(ruta) as imagen:
        gris = imagen.convert("L").resize((9, 8))
        pix = list(gris.getdata())
    return sum((pix[i] > pix[i+1]) << (i-i//9) for i in range(72) if i%9 < 8)

def preparar(cupo=100, cupo_externo=40, semilla=42):
    import shutil
    if RAIZ.exists():
        raise FileExistsError("La carpeta de datos ya existe. Usa el manifiesto existente o prepara otra carpeta.")
    r = random.Random(semilla)
    CACHE.mkdir(exist_ok=True)
    filas, firmas = [], []
    copias = []
    for fuente, campo, productos, externo, total, nombres in FUENTES:
        grupos = inventario(fuente, campo, productos, total, nombres)
        print(fuente, {k:len(v) for k,v in grupos.items()}, flush=True)
        for producto in sorted(productos):
            for estado in ("fresh","rotten"):
                lista = grupos.get((producto, estado), [])
                r.shuffle(lista)
                limite = cupo_externo if externo else cupo
                seleccion = []
                for idx, ruta in lista:
                    firma = huella(ruta)
                    if any((firma ^ previa).bit_count() <= 3 for previa in firmas):
                        continue
                    firmas.append(firma)
                    seleccion.append((idx,ruta))
                    if len(seleccion)==limite:
                        break
                if len(seleccion)<limite:
                    raise ValueError(f"{producto}/{estado}: solo {len(seleccion)} imágenes distintas de {fuente}")
                for i,(idx,ruta) in enumerate(seleccion):
                    split = "externo" if externo else "train" if i < int(.7*limite) else "val" if i < int(.85*limite) else "test"
                    destino=RAIZ / split / estado / ruta.name
                    copias.append((ruta, destino))
                    filas.append(dict(fuente=fuente, fila=idx, producto=producto, estado=estado,
                                      split=split, ruta=destino.as_posix()))
                print(producto,estado,len(seleccion),flush=True)
    for origen, destino in copias:
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(origen, destino)
    with open("manifiesto_yolo.csv", "w", newline="", encoding="utf-8") as archivo:
        writer = csv.DictWriter(archivo, fieldnames=list(filas[0]))
        writer.writeheader()
        writer.writerows(filas)
    return filas

if __name__=="__main__":
    preparar()
