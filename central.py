import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 2 + 0.75 * np.tanh(2 * x)

def f_prime(x):
    return 1.5 / np.cosh(2 * x)**2

def central_difference(x, h):
    return (f(x + h) - f(x - h)) / (2 * h)

x = np.linspace(-2, 2, 100)

step_sizes = [1, 0.5, 0.1]

for h in step_sizes:
    plt.plot(x, central_difference(x, h))

plt.plot(x, f_prime(x))

plt.show()