# Implement partial derivatives
import numpy as np
def f(x,y):
    return x**2 + 3*x*y + 2*y**2
#Analytical partial derivatives
def fx_analytical(x,y):
    return 2*x + 3*y
def fy_analytical(x, y):
    return 3*x + 4*y

# Numerical partial derivatives

def fx_numerical(func, x, y, h = 1e-5):
    return (func(x+h, y) - func(x-h, y)) / (2*h)
def fy_numerical(func, x, y, h= 1e-5):
    return (func(x, y+h) - func(x, y-h)) /(2*h)

x, y = 2.0, 1.0

print("Analytical fx:", fx_analytical(x, y))
print("Numerical fx:", fx_numerical(f, x, y))

print("Analytical fy:", fy_analytical(x, y))
print("Numerical fy:", fy_numerical(f, x, y))

# Second order derivatives
def second_x(func, x, y, h= 1e-4):
    return( 
        func(x+h, y) - 2* func(x, y) + func(x-h,y)
    ) / h**2
def second_y(func, x, y, h= 1e-4):
    return ( func(x, y+h) - 2*func(x,y)+ func(x, y-h)) / h**2
def mixed_xy(func, x, y, h = 1e-4):
    return( 
        func(x+h, y+h)
        - func(x+h, y-h)
        - func(x-h, y+h)
        + func(x-h, y-h)
    ) / (4*h**2)
print("f_xx:", second_x(f, 2, 1))
print("f_yy:", second_y(f, 2, 1))
print("f_xy:", mixed_xy(f, 2, 1))

# SymPy
import sympy as sp
x, y = sp.symbols('x y')
f = x **3*y + 2**x*y*2 + 4*y**3
fx = sp.diff(f, x)
fy = sp.diff(f, y)
fxx = sp.diff(fx, x)
fxy = sp.diff(fx, y)
fyx = sp.diff(fy, x)
fyy = sp.diff(fy, y)
print("fx =", fx)
print("fy =", fy)
print("fxx =", fxx)
print("fyy =", fyy)
print("fxy =", fxy)
print("fyx =", fyx)

print("Mixed derivatives equal:",
      sp.simplify(fxy - fyx) == 0)