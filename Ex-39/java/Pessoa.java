public class Pessoa {
    // Contador estatico de instancias de Pessoa (e subclasses)
    private static int pessoas = 0;

    protected String nome;
    protected int idade;

    public Pessoa(String nome, int idade) {
        pessoas++;
        this.nome = nome;
        this.idade = idade;
    }

    public Pessoa() {
        this("", -1);
    }

    public void Mostradados() {
        System.out.println("Nome da pessoa: " + nome);
        System.out.println("Idade da pessoa: " + idade);
        System.out.println();
    }

    public static int QuantidadePessoas() {
        return pessoas;
    }
}
