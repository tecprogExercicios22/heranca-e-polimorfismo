public class Potencia extends Operador {

    public Potencia(Expressao base, Expressao expoente) {
        super(base, expoente);
    }

    @Override
    public double calcular() {
        return Math.pow(mEsquerda.calcular(), mDireita.calcular());
    }

    @Override
    public Expressao clone() {
        return new Potencia(mEsquerda.clone(), mDireita.clone());
    }

    @Override
    protected char getOperadorSimbolo() {
        return '^';
    }
}
