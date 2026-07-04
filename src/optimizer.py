import os
import json

from scipy.optimize import differential_evolution

from src.objective import objective


def optimize_parameters():
    """
    Estimate theta, M and X using Differential Evolution.
    """

    bounds = [
        (0, 50),         # Theta (degrees)
        (-0.05, 0.05),   # M
        (0, 100)         # X
    ]

    result = differential_evolution(
        objective,
        bounds=bounds,
        strategy="best1bin",
        maxiter=300,
        popsize=20,
        tol=1e-6,
        mutation=(0.5, 1),
        recombination=0.7,
        seed=42,
        polish=True,
        disp=True,
        workers=1
    )

    return result


def save_results(result):
    """
    Save optimization results to JSON and TXT files.
    """

    theta, M, X = result.x

    os.makedirs("outputs", exist_ok=True)

    results = {
        "theta": float(theta),
        "M": float(M),
        "X": float(X),
        "objective_error": float(result.fun),
        "iterations": int(result.nit),
        "function_evaluations": int(result.nfev)
    }

    # Save JSON
    with open("outputs/optimization_results.json", "w") as f:
        json.dump(results, f, indent=4)

    # Save TXT
    with open("outputs/optimization_results.txt", "w") as f:
        f.write("FlamApp AI R&D Assignment\n")
        f.write("=" * 50 + "\n\n")

        f.write(f"Theta : {theta:.8f} degrees\n")
        f.write(f"M     : {M:.8f}\n")
        f.write(f"X     : {X:.8f}\n\n")

        f.write(f"Objective Error      : {result.fun:.8f}\n")
        f.write(f"Iterations           : {result.nit}\n")
        f.write(f"Function Evaluations : {result.nfev}\n")

    return theta, M, X


if __name__ == "__main__":

    print("=" * 60)
    print("FlamApp AI R&D Assignment")
    print("Parameter Estimation using Differential Evolution")
    print("=" * 60)

    result = optimize_parameters()

    theta, M, X = save_results(result)

    print("\nOptimization Completed Successfully")
    print("-" * 60)

    print(f"Theta : {theta:.8f} degrees")
    print(f"M     : {M:.8f}")
    print(f"X     : {X:.8f}")

    print("\nFinal Objective Error")
    print(f"{result.fun:.8f}")

    print("\nOptimizer Status")
    print(result.message)

    print("\nNumber of Iterations :", result.nit)
    print("Function Evaluations :", result.nfev)

    print("\nOptimization results saved successfully.")

    print("JSON : outputs/optimization_results.json")
    print("TXT  : outputs/optimization_results.txt")

    print("=" * 60)