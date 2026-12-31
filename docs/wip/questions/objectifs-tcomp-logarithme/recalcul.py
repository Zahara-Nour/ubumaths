"""Recalcule, sans les formules du générateur, les réponses attendues des aperçus (journaux de specs.sh)."""
import re,math,glob,os
L=os.environ['LOGS']; ok=ko=0
def val(t): return eval(re.sub(r'(?<=[\d)])(?=[a-z(])','*',t))
for f in sorted(glob.glob(L+'/O11*.log')+glob.glob(L+'/O22*.log')):
    for b in open(f).read().split('--- Aperçu, tirage')[1:]:
        en=b.split('Énoncé : ')[1].split('Réponses attendues')[0]; rep=int(re.search(r'Réponses attendues : (\S+)',b)[1])
        if 'O11' in f:
            v=dict(x.split('=') for x in re.search(r'Variables : (.*)',b)[1].split(', ')); s=int(re.search(r'supérieure ou égale à \$0\.(\d+)\$',en)[1].ljust(2,'0'))/100
            p=1/int(v['m']) if 'm' in v else int(v['t'])/100
            n=1
            while 1-(1-p)**n<s: n+=1
        else:
            e=re.search(r'f\(x\)=(.*?)\$\.',en)[1]; k=float(re.search(r'= (-?\d+)\$ admet',en)[1])
            e=e.replace('\\left','').replace('\\right','').replace('\\ln x','ln(x)').replace('\\ln','ln')
            e=re.sub(r'\\dfrac\{ *(\d+) *\}\{ *x *\}',r'(\1/x)',e); e=re.sub(r'\\mathrm\{e\}\^\{ *(\d+)x *\}',r'exp(\1*x)',e)
            e=re.sub(r'(\d)(x|ln|\()',r'\1*\2',e).replace('^','**')
            g=lambda x:eval(e,{'x':x,'ln':math.log,'exp':math.exp})-k
            m=re.search(r'left\[1\\,;(\d+)\\right\]\$ par',en)
            if m: a,c=1,int(m[1]); pts=[a+(c-a)*i/40000 for i in range(40001)]
            elif 'mathrm{e}^{ -1 }' in en: pts=[math.exp(-1+3*i/30000) for i in range(30001)]
            elif 'mathbb{R}' in en: pts=[-40+i*0.002 for i in range(30000)]
            elif 'left[0' in en: pts=[i*0.01 for i in range(100000)]
            else: pts=[math.exp(-40+80*i/40000) for i in range(40001)]
            y=[0 if abs(g(x))<1e-9 else g(x) for x in pts]; n=sum(1 for v in y if v==0)+sum(1 for u,v in zip(y,y[1:]) if u*v<0)
        if n==rep: ok+=1
        else: ko+=1; print('ÉCART',os.path.basename(f),rep,n,en[:200])
print(ok,'réponses retrouvées,',ko,'écart(s)')
