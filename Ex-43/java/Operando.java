public class Operando extends Expressao {
    private double mValor;

    public Operando(double v) {
        this.mValor = v;
    }

    @Override
    public double calcular() {
        return mValor;
    }

    @Override
    public String toString() {
        // Format like C++ std::to_string (removes trailing zeros variant)
        if (mValor == Math.floor(mValor) && !Double.isInfinite(mValor)) {
            return String.valueOf((long) mValor);
        }
        return String.valueOf(mValor);
    }

    @Override
    public Expressao clone() {
        return new Operando(mValor);
    }

    public double getValor() {
        return mValor;
    }

    public void setValor(double v) {
        this.mValor = v;
    }
}
