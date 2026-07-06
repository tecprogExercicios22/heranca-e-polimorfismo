public class AssinaturaMinimalista extends AssinaturaBase {

    public AssinaturaMinimalista(String nome, String ramal) {
        super("", nome, ramal);
    }

    @Override
    public void imprimirAssinatura() {
        System.out.println("=== ASSINATURA MINIMALISTA ===");
        System.out.println(m_nome + " | " + m_ramal);
        System.out.println("==============================");
    }
}
