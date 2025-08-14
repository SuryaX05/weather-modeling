# Stage 3: Read a single input set from a file
with open("input_single.txt", "r") as file:
    a, b, c, x = map(float, file.readline().strip().split())

y = a * x**2 + b * x + c
print(f"Predicted value: {y}")
