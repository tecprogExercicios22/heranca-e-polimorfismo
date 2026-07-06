from Pessoa import Pessoa


class Professor(Pessoa):
    def __init__(self, nome: str, genero: str, diaNasc: int, mesNasc: int,
                 anoNasc: int, universidade: str = "Sem Universidade",
                 anoIngresso: int = 2000):
        super().__init__(nome, genero, diaNasc, mesNasc, anoNasc)
        self.__universidade = universidade
        self.__anoIngresso = anoIngresso

    def obter_descricao(self) -> str:
        descricao = ""

        # Nome
        descricao += self._nome + ", "

        # Genero
        if self._genero == 'f' or self._genero == 'F':
            descricao += "Mulher, "
        else:
            descricao += "Homem, "

        # Nascimento
        descricao += "nasceu em "
        descricao += f"{self._diaNasc}/{self._mesNasc}/{self._anoNasc}"

        descricao += f", professor da {self.__universidade} desde {self.__anoIngresso}"

        return descricao
