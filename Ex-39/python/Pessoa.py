class Pessoa:
    # Contador de pessoas (atributo static do C++ -> atributo de classe).
    # Privado no C++ -> prefixo __ (name mangling fica restrito a Pessoa).
    __pessoas = 0

    # Atributos nome e idade sao protegidos (_) para que a classe
    # Aluno derive de Pessoa e os acesse.
    def __init__(self, nome_: str = "", idade_: int = -1):
        Pessoa.__pessoas += 1
        self._nome = nome_
        self._idade = idade_

    def __del__(self):
        Pessoa.__pessoas -= 1

    # Metodo virtual -> metodo normal sobrescrito
    def Mostradados(self):
        print(f"Nome da pessoa: {self._nome}")
        print(f"Idade da pessoa: {self._idade}\n")

    @staticmethod
    def QuantidadePessoas() -> int:
        return Pessoa.__pessoas
