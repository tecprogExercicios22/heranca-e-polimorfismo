public class Quadrado extends PolReg {

    public Quadrado(double tamLados, String cor) {
        super(4, tamLados, cor);
    }

    public Quadrado(double tamLados) {
        this(tamLados, "sem cor");
    }

    public Quadrado() {
        this(0.0, "sem cor");
    }

    @Override
    public double calculaArea() {
        // Area = l^2
        return mTamLados * mTamLados;
    }
}
