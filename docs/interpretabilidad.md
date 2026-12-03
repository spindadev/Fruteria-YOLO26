# Sensibilidad por oclusión
Para ver en qué zonas se fija el modelo al clasificar, tomé un ejemplo de prueba de cada producto, dividí la imagen de 128×128 en una cuadrícula de 16×16 y fui tapando cada parche con el color promedio de la foto
Al comparar cuánto baja la confianza de la predicción original cuando se cubre cada zona, se genera un mapa de calor en rojo sobre las áreas que más pesaron en la decisión. 
Esto sirve para confirmar si el modelo está viendo la mancha o el daño de la fruta y no guiándose por el fondo o reflejos de luz

[Mapas de tres productos](figuras/oclusion.png) · [Análisis de errores](errores.md)
