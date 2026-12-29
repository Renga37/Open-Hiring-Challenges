import java.util.Scanner;

public class PrimeCheck {
    static boolean isPrime(int n) {
        if (n < 2) return false;
        for (int divisor = 2; (long) divisor * divisor <= n; divisor++) {
            if (n % divisor == 0) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        try (Scanner scanner = new Scanner(System.in)) {
            System.out.print("Enter an integer: ");
            int n = scanner.nextInt();
            System.out.println(n + (isPrime(n) ? " is prime." : " is not prime."));
        }
    }
}
