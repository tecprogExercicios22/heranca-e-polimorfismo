from Curso import Curso


class CursoMestrado(Curso):
    def __init__(self, notaDefesa: float = 0,
                 nome: str = "Sem Nome",
                 cargaHorariaMin: int = 0):
        super().__init__(nome, cargaHorariaMin)
        self.__notaDefesa = notaDefesa

    # Nao eh polimorfismo, pois a funcao da base nao eh virtual
    # e os argumentos sao diferentes.
    def cumpriuCriterios(self, cargaHorariaCumprida: int, nota: float) -> bool:
        if (cargaHorariaCumprida >= self._cargaHorariaMin and
                nota >= self.__notaDefesa):
            return True
        else:
            return False
