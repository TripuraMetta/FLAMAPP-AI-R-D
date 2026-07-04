import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/xy_data.csv")

# Create figure
plt.figure(figsize=(10, 8))

# Scatter plot
plt.scatter(df["x"], df["y"], s=8, color="blue", label="CSV Points")

# Connect points in CSV order
plt.plot(df["x"], df["y"],
         color="red",
         linewidth=1,
         alpha=0.7,
         label="CSV Order")

plt.title("Dataset Order Verification")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.grid(True)

plt.show()