public class TrianguloEq extends PolReg {

    public TrianguloEq(double tamLados, String cor) {
        super(3, tamLados, cor);
    }

    public TrianguloEq(double tamLados) {
        this(tamLados, "sem cor");
    }

    public TrianguloEq() {
        this(0.0, "sem cor");
    }

    @Override
    public double calculaArea() {
        // Area = sqrt(3) * l^2 / 4
        return Math.sqrt(3) * Math.pow(mTamLados, 2) / 4;
    }
}
