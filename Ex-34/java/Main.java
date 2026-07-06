public class Main {
    public static void main(String[] args) {
        Pessoa mulher = new Pessoa("Ada Lovelace", 'f', 10, 12, 1815);
        Pessoa homem = new Pessoa();
        Aluno aluno = new Aluno("Fulano", 'm', 31, 12, 2000, "Engenharia da Computacao", 2020);
        Professor professor = new Professor("Ciclana", 'F', 15, 6, 1990, "UTFPR", 2015);

        System.out.println("Mulher: " + mulher.obter_descricao());
        System.out.println("Homem: " + homem.obter_descricao());
        System.out.println("Aluno(a): " + aluno.obter_descricao());
        System.out.println("Professor(a): " + professor.obter_descricao());
    }
}
