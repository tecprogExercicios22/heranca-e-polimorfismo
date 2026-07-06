from Veiculo import Veiculo


class CarroPasseio(Veiculo):
    def __init__(self, valor_locacao: float, imposto: float, categoria: str):
        super().__init__(valor_locacao, imposto)
        self.__categoria = categoria

    def valorDiaria(self) -> float:
        if self.__categoria == 'A':
            fator = 1.0
        elif self.__categoria == 'B':
            fator = 1.2
        elif self.__categoria == 'C':
            fator = 1.4
        else:
            fator = 1.0
        return (self._valor_locacao + self._imposto) * fator
