import numpy as np
import matplotlib
matplotlib.use('TKAgg')
import matplotlib.pyplot as plt

R_l = [1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2, 3, 4, 5, 6, 7, 8, 9, 10]

vx = []
vx0 = np.loadtxt("vec_1.12072,1200,0.4,10.0,40.txt")[-3]

for R in np.arange(1.2, 1.31, 0.1):
    file_name = f"vec_1.12072,6000,0.2,{np.round(R, 2)},40.txt"
    vx_add = np.loadtxt(file_name)[-3]
    vx.append(vx_add)

for R in np.linspace(1.4, 1.9, 6):
    file_name = f"vec_1.12072,4800,0.2,{np.round(R, 2)},40.txt"
    vx_add = np.loadtxt(file_name)[-3]
    vx.append(vx_add)

for R in np.arange(2, 11, 1):
    file_name = f"vec_1.12072,1200,0.4,{R}.0,40.txt"
    vx_add = np.loadtxt(file_name)[-3]
    vx.append(vx_add)

vx = vx/vx0

def fit(R):
    beta1 = 4.7525
    beta2 = 0.6944
    beta3 = 0.0981
    v = beta3*(1-beta1/R)/(1 + beta2/(R-1))
    return v/vx0
size = 15.5
plt.rcParams['text.usetex'] = True

fig, ax = plt.subplots(figsize=(4.2,4), dpi=300)

plt.plot(R_l, vx, 'o', markerfacecolor='none', markeredgecolor='#FF0000', markersize=6, linestyle='none', label=r'$\mathrm{numerical}\ \mathrm{results}$')
R = []
fit_l = []
for r in np.arange(1, 10.0001, 0.0001):
    fit_result = fit(r)
    if r < 1.5 and fit_result >= 0:
        pass
    else:
        fit_l.append(fit_result)
        R.append(r)
plt.plot(R, fit_l, c = "blue", linestyle='-', linewidth = 1.2, label=r'$\mathrm{scaling}\ \mathrm{analysis}\ (4.19)$')

gray_line_x = 1.12072
arrow_length = 1.4
arrow_y = -3.1

xy = (gray_line_x, arrow_y)
xytext = (gray_line_x + arrow_length, arrow_y+0.24)
ax.annotate(r'$R = a + h$', xy=xy, xytext= (gray_line_x + arrow_length, arrow_y+0.24),
            arrowprops=dict(arrowstyle='<-', color='black', lw=0.6),
            fontsize=size,
            ha='left',
            va='bottom',
            )

plt.xlabel(r'$R / a$', fontsize=size+2)
ax.set_xlim((0.8, 10.2))
ax.xaxis.set_ticks([1, 3, 5,  7, 9])
ax.xaxis.set_ticklabels([ r"$1$", r"$3$", r"$5$",  r"$7$",  r"$9$"])

plt.ylabel(r'$U/U_{0}$', fontsize=size+2)
ax.set_ylim((-3.2, 1.38))
ax.yaxis.set_ticks([-3, -2, -1, 0, 1])
ax.yaxis.set_ticklabels([r"$-3$", r"$-2$", r"$-1$", r"$0$", r"$1$"])

ax.tick_params(axis='both', direction='in', width=0.8, labelsize=size+2)

ax.axvline(x=1.12072, linestyle='--', color='black', linewidth=1.2, alpha=0.88)

legend = ax.legend(loc = "center",
                bbox_to_anchor=(0.6, 0.3),
                   frameon=True,
                   framealpha=0,
                   edgecolor='gray',
                   fancybox=False,
                    prop={'size': size, 'weight': 'bold'},
                   borderpad=0.2,
                   labelspacing=0.25,
                   handlelength=1.5,
                   handletextpad=0.5,
                   columnspacing=0.8
                   )

plt.tight_layout()
plt.savefig('figure5c.png', dpi=300, transparent=True)