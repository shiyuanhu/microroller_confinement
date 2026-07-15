import matplotlib
matplotlib.use('TKAgg')
from matplotlib import pyplot as plt
import numpy as np
import math

pi = math.pi
a = 1
o = 1
up = o * a

data = np.loadtxt("U0_h_Stokeslet.txt", skiprows=1)
hl = data[:, 0]
vl = data[:, 1]

data = np.loadtxt("U0_h_Blake_tensor.txt", skiprows=1)
hbl = data[:, 0]
vbl = data[:, 1]

def theoryl(h):
    h = (h+1) * a
    return( (a*o*((2/15)*math.log((h-a)/(a)) + 0.2526)/((8/15)*math.log((h-a)/(a)) - 0.9588))/up )

def theoryb(h):
    h = (h+1) * a
    return( (a*o*((1/8)*((a/h)**4)*(1-((3*a)/(8*h))))*(1-(9/16)*(a/h) + (1/8)*((a/h)**3) - (45/256)*((a/h)**4) - (1/16)*((a/h)**5)))/up )

def fit(h):
    c = 0.0974
    alpha1 = 2.9555
    alpha2 = 0.4651
    return(c*(1/h - alpha1 - alpha2)/(1/h + alpha1))

plt.rcParams['text.usetex'] = True

fig, ax = plt.subplots(figsize=(5,4), dpi=300)

plt.semilogy(np.arange(0.001, 0.1477, 0.0001), [theoryl(h) for h in np.arange(0.001, 0.1477, 0.0001)], linestyle=(0,(4,1)), linewidth = 1.5, c = 'black', label = r'$h / a \ll 1$')
plt.semilogy(np.arange(0.001, 1.5001, 0.001), [theoryb(h) for h in np.arange(0.001, 1.5001, 0.001)],  linewidth = 1.5, c = 'black', label = r'$h / a \gg 1$')
plt.semilogy(np.arange(0, 0, 0.001), [fit(h) for h in np.arange(0, 0, 0.001)],  linewidth = 1.5, c = 'green', label = r'$\mathrm{scaling}\ \mathrm{analysis}\ (4.5)$')

plt.semilogy(hl, vl, 'o', markerfacecolor='none', markeredgecolor='#FF0000', markersize=6, linestyle='none',label = r'$\mathrm{Stokeslet}$')
plt.semilogy(hbl, vbl, '^', markerfacecolor='blue', markeredgecolor='none', markersize=6, linestyle='none',label = r'$\mathrm{Blake}\ \mathrm{tensor}$')

legend = ax.legend(loc = "center",
                    bbox_to_anchor=(0.4, 0.21),
                   frameon=True,
                   framealpha=0,
                   edgecolor='gray',
                   fancybox=False,
                    prop={'family': 'DejaVu Sans','size': 11.5, 'weight': 'bold'},
                   borderpad=0.2,
                   labelspacing=0.3,
                   handlelength=1.8,
                   handletextpad=0.5,
                   columnspacing=0.8
                   )

plt.xlabel(r'$h/a$', fontsize = 13, labelpad = 0.01)
plt.ylabel(r'$U_0/\Omega a$', fontsize = 13, labelpad = 2)
plt.xticks([0, 0.5, 1, 1.5], [r'$0$', r'$0.5$', r'$1.0$', r'$1.5$'])
ax.set_xlim(left=0)

plt.yticks([1e-3, 1e-2, 1e-1])
ax.tick_params(axis='both', which='both', width=0.6, labelsize=13, direction='in', pad = 4)
plt.subplots_adjust(bottom=0.2, left=0.2)
ax_inset = fig.add_axes([0.6, 0.55, 0.3, 0.3])

ax_inset.set_box_aspect(1)

h_fit_inset = np.arange(0.001, 0.5001, 0.001)
v_fit_inset = [fit(h) for h in h_fit_inset]

ax_inset.plot(h_fit_inset, v_fit_inset, linewidth=1.5, c='green')
ax_inset.plot(hbl, vbl, '^', markerfacecolor='blue', markeredgecolor='none', markersize=6,
              linestyle='none')

ax_inset.set_yscale('linear')

ax_inset.set_xlabel(r'$h/a$', fontsize = 12, labelpad = 0.01)
ax_inset.set_ylabel(r'$U_0/\Omega a$', fontsize = 12, labelpad = 2)

ax_inset.set_ylim(0, 1e-1)
ax_inset.set_xlim(0, 0.5)
ax_inset.set_xticks([0.1, 0.3, 0.5])
ax_inset.set_xticklabels([r"$0.1$", r'$0.3$', r"$0.5$"], fontsize=12)
ax_inset.axvline(x=0.1, linestyle='--', color='gray', linewidth=0.8, alpha=0.8)

ax_inset.set_yticks([0, 0.05, 0.1])
ax_inset.set_yticklabels([r'$0$', r"$0.05$",r'$0.1$'], fontsize=12)

ax_inset.tick_params(direction='in', pad=2)

for spine in ax_inset.spines.values():
    spine.set_edgecolor('black')
    spine.set_linewidth(0.8)

plt.savefig('figure3c.png', dpi=300, transparent=True)
