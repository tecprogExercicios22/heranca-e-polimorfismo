from Empregado import Empregado


class Faxineiro(Empregado):
    def __init__(self, nome: str, CPF: int):
        super().__init__(nome, CPF, "Faxineiro")

    def mostraDados(self):
        print(f"Nome do faxineiro: {self._nome}, CPF: {self._CPF}")

    def calculaSalario(self, horasTrabalhadas: int) -> float:
        salario = 0.0

        if horasTrabalhadas > 0:
            if horasTrabalhadas < 176:
                salario = horasTrabalhadas * 4.5
            else:
                salario = (176 * 4.5) + ((horasTrabalhadas - 176) * 6.0)

        return salario
