from src.optimizer import optimize_parameters, save_results
from src.loader import load_dataset
from src.parametric_curve import generate_curve
from src.visualize import plot_validation
from src.metrics import print_metrics


def main():

    print("=" * 70)
    print("FlamApp AI - Research & Development Assignment")
    print("=" * 70)

    print("\n[1/5] Running parameter optimization...")

    result = optimize_parameters()

    theta, M, X = save_results(result)

    print("\nOptimization Completed Successfully!")

    print(f"\nTheta : {theta:.8f}°")
    print(f"M     : {M:.8f}")
    print(f"X     : {X:.8f}")

    print("\n[2/5] Loading dataset...")

    df = load_dataset()

    print("[3/5] Generating optimized curve...")

    x_pred, y_pred = generate_curve(theta, M, X)

    print("[4/5] Creating validation plot...")

    plot_validation(df, x_pred, y_pred)

    print("[5/5] Computing evaluation metrics...")

    print_metrics(result.fun, len(df))

    print("\n" + "=" * 70)
    print("Project executed successfully.")
    print("Results saved inside the outputs/ directory.")
    print("=" * 70)


if __name__ == "__main__":
    main()