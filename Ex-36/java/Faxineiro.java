public class Faxineiro extends Empregado {

    public Faxineiro(String nome, int CPF) {
        super(nome, CPF, "Faxineiro");
    }

    @Override
    public void mostraDados() {
        System.out.println("Nome do faxineiro: " + nome + ", CPF: " + CPF);
    }

    @Override
    public float calculaSalario(int horasTrabalhadas) {
        float salario = 0;

        if (horasTrabalhadas > 0) {
            if (horasTrabalhadas < 176)
                salario = horasTrabalhadas * 4.5f;
            else
                salario = (176 * 4.5f) + ((horasTrabalhadas - 176) * 6.0f);
        }

        return salario;
    }
}
