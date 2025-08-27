def generate_fibonacci(n):
    fib_series = []
    a, b = 0, 1
    for _ in range(n):
        fib_series.append(a)
        a, b = b, a + b
    return fib_series

def main():
    try:
        n = int(input("How many Fibonacci numbers to generate? "))
        if n <= 0:
            print("Please enter a positive number.")
        else:
            series = generate_fibonacci(n)
            print("Fibonacci series:", ' '.join(map(str, series)))
    except ValueError:
        print("Invalid input. Please enter a number.")

if __name__ == "__main__":
    main()
10