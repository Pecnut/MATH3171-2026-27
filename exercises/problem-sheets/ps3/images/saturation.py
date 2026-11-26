from __future__ import print_function, division
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import rc

rc('text', usetex=True)
#rc('text.latex', preamble=r'\usepackage[notextcomp]{stix2}')
rc('font', family='serif')
rc('font', size=12)

t_min = 0
t_max = 20
t1 = np.linspace(t_min, t_max, num=1000)


fig = plt.figure(figsize=(3,2.2))
ax = fig.subplots(1, 1)

ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.tick_params(top=False, right=False)

ax.set_xticks([0])
ax.set_xticklabels(['$0$'])
# ax.set_xticklabels([0,1,3])
ax.set_yticks([0,1])#0,A/(1+(A/K)),K])
ax.set_yticklabels(['$0$','$1$'])
# ax.set_yticklabels([0,"$2/3$",1])#(["0","$\\textstyle\\frac{A}{1+A/K}$","$K$"])
#ax.axhline(K,color='k',linewidth=0.8,dashes=(5,5),xmin=0.5)

ticklabelpad_x = mpl.rcParams['xtick.major.pad']
ticklabelpad_y = mpl.rcParams['ytick.major.pad']
ax.annotate('$u$', xy=(1, 0.01), xytext=(0, -2*ticklabelpad_x), ha='right', va='top',
            xycoords='axes fraction', textcoords='offset points')
ax.annotate('$\displaystyle\\frac{u}{1+u}$', xy=(0, 1), xytext=(-2*ticklabelpad_y, 0), ha='right', va='top',
            xycoords='axes fraction', textcoords='offset points')

ax.axhline(1, color='k', linewidth=0.8, dashes=(5, 5))

ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')

ax.plot(t1, [i/(1+i) for i in t1], color='C0',zorder=3,clip_on=False)

ax.spines['bottom'].set_color('#aaaaaa')
ax.spines['left'].set_color('#aaaaaa')

ax.set_xlim([t_min, t_max])
ax.set_ylim([0, 1.3])

plt.tight_layout(pad=0.2, w_pad=0, h_pad=0)
plt.savefig('saturation.pgf')
plt.show()
