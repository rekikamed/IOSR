from glob import glob
import os
import trimesh
import random
import numpy as np
from scipy.spatial import KDTree

if __name__ == "__main__":

    export_dir = "/home/ahmed/workspace/data/iosr/crops_dataset"
    os.makedirs(export_dir, exist_ok=True)

    scans_dir = "/home/ahmed/workspace/data/cleaning_dataset/after"
    centers_dir = "/home/ahmed/workspace/data/cleaning_dataset/centers"

    centers_files = glob(os.path.join(centers_dir, "*/*.txt"))

    # Global metadata file
    metadata_file = os.path.join(export_dir, "metadata.txt")

    # Open file in append mode so it gets updated after each line
    with open(metadata_file, "a") as f:
        for centers_path in centers_files:
            file_name = centers_path.split('/')[-1].split('.')[0]
            case_id = centers_path.split('/')[-2]
            scan_path = os.path.join(scans_dir, case_id, file_name + ".stl")

            if not os.path.exists(scan_path):
                print("scan file does not exist : ", scan_path)
                continue

            scan_mesh = trimesh.load_mesh(scan_path)
            centers = np.loadtxt(centers_path)

            for i, center in enumerate(centers):
                anomaly_radius = random.uniform(1, 6)

                # get crop region
                context_radius = anomaly_radius + 10
                tree = KDTree(center[None])
                distances, _ = tree.query(scan_mesh.triangles_center)
                gt_mesh = scan_mesh.submesh([distances < context_radius], only_watertight=False)[0]

                # remove anomaly region
                distances, _ = tree.query(gt_mesh.triangles_center)
                cropped_mesh = gt_mesh.submesh([~(distances < anomaly_radius)], only_watertight=False)[0]

                # metadata line
                meta_data = f"{i} {case_id} {file_name}.stl {center[0]} {center[1]} {center[2]} {context_radius} {anomaly_radius}\n"

                # export results
                gt_export_path = os.path.join(export_dir, f"gt__{i}__{file_name}.stl")
                crop_export_path = os.path.join(export_dir, f"crop__{i}__{file_name}.stl")

                gt_mesh.export(gt_export_path)
                cropped_mesh.export(crop_export_path)

                # write metadata (flush ensures file updated immediately)
                f.write(meta_data)
                f.flush()
