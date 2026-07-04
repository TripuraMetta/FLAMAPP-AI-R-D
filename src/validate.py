import os
import json

import pandas as pd
import matplotlib.pyplot as plt

from src.parametric_curve import generate_curve


def validate_results():

    # -------------------------------
    # Load optimization results
    # -------------------------------

    with open("outputs/optimization_results.json", "r") as f:
        results = json.load(f)

    theta = results["theta"]
    M = results["M"]
    X = results["X"]

    # -------------------------------
    # Load observed dataset
    # -------------------------------

    df = pd.read_csv("data/xy_data.csv")

    # -------------------------------
    # Generate predicted curve
    # -------------------------------

    x_pred, y_pred = generate_curve(theta, M, X)

    # -------------------------------
    # Create Output Folder
    # -------------------------------

    os.makedirs("outputs", exist_ok=True)

    # -------------------------------
    # Plot
    # -------------------------------

    plt.figure(figsize=(10, 8))

    plt.scatter(
        df["x"],
        df["y"],
        s=10,
        color="royalblue",
        alpha=0.6,
        label="Observed Data"
    )

    plt.plot(
        x_pred,
        y_pred,
        color="crimson",
        linewidth=2,
        label="Predicted Curve"
    )

    plt.title("Observed vs Predicted Curve", fontsize=16)

    plt.xlabel("X Coordinate", fontsize=12)

    plt.ylabel("Y Coordinate", fontsize=12)

    plt.grid(True)

    plt.legend()

    plt.tight_layout()

    plt.savefig(
        "outputs/validation_plot.png",
        dpi=300
    )

    plt.show()

    print("\nValidation plot saved successfully.")
    print("outputs/validation_plot.png")


if __name__ == "__main__":
    validate_results()