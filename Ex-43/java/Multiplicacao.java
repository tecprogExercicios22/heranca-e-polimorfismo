public class Multiplicacao extends Operador {

    public Multiplicacao(Expressao esq, Expressao dir) {
        super(esq, dir);
    }

    @Override
    public double calcular() {
        return mEsquerda.calcular() * mDireita.calcular();
    }

    @Override
    public Expressao clone() {
        return new Multiplicacao(mEsquerda.clone(), mDireita.clone());
    }

    @Override
    protected char getOperadorSimbolo() {
        return '*';
    }
}
