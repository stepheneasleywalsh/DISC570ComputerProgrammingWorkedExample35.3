import math
import matplotlib.pyplot as plt

# Define the function without numpy
def f(x):
    return math.exp(-x) * math.cos(x)

# Generate x and y values
x_values = []
y_values = []
x = 0.0
while x <= 10.0:
    x_values.append(x)
    y_values.append(f(x))
    x += 0.01  # step size

# Plot
plt.plot(x_values, y_values, color="blue")
plt.title("Plot of e^(-x) * cos(x) from x=0 to x=10")
plt.xlabel("x")
plt.ylabel("e^(-x) * cos(x)")
plt.grid(True)
plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)
