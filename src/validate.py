import pandas as pd
import matplotlib.pyplot as plt

from src.parametric_curve import generate_curve

# Estimated parameters
theta = 29.99947488
M = 0.02999985
X = 54.99913659

# Load observed data
df = pd.read_csv("data/xy_data.csv")

# Generate predicted curve
x_pred, y_pred = generate_curve(theta, M, X)

plt.figure(figsize=(10, 8))

# Observed points
plt.scatter(
    df["x"],
    df["y"],
    s=10,
    color="blue",
    alpha=0.6,
    label="Observed Data"
)

# Predicted curve
plt.plot(
    x_pred,
    y_pred,
    color="red",
    linewidth=2,
    label="Predicted Curve"
)

plt.title("Observed vs Predicted Curve")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.grid(True)

plt.show()