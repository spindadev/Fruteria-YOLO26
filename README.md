# Inspección visual de fruta y verdura con YOLO26

## Problema y usuario
El personal de una frutería coloca una manzana, un plátano o un tomate frente a una cámara, y el sistema clasifica el deterioro exterior visible y permite derivar resultados de baja confianza a inspección humana.

## Integrantes
Yael Alonso Martínez Zataray - 221460605

## Conjunto de datos
Usé 420 imágenes para entrenar, 90 para comparar los modelos y 90 para evaluar el modelo elegido. El entrenamiento tiene la misma cantidad de fotos de piezas frescas y podridas de cada producto para que sea igual entrenar ambas partes.
También probé el modelo con 160 imágenes de manzanas y plátanos de otra colección para ver cómo funcionaba con fotos nuevas, y comparé las imágenes para reducir las repetidas
## Arquitectura y justificación
```text
Cuadro RGB → recorte y escala a 128 px → extractor YOLO26
            → capa de clasificación → 2 clases con confianza
            → etiqueta o revisión manual → anotación del cuadro
```
En la Unidad 2 usamos YOLO26 para trabajar con video y autopartes, y para mi proyecto, con ayuda de Codex, elegí dos variantes de YOLO26 para clasificar cada pieza como fresca o podrida. Probé YOLO26n-cls y YOLO26s-cls con la misma resolución de imagen y seleccioné la semilla en 42 para que el experimento fuera más fácil de repetir. Al final elegí YOLO26s-cls porque obtuvo un F1 macro de 0.989 en validación, y  0.967 en YOLO26n-cls.
Consulta los detalles completos en la [ficha técnica (datasheet)](docs/datasheet.md).
## Resultados principales
| Evaluación | Imágenes | F1 macro | Matriz, filas reales y columnas predichas |
|---|---:|---:|---|
| Interna | 90 | 0.955 | [[45, 0], [4, 41]] |
| Externa | 160 | 0.770 | [[74, 6], [30, 50]] |

Orden de clases: fresca y deteriorada. La prueba externa omitió 24 de 40 manzanas deterioradas. [Evaluación por producto](eval/auditoria_subgrupos.ipynb) · [Ejemplos de errores](docs/errores.md)

## Instalación y reproducción
Python 3.12 y ejecuta desde la raíz del repositorio.
```bash
python -m pip install -r requirements.txt
python -m src.datos
python -m src.run
```

## Demo
```bash
python -m app.demo app/modelo.torchscript
```
La tecla + sube el umbral, - lo baja y Q cierra la ventana. Para reproducir la demo con un flujo de video agrega `--fuente app/video_prueba.mp4`. El rendimiento medido en mi Ryzen 5 5600X con cuatro hilos fue de 15.70 ms de mediana y 16.94 ms de p95 en 600 cuadros

## Video de respaldo
[Ver la ejecución de 60 segundos](docs/demo_yolo26.mp4).

## Limitaciones
El modelo ayuda a identificar frutas y verduras que parecen estar deterioradas, pero cosas como el fondo, la madurez y que haya varias piezas en la foto pueden alterar la predicción y complicarla más. La persona debe revisar la pieza antes de decidir qué hacer con ella. Una foto por sí sola no permite asegurar que sea segura para comer.

## Uso de IA generativa y créditos
Usé Codex para apoyarme con el código, resolver un problema de versiones en Colab, revisar algunas imágenes y ayudarme con parte de la documentación complicada como en LICENSE
