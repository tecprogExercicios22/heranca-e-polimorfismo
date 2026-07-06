public class Aluno extends Pessoa {
    private String curso;

    public Aluno(String nome, int idade, String curso) {
        super(nome, idade);
        this.curso = curso;
    }

    public Aluno() {
        this("", -1, "");
    }

    @Override
    public void Mostradados() {
        System.out.println("Nome do aluno: " + nome);
        System.out.println("Idade do aluno: " + idade);
        System.out.println("Curso do aluno: " + curso);
        System.out.println();
    }

    // Simula o static_cast<Pessoa>(bruno) — chama o metodo da base por slicing
    public void MostradadadosPessoa() {
        super.Mostradados();
    }
}
