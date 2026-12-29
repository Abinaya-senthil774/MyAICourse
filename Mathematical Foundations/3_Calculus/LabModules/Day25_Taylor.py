# Taylor polynomial evaluator
import math 
def taylor_approximation(x, a, derivatives):
    """
    Calculate a Taylor polynomial around expansion point a.

    derivatives:
        List containing:
        f(a), f'(a), f''(a), f'''(a), ...
    """
    result = 0.0
    for order, derivative_value in enumerate(derivatives):
        term = (
            derivative_value * (x-a) ** order /math.factorial(order)
        )
        result += term
    return result

#Approximating around zero
#Derivatives at zero: 0, 1, 0, -1, 0, 1
derivatives = [0, 1, 0, -1, 0, 1]
x = 0.5
a = 0
approximation = taylor_approximation(x, a, derivatives)
exact = math.sin(x)

print("Taylor approximation:", approximation)
print("Exact value:", exact)
print("Absolute error:", abs(exact - approximation))

# Comparing different taylor orders
def sin_taylor(x, order):
    result = 0.0
    for k in range(order + 1):
        power = 2*k + 1
        term = ((-1)**k
                * x **power
                /math.factorial(power)
                )
        result += term
    return result
x_values = [0.1, 0.5, 1.0, 1.5, 2.0]
orders = [0, 1, 2, 3, 4, 5]

for x in x_values:

    print(f"\nInput: {x}")

    exact = math.sin(x)

    for order in orders:

        approx = sin_taylor(x, order)

        error = abs(exact - approx)

        print(
            f"Order {order}: "
            f"Approx={approx:.8f}, "
            f"Error={error:.8f}"
        )
#Visualization 
import numpy as np
import matplotlib.pyplot as plt

def sin_taylor(x, order):
    result = 0.0

    for k in range(order + 1):

        power = 2 * k + 1

        result += (
            (-1) ** k
            * x ** power
            / math.factorial(power)
        )

    return result


x_values = np.linspace(-3, 3, 300)

exact_values = np.sin(x_values)

plt.figure(figsize=(10, 5))

plt.plot(
    x_values,
    exact_values,
    label="Exact sin(x)"
)

for order in [0, 1, 2, 3, 5]:

    approximation = sin_taylor(
        x_values, order
    )

    plt.plot(
        x_values,
        approximation,
        label=f"Taylor terms: {order + 1}"
    )

plt.xlabel("x (radians)")
plt.ylabel("Function value")
plt.title("Taylor Approximation of sin(x)")
plt.legend()
plt.grid(True)

plt.show()

import numpy as np
import math

def sin_taylor(x, terms):
    result = 0.0

    for k in range(terms):

        power = 2 * k + 1

        result += (
            (-1) ** k
            * x ** power
            / math.factorial(power)
        )

    return result


x_values = np.linspace(-2, 2, 500)

exact = np.sin(x_values)

for terms in [1, 2, 3, 4, 5, 6]:

    predicted = sin_taylor(
        x_values, terms
    )

    errors = np.abs(exact - predicted)

    print(
        f"Terms: {terms}, "
        f"Maximum error: {np.max(errors):.8f}, "
        f"RMSE: {np.sqrt(np.mean(errors ** 2)):.8f}"
    )