public class Subtracao extends Operador {

    public Subtracao(Expressao esq, Expressao dir) {
        super(esq, dir);
    }

    @Override
    public double calcular() {
        return mEsquerda.calcular() - mDireita.calcular();
    }

    @Override
    public Expressao clone() {
        return new Subtracao(mEsquerda.clone(), mDireita.clone());
    }

    @Override
    protected char getOperadorSimbolo() {
        return '-';
    }
}
