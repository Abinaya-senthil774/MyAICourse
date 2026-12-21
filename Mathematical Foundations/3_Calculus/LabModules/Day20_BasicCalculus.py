import numpy as np
def f(x):
    return x**2
def forward_difference(f, x, h):
    return (f(x+h) - f(x)) /h
def backward_difference(f, x, h):
    return (f(x) - f(x - h)) / h

def central_difference(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)
x = 3.0
h = 0.001

exact = 2 * x

forward = forward_difference(f, x, h)
backward = backward_difference(f, x, h)
central = central_difference(f, x, h)

print("Exact derivative:", exact)
print("Forward difference:", forward)
print("Backward difference:", backward)
print("Central difference:", central)

print("Forward error:", abs(forward - exact))
print("Backward error:", abs(backward - exact))
print("Central error:", abs(central - exact))

#calculus toolkit
#1) write a function to evaluate limits numerically from both sides 
def evaluate_limit(f,x,h):
    left_limit = (f(x) - f(x-h)) / h
    right_limit = (f(x+h) - f(x)) / h
    return left_limit, right_limit
#display left and right approximations
left, right = evaluate_limit(f,x,h)
print("left limit:", left)
print("right limit:", right)

#2) write a continuity checker for piecewise functions
def is_continuous(f,x,h):
    left_limit, right_limit = evaluate_limit(f,x,h)
    return np.isclose(left_limit, right_limit) and np.isclose(f(x), left_limit)
#compare function value and one sided limits
print("Is the function continuous at x = ", x,"?")
print(is_continuous(f,x,h))

# 3) Implement first principles differentiation
def first_principles_derivative(f,x,h):
    return (f(x+h) - f(x)) / h
#Use the difference quotient and decreasing h
first_principles = first_principles_derivative(f,x,h)
print("First principles derivative:", first_principles)

# 4) calculate velocity from sampled robot positions
def calculate_velocity(time, position):
    velocity = np.diff(position) / np.diff(time)
    return velocity
time = np.array([1,2,3,4, 5])
position = np.array([2,5,7,9,19])
velocity = calculate_velocity(time, position)

print("velocity at each time interval: ", velocity)

# 5) calculate acceleration from velocity samples
def calculate_acceleration(time, velocity):
    acceleration = np.diff(velocity)/ np.diff(time)
    return acceleration
time = np.array([0,1,2,3,4])
velocity = np.array([0,2,4,6,8])
acceleration = calculate_acceleration(time, velocity)
print("Acceleration at each time interval:", acceleration)

# compare numerical and analytical derivatives
import numpy as np

def f(x):
    return x**2

def numerical_derivative(x, h=0.001):
    return (f(x + h) - f(x - h)) / (2 * h)

def analytical_derivative(x):
    return 2 * x

def compare_derivatives(x):
    print("x\tNumerical\tAnalytical\tError")

    for value in x:
        numerical = numerical_derivative(value)
        analytical = analytical_derivative(value)
        error = abs(numerical - analytical)

        print(f"{value}\t{numerical:.4f}\t\t"
              f"{analytical:.4f}\t\t{error:.6f}")

x = [1, 2, 3, 4, 5]

compare_derivatives(x)

# Plot a function and its tangent line 
import matplotlib.pyplot
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return x**2

def calculate_slope(x):
    h = 0.001
    return (f(x + h) - f(x - h)) / (2 * h)
def plot_tangent(x0):
    y0 = f(x0)
    slope = calculate_slope(x0)
    x = np.linspace(0, 4, 100)
    tangent = y0 + slope * (x - x0)
    plt.plot(x, f(x), label = "f(x) = x^2")
    plt.plot(x, tangent, '--', label = "Tangent Line")
    plt.scatter(x0, y0, color = 'red')

    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.title("Function and Tangent Line")
    plt.legend()
    plt.grid()
    plt.show()
    print("Selected point", x0)
    print("Tangent Slope", slope)
plot_tangent(2)