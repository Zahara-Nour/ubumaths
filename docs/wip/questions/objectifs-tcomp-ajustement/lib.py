"""Écrit les modèles neufs du chapitre « ajustement » (Tle complémentaire). Chaque g<n>.py décrit un groupe.
Le tirage des specs est choisi ici ; deux erreurs prévues de même valeur sont écartées par une condition ajoutée."""
import re,json,os,math,random,glob
from fractions import Fraction as F
ICI=os.path.dirname(os.path.abspath(__file__)); RACINE=os.path.join(ICI,'../../../../scripts/questions/')
MSG={}
for _p in glob.glob(ICI+'/msgs-*.json'): MSG.update(json.load(open(_p)))
def _sqrt(a):
    a=F(a); n,d=math.isqrt(a.numerator),math.isqrt(a.denominator)
    return F(n,d) if n*n==a.numerator and d*d==a.denominator else math.sqrt(a)
def _ev(x,d):
    x=x.replace('^','**').replace('&&',' and ').replace('||',' or ')
    env=dict(d); env.update(binom=lambda n,k:F(math.comb(int(n),int(k))) if 0<=k<=n else F(0),abs=abs,min=min,max=max,sqrt=_sqrt,exp=math.exp,ln=math.log,mod=lambda a,b:a%b,gcd=lambda a,b:math.gcd(int(a),int(b)),floor=lambda a:F(math.floor(a)),round=lambda a:F(math.floor(F(a)+F(1,2))),F=F)
    return eval(re.sub(r'(?<![\w.])(\d+)(?![\w.])',r'F(\1)',x),env)
def dec(v,n=None):
    if n is None:
        s=('%.10f'%float(v)).rstrip('0').rstrip('.')
    else:
        q=F(math.floor(abs(F(v))*10**n+F(1,2)),10**n); s=('-' if v<0 and q else '')+'%.*f'%(n,float(q))
    return s.replace('.','{,}')
def tex(v):
    if isinstance(v,str): return v
    if isinstance(v,float): return dec(v)
    v=F(v)
    if v.denominator==1: return str(v.numerator)
    return ('-' if v<0 else '')+'\\frac{%d}{%d}'%(abs(v.numerator),v.denominator)
def _bloc(t):
    "le premier {{…}} sans autre {{ dedans"
    for c in re.finditer(r'\{\{',t):
        i=c.start(); p=0; j=i
        while j<len(t):
            if t[j]=='{': p+=1
            elif t[j]=='}':
                p-=1
                if p==0: break
            j+=1
        if '{{' not in t[i+2:j-1]: return i,j+1,t[i+2:j-1]
def res(t,d,brut=False):
    while True:
        m=_bloc(t)
        if not m: return t
        i,j,s=m
        if s.startswith('if:'):
            c,a,b=s[3:].split('|',2); r=a if _ev(c,d) else b
        else:
            s,f=(s.split(';')+[None])[:2]; r=_ev(s[5:] if s.startswith('eval:') else s,d); neg=not isinstance(r,str) and r<0
            if brut and i==0 and j==len(t): return r
            if f and f[0]=='a': r=dec(r,int(f[1:]))
            elif f=='d': r=dec(r)
            else:
                r=tex(r)
                if f=='+' and not neg: r='+'+r
                if f=='()' and neg: r='\\left('+r+'\\right)'
        t=t[:i]+r+t[j:]
def _val(t,d):
    "valeur d'une réponse, pour comparer"
    r=res(t,d,True)
    if isinstance(r,str):
        try: return F(r)
        except ValueError: return r
    return r if isinstance(r,F) else round(float(r),9)
def _tire(vs,rng):
    d={}; base={}
    for k,e in vs.items():
        if e.startswith('{{'):
            r=res(e,d,True); d[k]=F(r) if isinstance(r,str) and re.fullmatch(r'-?\d+(\.\d+)?',r) else r; continue
        m=re.fullmatch(r'(-?\d+)\.\.(-?\d+)(;±)?',e)
        v=rng.randint(int(m[1]),int(m[2]))*(rng.choice([1,-1]) if m[3] else 1) if m else rng.choice(e.split('|'))
        d[k]=F(str(v)) if re.fullmatch(r'-?\d+(\.\d+)?',str(v)) else v; base[k]=str(v)
    return d,base
def T(k,l):
    "valeur de la liste choisie par la variable k (0, 1, 2…)"
    return str(l[0]) if len(l)==1 else '{{if:%s==0|%s|%s}}'%(k,l[0],_T(k,l,1))
def _T(k,l,i): return str(l[i]) if i==len(l)-1 else '{{if:%s==%d|%s|%s}}'%(k,i,l[i],_T(k,l,i+1))
def cas(k,lignes,noms):
    "tableau de cas : une ligne par cas, une colonne par nom"
    return {k:'0..%d'%(len(lignes)-1),**{n:T(k,[l[i] for l in lignes]) for i,n in enumerate(noms.split())}}
def B(ans,*errs,**kw):
    b={'expectedAnswer':ans}
    if errs: b['expectedErrors']=[{'answer':a,'label':l,'message':m} for a,l,m in errs]
    b.update(kw); return b
def A(expr,n,*errs):
    "réponse arrondie à n décimales ; les erreurs sont données par leur expression, arrondies de même"
    r=lambda x:'{{eval:round(%d*(%s))/%d}}'%(10**n,x,10**n)
    return B('{{eval:%s;a%d}}'%(expr,n),*[(r(a),l,m) for a,l,m in errs],precision={'type':'decimal','digits':n})
def D_(expr,*errs): return B('{{eval:%s;d}}'%expr,*[(a if a.startswith('{{') else '{{eval:%s}}'%a,l,m) for a,l,m in errs])
def Q(bonne,*msgs):
    "case choix : bonne = indice ; msgs = messages des autres indices, dans l'ordre"
    autres=[i for i in range(len(msgs)+1) if i!=bonne]
    return B(str(bonne),*[(str(i),l,m) for i,(l,m) in zip(autres,msgs)])
def choix(*items,fixe=False): return '```choix\n'+('melanger: non\n' if fixe else '')+'\n'.join('- '+i for i in items)+'\n```'
def V(st,vs,blanks,steps,hint,conds=(),extra=()):
    return dict(st=st,vs=vs,blanks=blanks if isinstance(blanks,list) else [blanks],steps=steps,hint=hint,conds=list(conds),extra=extra)
def _expr(a):
    m=re.fullmatch(r'\{\{(?:eval:)?([^{}|]*?)(;\w+)?\}\}',a)
    return m[1] if m and not a.startswith('{{if') else (a if re.fullmatch(r'-?\d+',a) else None)
def M(dossier,fich,titre,desc,noeud,point,level,delay,vars_):
    out={'rangement':{'noeud':noeud,'point':point},'title':titre,'description':desc,'grades':['T_COMP'],'level':level,'delay':delay,'status':'draft',
      'options':{'constraints':{'spaces':'off'}},'shared':{'blankDefaults':{'acceptDecimal':True}},'variations':[],'testSpecs':[]}
    rng=random.Random(fich)
    for i,v in enumerate(vars_):
        ok=lambda d:all(_ev(c,d) for c in v['conds'])
        tirages=[t for t in (_tire(v['vs'],rng) for _ in range(500)) if ok(t[0])]; assert tirages,(fich,i,'conditions impossibles')
        for n,b in enumerate(v['blanks']):
            er=[x['answer'] for x in b.get('expectedErrors',[])]
            for a in range(len(er)):
                for c in range(a+1,len(er)):
                    if any(_val(er[a],d)==_val(er[c],d) for d,_ in tirages):
                        x,y=_expr(er[a]),_expr(er[c]); assert x and y,(fich,i,n,er[a],er[c],'erreurs confondues'); v['conds'].append('(%s) != (%s)'%(x,y))
        tirages=[t for t in tirages if ok(t[0])]; assert tirages,(fich,i,'erreurs toujours confondues')
        def net(d): return all(_val(x['answer'],d)!=_val(b['expectedAnswer'],d) if not b.get('precision') else F(res(b['expectedAnswer'],d).replace('{,}','.'))!=_val(x['answer'],d) for b in v['blanks'] for x in b.get('expectedErrors',[]))
        nets=[t for t in tirages if net(t[0])]; assert nets,(fich,i,'erreur toujours juste')
        if len(nets)<.6*len(tirages): print('⚠',fich,i,'erreur souvent juste',len(nets),'/',len(tirages))
        d,base=nets[0]
        out['variations'].append({'statement':v['st'],'variables':[{'name':k,'expression':e} for k,e in v['vs'].items()],'conditions':v['conds'],'blanks':v['blanks'],'correction':{'steps':v['steps']},'hint':v['hint']})
        for t in [v['st'],v['hint'],*v['steps']]: res(t,d)
        justes=[res(b['expectedAnswer'],d) for b in v['blanks']]
        spec=lambda de,a,ex:out['testSpecs'].append({'description':de,'variationIndex':i,'variables':base,'answers':a,'expected':ex})
        spec('réponse juste',justes,{'status':'correct'})
        for n,b in enumerate(v['blanks']):
            for x in b.get('expectedErrors',[]):
                a=res(x['answer'],d)
                if b.get('precision'): a=dec(_val(x['answer'],d),b['precision']['digits'])
                m=res(x['message'],d); m=MSG.get(m,m)
                spec(x['label']+(' (case %d)'%(n+1) if len(justes)>1 else ''),justes[:n]+[a]+justes[n+1:],{'status':'incorrect','expectedErrorMessage':m})
        for de,a,st in v['extra']: spec(de,[res(z,d) for z in a],{'status':st})
    p=RACINE+'tcomp-objectifs-ajustement-'+dossier; os.makedirs(p,exist_ok=True); f=p+'/'+fich+'.json'
    if os.path.exists(f):
        o=json.load(open(f))
        if 'id' in o: out={'id':o['id'],**out}
    open(f,'w').write(json.dumps(out,ensure_ascii=False,indent='\t')+'\n')
def fr(n,d): return '\\dfrac{ '+n+' }{ '+d+' }'
def e(x,f=''): return '{{eval:'+x+(';'+f if f else '')+'}}'
def d(x): return e(x,'d')
def P(*l): return '\n\n'.join(l)
def NX(x): return 'floor(100*(%s)) != 100*(%s)'%(x,x)   # écart type qui ne tombe pas juste : « ≈ » est vrai
_V=V
def lier(t):
    t=re.sub(r'(\}\}|\d)\$ €',r'\1~\\unit{€}$',re.sub(r'(\}\}|\d)\$ %',r'\1~\\%$',t))
    t=re.sub(r'« \$(\d+)\$ »',r'« \1 »',t); t=re.sub(r'(?<=[\w$»]) \?(?=\n|$)','\u00a0?',t)
    return t.replace(' :','\u00a0:').replace('« ','«\u00a0').replace(' »','\u00a0»').replace(' €','\u00a0€').replace(' %','\u00a0%')
def V(st,vs,blanks,steps,hint,conds=(),extra=()):
    "guillemets, € et % jamais séparés de leur mot en bout de ligne"
    bl=[{**b,**({'expectedErrors':[{**x,'message':lier(x['message'])} for x in b['expectedErrors']]} if 'expectedErrors' in b else {})} for b in (blanks if isinstance(blanks,list) else [blanks])]
    return _V(lier(st),vs,bl,[lier(x) for x in steps],lier(hint),conds,extra)
STAT='Statistiques > Statistique à deux variables > '
NUA,COR,AFF,CHG=(STAT+x for x in ('nuage de points','coefficient de corrélation','ajustement affine','changement de variable'))
def tab(tetes,*lignes): return '\n'.join('| '+' | '.join(l)+' |' for l in [tetes,['---']*len(tetes),*lignes])
def m(x): return '$'+x+'$'
def plus(l): return '+'.join('(%s)'%x for x in l)
class Serie:
    "x = x0 + u (somme des u nulle), y = c + a u + n : moindres carrés exacts, en expressions"
    def __init__(s,us,a='a',x0='x0',c='c'):
        s.us,s.k=us,len(us); assert sum(us)==0
        s.sxx=sum(u*u for u in us); s.x=['%s+(%d)'%(x0,u) for u in us]; s.y=['y%d'%(i+1) for i in range(s.k)]
        s.x0=x0; s.dy={'y%d'%(i+1):'{{eval:%s+(%s)*(%d)+n%d}}'%(c,a,u,i+1) for i,u in enumerate(us)}
    def bruits(s,b): return {'n%d'%(i+1):'%d..%d'%(-b,b) for i in range(s.k)}
    def calculs(s):
        "à placer après les y : moyenne ym, produits sxy, syy, pente p et ordonnée q"
        return {**s.dy,'ym':'{{eval:(%s)/%d}}'%('+'.join(s.y),s.k),'sxy':'{{eval:%s}}'%plus('(%d)*%s'%(u,y) for u,y in zip(s.us,s.y) if u),
          'syy':'{{eval:%s}}'%plus('(%s-ym)^2'%y for y in s.y),'p':'{{eval:sxy/%d}}'%s.sxx,'q':'{{eval:ym-p*(%s)}}'%s.x0}
    def tableau(s,tx='$x$',ty='$y$'): return tab([tx,ty],*[[m(e(x)),m('{{%s}}'%y)] for x,y in zip(s.x,s.y)])
