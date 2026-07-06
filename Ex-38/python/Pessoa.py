class Pessoa:
    # Atributos nome e idade sao protegidos (_) para que a classe
    # Aluno derive de Pessoa e os acesse.
    def __init__(self, nome_: str = "", idade_: int = -1):
        self._nome = nome_
        self._idade = idade_

    # Metodo virtual -> metodo normal sobrescrito
    def Mostradados(self):
        print(f"Nome da pessoa: {self._nome}")
        print(f"Idade da pessoa: {self._idade}\n")
