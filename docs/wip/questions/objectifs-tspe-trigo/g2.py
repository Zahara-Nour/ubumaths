from lib import *
D='tspe-objectifs-trigo-resoudre'
N6=[2,3,4,8,9,10]; N3=[2,3,4]; NS=[2,3,4,-2,-3,-4]
R_={2:'\\sqrt{3}',3:'\\sqrt{2}',4:'1'}
cv=lambda n:('' if n<6 else '-')+'\\dfrac{%s}{2}'%R_[min(n,12-n)]          # cos(n pi/12)
sv=lambda n:('' if n>0 else '-')+'\\dfrac{%s}{2}'%R_[6-abs(n)]             # sin(n pi/12)
ci=lambda n:('-' if n<6 else '+')+R_[min(n,12-n)]                          # 2cos x + ci(n) = 0
sg=lambda n:('-' if n>0 else '+')+R_[6-abs(n)]
def A(ns,f): return sel('n',{n:(pf(f(n),12) if not callable(f(n)) else '') for n in ns})
def T(ns,f): return sel('n',{n:f(n) for n in ns})
def E_(ns,*fs): return st_(*[A(ns,f) for f in fs])                        # ensemble fini de n -> douziemes
IP='\\left]-\\pi\\,;\\pi\\right]'; I2='\\left[0\\,;2\\pi\\right['; IF='\\left[-\\pi\\,;\\pi\\right]'; IG='\\left[0\\,;2\\pi\\right]'; I0='\\left[0\\,;\\pi\\right]'
def cercle(eq,angles,arc=False,pos=False): return "```trig\npreset: custom\nangles: %s\nequation: %s\nmode: %s\nmesures: %s\n```"%(angles,eq,'arc' if arc else 'points','0-2pi' if pos else 'principales')
aff=lambda s:s.replace(' ; ','\\,;')
def rs(I,e_,vs,blank,steps,h,dr,cond=(),mot="l'équation"): return V("Résous dans $"+I+"$ "+mot+" $"+e_+"$.\n\n$S=?$",vs,[blank],steps,h,dr,cond)
PM=lambda ns:T(ns,lambda n:'\\pi-'+pf(n,12) if n>0 else '\\pi-\\left('+pf(n,12)+'\\right)')
def pt(n):   # angle reduit pour le bloc trig : l'etiquette reprend l'ecriture
    f=F(n,12); a,d=abs(f.numerator),f.denominator
    if a==0: return '0'
    return ('-' if n<0 else '')+('' if a==1 else '%d*'%a)+'pi'+('' if d==1 else '/%d'%d)
def gd(t):   # grands crochets
    return '\\cup '.join(('\\left'+m.strip()[0]+m.strip()[1:-1]+'\\right'+m.strip()[-1]) for m in t.split('\\cup'))
nv=lambda ns:{'n':'|'.join(map(str,ns))}
# --- O8 ---
T8="Résoudre cos x = a ou sin x = a sur un intervalle : cas %d"
H8c="Trace le cercle : $\\cos x$ est l'abscisse du point. Deux points du cercle ont la même abscisse, l'un au-dessus de l'axe, l'autre en dessous."
H8s="Trace le cercle : $\\sin x$ est l'ordonnée du point. Deux points du cercle ont la même ordonnée, l'un à droite de l'axe vertical, l'autre à gauche."
UNE="Il manque une solution : la droite tracée sur le cercle le coupe en deux points."
HORS="Cette valeur n'est pas dans l'intervalle demandé : ajoute ou retire un tour, $2\\pi$."
FS="$\\pi-x$ a le même sinus que $x$, pas le même cosinus. Pour le cosinus, le second point est celui de $-x$."
FC_="$-x$ a le même cosinus que $x$, pas le même sinus. Pour le sinus, le second point est celui de $\\pi-x$."
SGN="Vérifie le signe : regarde de quel côté du cercle se trouvent les points."
def eqcos(I,form,ns,dr,iso=False,pos=False):
    a=lambda n:n; m=(lambda n:24-n) if pos else (lambda n:-n); s=[a,m]
    err=[(E_(ns,a),'Une seule solution',UNE),(E_(ns,a,lambda n:12-n),'Formule du sinus',FS)]
    if pos: err.append((E_(ns,lambda n:-n,a),"Hors de l'intervalle",HORS))
    else: err.append((E_(ns,lambda n:n-12,lambda n:12-n),'Signe',SGN))
    return rs(I,form,nv(ns),S(E_(ns,*(s if pos else s[::-1])),*err),
     (["On isole le cosinus : $\\cos x="+T(ns,cv)+"$."] if iso else [])+["Les points du cercle d'abscisse $"+T(ns,cv)+"$ sont associés à $"+A(ns,a)+"$ et à $-"+A(ns,a)+"$.",
      cercle('cos(x) = cos({{n}}*pi/12)',T(ns,lambda n:pt(m(n))+', '+pt(n)),pos=pos)]
      +(["Dans $"+I+"$, on remplace $-"+A(ns,a)+"$ par $"+A(ns,m)+"$ : $S="+E_(ns,a,m)+"$."] if pos else ["Les deux sont dans $"+I+"$ : $S="+E_(ns,m,a)+"$."]),H8c,dr)
M(D,'O8a-equation-avec-cos',T8%1,"Équation avec cosinus.",TE,'TSPE-457',1,75,[
 eqcos(IP,'\\cos x='+T(N6,cv),N6,{'n':8}),eqcos(I2,'\\cos x='+T(N6,cv),N6,{'n':4},pos=True),
 eqcos(IP,'2\\cos x'+T(N6,ci)+'=0',N6,{'n':9},iso=True),eqcos(I2,'2\\cos x'+T(N6,ci)+'=0',N6,{'n':10},iso=True,pos=True)])
def eqsin(I,form,ns,dr,iso=False,pos=False):
    if pos: s=[lambda n:n if n>0 else 12-n,lambda n:12-n if n>0 else 24+n]
    else: s=[lambda n:n if n>0 else -12-n,lambda n:12-n if n>0 else n]
    un=lambda n:n%24 if pos else n
    err=[(E_(ns,un),'Une seule solution',UNE),(E_(ns,un,(lambda n:(-n)%24) if pos else (lambda n:-n)),'Formule du cosinus',FC_)]
    if not pos: err.append((E_(ns,lambda n:-n if n<0 else -12+n,lambda n:12+n if n<0 else -n),'Signe',SGN))
    st=(["On isole le sinus : $\\sin x="+T(ns,sv)+"$."] if iso else [])+["Les points du cercle d'ordonnée $"+T(ns,sv)+"$ sont associés à $"+A(ns,lambda n:n)+"$ et à $"+PM(ns)+"="+A(ns,lambda n:12-n)+"$.",
      cercle('sin(x) = sin({{n}}*pi/12)',T(ns,lambda n:pt(s[0](n))+', '+pt(s[1](n))),pos=pos),"Dans $"+I+"$, on obtient $S="+E_(ns,*s)+"$."]
    return rs(I,form,nv(ns),S(E_(ns,*s),*err),st,H8s,dr)
M(D,'O8b-equation-avec-sin',T8%2,"Équation avec sinus.",TE,'TSPE-457',1,75,[
 eqsin(IP,'\\sin x='+T(NS,sv),NS,{'n':-2}),eqsin(I2,'\\sin x='+T(NS,sv),NS,{'n':-4},pos=True),
 eqsin(IP,'2\\sin x'+T(NS,sg)+'=0',NS,{'n':3},iso=True),eqsin(I2,'2\\sin x'+T(NS,sg)+'=0',NS,{'n':-3},iso=True,pos=True)])
Z={'z':'1'}; z1={'z':1}
def part(I,e_,r,errs,st,h,eqn=None,ang=None,pos=False,vs=Z,dr=z1): return rs(I,e_,vs,S(r,*errs),st[:1]+([cercle(eqn,ang,pos=pos)] if ang else [])+st[1:],h,dr)
HP="Place sur le cercle le point, ou les points, qui conviennent. Un cosinus et un sinus restent toujours entre $-1$ et $1$."
p=lambda *l:st_(*[pf(k,12) for k in l])
UN_="Un seul point du cercle convient."
def vide(f,e_,val,vs,dr,u,I=IP): return rs(I,e_,vs,S('\\varnothing',(st_('0'),'{0} au lieu de ∅',"L'ensemble qui contient seulement $0$ n'est pas vide : l'ensemble vide s'écrit $\\varnothing$."),(u,"Tout l'intervalle","Pour tout $x$, $-1\\leqslant\\"+f+" x\\leqslant1$ : aucun réel ne convient.")),["L'équation s'écrit $\\"+f+" x="+val+"$.","Pour tout $x$, $-1\\leqslant\\"+f+" x\\leqslant1$ : l'équation n'a pas de solution."],HP,dr)
M(D,'O8c-cas-particuliers',T8%3,"Valeurs 0, 1, −1, ou aucune solution.",TE,'TSPE-457',1,60,[
 part(I2,'\\cos x=0',p(6,18),[(p(6),'Une seule solution',UNE),(p(0,12),'Zéros du sinus',"C'est le sinus qui vaut $0$ en $0$ et en $\\pi$ : pour le cosinus, cherche les points d'abscisse $0$.")],["Les points d'abscisse $0$ sont tout en haut et tout en bas du cercle.","$S="+p(6,18)+"$."],HP,'cos(x) = 0','pi/2, 3*pi/2',True),
 part(I2,'\\cos x=-1',p(12),[(p(18),'Point du bas',"Le point du bas a pour abscisse $0$, et pour ordonnée $-1$."),(p(-12,12),'−π en trop',"$-\\pi$ n'est pas dans l'intervalle demandé, et il correspond au même point que $\\pi$.")],["Le point d'abscisse $-1$ est tout à gauche du cercle.",UN_+" $S="+p(12)+"$."],HP,'cos(x) = -1','pi',True),
 part(I2,'\\cos x=1',p(0),[(st_('0','2\\pi'),'2π en trop',"$2\\pi$ n'est pas dans $"+I2+"$, et il correspond au même point que $0$."),(p(6),'Point du haut',"Le point du haut a pour abscisse $0$, et pour ordonnée $1$.")],["Le point d'abscisse $1$ est tout à droite du cercle.",UN_+" $S="+p(0)+"$."],HP,'cos(x) = 1','0',True),
 part(IP,'\\sin x=0',p(0,12),[(p(0),'Une seule solution',UNE),(p(-6,6),'Zéros du cosinus',"C'est le cosinus qui vaut $0$ en ces réels : pour le sinus, cherche les points d'ordonnée $0$."),(p(-12,0,12),'−π en trop',"$-\\pi$ n'est pas dans $"+IP+"$ : le crochet est ouvert en $-\\pi$.")],["Les points d'ordonnée $0$ sont tout à droite et tout à gauche du cercle.","$-\\pi$ est exclu de l'intervalle : $S="+p(0,12)+"$."],HP,'sin(x) = 0','0, pi'),
 part(IP,'\\sin x=1',p(6),[(p(0),'Point de droite',"Le point associé à $0$ a pour ordonnée $0$, et pour abscisse $1$."),(p(-6,6),'Signe',"En $-\\dfrac{\\pi}{2}$, le sinus vaut $-1$.")],["Le point d'ordonnée $1$ est tout en haut du cercle.",UN_+" $S="+p(6)+"$."],HP,'sin(x) = 1','pi/2'),
 part(IP,'\\sin x=-1',p(-6),[(p(18),"Hors de l'intervalle",HORS),(p(12),'Point de gauche',"Le point associé à $\\pi$ a pour ordonnée $0$, et pour abscisse $-1$."),(p(6),'Signe',"En $\\dfrac{\\pi}{2}$, le sinus vaut $1$.")],["Le point d'ordonnée $-1$ est tout en bas du cercle.",UN_+" $S="+p(-6)+"$."],HP,'sin(x) = -1','-pi/2'),
 vide('cos','2\\cos x{{b;+}}=0','{{eval:-b/2}}',{'b':'3|5|7|-3|-5|-7'},{'b':-3},']-\\pi;\\pi]'),
 vide('sin','\\sin x=\\sqrt{ {{k}} }','\\sqrt{ {{k}} }',{'k':'2|3|5'},{'k':3},']-\\pi;\\pi]')])
# --- O9 ---
def reels(f,form,ns,b1,b2,dr,iso=False):
    c=f=='cos'; val=cv if c else sv
    if c and 6 in ns: val=lambda n:'0' if n==6 else cv(n)
    v=T(ns,val); a=A(ns,lambda n:n); m=A(ns,b2)
    e1=[(A(ns,(lambda n:12-n) if c else (lambda n:-n)),'Signe',SGN)]
    e2=[(A(ns,(lambda n:12-n) if c else (lambda n:-n)),'Formule du sinus' if c else 'Formule du cosinus',FS if c else FC_)]
    return V("Les solutions de l'équation $"+form+"$ sont les réels $x=?+2k\\pi$ et $x=?+2k\\pi$, où $k$ est un entier relatif. Dans la première case, écris la valeur qui est dans $"+b1+"$.",nv(ns),
     [B(a,*e1),B(m,*e2,angleModulo='2pi')],(["On isole : $\\"+f+" x="+v+"$."] if iso else [])+["Dans $"+b1+"$, $\\"+f+" x="+v+"$ pour $x="+a+"$.","Le second point du cercle est associé à $"+("-"+a if c else PM(ns)+"="+m)+"$.","Ajouter un nombre entier de tours redonne les mêmes points : $x="+a+"+2k\\pi$ et $x="+m+"+2k\\pi$, avec $k\\in\\mathbb{Z}$."],H8c if c else H8s,dr)
N7=[2,3,4,6,8,9,10]; Q='\\left[-\\dfrac{\\pi}{2}\\,;\\dfrac{\\pi}{2}\\right]'
T9="Résoudre cos x = a ou sin x = a dans ℝ : cas %d"
M(D,'O9a-toutes-les-solutions-avec-cos',T9%1,"Équation avec cosinus, solutions à écrire.",TE,'TSPE-457',2,90,[
 reels('cos','\\cos x='+T(N7,lambda n:'0' if n==6 else cv(n)),N7,I0,lambda n:-n,{'n':4}),reels('cos','2\\cos x'+T(N6,ci)+'=0',N6,I0,lambda n:-n,{'n':9},True)])
M(D,'O9b-toutes-les-solutions-avec-sin',T9%2,"Équation avec sinus, solutions à écrire.",TE,'TSPE-457',2,90,[
 reels('sin','\\sin x='+T(NS,sv),NS,Q,lambda n:12-n,{'n':-2}),reels('sin','2\\sin x'+T(NS,sg)+'=0',NS,Q,lambda n:12-n,{'n':3},True)])
# --- O10 --- (solutions en 24e ou 36e de pi)
def Ed(ns,d,*fs): return st_(*[sel('n',{n:pf(f(n),d) for n in ns}) for f in fs])
H10="Pose $X=2x$ et écris toutes les solutions de l'équation en $X$, avec $2k\\pi$. Divise ensuite tout par $2$, puis garde les valeurs dans l'intervalle."
H103="Pose $X=3x$ et écris toutes les solutions de l'équation en $X$, avec $2k\\pi$. Divise ensuite tout par $3$, puis garde les valeurs dans l'intervalle."
PER="Divise aussi $2k\\pi$ par le coefficient de $x$ : cela ajoute des solutions dans l'intervalle."
DIV="Ce sont les valeurs de $%dx$ : divise-les pour trouver $x$."
M(D,'O10a-equation-avec-cos-de-2x',"Résoudre une équation comme cos(2x) = a : cas 1","Équation avec cosinus.",TE,'TSPE-457',3,120,[
 rs(I2,'\\cos\\left(2x\\right)='+T(N6,cv),nv(N6),S(Ed(N6,24,lambda n:n,lambda n:24-n,lambda n:24+n,lambda n:48-n),(Ed(N6,24,lambda n:n,lambda n:48-n),'Deux solutions au lieu de quatre',PER),(Ed(N6,12,lambda n:n,lambda n:24-n),'Division oubliée',DIV%2)),
  ["$2x="+A(N6,lambda n:n)+"+2k\\pi$ ou $2x=-"+A(N6,lambda n:n)+"+2k\\pi$.","On divise par $2$ : $x="+T(N6,lambda n:pf(n,24))+"+k\\pi$ ou $x=-"+T(N6,lambda n:pf(n,24))+"+k\\pi$.","Dans $"+I2+"$ : $S="+Ed(N6,24,lambda n:n,lambda n:24-n,lambda n:24+n,lambda n:48-n)+"$."],H10,{'n':4}),
 rs(I0,'2\\cos\\left(2x\\right)'+T(N6,ci)+'=0',nv(N6),S(Ed(N6,24,lambda n:n,lambda n:24-n),(Ed(N6,24,lambda n:n),'Une seule solution',PER),(Ed(N6,12,lambda n:n),'Division oubliée',DIV%2),(Ed(N6,24,lambda n:12-n,lambda n:12+n),'Signe',SGN)),
  ["$\\cos\\left(2x\\right)="+T(N6,cv)+"$, donc $2x="+A(N6,lambda n:n)+"+2k\\pi$ ou $2x=-"+A(N6,lambda n:n)+"+2k\\pi$.","On divise par $2$ : $x="+T(N6,lambda n:pf(n,24))+"+k\\pi$ ou $x=-"+T(N6,lambda n:pf(n,24))+"+k\\pi$.","Dans $"+I0+"$ : $S="+Ed(N6,24,lambda n:n,lambda n:24-n)+"$."],H10,{'n':8}),
 rs(I0,'\\cos\\left(3x\\right)='+T(N6,cv),nv(N6),S(Ed(N6,36,lambda n:n,lambda n:24-n,lambda n:24+n),(Ed(N6,36,lambda n:n),'Une seule solution',PER),(Ed(N6,12,lambda n:n),'Division oubliée',DIV%3)),
  ["$3x="+A(N6,lambda n:n)+"+2k\\pi$ ou $3x=-"+A(N6,lambda n:n)+"+2k\\pi$.","On divise par $3$ : $x="+T(N6,lambda n:pf(n,36))+"+\\dfrac{2k\\pi}{3}$ ou $x=-"+T(N6,lambda n:pf(n,36))+"+\\dfrac{2k\\pi}{3}$.","Dans $"+I0+"$ : $S="+Ed(N6,36,lambda n:n,lambda n:24-n,lambda n:24+n)+"$."],H103,{'n':4})])
M(D,'O10b-equation-avec-sin-de-2x',"Résoudre une équation comme cos(2x) = a : cas 2","Équation avec sinus.",TE,'TSPE-457',3,120,[
 rs(I2,'\\sin\\left(2x\\right)='+T(N3,sv),nv(N3),S(Ed(N3,24,lambda n:n,lambda n:12-n,lambda n:24+n,lambda n:36-n),(Ed(N3,24,lambda n:n,lambda n:12-n),'Deux solutions au lieu de quatre',PER),(Ed(N3,12,lambda n:n,lambda n:12-n),'Division oubliée',DIV%2)),
  ["$2x="+A(N3,lambda n:n)+"+2k\\pi$ ou $2x="+A(N3,lambda n:12-n)+"+2k\\pi$.","On divise par $2$ : $x="+T(N3,lambda n:pf(n,24))+"+k\\pi$ ou $x="+T(N3,lambda n:pf(12-n,24))+"+k\\pi$.","Dans $"+I2+"$ : $S="+Ed(N3,24,lambda n:n,lambda n:12-n,lambda n:24+n,lambda n:36-n)+"$."],H10,{'n':2}),
 rs(I0,'2\\sin\\left(2x\\right)'+T(N3,lambda n:sg(-n))+'=0',nv(N3),S(Ed(N3,24,lambda n:12+n,lambda n:24-n),(Ed(N3,24,lambda n:n,lambda n:12-n),'Signe',SGN),(Ed(N3,12,lambda n:12+n,lambda n:24-n),'Division oubliée',DIV%2),(Ed(N3,24,lambda n:n-12,lambda n:-n),"Hors de l'intervalle","Ces valeurs ne sont pas dans l'intervalle demandé : ajoute $\\pi$, la moitié de $2\\pi$.")),
  ["$\\sin\\left(2x\\right)="+T(N3,lambda n:sv(-n))+"$, donc $2x="+A(N3,lambda n:12+n)+"+2k\\pi$ ou $2x="+A(N3,lambda n:24-n)+"+2k\\pi$.","On divise par $2$ : $x="+T(N3,lambda n:pf(12+n,24))+"+k\\pi$ ou $x="+T(N3,lambda n:pf(24-n,24))+"+k\\pi$.","Dans $"+I0+"$ : $S="+Ed(N3,24,lambda n:12+n,lambda n:24-n)+"$."],H10,{'n':3}),
 rs(I2,'\\sin\\left(2x\\right)=1',Z,S(st_(pf(1,4),pf(5,4)),(st_(pf(1,4)),'Une seule solution',PER),(st_(pf(1,2)),'Division oubliée',DIV%2)),
  ["$2x=\\dfrac{\\pi}{2}+2k\\pi$, donc $x=\\dfrac{\\pi}{4}+k\\pi$.","Dans $"+I2+"$ : $S="+st_(pf(1,4),pf(5,4))+"$."],H10,z1),
 rs(I2,'\\sin\\left(2x\\right)=0',Z,S(st_('0',pf(1,2),'\\pi',pf(3,2)),(st_('0','\\pi'),'Deux solutions au lieu de quatre',PER),(st_('0',pf(1,2)),'Un seul demi-tour',PER)),
  ["$2x=k\\pi$, donc $x=\\dfrac{k\\pi}{2}$.","Dans $"+I2+"$ : $S="+st_('0',pf(1,2),'\\pi',pf(3,2))+"$."],H10,z1)])
# --- O11 --- (2X - s)(X - k) = 2X² - (2k+s)X + sk
H11="Pose $X=\\%s x$, résous l'équation du second degré en $X$, puis cherche les $x$ pour chaque valeur de $X$ comprise entre $-1$ et $1$."
Q4={1:(1,1,'-3','+1'),2:(-1,1,'-','-1'),3:(1,-1,'+','-1'),4:(-1,-1,'+3','+1')}   # m -> s,k,coef X,constante
SC={(1,1):(-4,0,4),(-1,1):(-8,0,8),(1,-1):(-4,4,12),(-1,-1):(-8,8,12)}; SS={(1,1):(2,6,10),(-1,1):(6,14,22),(1,-1):(2,10,18),(-1,-1):(14,18,22)}
dm=lambda s:'\\dfrac{1}{2}' if s>0 else '-\\dfrac{1}{2}'
f4=lambda f:sel('m',{m:f(*v) for m,v in Q4.items()}); ens=lambda t:st_(*[pf(k,12) for k in t])
def sd(f,x='x'): return '2\\%s^2 %s'%(f,x)+f4(lambda s,k,b,c:b)+'\\%s %s'%(f,x)+f4(lambda s,k,b,c:c)
SX="2X^2"+f4(lambda s,k,b,c:b)+"X"+f4(lambda s,k,b,c:c)
OUBL="Il manque les solutions d'une des deux valeurs de $X$."
def deg(f):
    c=f=='cos'; TB=SC if c else SS; I=IP if c else I2
    demi=lambda s,k,b,cc:st_(*[pf(j,12) for j in TB[(s,k)] if j not in ((0,12) if c else (6,18))])
    return rs(I,sd(f)+'=0',{'m':'1..4'},S(f4(lambda s,k,b,cc:ens(TB[(s,k)])),(f4(demi),'Une valeur de X oubliée',OUBL),(f4(lambda s,k,b,cc:ens(TB[(-s,-k)])),'Signes des racines',"Vérifie les signes des deux valeurs de $X$ en les remplaçant dans l'équation.")),
     ["Avec $X=\\"+f+" x$ : $"+SX+"=0$, dont les racines sont $"+f4(lambda s,k,b,cc:dm(s))+"$ et $"+f4(lambda s,k,b,cc:str(k))+"$.",
      "$\\"+f+" x="+f4(lambda s,k,b,cc:dm(s))+"$ donne "+f4(lambda s,k,b,cc:'$'+'$ et $'.join(pf(j,12) for j in TB[(s,k)] if j not in ((0,12) if c else (6,18)))+'$')+" ; $\\"+f+" x="+f4(lambda s,k,b,cc:str(k))+"$ donne $"+f4(lambda s,k,b,cc:pf([j for j in TB[(s,k)] if j in ((0,12) if c else (6,18))][0],12))+"$.",
      "$S="+f4(lambda s,k,b,cc:ens(TB[(s,k)]))+"$."],H11%f,{'m':2})
T11="Résoudre une équation du second degré en cos x ou en sin x : cas %d"
s2=lambda a,b:'{{if:s==1|%s|%s}}'%(a,b)
M(D,'O11a-deux-valeurs-possibles',T11%1,"Les deux valeurs de X conviennent.",TE,'TSPE-457',3,150,[deg('cos'),deg('sin'),
 rs(IP,'2\\cos^2 x'+s2('-','+')+'\\cos x=0',{'s':'1|-1'},S(s2(ens((-6,-4,4,6)),ens((-8,-6,6,8))),(s2(ens((-4,4)),ens((-8,8))),'Division par cos x',"On ne divise pas par $\\cos x$, qui peut être nul : factorise par $\\cos x$."),(s2(ens((-8,-6,6,8)),ens((-6,-4,4,6))),'Signe',"Vérifie le signe de la seconde valeur de $\\cos x$.")),
  ["On factorise : $\\cos x\\left(2\\cos x"+s2('-','+')+"1\\right)=0$.","$\\cos x=0$ donne $"+pf(-1,2)+"$ et $"+pf(1,2)+"$ ; $\\cos x="+s2('','-')+"\\dfrac{1}{2}$ donne $"+s2(pf(-1,3),pf(-2,3))+"$ et $"+s2(pf(1,3),pf(2,3))+"$.","$S="+s2(ens((-6,-4,4,6)),ens((-8,-6,6,8)))+"$."],"Factorise par $\\cos x$ : un produit est nul quand un de ses facteurs est nul.",{'s':1})])
def degi(f):
    c=f=='cos'; I=IP if c else I2; r=s2(ens((-4,4)),ens((-8,8))) if c else s2(ens((2,10)),ens((14,22))); o=s2(ens((-8,8)),ens((-4,4))) if c else s2(ens((14,22)),ens((2,10)))
    return rs(I,'2\\%s^2 x{{eval:-(2*k+s);+}}\\%s x{{eval:s*k;+}}=0'%(f,f),{'s':'1|-1','k':'2|3|-2|-3'},S(r,('\\varnothing','Tout rejeté',"L'autre valeur de $X$ est comprise entre $-1$ et $1$ : elle donne des solutions."),(o,'Signe des racines',"Vérifie le signe de la valeur de $X$ en la remplaçant dans l'équation."),(s2(ens((4,)) if c else ens((2,)),ens((8,)) if c else ens((14,))),'Une seule solution',UNE)),
     ["Avec $X=\\"+f+" x$ : $2X^2{{eval:-(2*k+s);+}}X{{eval:s*k;+}}=0$, dont les racines sont $"+s2(dm(1),dm(-1))+"$ et ${{k}}$.","$\\"+f+" x={{k}}$ est impossible : on écarte cette valeur.","$\\"+f+" x="+s2(dm(1),dm(-1))+"$ donne $S="+r+"$."],H11%f,{'s':1,'k':2})
M(D,'O11b-une-valeur-a-ecarter',T11%2,"Une valeur de X hors de [−1 ; 1].",TE,'TSPE-457',3,150,[degi('cos'),degi('sin'),
 rs(IP,'\\cos^2 x{{eval:-(j+k);+}}\\cos x{{eval:j*k;+}}=0',{'j':'-5..-2','k':'2..5'},S('\\varnothing',(st_('{{j}}','{{k}}'),'Valeurs de X',"${{j}}$ et ${{k}}$ sont les valeurs de $X=\\cos x$, pas celles de $x$."),(st_('0'),'{0} au lieu de ∅',"L'ensemble qui contient seulement $0$ n'est pas vide : l'ensemble vide s'écrit $\\varnothing$.")),
  ["Avec $X=\\cos x$ : $X^2{{eval:-(j+k);+}}X{{eval:j*k;+}}=0$, dont les racines sont ${{j}}$ et ${{k}}$.","Un cosinus reste entre $-1$ et $1$ : aucune des deux valeurs ne convient, l'équation n'a pas de solution."],H11%'cos',{'j':-2,'k':4},['abs(j+k) > 1'])])
def pasd(f):
    c=f=='cos'; TB=SC if c else SS; I=IP if c else I2
    lo=lambda s,k:min(F(s,2),F(k)); hi=lambda s,k:max(F(s,2),F(k))
    SR_="Remplace $X$ par ta valeur dans l'équation : tu dois trouver $0$."
    return V("On veut résoudre dans $"+I+"$ l'équation $"+sd(f)+"=0$.\n\nOn pose $X=\\"+f+" x$. L'équation devient $"+SX+"=0$.\n\nSes racines, dans l'ordre croissant : $X_1=?$ et $X_2=?$\n\nLes solutions de l'équation de départ : $S=?$",{'m':'1..4'},
     [B(f4(lambda s,k,b,cc:tex(lo(s,k))),(f4(lambda s,k,b,cc:tex(-lo(s,k))),'Signe',SR_)),B(f4(lambda s,k,b,cc:tex(hi(s,k))),(f4(lambda s,k,b,cc:tex(-hi(s,k))),'Signe',SR_)),
      S(f4(lambda s,k,b,cc:ens(TB[(s,k)])),(f4(lambda s,k,b,cc:st_(*[pf(j,12) for j in TB[(s,k)] if j not in ((0,12) if c else (6,18))])),'Une valeur de X oubliée',OUBL))],
     ["Les racines de $"+SX+"$ sont $"+f4(lambda s,k,b,cc:tex(lo(s,k)))+"$ et $"+f4(lambda s,k,b,cc:tex(hi(s,k)))+"$.","Les deux sont entre $-1$ et $1$ : on cherche sur le cercle les $x$ pour chacune.","$S="+f4(lambda s,k,b,cc:ens(TB[(s,k)]))+"$."],H11%f,{'m':1})
M(D,'O11p-pas-a-pas',"Résoudre une équation du second degré en cos x ou en sin x : pas à pas","Trois étapes guidées.",TE,'TSPE-457',2,150,[pasd('cos'),pasd('sin')])
# --- O12, O13 ---
CMP={'>=':('\\geqslant','[',']'),'<=':('\\leqslant','[',']'),'>':('>',']','['),'<':('<',']','[')}
BO="Regarde si l'inégalité est stricte ou large : les bornes où il y a égalité %s."
def ine(f,I,op,ns,morceaux,dr,errs,iso=False):
    """morceaux : liste de (g, d) en douziemes, None = borne de I"""
    c=f=='cos'; val=cv if c else sv; sym,o,fe=CMP[op]; dI=(-12,12) if I==IF else (0,24)
    def itv(l,o,fe): return '\\cup'.join(('[' if g is None else o)+(pf(dI[0],12) if g is None else A(ns,g))+';'+(pf(dI[1],12) if d is None else A(ns,d))+(']' if d is None else fe) for g,d in l)
    r=itv(morceaux,o,fe); inv={'[':']',']':'['}
    # complementaire
    comp=[(None,morceaux[0][0]),(morceaux[0][1],None)] if len(morceaux)==1 else [(morceaux[0][1],morceaux[1][0])]
    tot={'errs':[(itv(comp,o,fe),'Mauvais arc',"Ce sont les $x$ pour lesquels $\\"+f+" x$ est "+('plus petit' if op[0]=='>' else 'plus grand')+" : prends l'autre arc du cercle."),
      (itv(morceaux,inv[o],inv[fe]),'Bornes',BO%('sont solutions' if '=' in op else 'ne sont pas solutions'))]}['errs']+[(itv(l,o,fe),lab,m) for l,lab,m in errs]
    lhs=('2\\'+f+' x'+T(ns,ci if c else sg)+sym+'0') if iso else '\\'+f+' x'+sym+T(ns,val)
    an=T(ns,lambda n:', '.join(pt(h(n)) for m in morceaux for h in m if h))
    if len(morceaux)==2: an+=', '+('pi' if I==IF else '0')
    ou=('à droite' if op[0]=='>' else 'à gauche') if c else ('au-dessus' if op[0]=='>' else 'en dessous')
    st=(["On isole : $\\"+f+" x"+sym+T(ns,val)+"$."] if iso else [])+["Sur le cercle, on garde les points situés "+ou+" de la droite "+("verticale d'abscisse" if c else "horizontale d'ordonnée")+" $"+T(ns,val)+"$.",
      cercle(f+'(x) '+op+' '+f+'({{n}}*pi/12)',an,True,I!=IF),"$S="+gd(itv(morceaux,o,fe))+"$."]
    return rs(I,lhs,nv(ns),S(r,*tot),st,"Résous d'abord l'équation : place les deux points sur le cercle. Repère ensuite l'arc où $\\"+f+" x$ est assez "+('grand' if op[0]=='>' else 'petit')+", puis lis-le dans l'intervalle demandé.",dr,mot="l'inéquation")
i_n=lambda n:n; m_n=lambda n:-n; c_n=lambda n:24-n
MOI="L'arc passe par un bout de l'intervalle : il donne deux morceaux."
EXC=lambda l,lab='Un seul morceau',m=MOI:(l,lab,m)
T12="Résoudre une inéquation avec cos : cas %d"
CF=lambda f,l:(l,'Sinus et cosinus échangés',"$\\"+f+" x$ se lit sur l'axe des "+('abscisses' if f=='cos' else 'ordonnées')+" : trace une droite "+('verticale' if f=='cos' else 'horizontale')+".")
MOIT="L'arc continue de l'autre côté de l'axe des abscisses : utilise la symétrie."
M(D,'O12a-solutions-en-un-intervalle',T12%1,"Solutions en un seul intervalle.",TI,'TSPE-458',2,90,[
 ine('cos',IF,'>=',N6,[(m_n,i_n)],{'n':4},[EXC([(None,i_n)],'Borne gauche oubliée',"Avant $-"+A(N6,i_n)+"$, le cosinus est trop petit : l'arc a deux bouts.")]),
 ine('cos',IF,'>',N6,[(m_n,i_n)],{'n':9},[],True),
 ine('cos',IG,'<=',N6,[(i_n,c_n)],{'n':8},[EXC([(i_n,lambda n:12)],'Moitié du haut seulement',MOIT)]),
 ine('cos',IG,'<',N6,[(i_n,c_n)],{'n':3},[EXC([(i_n,lambda n:12)],'Moitié du haut seulement',MOIT)],True)])
M(D,'O12b-solutions-en-deux-intervalles',T12%2,"Solutions en deux intervalles.",TI,'TSPE-458',2,90,[
 ine('cos',IF,'<=',N6,[(None,m_n),(i_n,None)],{'n':4},[EXC([(i_n,None)])]),
 ine('cos',IF,'<',N6,[(None,m_n),(i_n,None)],{'n':9},[EXC([(i_n,None)])],True),
 ine('cos',IG,'>',N6,[(None,i_n),(c_n,None)],{'n':8},[EXC([(None,i_n)])]),
 ine('cos',IG,'>=',N6,[(None,i_n),(c_n,None)],{'n':2},[EXC([(None,i_n)])],True)])
T13="Résoudre une inéquation avec sin : cas %d"
s_n=lambda n:12-n; Nm=[-2,-3,-4]
PMA="Le second point de même sinus est celui de $\\pi-x$, pas la fin de l'intervalle."
M(D,'O13a-solutions-en-un-intervalle',T13%1,"Solutions en un seul intervalle.",TI,'TSPE-458',2,90,[
 ine('sin',IF,'>=',N3,[(i_n,s_n)],{'n':2},[CF('sin',[(m_n,i_n)]),EXC([(i_n,None)],'π − x oublié',PMA)]),
 ine('sin',IF,'<',Nm,[(lambda n:-12-n,i_n)],{'n':-3},[EXC([(None,i_n)],'Second point oublié',PMA)],True),
 ine('sin',IG,'>',N3,[(i_n,s_n)],{'n':4},[EXC([(i_n,None)],'π − x oublié',PMA)],True),
 ine('sin',IG,'<=',Nm,[(lambda n:12-n,lambda n:24+n)],{'n':-2},[EXC([(lambda n:12-n,None)],'Second point oublié',PMA)])])
M(D,'O13b-solutions-en-deux-intervalles',T13%2,"Solutions en deux intervalles.",TI,'TSPE-458',2,90,[
 ine('sin',IF,'<=',N3,[(None,i_n),(s_n,None)],{'n':2},[EXC([(None,i_n)])]),
 ine('sin',IF,'>',Nm,[(None,lambda n:-12-n),(i_n,None)],{'n':-4},[EXC([(i_n,None)])],True),
 ine('sin',IG,'<',N3,[(None,i_n),(s_n,None)],{'n':3},[EXC([(None,i_n)])],True),
 ine('sin',IG,'>=',Nm,[(None,lambda n:12-n),(lambda n:24+n,None)],{'n':-2},[EXC([(None,lambda n:12-n)])])])
# --- O14 ---
IDEM="C'est l'ensemble où l'expression est du signe contraire."
QS="Sur $%s$, on étudie le signe de l'expression $A(x)=%s$.\n\n$A(x)>0$ pour $x\\in ?$\n\n$A(x)<0$ pour $x\\in ?$"
BZ="En cette borne, l'expression vaut $0$ : elle n'est pas strictement positive ni strictement négative."
def sig(I,expr,ns,po,ne,st,h,dr,ferm=None):
    fm=ferm or (lambda t:t.replace(';','#').replace(']#','#').replace('[#','#'))
    return V(QS%(I,expr),nv(ns),[S(po,(ne,'Signes échangés',IDEM)),S(ne,(po,'Signes échangés',IDEM))],st,h,dr)
H14="Résous d'abord l'équation $A(x)=0$ dans l'intervalle, puis cherche sur le cercle où $A(x)$ est strictement positif."
HQ='\\left[-\\dfrac{\\pi}{2}\\,;\\dfrac{\\pi}{2}\\right]'; q2=pf(1,2)
T14="Trouver le signe d'une expression avec cos ou sin : cas %d"
an=A(N6,i_n); z6="$A(x)=0$ quand $\\cos x="+T(N6,cv)+"$"
def opp(n): return ('' if n<6 else '-')+R_[min(n,12-n)]
M(D,'O14a-avec-cos',T14%1,"Expression avec cosinus.",TI,'TSPE-458',2,90,[
 sig(I0,'2\\cos x'+T(N6,ci),N6,'[0;'+an+'[',']'+an+';\\pi]',[z6+", donc en $x="+an+"$.","Sur $"+I0+"$, le cosinus diminue : $A(x)$ est positif avant $"+an+"$, négatif après."],H14,{'n':4}),
 sig(I0,T(N6,opp)+'-2\\cos x',N6,']'+an+';\\pi]','[0;'+an+'[',[z6+", donc en $x="+an+"$.","Sur $"+I0+"$, le cosinus diminue, donc $-2\\cos x$ augmente : $A(x)$ est négatif avant $"+an+"$, positif après."],H14,{'n':8}),
 sig(IF,'2\\cos x'+T(N6,ci),N6,']-'+an+';'+an+'[','[-\\pi;-'+an+'[\\cup]'+an+';\\pi]',[z6+", donc en $x=-"+an+"$ et en $x="+an+"$.","Le cosinus est grand quand $x$ est proche de $0$ : $A(x)$ est positif entre ces deux valeurs, négatif ailleurs."],H14,{'n':9})])
a3=A(N3,i_n); b3=A(N3,s_n); aS=A(NS,i_n)
M(D,'O14b-avec-sin',T14%2,"Expression avec sinus.",TI,'TSPE-458',2,90,[
 sig(I0,'2\\sin x'+T(N3,sg),N3,']'+a3+';'+b3+'[','[0;'+a3+'[\\cup]'+b3+';\\pi]',["$A(x)=0$ quand $\\sin x="+T(N3,sv)+"$, donc en $x="+a3+"$ et en $x="+b3+"$.","Entre ces deux valeurs, le point du cercle est plus haut : $A(x)$ est positif. Ailleurs, il est négatif."],H14,{'n':2}),
 sig(HQ,'2\\sin x'+T(NS,sg),NS,']'+aS+';'+q2+']','[-'+q2+';'+aS+'[',["$A(x)=0$ quand $\\sin x="+T(NS,sv)+"$, donc en $x="+aS+"$.","Sur $"+HQ+"$, le sinus augmente : $A(x)$ est négatif avant $"+aS+"$, positif après."],H14,{'n':-3}),
 sig(IG,'2\\sin x'+T(N3,lambda n:sg(-n)),N3,'[0;'+A(N3,lambda n:12+n)+'[\\cup]'+A(N3,c_n)+';2\\pi]',']'+A(N3,lambda n:12+n)+';'+A(N3,c_n)+'[',["$A(x)=0$ quand $\\sin x="+T(N3,lambda n:sv(-n))+"$, donc en $x="+A(N3,lambda n:12+n)+"$ et en $x="+A(N3,c_n)+"$.","Entre ces deux valeurs, le point du cercle est plus bas : $A(x)$ est négatif. Ailleurs, il est positif."],H14,{'n':4})])
H14c="Étudie le signe de chaque facteur sur l'intervalle, puis applique la règle des signes. Aux valeurs où un facteur s'annule, le produit est nul."
M(D,'O14c-produit',T14%3,"Produit de deux facteurs.",TI,'TSPE-458',3,120,[
 sig(I0,'\\sin x\\left(2\\cos x'+T(N6,ci)+'\\right)',N6,']0;'+an+'[',']'+an+';\\pi[',["$\\sin x$ est positif sur $"+I0+"$, et s'annule en $0$ et en $\\pi$.","$2\\cos x"+T(N6,ci)+"$ s'annule en $"+an+"$ : ce facteur est positif avant, négatif après.","$A(x)$ a le signe de ce facteur, sauf en $0$ et en $\\pi$, où il est nul."],H14c,{'n':4}),
 sig(IF,'\\sin x\\left(2\\cos x'+T(N6,ci)+'\\right)',N6,']-\\pi;-'+an+'[\\cup]0;'+an+'[',']-'+an+';0[\\cup]'+an+';\\pi[',["$\\sin x$ est négatif sur $\\left]-\\pi\\,;0\\right[$ et positif sur $\\left]0\\,;\\pi\\right[$.","$2\\cos x"+T(N6,ci)+"$ est positif entre $-"+an+"$ et $"+an+"$, négatif ailleurs.","On applique la règle des signes sur chaque morceau."],H14c,{'n':3}),
 sig(I0,'\\cos x\\left(2\\sin x'+T(N3,sg)+'\\right)',N3,']'+a3+';'+q2+'[\\cup]'+b3+';\\pi]','[0;'+a3+'[\\cup]'+q2+';'+b3+'[',["$\\cos x$ est positif avant $\\dfrac{\\pi}{2}$, négatif après.","$2\\sin x"+T(N3,sg)+"$ est positif entre $"+a3+"$ et $"+b3+"$, négatif ailleurs.","On applique la règle des signes sur chaque morceau."],H14c,{'n':2})])
def pas14(I,f,ns,ang,po,ne,sens,dr):
    c=f=='cos'
    return V("Sur $"+I+"$, on étudie le signe de l'expression $A(x)=2\\"+f+" x"+T(ns,ci if c else sg)+"$.\n\n$A(x)=0$ pour $x=?$\n\n$A(x)>0$ pour $x\\in ?$\n\n$A(x)<0$ pour $x\\in ?$",nv(ns),
     [B(ang,(A(ns,(lambda n:12-n) if c else (lambda n:-n)),'Signe',SGN)),S(po,(ne,'Signes échangés',IDEM)),S(ne,(po,'Signes échangés',IDEM))],
     ["$A(x)=0$ quand $\\"+f+" x="+T(ns,cv if c else sv)+"$, donc en $x="+ang+"$.",sens],"Isole $\\"+f+" x$ pour trouver la valeur qui annule $A(x)$. Sur $"+I+"$, $\\"+f+" x$ "+("diminue" if c else "augmente")+" quand $x$ augmente.",dr)
M(D,'O14p-pas-a-pas',"Trouver le signe d'une expression avec cos ou sin : pas à pas","Trois étapes guidées.",TI,'TSPE-458',1,120,[
 pas14(I0,'cos',N6,an,'[0;'+an+'[',']'+an+';\\pi]',"Sur $"+I0+"$, le cosinus diminue : $A(x)$ est positif avant $"+an+"$, négatif après.",{'n':4}),
 pas14(HQ,'sin',NS,aS,']'+aS+';'+q2+']','[-'+q2+';'+aS+'[',"Sur $"+HQ+"$, le sinus augmente : $A(x)$ est négatif avant $"+aS+"$, positif après.",{'n':2})])
