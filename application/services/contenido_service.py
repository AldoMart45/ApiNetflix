from domain.contenido import Contenido


class ContenidoService:
    def __init__(self, repository):
        self.repository = repository

    def crear_contenido(self, id, catalogo, perfil, idioma, calidad):
        contenido = Contenido(id, catalogo, perfil, idioma, calidad)
        self.repository.guardar(contenido)
        return contenido

    def listar_contenido(self):
        return self.repository.obtener_todos()

    def obtener_contenido(self, id):
        return self.repository.obtener_por_id(id)

    def actualizar_contenido(self, id, catalogo, perfil, idioma, calidad):
        contenido = Contenido(id, catalogo, perfil, idioma, calidad)
        return self.repository.actualizar(contenido)

    def eliminar_contenido(self, id):
        return self.repository.eliminar(id)
