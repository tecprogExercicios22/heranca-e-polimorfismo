from AssinaturaBase import TipoDestinatario
from GerenciadorAssinaturas import GerenciadorAssinaturas
from AssinaturaDefault import AssinaturaDefault
from AssinaturaFormal import AssinaturaFormal
from AssinaturaAmigavel import AssinaturaAmigavel
from AssinaturaMinimalista import AssinaturaMinimalista


def main():
    print("=== SISTEMA DE ASSINATURAS DE E-MAIL ===")

    assinaturaDefault = AssinaturaDefault(
        "Obrigado pelo contato!",
        "Joao Silva",
        "2345"
    )

    gerenciador = GerenciadorAssinaturas(assinaturaDefault)

    assinaturaFormal = AssinaturaFormal(
        "Atenciosamente,",
        "Joao Silva",
        "2345",
        "Gerente de Vendas",
        "TechCorp Solutions Ltda."
    )

    assinaturaAmigavel = AssinaturaAmigavel(
        "Valeu pela mensagem!",
        "Joao Silva",
        "2345",
        "Joaozinho"
    )

    assinaturaMinimalista = AssinaturaMinimalista(
        "J. Silva",
        "2345"
    )

    gerenciador.adicionarAssinatura(assinaturaFormal)
    gerenciador.adicionarAssinatura(assinaturaAmigavel)
    gerenciador.adicionarAssinatura(assinaturaMinimalista)

    gerenciador.imprimirTodasAssinaturas()

    gerenciador.escolherAssinatura(TipoDestinatario.ClienteImportante)
    gerenciador.escolherAssinatura(TipoDestinatario.ColegaProximo)
    gerenciador.escolherAssinatura(TipoDestinatario.EmailInterno)
    gerenciador.escolherAssinatura(TipoDestinatario.Desconhecido)


if __name__ == "__main__":
    main()
