public class Main {
    public static void main(String[] args) {
        Curso cursoNormal = new Curso("Nome do Curso", 60);
        CursoMestrado cursoMestrado = new CursoMestrado(7.0f, "Nome do Mestrado", 40);

        // Teste curso normal
        if (cursoNormal.cumpriuCriterios(90))
            System.out.println("Cumpriu o criterio do curso normal");
        else
            System.out.println("Nao cumpriu o criterio do curso normal");

        // Teste curso mestrado
        if (cursoMestrado.cumpriuCriterios(30, 8.0f))
            System.out.println("Cumpriu os criterios do curso Mestrado");
        else
            System.out.println("Nao cumpriu os criterios do curso Mestrado");
    }
}
