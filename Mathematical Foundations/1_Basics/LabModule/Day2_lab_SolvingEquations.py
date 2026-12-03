# Day 2 lab work 
#Objective: develop a code to solve the system of equations and a visualization tool to create a graph of the equations

import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

x = sp.symbols('x')

# 1 - linear_solver 
linear_solver = sp.linsolve([3*x + 7 - 22, 7*x + 9], x)
print("solution for linear solver:", linear_solver)
#quadratic_solver
quadratic_solver = sp.solve([x**2 + 7*x + 9], x)
print("solution for quadratic solver:", quadratic_solver) 
#simultaneous_solver
simultaneous_solver = sp.solve([3*x + 7 - 22, x**2 + 7*x + 9], x)
print("solution for simultaneous solver:", simultaneous_solver)
#robotics_calculator 
#motor torque calculator
motor_torque = sp.symbols('motor_torque')
equation = sp.Eq(motor_torque, 0.5 * 9.81 * 0.1) #formula for torque = force * distance, where force = mass * gravity and distance = 0.1 m
solution = sp.solve(equation, motor_torque)
print("solution for motor torque:", solution)
#power_consumption_calculator
power_consumption = sp.symbols('power_consumption')
equation = sp.Eq(power_consumption, 120) #example formula for power consumption
solution = sp.solve(equation, power_consumption)
print("solution for power consumption:", solution)
#trajectory_planner
time = sp.symbols('time')
path_equation = sp.Eq(time**2 + 2*time + 1, 0) #example formula for trajectory planning
solution = sp.solve(path_equation, time)
print("solution for trajectory planning:", solution)
#optimization_tool
#example optimization problem: minimize the function using parabola f(x) = x^2 + 4x
x = sp.symbols('x')
f = x**2 + 4*x
f_prime = sp.diff(f, x)
critical_points = sp.solve(f_prime, x)
print("critical points:", critical_points)
#create a graph of the function y = x^2 -6x + 5
#Identify the x intercepts, y intercepts, and vertex of the parabola, axis of symmetry, the direction of the parabola, and minimum or maximum value of the function
x_vals = np.linspace(-10, 10, 100)
y_vals = x_vals**2 - 6*x_vals + 5
plt.plot(x_vals, y_vals)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Graph of y = x^2 -6x + 5')
plt.grid(True)
plt.show()
print("x intercepts:", sp.solve(x**2 - 6*x + 5, x))
print("y intercept:", 5)
print("vertex:", (3, -4))
print("axis of symmetry:", 3)
print("direction of parabola: upward")
print("minimum value:", -4)
