class Empregado:
    # Atributos protegidos (_) para que Faxineiro e Gerente derivem e os acessem.
    def __init__(self, nome: str = "Sem Nome", CPF: int = 0, cargo: str = "Sem cargo"):
        self._nome = nome
        self._CPF = CPF
        self._cargo = cargo

    def mostraDados(self):
        print(f"Nome: {self._nome}, CPF: {self._CPF}, Cargo: {self._cargo}")

    def calculaSalario(self, horasTrabalhadas: int) -> float:
        return 415.0
