# Inspección visual de fruta y verdura con YOLO26

## Problema y usuario
El personal de recepción de una frutería coloca una manzana, un plátano o un tomate frente a una cámara. El sistema clasifica el deterioro exterior visible y permite derivar resultados de baja confianza a inspección humana.

## Integrantes
Yael Alonso Martínez Zataray. Completar el código universitario y confirmar si hay más integrantes antes de entregar.

## Conjunto de datos
Hugging Face sirve imágenes originales de dos conjuntos internos y FruitVision para prueba externa. Se usaron 420 imágenes de entrenamiento, 90 de validación, 90 de prueba interna y 160 externas. La prueba externa contiene manzana y plátano. Los cupos por producto y estado equilibran entrenamiento. Las huellas perceptuales reducen copias entre conjuntos. Las fuentes no ofrecen identificadores confiables para todas las piezas. [Ficha técnica](docs/datasheet.md) · [Descarga](data/README.md)

## Arquitectura y justificación
```text
Cuadro RGB → recorte y escala a 128 px → extractor YOLO26
            → capa de clasificación → 2 clases con confianza
            → etiqueta o revisión manual → anotación del cuadro
```
La Unidad 2 cubrió YOLO26 en video y autopartes. Aquí se ajustaron dos variantes de clasificación con los mismos datos, resolución y semilla 42. Se eligió YOLO26s-cls por su F1 macro de validación de 0.989 frente a 0.967 de YOLO26n-cls. El modelo se exportó a TorchScript para uso en CPU.

## Resultados principales
| Evaluación | Imágenes | F1 macro | Matriz, filas reales y columnas predichas |
|---|---:|---:|---|
| Interna | 90 | 0.955 | [[45, 0], [4, 41]] |
| Externa | 160 | 0.770 | [[74, 6], [30, 50]] |

Orden de clases: fresca y deteriorada. La prueba externa omitió 24 de 40 manzanas deterioradas. [Evaluación por producto](eval/auditoria_subgrupos.ipynb) · [Ejemplos de errores](docs/errores.md)

## Instalación y reproducción
Usa Python 3.12 y ejecuta desde la raíz del repositorio.
```bash
python -m pip install -r requirements.txt
python -m src.datos
python -m src.run
```

## Demo
```bash
python -m app.demo app/modelo.torchscript
```
La tecla + sube el umbral, - lo baja y Q cierra la ventana. Para reproducir la demo con un flujo de video agrega `--fuente app/video_prueba.mp4`. El rendimiento medido en Ryzen 5 5600X con cuatro hilos fue de 15.70 ms de mediana y 16.94 ms de p95 en 600 cuadros, desde lectura hasta decisión. La latencia de webcam se mide en el equipo de defensa.

## Video de respaldo
[Ver la ejecución de 60 segundos](docs/demo_yolo26.mp4).

## Limitaciones
La cámara observa la superficie de una pieza. El fondo, las sombras, la madurez y varias piezas en el cuadro pueden alterar la predicción. El sistema apoya inspecciones, y confirmar inocuidad requiere otros procedimientos. El personal conserva la decisión final.

## Uso de IA generativa y créditos
Codex ayudó en la implementación, revisión asistida de imágenes, documentación y validación del flujo. Las métricas corresponden a ejecuciones reales. Consultar Ultralytics para los términos de YOLO26 y las licencias de los datos en la ficha técnica.
