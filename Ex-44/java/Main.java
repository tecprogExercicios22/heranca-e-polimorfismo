import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<Veiculo> veiculos = new ArrayList<>();

        veiculos.add(new Caminhao(200.0, 50.0, 4));
        veiculos.add(new CarroPasseio(100.0, 20.0, 'A'));
        veiculos.add(new CarroPasseio(100.0, 20.0, 'B'));
        veiculos.add(new CarroPasseio(100.0, 20.0, 'C'));
        veiculos.add(new Utilitario(150.0, 30.0, 1000));
        veiculos.add(new Moto(50.0, 10.0, 125));
        veiculos.add(new Moto(50.0, 10.0, 250));

        for (Veiculo veiculo : veiculos) {
            veiculo.imprimir();
            System.out.println();
        }
    }
}
