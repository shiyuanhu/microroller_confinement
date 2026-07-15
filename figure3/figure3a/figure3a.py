import numpy as np
import pyvista as pv

plot = pv.Plotter(off_screen=True)

points = np.load("points_meshp.npy")
faces = np.load("faces_meshp.npy")

meshp = pv.PolyData()
meshp.points = np.array(points)
meshp.faces = np.array(faces, dtype=np.int32)

plot.add_mesh(
    meshp,
    color="whitesmoke",
    opacity=1,
    lighting=True,
    ambient=0.18,
    smooth_shading=True,
    specular=0.5,
    show_edges=True,
    edge_color='black',
    line_width=4,
)

points = np.load("points_meshb.npy")
faces = np.load("faces_meshb.npy")

meshb = pv.PolyData()
meshb.points = np.array(points)
meshb.faces = np.array(faces, dtype=np.int32)

plot.add_mesh(
    meshb,
    color="darkorange",
    opacity=0.5,
    lighting=False,
    show_edges=True,
    edge_color='black',
    line_width=8,
)

plot.camera_position = [
    (6.234037833516567, 6.227143595870518,2),
    (0.0, 0.0, 1.25),
    (-0.2006326051482966, -0.19523007684130017, 0.9600165492573282)
]

plot.screenshot("figure3a.png", scale=4, transparent_background=False)