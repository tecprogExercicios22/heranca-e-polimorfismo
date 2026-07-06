public class Empregado {
    protected String nome;
    protected int CPF;
    protected String cargo;

    public Empregado(String nome, int CPF, String cargo) {
        this.nome = nome;
        this.CPF = CPF;
        this.cargo = cargo;
    }

    public Empregado() {
        this("Sem Nome", 0, "Sem cargo");
    }

    public void mostraDados() {
        System.out.println("Nome: " + nome + ", CPF: " + CPF + ", Cargo: " + cargo);
    }

    public float calculaSalario(int horasTrabalhadas) {
        return 415.f;
    }
}
