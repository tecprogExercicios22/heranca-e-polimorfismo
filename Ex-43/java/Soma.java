public class Soma extends Operador {

    public Soma(Expressao esq, Expressao dir) {
        super(esq, dir);
    }

    @Override
    public double calcular() {
        return mEsquerda.calcular() + mDireita.calcular();
    }

    @Override
    public Expressao clone() {
        return new Soma(mEsquerda.clone(), mDireita.clone());
    }

    @Override
    protected char getOperadorSimbolo() {
        return '+';
    }
}
