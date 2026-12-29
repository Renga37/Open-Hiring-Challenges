import java.util.Scanner;

public class MaximumOfThree {
    public static void main(String[] args) {
        try (Scanner scanner = new Scanner(System.in)) {
            System.out.print("Enter three integers: ");
            int a = scanner.nextInt();
            int b = scanner.nextInt();
            int c = scanner.nextInt();
            System.out.println("Maximum: " + Math.max(a, Math.max(b, c)));
        }
    }
}
