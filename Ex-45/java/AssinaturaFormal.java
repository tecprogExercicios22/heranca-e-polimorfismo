public class AssinaturaFormal extends AssinaturaBase {
    private String m_cargo;
    private String m_empresa;

    public AssinaturaFormal(String msg, String nome, String ramal, String cargo, String empresa) {
        super(msg, nome, ramal);
        this.m_cargo = cargo;
        this.m_empresa = empresa;
    }

    @Override
    public void imprimirAssinatura() {
        System.out.println("=== ASSINATURA FORMAL ===");
        System.out.println(m_mensagem);
        System.out.println(m_nome + " - " + m_cargo);
        System.out.println(m_empresa);
        System.out.println("Contato: Ramal " + m_ramal);
        System.out.println("=========================");
    }

    public String getCargo() {
        return m_cargo;
    }

    public String getEmpresa() {
        return m_empresa;
    }

    public void setCargo(String cargo) {
        this.m_cargo = cargo;
    }

    public void setEmpresa(String empresa) {
        this.m_empresa = empresa;
    }
}
