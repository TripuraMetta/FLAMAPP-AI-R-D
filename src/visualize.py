import matplotlib.pyplot as plt


def plot_validation(observed_df,
                    x_pred,
                    y_pred,
                    save_path="outputs/validation_plot.png"):

    plt.figure(figsize=(10,8))

    plt.scatter(
        observed_df["x"],
        observed_df["y"],
        s=10,
        color="blue",
        alpha=0.6,
        label="Observed Data"
    )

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

    plt.grid(True)

    plt.legend()

    plt.savefig(save_path, dpi=300)

    plt.show()