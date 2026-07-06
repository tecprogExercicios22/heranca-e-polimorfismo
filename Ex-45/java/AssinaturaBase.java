public abstract class AssinaturaBase {
    protected String m_mensagem;
    protected String m_nome;
    protected String m_ramal;

    public AssinaturaBase(String msg, String nome, String ramal) {
        this.m_mensagem = msg;
        this.m_nome = nome;
        this.m_ramal = ramal;
    }

    public abstract void imprimirAssinatura();

    public String getMensagem() {
        return m_mensagem;
    }

    public String getNome() {
        return m_nome;
    }

    public String getRamal() {
        return m_ramal;
    }

    public void setMensagem(String msg) {
        this.m_mensagem = msg;
    }

    public void setNome(String nome) {
        this.m_nome = nome;
    }

    public void setRamal(String ramal) {
        this.m_ramal = ramal;
    }
}
