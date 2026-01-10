from abc import ABC, abstractmethod

class BaseColector(ABC):
    """

    Clase base para todos los collectors de noticias. Obliga a implementar el metodo fetch()
    """

    def __init__(self, source_name: str):
        self.source_name = source_name

@abstractmethod
def fetch(self) -> list[dict]:
    # Devuelve una lista de noticias con estructura estandar

    pass