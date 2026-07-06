public class Aluno extends Pessoa {
    private String curso;
    private int anoIngresso;

    public Aluno(String nome, char genero, int diaNasc, int mesNasc, int anoNasc, String curso, int anoIngresso) {
        super(nome, genero, diaNasc, mesNasc, anoNasc);
        this.curso = curso;
        this.anoIngresso = anoIngresso;
    }

    public Aluno(String nome, char genero, int diaNasc, int mesNasc, int anoNasc) {
        this(nome, genero, diaNasc, mesNasc, anoNasc, "Sem Curso", 2000);
    }

    @Override
    public String obter_descricao() {
        String descricao = "";

        // Nome
        descricao += nome + ", ";

        // Genero
        if (genero == 'f' || genero == 'F')
            descricao += "Mulher, ";
        else
            descricao += "Homem, ";

        // Nascimento
        descricao += "nasceu em ";
        descricao += diaNasc + "/" + mesNasc + "/" + anoNasc;

        descricao += ", cursa " + curso + " desde " + anoIngresso;

        return descricao;
    }
}
