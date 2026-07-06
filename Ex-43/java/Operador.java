public abstract class Operador extends Expressao {
    protected Expressao mEsquerda;
    protected Expressao mDireita;

    public Operador(Expressao esq, Expressao dir) {
        if (esq == null || dir == null) {
            throw new IllegalArgumentException("Operandos nulos nao sao permitidos");
        }
        this.mEsquerda = esq;
        this.mDireita = dir;
    }

    protected abstract char getOperadorSimbolo();

    @Override
    public String toString() {
        return "(" + mEsquerda.toString() + " " + getOperadorSimbolo() + " " + mDireita.toString() + ")";
    }
}
