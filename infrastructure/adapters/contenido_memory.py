from application.ports.contenido_repository import ContenidoRepository


class ContenidoMemoryRepository(ContenidoRepository):

    def __init__(self):
        self.contenidos = []

    def guardar(self, contenido):
        self.contenidos.append(contenido)

    def obtener_todos(self):
        return self.contenidos

    def obtener_por_id(self, id):
        for c in self.contenidos:
            if c.id == id:
                return c
        return None

    def actualizar(self, contenido):
        for i, c in enumerate(self.contenidos):
            if c.id == contenido.id:
                self.contenidos[i] = contenido
                return True
        return False

    def eliminar(self, id):
        for c in self.contenidos:
            if c.id == id:
                self.contenidos.remove(c)
                return True
        return False
