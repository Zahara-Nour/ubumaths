"""Outils du chapitre « La trigonométrie » (1re spé) : modèles neufs des objectifs.
M(...) écrit un fichier de modèle ; chaque variation porte un tirage de contrôle, d'où sortent ses specs."""
import json,re,os,math
from fractions import Fraction as F
ICI=os.path.dirname(os.path.abspath(__file__)); RACINE=os.path.join(ICI,'../../../../scripts/questions/')
_p=ICI+'/msgs.json'; MSG=json.load(open(_p)) if os.path.exists(_p) else {}
FCT={'abs':abs,'min':min,'max':max,'sqrt':math.sqrt,'cos':math.cos,'sin':math.sin,'pi':math.pi,'floor':math.floor,
 'round':lambda a:math.floor(a+0.5),'mod':lambda a,b:a%b,'gcd':lambda a,b:math.gcd(int(a),int(b))}
def ev(x,d):
    x=x.replace('\\pi','pi').replace('^','**').replace('&&',' and ').replace('||',' or ')
    return eval(x,{**FCT,**d})
def rat(v,q):
    f=F(v).limit_denominator(q); return f if abs(float(f)-v)<1e-9 else None
def frac(a,b): return a if b==1 else '\\frac{%s}{%d}'%(a,b)
def tex(v):
    "valeur exacte reconnue : rationnel, multiple de pi, multiple d'une racine"
    s='-' if v<-1e-12 else ''; a=abs(v)
    f=rat(a,1000)
    if f is not None: return s+frac(str(f.numerator),f.denominator)
    f=rat(a/math.pi,400)
    if f is not None: return s+frac(('' if f.numerator==1 else str(f.numerator))+'\\pi',f.denominator)
    f=rat(a*a,2000)
    if f is not None:
        n,k=f.numerator*f.denominator,1; j=2
        while j*j<=n:
            while n%(j*j)==0: n//=j*j; k*=j
            j+=1
        g=F(k,f.denominator); return s+frac(('' if g.numerator==1 else str(g.numerator))+'\\sqrt{%d}'%n,g.denominator)
    for n in (2,3):
        for k in range(-400,401):
            f=rat(v-k*math.sqrt(n)/2,2) if k else None
            if f is not None and abs(f)<1000: return tex(float(f))+('' if k<0 else '+')+tex(k*math.sqrt(n)/2)
    return '%.10f'%v
def res(t,d):
    for _ in range(200):
        m=None
        for c in re.finditer(r'\{\{',t):
            i=c.start(); p=0
            for j in range(i,len(t)):
                p+=(t[j]=='{')-(t[j]=='}')
                if p==0: break
            s=t[i+2:j-1]
            if '{{' not in s: m=(i,j+1,s); break
        if not m: return t
        i,j,s=m
        if s.startswith('if:'):
            c,a,b=(s[3:].split('|',2)+[''])[:3]; r=a if ev(c,d) else b
        else:
            f=''
            if ';' in s: s,f=s.rsplit(';',1)
            v=ev(s[5:] if s.startswith('eval:') else s,d)
            if f[:1]=='a': r='%.*f'%(int(f[1:]),v)
            elif f=='d': r=('%.8f'%v).rstrip('0').rstrip('.')
            else: r=tex(v); r='+'+r if f=='+' and v>=0 else r
        t=t[:i]+r+t[j:]
    raise Exception(t)
def B(ans,*errs,**kw):
    b={'expectedAnswer':ans}
    if errs: b['expectedErrors']=[{'answer':a,'label':l,'message':m} for a,l,m in errs]
    b.update(kw); return b
def V(st,vs,blanks,steps,hint,draw,conds=(),justes=None,extra=()):
    return dict(st=st,vs=vs,blanks=blanks,steps=steps,hint=hint,draw=draw,conds=list(conds),justes=justes,extra=extra)
NOEUD={'C':'cercle et radians','S':"cosinus et sinus d'un réel",'A':'angles associés'}
def M(dossier,fich,titre,desc,noeud,point,level,delay,vars_,consigne=None):
    out={'rangement':{'noeud':'Fonctions > Fonctions trigonométriques > '+NOEUD[noeud],'point':'1SPE-%d'%point},
      'title':titre,'description':desc,'grades':['1_SPE'],'level':level,'delay':delay,'status':'draft','variations':[],'testSpecs':[]}
    if consigne: out['exerciseInstruction']=consigne
    for i,v in enumerate(vars_):
        out['variations'].append({'statement':v['st'],'variables':[{'name':k,'expression':e} for k,e in v['vs'].items()],'conditions':v['conds'],'blanks':v['blanks'],'correction':{'steps':v['steps']},'hint':v['hint']})
        d=dict(v['draw'])
        for k,e in v['vs'].items():
            if e.startswith('eval:'): d[k]=ev(e[5:],d)
        assert all(k in d for k in v['vs']),(fich,i,'tirage incomplet')
        for c in v['conds']: assert ev(re.sub(r'(?<![<>=!])=(?!=)','==',c),d),(fich,i,c)
        dd={k:tex(x) for k,x in d.items()}
        spec=lambda de,a,ex_:out['testSpecs'].append({'description':de,'variationIndex':i,'variables':dd,'answers':a,'expected':ex_})
        justes=v['justes'] or [res(b['expectedAnswer'],d) for b in v['blanks']]
        spec('juste',justes,{'status':'correct'})
        for n,b in enumerate(v['blanks']):
            for x in b.get('expectedErrors',[]):
                a=res(x['answer'],d)
                if a==justes[n]: raise Exception(('erreur = juste',fich,i,n,x['label']))
                if ';' in justes[n]: a=justes[n]+';'+a
                m=res(x['message'],d); m=MSG.get(m,m)
                spec(x['label']+(' (case %d)'%(n+1) if len(justes)>1 else ''),justes[:n]+[a]+justes[n+1:],{'status':'incorrect','expectedErrorMessage':m})
        for de,a in v['extra']: spec(de,a,{'status':'incorrect'})
    p=RACINE+dossier; os.makedirs(p,exist_ok=True); f=p+'/'+fich+'.json'
    if os.path.exists(f):
        o=json.load(open(f))
        if 'id' in o: out={'id':o['id'],**out}
    open(f,'w').write(json.dumps(out,ensure_ascii=False,indent='\t')+'\n')
def choix(items,plus=False,fixe=False): return '```choix\n'+('plusieurs: oui\n' if plus else '')+('melanger: non\n' if fixe else '')+'\n'.join('- '+i for i in items)+'\n```'
def E(x,f=''): return '{{eval:'+x+(';'+f if f else '')+'}}'
def pi(n,q): return E('%s*\\pi/%s'%(n,q))
def sel(v,dic): return ''.join('{{if:%s==%s|%s}}'%(v,k,t) for k,t in dic.items())
def coul(x): return '\\textcolor{{{color:primary.0}}}{ '+x+' }'
def trig(*l): return '```trig\n'+'\n'.join(l)+'\n```'
PRINC='\\left]-\\pi\\,;\\pi\\right]'; TOUR='\\left[0\\,;2\\pi\\right['
DEC=lambda n:{'precision':{'type':'decimal','digits':n}}
