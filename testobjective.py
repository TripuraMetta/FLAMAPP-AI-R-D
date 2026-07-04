from src.objective import objective

params = [20, 0.01, 50]

error = objective(params)

print(f"Objective Error: {error:.4f}")