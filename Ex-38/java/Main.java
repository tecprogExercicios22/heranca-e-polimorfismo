public class Main {
    public static void main(String[] args) {
        Pessoa joao = new Pessoa("Joao", 20);
        joao.Mostradados();

        Aluno bruno = new Aluno("Bruno", 19, "eng comp");

        // Demonstra que um Aluno tambem e uma Pessoa (equivalente ao static_cast<Pessoa>)
        bruno.MostradadadosPessoa();

        bruno.Mostradados();
    }
}
