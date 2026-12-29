import java.util.Scanner;

public class Fibonacci {
    public static void main(String[] args) {
        try (Scanner scanner = new Scanner(System.in)) {
            System.out.print("How many terms? (0–90): ");
            int count = scanner.nextInt();
            if (count < 0 || count > 90) {
                System.out.println("Please enter a value between 0 and 90.");
                return;
            }
            long a = 0, b = 1;
            for (int i = 0; i < count; i++) {
                System.out.print(a + (i + 1 == count ? "\n" : " "));
                long next = a + b;
                a = b;
                b = next;
            }
        }
    }
}
