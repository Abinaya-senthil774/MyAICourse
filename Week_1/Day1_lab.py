# Day 1 lab work 
# Objective - differentiate and define variables and constants, utilize equations to identify the numerical outcome

# 1. Distance calculation
velocity = 3.0
time = 12.0

distance = velocity * time

print("\nDistance Calculation")
print("Velocity:", velocity, "m/s")
print("Time:", time, "seconds")
print("Distance:", distance, "metres")


# 2. Motor power
torque = 8.0
angular_velocity = 15.0

power = torque * angular_velocity

print("\nMotor Power")
print("Torque:", torque, "Nm")
print("Angular Velocity:", angular_velocity, "rad/s")
print("Power:", power, "Watts")


# 3. Kinetic energy
mass = 20.0
speed = 3.0

kinetic_energy = 0.5 * mass * speed**2

print("\nKinetic Energy")
print("Mass:", mass, "kg")
print("Velocity:", speed, "m/s")
print("Energy:", kinetic_energy, "J")


# 4. Compare energy at two speeds
speed_1 = 2.0
speed_2 = 4.0

energy_1 = 0.5 * mass * speed_1**2
energy_2 = 0.5 * mass * speed_2**2

print("\nEnergy Comparison")
print("Energy at 2 m/s:", energy_1, "J")
print("Energy at 4 m/s:", energy_2, "J")