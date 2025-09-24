import open3d as o3d
import numpy as np
from glob import glob
import os

if __name__ == "__main__":

    dir_path = "/home/ahmed/workspace/data/cleaning_dataset/after"

    scan_list = glob(os.path.join(dir_path, "*/*.stl"))
    # Load STL mesh
    for scan_path in scan_list:
        export_path = scan_path.replace('after', 'centers').replace('.stl', '.txt')
        if os.path.exists(export_path):
            print("SKIP : ", scan_path)
            continue
        os.makedirs(os.path.dirname(export_path), exist_ok=True)

        mesh = o3d.io.read_triangle_mesh(scan_path)
        mesh.compute_vertex_normals()

        # Convert mesh to point cloud (sampled points on the surface)
        pcd = mesh.sample_points_uniformly(number_of_points=50000)

        print("Instructions:")
        print("  Shift + Left Click : pick points on the point cloud")
        print("  Q or ESC           : close window and see results")

        # Launch visualizer with editing
        vis = o3d.visualization.VisualizerWithEditing()
        vis.create_window()
        vis.add_geometry(pcd)
        vis.run()   # Pick points here
        vis.destroy_window()

        picked_indices = vis.get_picked_points()
        print("Picked point indices:", picked_indices)

        if picked_indices:
            points = np.asarray(pcd.points)
            coords = [points[i] for i in picked_indices]
            print("Picked point coordinates:", coords)
            np.savetxt(export_path, coords)
        else:
            print("No points were picked.")

