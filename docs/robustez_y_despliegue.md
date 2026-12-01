# Resultados de YOLO26

La prueba interna incluyó manzanas, plátanos y tomates. La prueba externa empleó manzanas y plátanos de FruitVision.

| Evaluación | N | F1 macro | Falsas alarmas | Deterioradas omitidas |
|---|---:|---:|---:|---:|
| Interna | 90 | 0.955 | 0 | 4 |
| Externa | 160 | 0.770 | 6 | 30 |

Se eligió **yolo26s-cls** por F1 macro de validación. La corrección de etiquetas requiere el juicio de una persona que revise el mosaico.

## Exportación y video

La comparación de latencia usa un Ryzen 5 5600X con 4 hilos de PyTorch, 8 inferencias de calentamiento y 40 mediciones por variante. La mediana fue de 8.54 ms en PyTorch y 7.42 ms en TorchScript. Incluye el preprocesamiento y la predicción con Ultralytics sobre un cuadro ya leído. Las probabilidades coincidieron en el ejemplo comprobado dentro de la tolerancia numérica.

El video de respaldo midió 15.70 ms de mediana y 16.94 ms en el percentil 95 para 600 cuadros, desde lectura hasta decisión y antes de dibujar o mostrar. El archivo se reproduce a 10 FPS. La validación física de webcam queda pendiente.

[Resultados y matriz por producto](../eval/metricas.json) · [Video](demo_yolo26.mp4)
