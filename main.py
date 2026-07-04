from src.optimizer import optimize_parameters

from src.parametric_curve import generate_curve

from src.loader import load_dataset

from src.visualize import plot_validation

from src.metrics import print_metrics


def main():

    print("=" * 60)
    print("FlamApp AI R&D Assignment")
    print("=" * 60)

    result = optimize_parameters()

    theta, M, X = result.x

    print("\nEstimated Parameters")
    print("-" * 40)

    print(f"Theta : {theta:.8f}")

    print(f"M     : {M:.8f}")

    print(f"X     : {X:.8f}")

    df = load_dataset()

    x_pred, y_pred = generate_curve(theta, M, X)

    plot_validation(df, x_pred, y_pred)

    print_metrics(result.fun, len(df))


if __name__ == "__main__":
    main()