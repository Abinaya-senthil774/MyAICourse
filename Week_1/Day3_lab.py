#Day 3 lab - functions
#function calculator

import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

def calculator():
    #accept input from the user
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    #evaluate a linear function
    x = sp.Symbol('x')
    linear_function = num1 * x + num2
    solution = sp.solve(linear_function, x)
    print(f"The linear function is: {linear_function}")
    print(f"The solution is: {solution}")

    #evaluate a quadratic function
    a = float(input("Enter coefficient a for quadratic function: "))
    b = float(input("Enter coefficient b for quadratic function: "))
    c = float(input("Enter coefficient c for quadratic function: "))
    quadratic_function = a * x**2 + b * x + c
    solution_quadratic = sp.solve(quadratic_function, x)
    print(f"The quadratic function is: {quadratic_function}")
    print(f"The solutions are: {solution_quadratic}")

    #evaluate a cubic function
    a_cubic = float(input("Enter coefficient a for cubic function: "))
    b_cubic = float(input("Enter coefficient b for cubic function: "))
    c_cubic = float(input("Enter coefficient c for cubic function: "))
    d_cubic = float(input("Enter coefficient d for cubic function: "))
    cubic_function = a_cubic * x**3 + b_cubic * x**2 + c_cubic * x + d_cubic
    solution_cubic = sp.solve(cubic_function, x)
    print(f"The cubic function is: {cubic_function}")
    print(f"The solutions are: {solution_cubic}")

    #evaluate an exponential function
    base = float(input("Enter the base for exponential function: "))
    exponent = float(input("Enter the exponent for exponential function: "))
    exponential_function = base ** exponent
    solution_exponential = sp.solve(sp.Eq(exponential_function, 0), x)
    print(f"The exponential function is: {exponential_function}")
    print(f"The solution is: {solution_exponential}")

    #evaluate a logarithmic function
    base_log = float(input("Enter the base for logarithmic function: "))
    argument = float(input("Enter the argument for logarithmic function: "))
    logarithmic_function = sp.log(argument, base_log)
    solution_logarithmic = sp.solve(sp.Eq(logarithmic_function, 0), x)
    print(f"The logarithmic function is: {logarithmic_function}")
    print(f"The solution is: {solution_logarithmic}")

    #evaluate a trigonometric function
    trig_function = input("Enter a trigonometric function (sin, cos, tan): ")
    angle = float(input("Enter the angle in degrees for trigonometric function: "))
    if trig_function == "sin":
        trig_function = sp.sin(sp.rad(angle))
    elif trig_function == "cos":
        trig_function = sp.cos(sp.rad(angle))
    elif trig_function == "tan":
        trig_function = sp.tan(sp.rad(angle))
    print(f"The trigonometric function is: {trig_function}")
    solution_trig = sp.solve(sp.Eq(trig_function, 0), x)
    print(f"The solution is: {solution_trig}")

    display_graph = input("Do you want to display the graph of the functions? (yes/no): ")
    if display_graph.lower() == "yes":
  

        # Plot linear function
        x_vals = np.linspace(-10, 10, 400)
        linear_vals = num1 * x_vals + num2
        plt.figure(figsize=(10, 6))
        plt.subplot(2, 3, 1)
        plt.plot(x_vals, linear_vals, label=f'Linear: {num1}x + {num2}')
        plt.title('Linear Function')
        plt.axhline(0, color='black', lw=0.5)
        plt.axvline(0, color='black', lw=0.5)
        plt.grid()
        plt.legend()

        # Plot quadratic function
        quadratic_vals = a * x_vals**2 + b * x_vals + c
        plt.subplot(2, 3, 2)
        plt.plot(x_vals, quadratic_vals, label=f'Quadratic: {a}x^2 + {b}x + {c}')
        plt.title('Quadratic Function')
        plt.axhline(0, color='black', lw=0.5)
        plt.axvline(0, color='black', lw=0.5)
        plt.grid()
        plt.legend()

        # Plot cubic function
        cubic_vals = a_cubic * x_vals**3 + b_cubic * x_vals**2 + c_cubic * x_vals + d_cubic
        plt.subplot(2, 3, 3)
        plt.plot(x_vals, cubic_vals, label=f'Cubic: {a_cubic}x^3 + {b_cubic}x^2 + {c_cubic}x + {d_cubic}')
        plt.title('Cubic Function')
        plt.axhline(0, color='black', lw=0.5)
        plt.axvline(0, color='black', lw=0.5)
        plt.grid()
        plt.legend()

        # Plot exponential function
        exponential_vals = base ** exponent * np.ones_like(x_vals)  # constant line for visualization
        plt.subplot(2, 3, 4)
        plt.plot(x_vals, exponential_vals, label=f'Exponential: {base}^{exponent}')
        plt.title('Exponential Function')
        plt.axhline(0, color='black', lw=0.5)
        plt.axvline(0, color='black', lw=0.5)
        plt.grid()
        plt.legend()

        # Plot logarithmic function
        x_log = np.linspace(0.1, 10, 400)
        logarithmic_vals = np.log(x_log) / np.log(base_log)  # constant line for visualization
        plt.subplot(2, 3, 5)
        plt.plot(x_vals, logarithmic_vals, label=f'Logarithmic: log_{base_log}({x_vals})')
        plt.title('Logarithmic Function')
        plt.axhline(0, color='black', lw=0.5)
        plt.axvline(0, color='black', lw=0.5)
        plt.grid()
        plt.legend()

        # Plot trigonometric function
        trig_vals = np.sin(np.radians(x_vals))  # constant line for visualization
        plt.subplot(2, 3, 6)
        plt.plot(x_vals, trig_vals, label=f'Trigonometric: {trig_function}')
        plt.title('Trigonometric Function')
        plt.axhline(0, color='black', lw=0.5)
        plt.axvline(0, color='black', lw=0.5)
        plt.grid()
        plt.legend()

        plt.tight_layout()
        plt.show()
    else:
        print("Graph display skipped.")
#calculator()

#Robotic_motion_model
def robotic_motion_model():
    t = np.linspace(0, 10, 100)  # time from 0 to 10 seconds
    s = 2*t**2 + 3*t + 5  # example motion equation: s = 2t^2 + 3t + 5
    plt.figure(figsize=(8, 5))
    plt.plot(t, s, label='position s(t) = 2t^2 + 3t + 5')
    plt.title('Robot position over time')
    plt.xlabel('Time (s)')
    plt.ylabel('Position (m)')
    plt.legend()
    plt.grid()
    plt.show()

    plt.figure(figsize=(8, 5))
    v = np.gradient(s, t)  # velocity as the gradient of position
    plt.plot(t, v, label='velocity v(t) = ds/dt')
    plt.title('Robot velocity over time')
    plt.xlabel('Time (s)')
    plt.ylabel('Velocity (m/s)')
    plt.legend()
    plt.grid()
    plt.show()

    time = float(input("Enter a specific time to calculate position and velocity: "))
    position_at_time = 2*time**2 + 3*time + 5
    velocity_at_time = 4*time + 3  # derivative of position function
    print(f"At time {time} seconds:")
    print(f"Position: {position_at_time} meters")
    print(f"Velocity: {velocity_at_time} m/s")
robotic_motion_model()
