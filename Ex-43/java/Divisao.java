public class Divisao extends Operador {

    public Divisao(Expressao esq, Expressao dir) {
        super(esq, dir);
    }

    @Override
    public double calcular() {
        double divisor = mDireita.calcular();
        if (divisor == 0.0) {
            throw new ArithmeticException("Divisao por zero nao eh permitida");
        }
        return mEsquerda.calcular() / divisor;
    }

    @Override
    public Expressao clone() {
        return new Divisao(mEsquerda.clone(), mDireita.clone());
    }

    @Override
    protected char getOperadorSimbolo() {
        return '/';
    }
}
