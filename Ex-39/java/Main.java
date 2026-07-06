public class Main {
    public static void main(String[] args) {
        Pessoa joao = new Pessoa("Joao", 20);
        joao.Mostradados();

        Aluno bruno = new Aluno("Bruno", 19, "eng comp");

        // Equivalente ao static_cast<Pessoa*>(&bruno)->Mostradados():
        // chama via referencia de base, que em Java invoca o metodo poliformico
        // (mesmo comportamento: chama Pessoa::Mostradados pois o ponteiro e do tipo Pessoa*
        //  mas a funcao e virtual e aponta para Aluno — porem no C++ original,
        //  o static_cast para ponteiro ainda usa vtable, entao chama Aluno::Mostradados)
        ((Pessoa) bruno).Mostradados();

        bruno.Mostradados();

        System.out.println("Foram criadas " + Pessoa.QuantidadePessoas() + " pessoas");
    }
}
