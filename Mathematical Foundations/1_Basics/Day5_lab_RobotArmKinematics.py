#Day 5- robotic arm design and kinematics
import numpy as np
import matplotlib.pyplot as plt
#link length 
L1 = 5.0
L2 = 3.0
theta1 = np.radians(30)
theta2 = np.radians(45)
x = L1 * np.cos(theta1) + L2 * np.cos(theta1 + theta2)
y = L1 * np.sin(theta1) + L2 * np.sin(theta1 + theta2)
print("End effector position: (", x, ",", y, ")")
plt.plot([0, L1 * np.cos(theta1), x], [0, L1 * np.sin(theta1), y], marker='o')
plt.xlim(-10, 10)
plt.ylim(-10, 10)
plt.title("2D Robotic Arm Kinematics")
plt.xlabel("X Position")
plt.ylabel("Y Position")
plt.grid()
plt.show()

#animating the robotic arm movement
import matplotlib.animation as animation
for theta1 in np.linspace(0, np.pi/2, 100):
    for theta2 in np.linspace(0, np.pi/2, 100):
        x = L1 * np.cos(theta1) + L2 * np.cos(theta1 + theta2)
        y = L1 * np.sin(theta1) + L2 * np.sin(theta1 + theta2)
        plt.clf()
        plt.plot([0, L1 * np.cos(theta1), x], [0, L1 * np.sin(theta1), y], marker='o')
        plt.xlim(-10, 10)
        plt.ylim(-10, 10)
        plt.title("2D Robotic Arm Kinematics Animation")
        plt.xlabel("X Position")
        plt.ylabel("Y Position")
        plt.grid()
        plt.pause(0.01)
        plt.show()
        