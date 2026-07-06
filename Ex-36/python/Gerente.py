from Empregado import Empregado


class Gerente(Empregado):
    def __init__(self, nome: str, CPF: int, bonus: float = 0):
        super().__init__(nome, CPF, "Gerente")
        self.__bonus = bonus

    def mostraDados(self):
        print(f"Nome do gerente: {self._nome}, CPF: {self._CPF}, bonus: {self.__bonus:g}")

    def calculaSalario(self, horasTrabalhadas: int) -> float:
        salario = 0.0

        if horasTrabalhadas > 0:
            if horasTrabalhadas < 176:
                salario = horasTrabalhadas * 30.0 + self.__bonus
            else:
                salario = (176 * 30.0) + self.__bonus

        return salario
