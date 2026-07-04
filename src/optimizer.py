from scipy.optimize import differential_evolution

from src.objective import objective


def optimize_parameters():
    """
    Estimate theta, M and X using Differential Evolution.
    """

    # Parameter bounds from assignment
    bounds = [
        (0, 50),        # Theta (degrees)
        (-0.05, 0.05),  # M
        (0, 100)        # X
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


if __name__ == "__main__":

    print("=" * 60)
    print("FlamApp AI R&D Assignment")
    print("Parameter Estimation using Differential Evolution")
    print("=" * 60)

    result = optimize_parameters()

    theta, M, X = result.x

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

    print("=" * 60)