from AssinaturaBase import AssinaturaBase, TipoDestinatario
from AssinaturaFormal import AssinaturaFormal
from AssinaturaAmigavel import AssinaturaAmigavel
from AssinaturaMinimalista import AssinaturaMinimalista


class GerenciadorAssinaturas:
    def __init__(self, defaultSig: AssinaturaBase):
        self.__assinaturas = []
        self.__assinatura_default = defaultSig

    def adicionarAssinatura(self, assinatura: AssinaturaBase) -> None:
        if assinatura is not None:
            self.__assinaturas.append(assinatura)

    def imprimirTodasAssinaturas(self) -> None:
        print("\n*** DEMONSTRACAO DE POLIMORFISMO ***\n")

        if self.__assinatura_default is not None:
            self.__assinatura_default.imprimirAssinatura()
            print()

        for assinatura in self.__assinaturas:
            if assinatura is not None:
                assinatura.imprimirAssinatura()
                print()

    def escolherAssinatura(self, tipoDestinatario: TipoDestinatario) -> None:
        if tipoDestinatario == TipoDestinatario.ClienteImportante:
            tipoStr = "cliente_importante"
        elif tipoDestinatario == TipoDestinatario.ColegaProximo:
            tipoStr = "colega_proximo"
        elif tipoDestinatario == TipoDestinatario.EmailInterno:
            tipoStr = "email_interno"
        else:
            tipoStr = "destinatario_desconhecido"

        print(f"\n=== ESCOLHENDO ASSINATURA PARA: {tipoStr} ===")

        if tipoDestinatario == TipoDestinatario.ClienteImportante:
            for assinatura in self.__assinaturas:
                if isinstance(assinatura, AssinaturaFormal):
                    assinatura.imprimirAssinatura()
                    return

        elif tipoDestinatario == TipoDestinatario.ColegaProximo:
            for assinatura in self.__assinaturas:
                if isinstance(assinatura, AssinaturaAmigavel):
                    assinatura.imprimirAssinatura()
                    return

        elif tipoDestinatario == TipoDestinatario.EmailInterno:
            for assinatura in self.__assinaturas:
                if isinstance(assinatura, AssinaturaMinimalista):
                    assinatura.imprimirAssinatura()
                    return

        if self.__assinatura_default is not None:
            self.__assinatura_default.imprimirAssinatura()
