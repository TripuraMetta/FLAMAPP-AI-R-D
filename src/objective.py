import numpy as np
import pandas as pd

from src.parametric_curve import generate_curve
from src.matcher import CurveMatcher

# Load data once
df = pd.read_csv("data/xy_data.csv")
observed = df[["x", "y"]].values

matcher = CurveMatcher(observed)


def objective(params):
    theta, M, X = params

    x, y = generate_curve(theta, M, X)

    predicted = np.column_stack((x, y))

    return matcher.l1_distance(predicted)