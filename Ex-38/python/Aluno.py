from Pessoa import Pessoa


class Aluno(Pessoa):
    def __init__(self, nome: str = "", idade: int = -1, curso: str = ""):
        super().__init__(nome, idade)
        self.__curso = curso

    def Mostradados(self):
        print(f"Nome do aluno: {self._nome}")
        print(f"Idade do aluno: {self._idade}")
        print(f"Curso do aluno: {self.__curso}\n")
