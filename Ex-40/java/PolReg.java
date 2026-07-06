public abstract class PolReg {
    protected int num_lados;
    protected double tam_lados;

    public PolReg(int numlados, double tamlados) {
        this.num_lados = numlados;
        this.tam_lados = tamlados;
    }

    public PolReg() {
        this(0, 0);
    }

    public int getNumLados() {
        return num_lados;
    }

    public double getTamLados() {
        return tam_lados;
    }

    public double calculaPerimetro() {
        // Perimetro = n * l
        return num_lados * tam_lados;
    }

    public int calculaAnguloInterno() {
        // Angulo Interno = (n - 2) * 180
        return (num_lados - 2) * 180;
    }

    public abstract double calculaArea();
}
