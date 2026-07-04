import numpy as np
from scipy.spatial import cKDTree


class CurveMatcher:
    def __init__(self, observed_points):
        self.tree = cKDTree(observed_points)

    def l1_distance(self, predicted_points):
        distances, _ = self.tree.query(predicted_points)
        return np.sum(distances)