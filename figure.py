"""Read the integer sample and plot successive high-field states."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from ring import *

if __name__=='__main__':
    d=json.loads(Path('sample.json').read_text())
    n=validate(d)
    x=[0]*n
    states=[]
    for k in range(33):
        y=greedy(x,d['up'],d['right'])
        states.append([1-p for p in y])
        x=greedy(y,d['down'],d['right'])
    states=np.array(states)
    need((states[:16]==states[16:32]).all())
    ink='#16344c'
    teal='#00695c'
    orange='#b64614'
    fig=plt.figure(figsize=(12,6.8),facecolor='white')
    fig.text(.052,.926,'A 16-cycle magnetic response from 33 reciprocal sites',size=20,color=ink,weight='bold')
    fig.text(.052,.866,'All sites start off. The deficits move across the ring at successive upper reversals.',size=12,color=ink)
    a=fig.add_axes([.094,.42,.837,.33])
    a.imshow(states[:32].T,cmap=ListedColormap([orange,'#d6e9e5']),extent=(-.5,31.5,32.5,-.5),interpolation='nearest',aspect='auto')
    a.set_ylabel('Site index',color=ink,labelpad=9)
    a.set_yticks([0,4,8,12,16,20,24,28,32])
    for j in range(4,32,4):a.axhline(j-.5,lw=1,color='white')
    a.axvline(15.5,ls='--',lw=1.2,color=ink)
    a.set_xticks([])
    from matplotlib.patches import Patch
    a.legend(handles=[Patch(color='#d6e9e5',label='Active'),Patch(color=orange,label='Inactive')],loc='lower left',bbox_to_anchor=(0,1.006),ncol=2,frameon=False)
    b=fig.add_axes([.094,.155,.837,.208])
    b.set_facecolor('#f0f5f9')
    b.plot(range(32),states[:32].sum(axis=1),'-o',color=teal,lw=1.9,ms=4)
    b.set_xlim(-.5,31.5)
    b.set_ylim(24,34)
    b.set_ylabel('Active sites',color=ink,labelpad=8)
    b.set_yticks([25,27,29,31,33])
    b.set_xticks([0,4,8,12,16,20,24,28,31])
    b.grid(lw=1,color='white')
    b.axvline(15.5,ls='--',lw=1.2,color=ink)
    b.set_xlabel('Upper reversal index',color=ink,labelpad=7)
    for ax in (a,b):
        for edge in ax.spines.values():edge.set_visible(False)
        ax.tick_params(length=0,pad=4,labelcolor=ink)
    fig.text(.052,.035,'Each column records the state after one increasing sweep. A dashed line separates two repeats.',size=10.4,color=ink)
    fig.savefig('ring.png',dpi=175)
