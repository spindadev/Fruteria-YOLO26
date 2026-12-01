# Modelo de clasificación con YOLO26

La entrada es un cuadro con una sola manzana, plátano o tomate. La salida indica ausencia o presencia de deterioro exterior visible. Una predicción por debajo del umbral configurado conduce a inspección humana. La confianza de softmax puede ser elevada en escenas desconocidas.

La descarga usa tres conjuntos públicos de Hugging Face. Los ejemplos de manzana y plátano del conjunto FruitVision se reservan para la prueba externa. La prueba de tomate se limita a su fuente original. El uso previsto es ayudar al personal de frutería a priorizar la inspección. La seguridad alimentaria y los daños internos requieren métodos adicionales.

Se ajustaron dos variantes de clasificación YOLO26 con las mismas particiones. El proceso selecciona por F1 macro en validación y reserva la prueba para evaluar la variante elegida. Los resultados por producto permiten identificar falsas alarmas y deterioros omitidos. El operador conserva la decisión final. En una prueba futura conviene recoger fotos con otras piezas, cámaras y fondos y comprobar el desempeño del umbral con el usuario real.
