public class Main {
    public static void main(String[] args) {
        System.out.println("=== SISTEMA DE ASSINATURAS DE E-MAIL ===");

        AssinaturaBase assinaturaDefault = new AssinaturaDefault(
            "Obrigado pelo contato!",
            "Joao Silva",
            "2345"
        );

        GerenciadorAssinaturas gerenciador = new GerenciadorAssinaturas(assinaturaDefault);

        AssinaturaBase assinaturaFormal = new AssinaturaFormal(
            "Atenciosamente,",
            "Joao Silva",
            "2345",
            "Gerente de Vendas",
            "TechCorp Solutions Ltda."
        );

        AssinaturaBase assinaturaAmigavel = new AssinaturaAmigavel(
            "Valeu pela mensagem!",
            "Joao Silva",
            "2345",
            "Joaozinho"
        );

        AssinaturaBase assinaturaMinimalista = new AssinaturaMinimalista(
            "J. Silva",
            "2345"
        );

        gerenciador.adicionarAssinatura(assinaturaFormal);
        gerenciador.adicionarAssinatura(assinaturaAmigavel);
        gerenciador.adicionarAssinatura(assinaturaMinimalista);

        gerenciador.imprimirTodasAssinaturas();

        gerenciador.escolherAssinatura(TipoDestinatario.ClienteImportante);
        gerenciador.escolherAssinatura(TipoDestinatario.ColegaProximo);
        gerenciador.escolherAssinatura(TipoDestinatario.EmailInterno);
        gerenciador.escolherAssinatura(TipoDestinatario.Desconhecido);
    }
}
