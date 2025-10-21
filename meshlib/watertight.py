import meshlib.mrmeshpy as mrmeshpy

# Load mesh
mesh = mrmeshpy.loadMesh(r"C:\workspace\ons\TeethData\NEW_CROPS\2024-03-21_10-43_SCAN_2024-03-21_10-23_SCAN_impression_ds111520_occlusion_2__0__gt.stl")
# Setup parameters
params = mrmeshpy.OffsetParameters()
params.voxelSize = mesh.computeBoundingBox().diagonal() * 1e-3  # offset grid precision (algorithm is voxel based)
if mrmeshpy.findRightBoundary(mesh.topology).empty():
    params.signDetectionMode = mrmeshpy.SignDetectionMode.HoleWindingRule  # use if you have holes in mesh

# Make offset mesh
offset = mesh.computeBoundingBox().diagonal() * 0.003
result_mesh = mrmeshpy.offsetMesh(mesh, offset, params)

# Save result
mrmeshpy.saveMesh(result_mesh, "out\crop_0.003_1e-3.stl")