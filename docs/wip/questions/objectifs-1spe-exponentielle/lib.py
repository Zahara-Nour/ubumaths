import json,re,os,math
from fractions import Fraction as F
import os
RACINE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../scripts/questions/')
def _ev(x,d):
    x=x.replace('^','**').replace('&&',' and ').replace('||',' or ')
    env={k:(F(v) if re.fullmatch(r'-?\d+',str(v)) else v) for k,v in d.items()}
    env.update(abs=abs,min=min,max=max,gcd=lambda a,b:math.gcd(int(a),int(b)),
      sign=lambda a:(a>0)-(a<0),mod=lambda a,b:a%b,ln=lambda a:math.log(a),exp=lambda a:math.exp(a),e=math.e,floor=lambda a:F(math.floor(a)),round=lambda a:F(round(a)))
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
            if f and re.fullmatch(r'a\d',f): r=('%.*f'%(int(f[1]),float(r)+1e-12))
            elif isinstance(r,float): r=('%.10f'%r).rstrip('0').rstrip('.')
            elif isinstance(r,F) or isinstance(r,int):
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
_p=os.path.dirname(os.path.abspath(__file__))+'/msgs.json'; MSG=json.load(open(_p)) if os.path.exists(_p) else {}
_o=os.path.dirname(os.path.abspath(__file__))+'/ordres.json'; ORD=json.load(open(_o)) if os.path.exists(_o) else {}
def M(dossier,fich,titre,desc,noeud,point,level,delay,vars_,options=None,consigne=None):
    out={'rangement':{'noeud':'Fonctions > '+noeud,'point':point},
      'title':titre,'description':desc,'grades':['1_SPE'],'level':level,'delay':delay,'status':'draft','shared':{'cleanCoefficients':True},'variations':[],'testSpecs':[]}
    if options: out['options']=options
    if consigne: out['exerciseInstruction']=consigne
    for i,v in enumerate(vars_):
        out['variations'].append({'statement':v['st'],'variables':[{'name':k,'expression':e} for k,e in v['vs'].items()],'conditions':v['conds'],'blanks':v['blanks'],'correction':{'steps':v['steps']},'hint':v['hint']})
        d={k:str(x) for k,x in v['draw'].items()}
        for k,e in v['vs'].items():
            if e.startswith('eval:'): d[k]=tex(_ev(e[5:],d))
        for c in v['conds']: assert _ev(c.replace('!=','!='),d),(fich,i,c)
        manque=[k for k in v['vs'] if k not in d and k!='x']; assert not manque,(fich,i,manque)
        if not v['blanks']:
            # ranger / associer : l'ordre affiché du tirage est relevé par ordres.py
            del out['variations'][-1]['blanks']; v['justes']=ORD.get(fich,{}).get(str(i)) or ['0','1','2','3']; v['extra']=[(de,[v['justes'][k] for k in a]) for de,a in v['extra']]
        justes=v['justes'] or [res(b['expectedAnswer'],d) for b in v['blanks']]
        assert (len(justes)==len(v['blanks']) or not v['blanks']) and all(justes),(fich,i,justes)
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
        for de,a,*st in v['extra']: spec(de,a,{'status':'bad_form','constraintViolations':['form']} if st else {'status':'incorrect'})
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
# --- tableaux de variations, repris du logarithme ---
C20="Étudie le signe de $f'(x)$, puis complète le tableau de variations de $f$."
def tb1(z,v,s,g=None,d=None,deb="-inf",fin='+inf'):
    "extremum en z ; f' du signe de s APRES z ; g, d = limites (sinon rien)"
    var=[]
    if g: var.append(deb+': ?'+g+', '+tb(s))
    var.append(z+': ?'+v+', '+bt(s))
    if d: var.append(fin+': ?'+d+', '+tb(s))
    var+=[deb+','+z+': ?flèche',z+','+fin+': ?flèche']
    return tab(deb+', ?'+z+', '+fin,[("f'(x)",[deb+','+z+': ?'+s_('-(%s)'%s),z+': z',z+','+fin+': ?'+s_(s)])],var)
def T_(f,z,v,s,ez_,ev,vs,d,j,st,h,cond=(),lims=None,dom=SR,deb="-inf",fin='+inf'):
    "j = (z, v, s>0 ?) du tirage ; lims = ((g,errs,juste),(d,errs,juste))"
    a,b=('-','+') if j[2]>0 else ('+','-'); u,w=(DN,UP) if j[2]>0 else (UP,DN)
    if lims:
        (g,eg,jg),(dd,ed,jd)=lims
        bl=[E(*ez_),E0,E0,E(*eg),E0,E(*ev),E0,E(*ed)]; js=[j[0],a,b,jg,u,j[1],w,jd]
    else: g=dd=None; bl=[E(*ez_),E0,E0,E0,E(*ev),E0]; js=[j[0],a,b,u,j[1],w]
    return soitT(f,dom,C20,tb1(z,v,s,g,dd,deb,fin),bl,{**X,**vs},d,js,st,h,cond)
def cb(expr,desc,ind='',t='petite',x='-4 ; 6',y='-5 ; 5'): return ('```courbe\nx: %s\ny: %s\ngrille: 1 ; 1\nf(x) = %s   bleu\ntaille: %s\ndescription: %s\n```'%(x,y,expr,t,desc)).replace('\n','\n'+ind)
def ch4(l): return '````choix\n'+'\n'.join('- '+cb(a,b,'  ') for a,b in l)+'\n````'
