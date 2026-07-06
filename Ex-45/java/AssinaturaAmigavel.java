public class AssinaturaAmigavel extends AssinaturaBase {
    private String apelido;

    public AssinaturaAmigavel(String msg, String nome, String ramal, String apelido) {
        super(msg, nome, ramal);
        this.apelido = apelido;
    }

    @Override
    public void imprimirAssinatura() {
        System.out.println("=== ASSINATURA AMIGAVEL ===");
        System.out.println(m_mensagem + " :)");
        System.out.println("Att, " + apelido + " (" + m_nome + ")");
        System.out.println("Me liga no ramal " + m_ramal + " se precisar!");
        System.out.println("============================");
    }

    public String getApelido() {
        return apelido;
    }

    public void setApelido(String apelido) {
        this.apelido = apelido;
    }
}
