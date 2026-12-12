"""Regenerate both figures in paper2 from formulas and proxy_2.json."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from figure_data import plot_data

p = plot_data()
plt.rcParams.update({'font.size': 10, 'font.family': 'serif', 'mathtext.fontset': 'cm', 'axes.linewidth': .6})


def save(fig, ax, name):
    ax.set_xscale('log')
    ax.legend(fontsize=8.5, frameon=False, loc='upper center', bbox_to_anchor=(.5,-.21), ncol=2)
    fig.tight_layout()
    fig.savefig(name+'.pdf')
    fig.savefig(name+'.png',dpi=160)


fig, ax = plt.subplots(figsize=(5.7,4.1))
ax.plot(p['alpha'],p['H'],'k-',lw=1.4,label=r'$H_\alpha$ (sharp under NC)')
ax.plot(p['alpha'],p['L'],'C0--',lw=1.3,label=r'$L_\alpha$ (uncapped bound)')
ax.axhline(p['Phi'],color='C2',ls=':',label=r'$\Phi$ (full observation)')
ax.axhline(p['H0'],color='0.5',lw=.9,ls='-.',label=r'$H_0$ (jump floor)')
ax.plot(1,p['proxy'],'^',mfc='none',mec='C1',ms=6,label=r'2D switched, proxy only ($\nu=10^3$)')
ax.plot(1,p['example'],'*',color='C4',ms=9,label=r'magnetic, feasible ($\nu=10^5$)')
ax.set_xlabel(r'$\alpha=m\nu$ (momentum lifetime / sensor-noise correlation time)')
ax.set_ylabel(r'Heat rate ($k_BT$ per unit time)')
ax.set_ylim(0,2)
save(fig,ax,'fig_heat_vs_alpha')

fig, ax = plt.subplots(figsize=(5.6,3.8))
ax.plot(p['caps'],p['curve'],'k-',lw=1.4,label=r'$H_{1,B_{\rm max}}(0.35)$')
ax.axhline(p['zero'],color='C0',ls='--',lw=1,label=r'$B_{\rm max}=0$: $H_1=1.0194$')
ax.axhline(p['Phi'],color='C2',ls=':',lw=1,label=r'$B_{\rm max}\to\infty$: $\Phi=0.1857$')
ax.plot(p['dots'],p['values'],'ko',ms=4)
ax.plot(24,p['limit'],'*',color='C4',ms=9,label=r'explicit $B=24$ design')
ax.set_xlabel(r'Maximum magnetic coupling $B_{\rm max}$ (units of $\gamma$)')
ax.set_ylabel('Limiting heat rate')
ax.set_ylim(0,1.15)
save(fig,ax,'fig_crossover')
