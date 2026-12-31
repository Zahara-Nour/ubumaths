import json,re,os,math
from fractions import Fraction as F
import os
RACINE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../scripts/questions/')
def _ev(x,d):
    x=x.replace('^','**').replace('&&',' and ').replace('||',' or ')
    env={k:(F(v) if re.fullmatch(r'-?\d+',str(v)) else v) for k,v in d.items()}
    env.update(abs=abs,min=min,max=max,gcd=lambda a,b:math.gcd(int(a),int(b)),
      sign=lambda a:(a>0)-(a<0),mod=lambda a,b:a%b,ln=lambda a:math.log(a),e=math.e,floor=lambda a:F(math.floor(a)),round=lambda a:F(round(a)))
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
            if isinstance(r,F) or isinstance(r,int):
                q=r; r=tex(r)
                if f=='+' and q>=0: r='+'+r
                if f=='d': r=('%.10f'%float(q)).rstrip('0').rstrip('.')
        t=t[:i]+r+t[j:]
    raise Exception(t)
def B(ans,*errs,**kw):
    b={'expectedAnswer':ans}
    if errs: b['expectedErrors']=[{'answer':a,'label':l,'message':m} for a,l,m in errs]
    b.update(kw); return b
def V(st,vs,blanks,steps,hint,draw,conds=(),justes=None,extra=()):
    return dict(st=st,vs=vs,blanks=blanks,steps=steps,hint=hint,draw=draw,conds=list(conds),justes=justes,extra=extra)
import glob
MSG={}
for _p in glob.glob(os.path.dirname(os.path.abspath(__file__))+'/msgs-*.json'): MSG.update(json.load(open(_p)))
def M(dossier,fich,titre,desc,noeud,point,level,delay,vars_,options=None,consigne=None):
    out={'rangement':{'noeud':noeud,'point':point},
      'title':titre,'description':desc,'grades':['T_COMP'],'level':level,'delay':delay,'status':'draft','shared':{'cleanCoefficients':True},'variations':[],'testSpecs':[]}
    if options: out['options']=options
    if consigne: out['exerciseInstruction']=consigne
    for i,v in enumerate(vars_):
        out['variations'].append({'statement':v['st'],'variables':[{'name':k,'expression':e} for k,e in v['vs'].items()],'conditions':v['conds'],'blanks':v['blanks'],'correction':{'steps':v['steps']},'hint':v['hint']})
        d={k:str(x) for k,x in v['draw'].items()}
        for k,e in v['vs'].items():
            if e.startswith('eval:'): d[k]=tex(_ev(e[5:],d))
        for c in v['conds']: assert _ev(c.replace('!=','!='),d),(fich,i,c)
        manque=[k for k in v['vs'] if k not in d and k!='x']; assert not manque,(fich,i,manque)
        justes=v['justes'] or [res(b['expectedAnswer'],d) for b in v['blanks']]
        assert len(justes)==len(v['blanks']) and all(justes),(fich,i,justes)
        dd={k:x for k,x in d.items()}
        spec=lambda de,a,ex:out['testSpecs'].append({'description':de,'variationIndex':i,'variables':dd,'answers':a,'expected':ex})
        spec('juste',justes,{'status':'correct'})
        for n,b in enumerate(v['blanks']):
            for x in b.get('expectedErrors',[]):
                a=res(x['answer'],d)
                if a==justes[n]: raise Exception(('erreur = juste',fich,i,n,x['label']))
                if ';' in justes[n] and b.get('answerKind')!='intervalles': a=justes[n]+';'+a
                m=res(x['message'],d); m=MSG.get(m,m)
                spec(x['label']+(' (case %d)'%(n+1) if len(justes)>1 else ''),justes[:n]+[a]+justes[n+1:],{'status':'incorrect','expectedErrorMessage':m})
        for de,a,*st in v['extra']: spec(de,a,{'status':'correct'} if st==['ok'] else {'status':'bad_form','constraintViolations':['form']} if st else {'status':'incorrect'})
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

LIBRE={'constraints':{'form':'off','spaces':'off'}}
FC='Dérivation > fonctions composées'
# --- tableaux (signes : liste de (nom, lignes)) ---
VE='Dérivation > variations et extremums'
E0=B('')
def E(*e,**k): return B('',*e,**k)
bt=lambda c:"{{if:%s>0|bottom|top}}"%c
tb=lambda c:"{{if:%s>0|top|bottom}}"%c
i_=lambda c:"{{if:%s>0|+inf|-inf}}"%c
s_=lambda c:"{{if:%s>0|+|-}}"%c
UP='↗'; DN='↘'
def tab(domn,signes=(),var=(),nom='f(x)'):
    t="```variation\nvariable: x\ndomain: "+domn+"\n"
    for n,l in signes: t+="\nsign: "+n+"\n"+''.join('  %s\n'%x for x in l)
    if var: t+="\nvariation: "+nom+"\n"+''.join('  %s\n'%x for x in var)
    return t+"```"
def sol(t): return '\n'.join(l for l in re.sub(r'\?(?=[+\-{\d\\])','',t).split('\n') if '?flèche' not in l)
def soitT(ex,dd,cons,t,blanks,vs,dr,justes,st,h,cond=(),extra=()):
    return V(soit(ex,dd)+"\n\n"+cons+"\n\n"+t,vs,blanks,st+[sol(t)],h,dr,cond,justes,extra)
SR='sur $\\mathbb{R}$'
e='\\mathrm{e}'
def ex(p): return e+'^{ '+p+' }'
def fr(n,d): return '\\dfrac{ '+n+' }{ '+d+' }'
X={'x':'x|x'}
# --- intervalles et derivees secondes ---
DS='Convexité > dérivée seconde'; CA='Convexité > caractérisations'; PIF="Convexité > point d'inflexion"
def I(a,*errs): return B(a,*errs,answerKind='intervalles',openableBounds=True)
def g_(r): return ']-\\infty;%s]'%r
def d_(r): return '[%s;+\\infty['%r
def si(c,a,b): return '{{if:%s>0|%s|%s}}'%(c,a,b)
AUTRE="C'est l'intervalle où $f''$ a l'autre signe : convexe quand $f''(x)\\geqslant0$, concave quand $f''(x)\\leqslant0$."
OPT={'constraints':{'spaces':'off'}}
CCV="$f$ est convexe sur $?$\n\n$f$ est concave sur $?$"
def deux(c,r,*e):
    "cases « convexe » et « concave » quand f'' est du signe de c apres r"
    return [I(si(c,d_(r),g_(r)),('' or si(c,g_(r),d_(r)),'Autre côté',AUTRE),*[(si(c,d_(x),g_(x)),l,m) for x,l,m in e]),
            I(si(c,g_(r),d_(r)),(si(c,d_(r),g_(r)),'Autre côté',AUTRE),*[(si(c,g_(x),d_(x)),l,m) for x,l,m in e])]
# --- logarithme ---
LR="Logarithmes > réciproque de l'exponentielle"; LP='Logarithmes > propriétés algébriques'; LE='Logarithmes > équations et inéquations'
LC='Logarithmes > courbe'; LD='Logarithmes > dérivée'; EP='Fonction exponentielle > propriétés algébriques'
def ln(p): return '\\ln\\left('+p+'\\right)'
def co(c): return '{{if:%s==1||{{if:%s==-1|-|{{%s}}}}}}'%(c,c,c)
EE='Fonction exponentielle > équations et inéquations'
def S(a,*errs): return B(a,*errs,answerKind='intervalles')
def st_(*v): return '\\left\\{ '+' ; '.join(v)+' \\right\\}'
VIDE='\\emptyset'
def eq(f,vs,blank,steps,h,dr,cond=()): return V('$$'+f+'$$\n\n$S=?$',vs,[blank],steps,h,dr,cond)
def pe(c): return '{{if:%s==1|%s|{{if:%s==0|1|%s}}}}'%(c,e,c,ex('{{%s}}'%c if re.fullmatch(r'\w+',c) else '{{eval:%s}}'%c))
def Io(a,b): return ']'+a+';'+b+'['
# --- équations différentielles ---
ED='Équations différentielles > '
NP=ED+'y′ = f > primitives : notion'; NR=ED+'y′ = f > primitives des fonctions de référence'; NC=ED+'y′ = f > forme (v′∘u)×u′'
NF=ED+'y′ = f'; NA=ED+'y′ = ay'; NB=ED+'y′ = ay + b'; NY=ED+'y′ = ay + f'; NL=ED+'Généralités > allure des courbes'; NS=ED+'Généralités > notion de solution'
DP=']0;+\\infty['
def P(a,f,dom=None):
    "case « une primitive de f » : toute constante est acceptée, pas d'erreur prévue possible"
    k={'answerKind':'primitive','integrand':f}
    if dom: k['interval']=dom
    return B(a,**k)
def prim(f,a,vs,steps,h,dr,faux,cond=(),pos=False,fd=None,dom=None,domt=None):
    "faux : réponses refusées (description, réponse)"
    dt=domt or (R0 if pos else SR)
    return V(soit(f,dt)+"\n\nUne primitive $F$ de $f$ "+dt+" est définie par $F(x)=?$.",vs,[P(a,fd or f,dom or (DP if pos else None))],steps,h,dr,cond,None,[(l,[res(x,_draw(vs,dr))]) for l,x in faux])
def _draw(vs,dr):
    d={k:str(x) for k,x in dr.items()}
    for k,x in vs.items():
        if x.startswith('eval:'): d[k]=tex(_ev(x[5:],d))
    return d

def G(a,eq,**k): return B(a,answerKind='solution-ed',equation=eq,solutionMode='generale',**k)
def gen(eq,a,vs,steps,h,dr,faux,cond=(),dt=SR,vrai=()):
    "toutes les solutions, constante C ; faux : réponses refusées ; vrai : autres écritures admises"
    dd=_draw(vs,dr)
    return V("On considère l'équation différentielle (E) :\n\n$$"+eq+"$$\n\nEn notant $C$ une constante réelle, les solutions de (E) "+dt+" sont les fonctions $f$ définies par :\n\n$f(x)=?$",vs,[G(a,eq)],steps,h,dr,cond,None,[(l,[res(x,dd)]) for l,x in faux]+[(l,[res(x,dd)],'ok') for l,x in vrai])
def une(eq,x0,y0,a,errs,vs,steps,h,dr,cond=(),nom='f',avant='',vrai=()):
    "la solution qui vérifie une condition"
    dd=_draw(vs,dr)
    return V("On considère l'équation différentielle (E) :\n\n$$"+eq+"$$\n\n"+avant+"La solution $"+nom+"$ de (E) sur $\\mathbb{R}$ telle que $"+nom+"("+x0+")="+y0+"$ est définie par :\n\n$"+nom+"(x)=?$",vs,[B(a,*errs)],steps,h,dr,cond,None,[(l,[res(x,dd)],'ok') for l,x in vrai])
CC='C'+e+'^{ %s }'
# --- calcul intégral ---
IN='Intégration > '
NAA=IN+'Intégrale et aire > aire algébrique'; NPI=IN+"Calcul d'intégrales > positivité et inégalités"
NPR=IN+"Calcul d'intégrales > par une primitive"; NLI=IN+"Calcul d'intégrales > linéarité"; NCH=IN+"Calcul d'intégrales > relation de Chasles"
NFI=IN+"Fonction intégrale > dérivée d'une fonction intégrale"; NIP=IN+"Calcul d'intégrales > intégration par parties"; NSU=IN+"Calcul d'intégrales > suites d'intégrales"
NA2=IN+'Intégrale et aire > aire entre deux courbes'; NIA=IN+'Intégrale et aire'; NVM=IN+'Valeur moyenne'
def it(a,b,f='f(x)',v='x'): return '\\displaystyle\\int_{ %s }^{ %s }%s\\,\\mathrm{d}%s'%(a,b,f,v)
def cou(x,y,l,desc,aires=(),plus='',grille='1 ; 1',taille='moyenne'):
    "l : lignes « f(x) = … » déjà écrites"
    return '```courbe\nx: %s\ny: %s\ngrille: %s\n%s\n%s%staille: %s\ndescription: %s\n```'%(x,y,grille,'\n'.join(l),''.join('aire: %s\n'%a for a in aires),plus,taille,desc)
VX=' (valeur exacte)'
pa=lambda f:'\\left('+f+'\\right)'
def par(x): return '{{if:%s<0|\\left({{eval:%s}}\\right)|{{eval:%s}}}}'%(x,x,x)
def coef(c): return '{{if:%s==1||{{if:%s==-1|-|{{eval:%s}}}}}}'%(c,c,c)
def ev(x,f=''): return '{{eval:%s%s}}'%(x,f)
def er_(l): return [(str(i+1),a,m) for i,(a,m) in enumerate(l)]
