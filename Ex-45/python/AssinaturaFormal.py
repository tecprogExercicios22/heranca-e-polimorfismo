from AssinaturaBase import AssinaturaBase


class AssinaturaFormal(AssinaturaBase):
    def __init__(self, msg: str, nome: str, ramal: str, c: str, emp: str):
        super().__init__(msg, nome, ramal)
        self.__cargo = c
        self.__empresa = emp

    def imprimirAssinatura(self) -> None:
        print("=== ASSINATURA FORMAL ===")
        print(self._mensagem)
        print(f"{self._nome} - {self.__cargo}")
        print(self.__empresa)
        print(f"Contato: Ramal {self._ramal}")
        print("=========================")

    def getCargo(self) -> str:
        return self.__cargo

    def getEmpresa(self) -> str:
        return self.__empresa

    def setCargo(self, c: str) -> None:
        self.__cargo = c

    def setEmpresa(self, emp: str) -> None:
        self.__empresa = emp
