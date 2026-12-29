"""Small Python reasoning exercises with input validation."""


def maximum_of_three(a: int, b: int, c: int) -> int:
    return max(a, b, c)


def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("factorial is undefined for negative integers")
    result = 1
    for value in range(2, n + 1):
        result *= value
    return result


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1
    return True


def fibonacci(count: int) -> list[int]:
    if count < 0:
        raise ValueError("count must be non-negative")
    sequence = []
    a, b = 0, 1
    for _ in range(count):
        sequence.append(a)
        a, b = b, a + b
    return sequence


if __name__ == "__main__":
    print("Maximum:", maximum_of_three(12, 35, 21))
    print("5! =", factorial(5))
    print("29 is prime:", is_prime(29))
    print("First 10 Fibonacci numbers:", fibonacci(10))
