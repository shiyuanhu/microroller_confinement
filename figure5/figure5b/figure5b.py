import numpy as np
import matplotlib
matplotlib.use('TKAgg')
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from matplotlib.patches import Circle
from mpl_toolkits.axes_grid1 import make_axes_locatable

La = Lb = Lc = 5

tau = 1/25.12

oa = La/tau

a = La/La
b = Lb/La
c = Lc/La
xc = 0
yc = 0
zc = 1.12072

R = 1.8
L = 40

x_abs = x_max = 10 * La
x_min = -x_abs
z_max = 2*R * La
z_min = 0
step = La / 40
X_pos = np.arange(0, x_abs + step / 2, step)
X = np.concatenate((np.flip(-X_pos[1:]), X_pos))
Z = np.arange(z_min, z_max + step / 2, step)

VX = np.loadtxt(f"streamplot_y_VX_0,False,tube,1.8,40.txt")/oa
VZ = np.loadtxt(f"streamplot_y_VZ_0,False,tube,1.8,40.txt")/oa
V = np.loadtxt(f"streamplot_y_V_0,False,tube,1.8,40.txt")/oa

size = 20

plt.rcParams['text.usetex'] = True

fig, ax = plt.subplots(figsize=(4.5, 4), dpi=600)

max = min = V[0, 0]
for i in range(len(X)):
    for j in range(len(Z)):
        if V[j, i] < min:
            min = V[j, i]
        if max < V[j, i]:
            max = V[j, i]

c = ax.pcolormesh(X, Z, V, cmap='jet', norm=LogNorm(1, 1e-3))
c_prime = make_axes_locatable(ax)
cax = c_prime.append_axes("right", size="4%", pad=0)
cbar = plt.colorbar(c, cax=cax)
cbar.set_ticks([1, 1e-3])
cbar.set_ticklabels([r"$0$", r"$-3$"], fontsize=size)
cbar.ax.minorticks_off()

lw = 0.72 * np.log(1 + V * oa) / np.log(max * oa)
for i in range(len(X)):
    for j in range(len(Z)):
        if lw[j, i] <= 0.12:
            lw[j, i] = 0.12

ax.streamplot(X, Z, VX, VZ, color='dimgray', broken_streamlines=False,
                  density=[0.32, 0.34], linewidth=0.6, arrowstyle='->',
                  arrowsize=1.2, minlength=2.4)

circle = Circle((xc * La, zc * La), a * La, facecolor='lightgray',
                edgecolor='black', linewidth=0.8)
ax.add_patch(circle)

for arrow_inf in [[-10, 1.62, -13], [-14, 5.55, -30], [-18, 10.3, -40], [10, 1.93, 15], [14, 5.58, 30], [18, 10.3, 40]]:

    arrow_begin_x = arrow_inf[0]
    arrow_begin_y = arrow_inf[1]

    theta = (arrow_inf[2]/360)*2*np.pi

    arrow_end_x = arrow_begin_x+0.08*np.cos(theta)
    arrow_end_y = arrow_begin_y+0.08*np.sin(theta)

    ax.annotate('',xy = (arrow_begin_x, arrow_begin_y),
    xytext = (arrow_end_x, arrow_end_y),
                arrowprops=dict(arrowstyle='<-', color='dimgray', lw=0.5,
                                mutation_scale=12)
                )

ax.set_xlabel(r'$x/2a$', fontsize=size)
ax.set_ylabel(r'$z/2a$', fontsize=size)

ax.xaxis.labelpad = 1

ax.yaxis.labelpad = 4


ax.set_xlim(-20, 20)
ax.xaxis.set_ticks([-20, 0, 20])
ax.xaxis.set_ticklabels([r"$-2$", r"$0$", r"$2$"])

ax.set_ylim(0, 3.6 * 5)
ax.yaxis.set_ticks([0, 10])
ax.yaxis.set_ticklabels([r"$0$", r"$1$"])

ax.tick_params(axis='both', direction='in', width=0.8, labelsize=size)

ax.set_aspect('equal')
plt.subplots_adjust(bottom=0.2, left=0.2)
plt.tight_layout()

file_name = f"figure5b.png"

plt.savefig(file_name, dpi=600, transparent=True)