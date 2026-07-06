public abstract class PolReg implements Classificavel {
    protected int mNumLados;
    protected double mTamLados;
    protected String mCor;

    public PolReg(int numLados, double tamLados, String cor) {
        this.mNumLados = numLados;
        this.mTamLados = tamLados;
        this.mCor = cor;
    }

    public PolReg() {
        this(0, 0.0, "sem cor");
    }

    public int getNumLados() {
        return mNumLados;
    }

    public double getTamLados() {
        return mTamLados;
    }

    public String getCor() {
        return mCor;
    }

    public void setCor(String novaCor) {
        this.mCor = novaCor;
    }

    public double calculaPerimetro() {
        // Perimetro = n * l
        return mNumLados * mTamLados;
    }

    public int calculaAnguloInterno() {
        // Angulo Interno = (n - 2) * 180
        return (mNumLados - 2) * 180;
    }

    public abstract double calculaArea();

    @Override
    public boolean maiorQue(Classificavel outro) {
        if (outro instanceof PolReg outroPoligono) {
            return this.calculaArea() > outroPoligono.calculaArea();
        }
        return false;
    }
}
