def generate_fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=' ')
        a, b = b, a + b

# Get user input
terms = int(input("Enter the number of terms: "))
generate_fibonacci(terms)