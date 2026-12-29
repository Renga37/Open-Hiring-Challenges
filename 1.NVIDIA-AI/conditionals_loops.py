"""Practice conditional statements and loops."""


def sign_check(number: int) -> str:
    if number > 0:
        return "Positive"
    if number < 0:
        return "Negative"
    return "Zero"


def grade_from_mark(mark: int) -> str:
    if not 0 <= mark <= 100:
        return "Invalid mark"
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "F"


def multiplication_table(number: int) -> None:
    for i in range(1, 11):
        print(f"{number} x {i} = {number * i}")


def sum_natural_numbers(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    total = 0
    for value in range(1, n + 1):
        total += value
    return total


if __name__ == "__main__":
    value = int(input("Enter an integer: "))
    print(sign_check(value))
    print("Sum from 1 to n:", sum_natural_numbers(abs(value)))
    multiplication_table(value)
    mark = int(input("Enter a mark (0–100): "))
    print("Grade:", grade_from_mark(mark))
