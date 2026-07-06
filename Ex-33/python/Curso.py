class Curso:
    # Atributos cargaHorariaMin e nome sao protegidos (_)
    # para que a classe CursoMestrado derive de Curso e os acesse.
    def __init__(self, nome: str = "Sem Nome", cargaHorariaMin: int = 0):
        self._nome = nome
        self._cargaHorariaMin = cargaHorariaMin

    def cumpriuCriterios(self, cargaHorariaCumprida: int) -> bool:
        if cargaHorariaCumprida >= self._cargaHorariaMin:
            return True
        else:
            return False

    def getNome(self) -> str:
        return self._nome
