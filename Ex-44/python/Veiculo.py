from abc import ABC, abstractmethod


class Veiculo(ABC):
    # Classe abstrata: possui o metodo virtual puro valorDiaria().
    # Atributos valor_locacao e imposto sao protegidos (_) para que
    # as subclasses (CarroPasseio, Caminhao, Moto, Utilitario) os acessem.
    def __init__(self, valor_locacao: float, imposto: float):
        self._valor_locacao = valor_locacao
        self._imposto = imposto

    @abstractmethod
    def valorDiaria(self) -> float:
        ...

    def imprimir(self) -> None:
        print(f"Valor da locacao: {self._valor_locacao:g}")
        print(f"Imposto: {self._imposto:g}")
        print(f"Valor da diaria: {self.valorDiaria():g}")
