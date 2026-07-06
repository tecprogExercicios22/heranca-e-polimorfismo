from AssinaturaBase import AssinaturaBase


class AssinaturaMinimalista(AssinaturaBase):
    def __init__(self, nome: str, ramal: str):
        super().__init__("", nome, ramal)

    def imprimirAssinatura(self) -> None:
        print("=== ASSINATURA MINIMALISTA ===")
        print(f"{self._nome} | {self._ramal}")
        print("==============================")
