import numpy as np


def generate_curve(theta_deg, M, X, num_points=1500):
    """
    Generate parametric curve.
    """

    theta = np.deg2rad(theta_deg)

    epsilon = 1e-6

    t = np.linspace(
    6 + epsilon,
    60 - epsilon,
    num_points
)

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

    import matplotlib.pyplot as plt

    x, y = generate_curve(20, 0.01, 50)

    plt.figure(figsize=(8,6))
    plt.plot(x, y)
    plt.grid(True)
    plt.show()