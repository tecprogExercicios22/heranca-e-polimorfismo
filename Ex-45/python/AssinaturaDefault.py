from AssinaturaBase import AssinaturaBase


class AssinaturaDefault(AssinaturaBase):
    def __init__(self, msg: str, nome: str, ramal: str):
        super().__init__(msg, nome, ramal)

    def imprimirAssinatura(self) -> None:
        print("=== ASSINATURA PADRAO ===")
        print(self._mensagem)
        print(self._nome)
        print(f"Ramal: {self._ramal}")
        print("=========================")
