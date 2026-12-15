"""Render the analytic illustration after signal_check.py has written curves.csv."""
import numpy as np, matplotlib, platform, json, hashlib, scipy
from pathlib import Path
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
h=sha('curves.csv')
x,y,z=np.loadtxt('curves.csv',delimiter=',',skiprows=1,unpack=True)
assert x.size==301 and np.all(np.isfinite(y+z)) and np.all(np.diff(x)>0)
with plt.rc_context({'font.size':8.1,'axes.labelsize':8.6,'axes.linewidth':.65,'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans','pdf.fonttype':42,'svg.fonttype':'none','svg.hashsalt':'gu54','lines.solid_capstyle':'round'}):
 fig=plt.figure(figsize=(86/25.4,55/25.4),facecolor='white')
 ax=fig.add_subplot(111)
 fig.subplots_adjust(left=.165,right=.97,top=.81,bottom=.232)
 ax.spines[['right','top']].set_visible(False)
 ax.axhline(0,linewidth=.75,color='#7c848a')
 for v,c,m,ls,lab in [(y,'#184f7b','o','-','1/4'),(z,'#ae471b','s',(0,(4,2)),'1/2')]:
  ax.plot(x,v,color=c,lw=1.4,marker=m,ms=4,markevery=[100,150,200],mew=.55,mec='white',ls=ls,label='Overlap '+lab)
 ax.set(xlim=(-3.07,3.07),ylim=(-7.2,5.7),xticks=np.arange(-3,4),yticks=[-6,-3,0,3],xlabel='Standardized threshold $x$',ylabel='CDF difference (pp)')
 ax.legend(ncols=2,frameon=False,loc='lower center',handlelength=2.2,columnspacing=1.2,bbox_to_anchor=(.50,.985))
 ax.tick_params(direction='out',width=.65,length=2.7,pad=2.6)
 for ext in ('svg','pdf','png'):
  fig.savefig('signal.'+ext,dpi=300,bbox_inches=None,transparent=False,metadata={'Date':None} if ext=='svg' else {'CreationDate':None} if ext=='pdf' else {})
 plt.close(fig)
svg=Path('signal.svg')
svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines())+'\n')
assert h==sha('curves.csv')
m=dict(schema_version=1,figure='1',panels=['single'],data_kind='analytic',origin='supplement.tex, sections on the direct test and Gaussian crossing',inputs={'curves.csv':h,'supplement.tex':sha('supplement.tex')},columns=['x, dimensionless standardized threshold','quarter_pp, CDF minus Phi in percentage points at overlap 1/4','half_pp, same at overlap 1/2'],replication_unit='no random sampling',seed=None,reason='deterministic integration',transformation='100 times H_b(x,u), u=gamma sqrt(v)/sqrt(s^2+gamma^2 v)',model='two pure signal states in dimension 2 with specified real overlap. Truncated normal conditioned at m=-1 then recentered. Limiting law only.',parameters={'thresholds':[-3,3,301],'m':-1,'overlaps':[.25,.5]},inclusion='all rows',uncertainty='two conditional quadratures and finite normalization checks in signal_check.log. No statistical errors or proof by quadrature.',width_mm=86,height_mm=55,versions=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,matplotlib=matplotlib.__version__),commands=['python3 signal_check.py > signal_check.log','python3 figure.py'],scripts={k:sha(k) for k in ['figure.py','signal_check.py']},outputs={k:sha(k) for k in ['signal.png','signal.svg','signal.pdf','signal_check.log']})
Path('source_data_manifest.json').write_text(json.dumps(m,indent=2)+'\n')
