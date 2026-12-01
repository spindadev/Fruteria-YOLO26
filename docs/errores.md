# Errores de clasificación investigados

Las hipótesis se basan en la inspección de las imágenes y se pueden comprobar con nuevas fotos de las mismas piezas bajo iluminación y ángulos distintos.

| Foto | Caso | Hipótesis |
|---|---|---|
| Interna, manzana 1691 | Deterioro omitido, confianza 70 % | El área oscura está cerca de la hendidura natural del tallo. Puede confundirse con sombra del relieve. |
| Interna, plátano 1844 | Deterioro omitido, confianza 91 % | La mayor parte de la piel permanece amarilla y la zona más oscura está en el extremo. |
| Interna, plátano 1908 | Deterioro omitido, confianza 97 % | El racimo contiene varias piezas y zonas amarillas. El modelo recibe una etiqueta por imagen. |
| Interna, tomate 327 | Deterioro omitido, confianza 54 % | La pieza ocupa poco espacio y la marca es pequeña. La demo pediría revisión con el umbral inicial de 0.75. |
| Externa, manzana 1053 | Falsa alarma, confianza 86 % | La iluminación frontal y la sombra marcada cambian el aspecto respecto a las fotos de entrenamiento. |
| Externa, manzana 1798 | Deterioro omitido, confianza cercana a 100 % | El patrón de puntos se parece a textura superficial y contrasta con lesiones grandes de otras fotografías. |

En la prueba externa se omitieron 24 de 40 manzanas deterioradas. Esta diferencia señala una prioridad para evaluar con otra iluminación y piezas identificadas individualmente. [Métricas por producto](../eval/metricas.json)
