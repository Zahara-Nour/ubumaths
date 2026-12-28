import json,re,os,math
from fractions import Fraction as F
import os
RACINE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../scripts/questions/')
def _ev(x,d):
    x=x.replace('^','**').replace('&&',' and ').replace('||',' or ')
    env={k:(F(v) if re.fullmatch(r'-?\d+',str(v)) else v) for k,v in d.items()}
    env.update(abs=abs,min=min,max=max,gcd=lambda a,b:math.gcd(int(a),int(b)),
      sign=lambda a:(a>0)-(a<0),mod=lambda a,b:a%b,exp=lambda a:math.exp(a),round=lambda a:int(math.floor(abs(a)+F(1,2)))*(1 if a>=0 else -1))
    x=re.sub(r'(?<![\w.])(\d+)(?![\w.])',r'F(\1)',x); env['F']=F
    return eval(x,env)
def tex(v):
    v=F(v)
    if v.denominator==1: return str(v.numerator)
    return ('-' if v<0 else '')+'\\frac{%d}{%d}'%(abs(v.numerator),v.denominator)
def res(t,d):
    pat=re.compile(r'\{\{([^{}]*(?:\{[^{}]+\}[^{}]*)*?)\}\}')
    for _ in range(60):
        m=None
        for c in re.finditer(r'\{\{',t):
            i=c.start(); depth=0; j=i
            while j<len(t):
                if t[j]=='{': depth+=1
                elif t[j]=='}':
                    depth-=1
                    if depth==0: break
                j+=1
            inner=t[i+2:j-1]
            if '{{' not in inner: m=(i,j+1,inner)
        if not m: return t
        i,j,s=m
        if s.startswith('if:'):
            c,a,b=s[3:].split('|',2); r=a if _ev(c,d) else b
        else:
            f=None
            if ';' in s: s,f=s.split(';')
            r=_ev(s[5:] if s.startswith('eval:') else s,d)
            if f=='d': r=('%.6f'%float(r)).rstrip('0').rstrip('.'); r='0' if r in ('-0','') else r
            elif isinstance(r,F) or isinstance(r,int):
                q=r; r=tex(r)
                if f=='+' and q>=0: r='+'+r
        t=t[:i]+r+t[j:]
    raise Exception(t)
def B(ans,*errs,**kw):
    b={'expectedAnswer':ans}
    if errs: b['expectedErrors']=[{'answer':a,'label':l,'message':m} for a,l,m in errs]
    b.update(kw); return b
def V(st,vs,blanks,steps,hint,draw,conds=(),justes=None,extra=()):
    return dict(st=st,vs=vs,blanks=blanks,steps=steps,hint=hint,draw=draw,conds=list(conds),justes=justes,extra=extra)
_p=os.path.dirname(os.path.abspath(__file__))+'/msgs.json'; MSG=json.load(open(_p)) if os.path.exists(_p) else {}
import random
SHARED={'cleanCoefficients':True}
def _plage(e):
    pm=e.endswith(';±'); e=e[:-2] if pm else e
    l=[]
    for m in e.split('|'):
        r=re.fullmatch(r'(-?\d+)\.\.(-?\d+)',m)
        l+=[str(k) for k in range(int(r[1]),int(r[2])+1)] if r else [m]
    return l+['-'+k for k in l if k!='0'] if pm else l
def _complet(v,d):
    d={k:str(x) for k,x in d.items()}
    for k,e in v['vs'].items():
        if e.startswith('eval:'): d[k]=tex(_ev(e[5:],d))
    return d
def _bon(v,d,souple=False):
    if not all(_ev(c,d) for c in v['conds']): return False
    for n,b in enumerate(v['blanks']):
        j=v['justes'][n] if v['justes'] else res(b['expectedAnswer'],d)
        l=[res(x['answer'],d) for x in b.get('expectedErrors',[])]
        if len(set(l+[j]))<len(l)+(0 if souple else 1): return False
    return True
def tirage(v,fich,i):
    d=_complet(v,v['draw']) if all(k in v['draw'] or e.startswith('eval:') for k,e in v['vs'].items()) else None
    if d and _bon(v,d): return d
    h=random.Random(fich+str(i))
    # souple : une erreur prévue peut coïncider avec la bonne réponse de ce tirage (réponses 0, 1, 2)
    for souple in (False,True):
        for _ in range(1500):
            d=_complet(v,{k:h.choice(_plage(e)) for k,e in v['vs'].items() if not e.startswith('eval:')})
            if _bon(v,d,souple): return d
    raise Exception(('aucun tirage valable',fich,i))
def M(dossier,fich,titre,desc,noeud,point,level,delay,vars_):
    out={'rangement':{'noeud':'Fonctions > Continuité'+noeud if not noeud.startswith('=') else noeud[1:],'point':point},
      'title':titre,'description':desc,'grades':['T_SPE'],'level':level,'delay':delay,'status':'draft','shared':dict(SHARED),'variations':[],'testSpecs':[]}
    for i,v in enumerate(vars_):
        out['variations'].append({'statement':v['st'],'variables':[{'name':k,'expression':e} for k,e in v['vs'].items()],'conditions':v['conds'],'blanks':v['blanks'],'correction':{'steps':v['steps']},'hint':v['hint']})
        d=tirage(v,fich,i)
        manque=[k for k in v['vs'] if k not in d and k!='x']; assert not manque,(fich,i,manque)
        justes=v['justes'] if v['justes'] else [res(b['expectedAnswer'],d) for b in v['blanks']]
        assert (len(justes)==len(v['blanks']) or not v['blanks']) and all(justes),(fich,i,justes)
        dd={k:x for k,x in d.items()}
        spec=lambda de,a,ex:out['testSpecs'].append({'description':de,'variationIndex':i,'variables':dd,'answers':a,'expected':ex})
        spec('juste',justes,{'status':'correct'})
        for n,b in enumerate(v['blanks']):
            for x in b.get('expectedErrors',[]):
                a=res(x['answer'],d)
                if a==justes[n]: continue
                if ';' in justes[n] and 'answerKind' not in b: a=justes[n]+';'+a
                m=res(x['message'],d); m=MSG.get(m,m)
                spec(x['label']+(' (case %d)'%(n+1) if len(justes)>1 else ''),justes[:n]+[a]+justes[n+1:],{'status':'incorrect','expectedErrorMessage':m})
        for de,a in v['extra']: spec(de,a,{'status':'incorrect'})
    for w in out['variations']:
        if not w['blanks']: del w['blanks']  # étiquettes à ranger : pas de case écrite
    p=RACINE+dossier; os.makedirs(p,exist_ok=True)
    # garder l'id deja ecrit
    f=p+'/'+fich+'.json'
    if os.path.exists(f):
        o=json.load(open(f))
        if 'id' in o: out={'id':o['id'],**out}
    open(f,'w').write(json.dumps(out,ensure_ascii=False,indent='\t')+'\n')
PI='+\\infty'; MI='-\\infty'
def inf(c): return '{{if:%s>0|+\\infty|-\\infty}}'%c
def lim(x,var='x',f='f(x)'): return '$\\displaystyle\\lim_{%s\\to%s}%s=?$'%(var,x,f)
SIGNE='Vérifie le signe devant l\'infini.'
R='\\mathbb{R}'
def soit(expr,dom='sur $\\mathbb{R}$'): return 'Soit $f$ la fonction définie %s par $f(x)=%s$.'%(dom,expr)
RE='sur $\\mathbb{R}^*$'; R0='sur $\\left]0\\,;+\\infty\\right[$'
def Rs(a): return 'sur $\\mathbb{R}\\setminus\\left\\{ {{%s}} \\right\\}$'%a
def choix(items,plus=False,fixe=False): return '```choix\n'+('plusieurs: oui\n' if plus else '')+('melanger: non\n' if fixe else '')+'\n'.join('- '+i for i in items)+'\n```'
