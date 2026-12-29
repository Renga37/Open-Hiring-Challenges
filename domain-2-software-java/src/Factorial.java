import java.util.Scanner;
import java.math.BigInteger;

public class Factorial {
    public static void main(String[] args) {
        try (Scanner scanner = new Scanner(System.in)) {
            System.out.print("Enter n (0–1000): ");
            int n = scanner.nextInt();
            if (n < 0 || n > 1000) {
                System.out.println("Please enter a value between 0 and 1000.");
                return;
            }
            BigInteger result = BigInteger.ONE;
            for (int i = 2; i <= n; i++) {
                result = result.multiply(BigInteger.valueOf(i));
            }
            System.out.println(n + "! = " + result);
        }
    }
}
