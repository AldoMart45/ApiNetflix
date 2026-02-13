from abc import ABC, abstractmethod


class ContenidoRepository(ABC):

    @abstractmethod
    def guardar(self, contenido):
        pass

    @abstractmethod
    def obtener_todos(self):
        pass

    @abstractmethod
    def obtener_por_id(self, id):
        pass

    @abstractmethod
    def actualizar(self, contenido):
        pass

    @abstractmethod
    def eliminar(self, id):
        pass
