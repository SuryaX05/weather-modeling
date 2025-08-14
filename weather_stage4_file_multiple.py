# Stage 4: Read multiple input sets from file
with open("input_multiple.txt", "r") as file:
    for line in file:
        a, b, c, x = map(float, line.strip().split())
        y = a * x**2 + b * x + c
        print(f"Input: a={a}, b={b}, c={c}, x={x} => Predicted value: {y}")
