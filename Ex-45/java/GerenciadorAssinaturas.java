import java.util.ArrayList;
import java.util.List;

public class GerenciadorAssinaturas {
    private List<AssinaturaBase> m_assinaturas;
    private AssinaturaBase m_assinatura_default;

    public GerenciadorAssinaturas(AssinaturaBase defaultSig) {
        this.m_assinatura_default = defaultSig;
        this.m_assinaturas = new ArrayList<>();
    }

    public void adicionarAssinatura(AssinaturaBase assinatura) {
        if (assinatura != null) {
            m_assinaturas.add(assinatura);
        }
    }

    public void imprimirTodasAssinaturas() {
        System.out.println("\n*** DEMONSTRACAO DE POLIMORFISMO ***\n");

        if (m_assinatura_default != null) {
            m_assinatura_default.imprimirAssinatura();
            System.out.println();
        }

        for (AssinaturaBase assinatura : m_assinaturas) {
            if (assinatura != null) {
                assinatura.imprimirAssinatura();
                System.out.println();
            }
        }
    }

    public void escolherAssinatura(TipoDestinatario tipoDestinatario) {
        String tipoStr;
        switch (tipoDestinatario) {
            case ClienteImportante:
                tipoStr = "cliente_importante";
                break;
            case ColegaProximo:
                tipoStr = "colega_proximo";
                break;
            case EmailInterno:
                tipoStr = "email_interno";
                break;
            case Desconhecido:
            default:
                tipoStr = "destinatario_desconhecido";
                break;
        }

        System.out.println("\n=== ESCOLHENDO ASSINATURA PARA: " + tipoStr + " ===");

        switch (tipoDestinatario) {
            case ClienteImportante:
                for (AssinaturaBase assinatura : m_assinaturas) {
                    if (assinatura instanceof AssinaturaFormal) {
                        assinatura.imprimirAssinatura();
                        return;
                    }
                }
                break;

            case ColegaProximo:
                for (AssinaturaBase assinatura : m_assinaturas) {
                    if (assinatura instanceof AssinaturaAmigavel) {
                        assinatura.imprimirAssinatura();
                        return;
                    }
                }
                break;

            case EmailInterno:
                for (AssinaturaBase assinatura : m_assinaturas) {
                    if (assinatura instanceof AssinaturaMinimalista) {
                        assinatura.imprimirAssinatura();
                        return;
                    }
                }
                break;

            case Desconhecido:
            default:
                break;
        }

        if (m_assinatura_default != null) {
            m_assinatura_default.imprimirAssinatura();
        }
    }
}
