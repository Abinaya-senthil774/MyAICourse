# 🤖 Robot Coordinate Transformation Simulator (2D)

An interactive robotics simulator designed to understand and visualize **2D coordinate transformations, reference frames, homogeneous transformation matrices, and robot arm kinematics**.

The project combines Python-based mathematical computations with an interactive web interface, allowing users to explore robotics concepts through real-time simulations.

## Project Links

| Resource | Link |
|---|---|
| **GitHub Repository** | [Robot Transform Simulator](https://github.com/Abinaya-senthil774/robot-transform-simulator) |
| **Live Demo** | [Launch Robot Transform Simulator](https://abinaya-senthil774.github.io/robot-transform-simulator/) |

### Live Deployment

The project is deployed using **GitHub Pages** and can be accessed directly through the link below without installing any software.

**[Open Robot Transform Simulator](https://abinaya-senthil774.github.io/robot-transform-simulator/)**

## Features

- **Coordinate Frame Transformations:** Explore transformations between multiple coordinate frames.
- **Homogeneous Transformation Matrices:** Understand rotation, translation, matrix composition, and inverse transformations.
- **Mobile Robot and Sensor Simulation:** Transform sensor measurements into robot and world coordinates.
- **Robot Arm Kinematics:** Simulate planar robot arms with multiple links and adjustable joint angles.
- **Forward Kinematics:** Calculate the end-effector position using transformation matrices.
- **Jacobian Computation:** Explore the relationship between joint velocities and end-effector motion.
- **Mathematical Validation:** Run numerical tests to validate transformation properties and kinematic calculations.

## Technologies Used

- Python
- NumPy
- Matplotlib
- HTML5
- CSS3
- JavaScript
- Pyodide
- GitHub Pages

## Project Structure

```text
robot-transform-simulator/
│
├── index.html
├── style.css
├── app.js
├── robot_transforms.py
├── DOCUMENTATION.md
├── requirements.txt
├── .nojekyll
├── example_arm.png
├── example_frames.png
└── images/
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Abinaya-senthil774/robot-transform-simulator.git
```

### 2. Navigate to the project directory

```bash
cd robot-transform-simulator
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Python implementation

```bash
python robot_transforms.py
```

### 5. Launch the web application locally

```bash
python -m http.server 8000
```

Open the following URL in your browser:

```text
http://localhost:8000
```

**Note:** The browser-based simulator uses Pyodide to execute Python in the browser. The first load requires downloading its Python runtime and dependencies.

## Deployment

This project can be deployed using GitHub Pages.

1. Push the project files to your GitHub repository.
2. Navigate to **Settings → Pages**.
3. Under Build and Deployment, select **Deploy from a branch**.
4. Select the `main` branch and `/ (root)` folder.
5. Save the configuration.
6. Access the application through:

https://abinaya-senthil774.github.io/robot-transform-simulator/

## Objective

The primary objective of this project is to provide an interactive learning environment for robotics mathematics, helping users understand how coordinate transformations connect different reference frames and how these transformations are applied in mobile robotics and robotic manipulators.

---


[GitHub Repository](https://github.com/Abinaya-senthil774/robot-transform-simulator) | [Live Application](https://abinaya-senthil774.github.io/robot-transform-simulator/)