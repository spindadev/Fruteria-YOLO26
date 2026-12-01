# Conjuntos de datos para inspección visual

El prototipo ayuda al personal de una frutería a identificar piezas que merecen inspección adicional. Conserva dos etiquetas de origen, `fresh` y `rotten`, y registra producto para desglosar errores. Las dos etiquetas describen la apariencia usada durante la clasificación y tienen ambigüedad en piezas muy maduras o con golpes.

| Procedencia | Productos empleados | Subconjunto | Licencia publicada | Uso |
|---|---|---|---|---|
| Sultana, Jahan y Uddin, Fresh and Rotten Fruits Dataset, DOI 10.17632/bdd69gyhv8.1 | Manzana y plátano | raw | CC BY 4.0 | Entrenamiento, validación y prueba interna |
| Khatun et al., Tomato Maturity Detection and Quality Grading Dataset, DOI 10.17632/s42kpg8h37.1 | Tomate | raw | CC BY 4.0 | Entrenamiento, validación y prueba interna |
| Bijoy et al., FruitVision, DOI 10.17632/xkbjx8959c.2 | Manzana y plátano | raw, fresh y rotten | CC BY-NC-ND 4.0 según AgML | Prueba externa académica |

[Frutas](https://huggingface.co/datasets/Project-AgML/fresh_rotten_fruit_classification) · [Tomates](https://huggingface.co/datasets/Project-AgML/tomato_quality_classification) · [FruitVision](https://huggingface.co/datasets/Project-AgML/FruitVision_quality_classification)

AgML proporciona las etiquetas de los conjuntos originales en formato Parquet. El script toma esas etiquetas y aplica una huella perceptual para eliminar imágenes similares. Las piezas o escenas desde distintos ángulos pueden sobrevivir al filtro. No se dispone de un identificador de pieza que permita verificar la independencia a ese nivel. El manifiesto registra conjunto y número de fila para cada foto. Se usan las variantes originales para limitar el riesgo de aumentos preexistentes compartidos entre particiones.

En la prueba interna se toman 100 imágenes por producto y estado (70 entrenamiento, 15 validación, 15 prueba). El total interno es de 600. En FruitVision se seleccionan 40 imágenes por estado para cada uno de los dos productos, 160 en total. No se ofrece una medida externa para tomate con este protocolo. El mosaico de 24 ejemplos es la hoja visual para confirmar etiquetas. Registra quién revisó, cuántos desacuerdos encontró y qué correcciones corresponderían.

Las imágenes se redimensionan para el uso local. Las fotos externas se obtienen de su ficha original y se usan en evaluación académica. El video de respaldo muestra ejemplos de la prueba interna. Créditos de las fotografías en la tabla anterior.

## Revisión de etiquetas

Se revisó visualmente el mosaico de 24 imágenes, cuatro por combinación de producto y estado, con asistencia de Codex. Se anotaron 0 contradicciones claras (0 %) y 6 casos ambiguos (25 %). Se conservó el etiquetado original mientras se confirma cada caso ambiguo con una segunda lectura humana. [Mosaico](figuras/auditoria_24.png) · [Registro de 24 muestras](../eval/auditoria_etiquetas_24.csv)
