import open3d as o3d
import numpy as np

m_ident_matrix = np.asarray([[1.0, 0.0, 0.0, 0.0],
                             [0.0, 1.0, 0.0, 0.0],
                             [0.0, 0.0, 1.0, 0.0],
                             [0.0, 0.0, 0.0, 1.0]])


def calculate_rmse(source, target, transformation=m_ident_matrix):
    evaluation_result = o3d.pipelines.registration.evaluate_registration(
            source, target, 1.0, transformation)

    return evaluation_result.inlier_rmse
