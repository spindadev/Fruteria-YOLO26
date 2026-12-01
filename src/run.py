from src.experimento import entrenar
from src.exportar import exportar
from src.interpretar import interpretar
from src.revision import revision

if __name__ == "__main__":
    print(entrenar())
    revision()
    interpretar()
    print(exportar())
