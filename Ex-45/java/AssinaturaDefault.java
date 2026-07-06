public class AssinaturaDefault extends AssinaturaBase {

    public AssinaturaDefault(String msg, String nome, String ramal) {
        super(msg, nome, ramal);
    }

    @Override
    public void imprimirAssinatura() {
        System.out.println("=== ASSINATURA PADRAO ===");
        System.out.println(m_mensagem);
        System.out.println(m_nome);
        System.out.println("Ramal: " + m_ramal);
        System.out.println("=========================");
    }
}
