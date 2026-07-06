from AssinaturaBase import AssinaturaBase


class AssinaturaAmigavel(AssinaturaBase):
    def __init__(self, msg: str, nome: str, ramal: str, ap: str):
        super().__init__(msg, nome, ramal)
        self.__apelido = ap

    def imprimirAssinatura(self) -> None:
        print("=== ASSINATURA AMIGAVEL ===")
        print(f"{self._mensagem} :)")
        print(f"Att, {self.__apelido} ({self._nome})")
        print(f"Me liga no ramal {self._ramal} se precisar!")
        print("============================")

    def getApelido(self) -> str:
        return self.__apelido

    def setApelido(self, ap: str) -> None:
        self.__apelido = ap
