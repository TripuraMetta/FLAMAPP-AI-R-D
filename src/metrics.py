import numpy as np


def average_error(total_error, num_points):
    """
    Average point-wise error.
    """

    return total_error / num_points


def print_metrics(total_error, num_points):

    avg = average_error(total_error, num_points)

    print("\nEvaluation Metrics")
    print("-" * 40)

    print(f"Total L1 Error       : {total_error:.6f}")
    print(f"Average Point Error  : {avg:.6f}")