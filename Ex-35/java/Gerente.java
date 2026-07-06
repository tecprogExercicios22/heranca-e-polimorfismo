public class Gerente extends Empregado {
    private float bonus;

    public Gerente(String nome, int CPF, float bonus) {
        super(nome, CPF, "Gerente");
        this.bonus = bonus;
    }

    public Gerente(String nome, int CPF) {
        this(nome, CPF, 0);
    }

    @Override
    public void mostraDados() {
        System.out.println("Nome do gerente: " + nome + ", CPF: " + CPF + ", bonus: " + bonus);
    }

    @Override
    public float calculaSalario(int horasTrabalhadas) {
        float salario = 0;

        if (horasTrabalhadas > 0) {
            if (horasTrabalhadas < 176)
                salario = horasTrabalhadas * 30.f + bonus;
            else
                salario = (176 * 30.f) + bonus;
        }

        return salario;
    }
}
