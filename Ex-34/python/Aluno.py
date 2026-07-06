from Pessoa import Pessoa


class Aluno(Pessoa):
    def __init__(self, nome: str, genero: str, diaNasc: int, mesNasc: int,
                 anoNasc: int, curso: str = "Sem Curso", anoIngresso: int = 2000):
        super().__init__(nome, genero, diaNasc, mesNasc, anoNasc)
        self.__curso = curso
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

        descricao += f", cursa {self.__curso} desde {self.__anoIngresso}"

        return descricao
