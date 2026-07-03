import numpy as np
import matplotlib.pyplot as plt

def generate_curve(theta_deg, M, X, num_points=1500):
    """
    Generate curve using the assignment equation.
    """

    theta = np.deg2rad(theta_deg)

    t = np.linspace(6, 60, num_points)

    x = (
        t * np.cos(theta)
        - np.exp(M * np.abs(t))
        * np.sin(0.3 * t)
        * np.sin(theta)
        + X
    )

    y = (
        42
        + t * np.sin(theta)
        + np.exp(M * np.abs(t))
        * np.sin(0.3 * t)
        * np.cos(theta)
    )

    return x, y


if __name__ == "__main__":

    x, y = generate_curve(
        theta_deg=20,
        M=0.01,
        X=50
    )

    plt.figure(figsize=(8,6))
    plt.plot(x, y)
    plt.title("Generated Parametric Curve")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.show()