import open3d as o3d

# Default values for outlier removal
m_nb_neighbors = 200
m_std_ratio = 2.


def remove_outlier(pcd):
    cl, ind = pcd.remove_statistical_outlier(nb_neighbors=m_nb_neighbors, std_ratio=m_std_ratio)
    return pcd.select_by_index(ind)


def get_intersecting_point_clouds(pcd_1, pcd_2):
    pcd_1_bb = pcd_1.get_oriented_bounding_box()
    pcd_2_bb = pcd_2.get_oriented_bounding_box()

    pcd_1_cropped = pcd_1.crop(pcd_2_bb)
    pcd_2_cropped = pcd_2.crop(pcd_1_bb)

    return pcd_1_cropped, pcd_2_cropped


def down_sampling(pcd, voxel_size):
    return pcd.voxel_down_sample(voxel_size)


def estimate_normals(pcd, voxel_size):
    radius_normal = voxel_size * 2  # TODO: For some reason the factor of 2 was added in the the docs
    pcd.estimate_normals(o3d.geometry.KDTreeSearchParamHybrid(radius=radius_normal, max_nn=30))
