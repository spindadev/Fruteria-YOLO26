# Modelo de clasificación con YOLO26

El modelo recibe una imagen de una sola manzana, plátano o tomate y la clasifica como fresca o podrida según su apariencia, y si la confianza queda por debajo del valor establecido, se le pide que una persona revise la pieza. También puede equivocarse aunque muestre una confianza alta, especialmente con imágenes diferentes a las del entrenamiento.

Usé una colección de frutas frescas y podridas, otra de tomates y una tercera llamada FruitVision para hacer una prueba con imágenes de otra fuente descargadas desde hugging face. Para tomate, las fotos de prueba vienen del mismo dataset que las de entrenamiento, aunque son imágenes separadas.

Probé YOLO26n-cls y YOLO26s-cls usando la misma división de imágenes. Elegí el modelo con mejor F1 macro en validación y después lo evalué con las imágenes de prueba y también revisé los resultados de cada producto para saber en cuáles se equivocaba más.

La idea es ayudar al personal de una frutería a decidir qué piezas revisar, la persona toma la decisión final. El modelo analiza lo que se ve en la foto, por lo que una clasificación como fresca no garantiza que la pieza sea segura para comer ni que esté bien por dentro.

Lo próximo que tendría que hacer, sería probarlo con fotos de otras piezas, cámaras y fondos, y revisar con el personal si el nivel de confianza elegido funciona para su trabajo.
