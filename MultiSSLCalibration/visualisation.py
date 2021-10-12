import open3d as o3d

# Default values for drawing call
m_zoom = 0.02
m_front = [-0.88207343240636815, 0.23772630073755963, 0.40673414631732574]
m_lookat = [11.940487878864165, -0.58109376005067859, -1.6723159874529427]
m_up = [0.43057972625745072, 0.056464467922324971, 0.90078458201631517]


def draw(pcd_list, zoom=m_zoom, front=m_front, lookat=m_lookat, up=m_up):
    o3d.visualization.draw_geometries(pcd_list,
                                      zoom=zoom,
                                      front=front,
                                      lookat=lookat,
                                      up=up)
