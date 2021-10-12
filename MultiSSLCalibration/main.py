import open3d as o3d
import calibration as calib
import error_calculation as errc
import preprocessing as pp
import visualisation as vis

if __name__ == "__main__":
    source = o3d.io.read_point_cloud("../data_xyz/cepton-0.xyz")

    target_1 = o3d.io.read_point_cloud("../data_xyz/livoxMiddle-0.xyz")
    target_2 = o3d.io.read_point_cloud("../data_xyz/livoxLeft-0.xyz")
    target_3 = o3d.io.read_point_cloud("../data_xyz/livoxRight-2.xyz")
    target = target_1 + target_2 + target_3

    source.paint_uniform_color([1.0, 0.0, 0.0])
    target.paint_uniform_color([0.0, 1.0, 0.0])

    source = pp.remove_outlier(source)
    target = pp.remove_outlier(target)

    source, target = pp.get_intersecting_point_clouds(source, target)

    error_before = errc.calculate_rmse(source, target)

    extr_param = calib.calibrate(source, target, 0.5)

    error_after = errc.calculate_rmse(source, target, extr_param)

    print("RMSE - Before: " + str(error_before) +  " - After: " + str(error_after))

    vis.draw([source, target])
    source.transform(extr_param)
    vis.draw([source, target])
