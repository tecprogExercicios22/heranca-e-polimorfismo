from abc import ABC, abstractmethod
from enum import Enum


class TipoDestinatario(Enum):
    ClienteImportante = 0
    ColegaProximo = 1
    EmailInterno = 2
    Desconhecido = 3


class AssinaturaBase(ABC):
    # Classe abstrata: imprimirAssinatura() e um metodo virtual puro.
    # Atributos mensagem, nome e ramal sao protegidos (_) para que
    # as subclasses os acessem diretamente.
    def __init__(self, msg: str, n: str, r: str):
        self._mensagem = msg
        self._nome = n
        self._ramal = r

    @abstractmethod
    def imprimirAssinatura(self) -> None:
        ...

    def getMensagem(self) -> str:
        return self._mensagem

    def getNome(self) -> str:
        return self._nome

    def getRamal(self) -> str:
        return self._ramal

    def setMensagem(self, msg: str) -> None:
        self._mensagem = msg

    def setNome(self, n: str) -> None:
        self._nome = n

    def setRamal(self, r: str) -> None:
        self._ramal = r
