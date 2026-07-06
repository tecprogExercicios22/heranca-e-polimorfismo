public class TrianguloEq extends PolReg {

    public TrianguloEq(double tamlados) {
        super(3, tamlados);
    }

    public TrianguloEq() {
        this(0);
    }

    @Override
    public double calculaArea() {
        // Area = sqrt(3) * l^2 / 4
        return Math.sqrt(3) * Math.pow(tam_lados, 2) / 4;
    }
}
