# Les 4 modèles neufs du chapitre « intégration » (Tle complémentaire). Relancer : ./tour.sh (garde les id déjà écrits)
from lib import *
D='tcomp-objectifs-integration'
NRE=IN+"Calcul d'intégrales > méthode des rectangles"
# --- O6 : somme des aires des rectangles (s = 1 : à gauche, s = -1 : à droite) ---
COTE=si('s','gauche','droite')
AC="Relis l'énoncé : la hauteur de chaque rectangle se prend de l'autre côté de l'intervalle."
LO="C'est la somme des hauteurs : chaque aire est le produit de la largeur par la hauteur."
def rect(debut,a,b,n,larg,g,d_,trop,vs,xg,xd,hg,hd,dr,cond=()):
    "g, d_ : somme des hauteurs à gauche, à droite ; trop : une hauteur de plus ; xg, hg… : abscisses et hauteurs écrites"
    lg='('+larg+')*'
    deux_=lambda x,y,f='':si('s',ev(f+'('+x+')'),ev(f+'('+y+')'))
    return V(debut+"On approche $"+it(a,b)+"$ par la méthode des rectangles. On partage $\\left["+a+"\\,;"+b+"\\right]$ en $%d$ intervalles de même largeur. Sur chacun, la hauteur du rectangle est la valeur de $f$ à **"%n+COTE+"**.\n\nLa somme des aires des $%d$ rectangles est $?$ (valeur exacte)."%n,vs,
     [B(deux_(g,d_,lg),(deux_(d_,g,lg),'Autre côté',AC),(deux_(g,d_),'Largeur oubliée',LO),(ev(lg+'('+trop+')'),'Un rectangle de trop',"Il y a $%d$ rectangles, donc $%d$ hauteurs : tu en as pris une de trop."%(n,n)))],
     ["Largeur de chaque rectangle : ${{eval:"+larg+"}}$","Hauteurs à "+COTE+", pour $x$ égal à "+si('s',xg,xd)+" : "+si('s',hg,hd),
      "Somme des hauteurs : $"+deux_(g,d_)+"$","Somme des aires : ${{eval:"+larg+"}}\\times"+deux_(g,d_)+"="+deux_(g,d_,lg)+"$"],
     "Quelle est la largeur d'un rectangle ? Écris ensuite les valeurs de $x$ où tu prends les hauteurs : une par rectangle.",dr,cond)
def suite(l): return ', '.join('$%s$'%x for x in l[:-1])+' et $%s$'%l[-1]
SF="Soit $f$ la fonction définie %s par $f(x)=%s$.\n\n"
g0,d0,t0='4*a^2+6*a+7/2+4*c','4*a^2+10*a+15/2+4*c','5*a^2+10*a+15/2+5*c'
x0=['{{eval:a+%d/2;d}}'%i for i in range(5)]; h0=['{{eval:(a+%d/2)^2+c;d}}'%i for i in range(5)]
x1=['2','4','6','8']; h1=['{{eval:k/%d;d}}'%(2*i) for i in range(1,5)] ; h1[2]='{{eval:k/6;d}}'
x2=['{{eval:%d*h}}'%i for i in range(5)]; h2=['{{y%d}}'%i for i in range(5)]
TAB='| $x$ | $f(x)$ |\n| :---: | :---: |\n'+'\n'.join('| $%s$ | $%s$ |'%z for z in zip(['0']+x2[1:],h2))
M(D,'O6a-somme-des-rectangles',"Calculer la somme des aires des rectangles : cas 1","Méthode des rectangles à la main, hauteurs à gauche ou à droite.",NRE,'TCOMP-270',2,120,[
 rect(SF%('sur $\\mathbb{R}$','x^2+{{c}}'),'{{a}}','{{eval:a+2}}',4,'1/2',g0,d0,t0,{'a':'1..3','c':'1..5','s':'1|-1'},suite(x0[:4]),suite(x0[1:]),suite(h0[:4]),suite(h0[1:]),{'a':1,'c':1,'s':1}),
 rect(SF%('sur $\\left]0\\,;+\\infty\\right[$',fr('{{k}}','x')),'2','8',3,'2','k/2+k/4+k/6','k/4+k/6+k/8','k/2+k/4+k/6+k/8',{'k':'12|24|36|48|60|72','s':'1|-1'},suite(x1[:3]),suite(x1[1:]),suite(h1[:3]),suite(h1[1:]),{'k':24,'s':-1}),
 rect("Voici quelques valeurs d'une fonction $f$ continue et positive sur $\\left[0\\,;{{eval:4*h}}\\right]$.\n\n"+TAB+"\n\n",'0','{{eval:4*h}}',4,'h','y0+y1+y2+y3','y1+y2+y3+y4','y0+y1+y2+y3+y4',{'h':'2..5',**{'y%d'%i:'2..12' for i in range(5)},'s':'1|-1'},suite(['0']+x2[1:4]),suite(x2[1:]),suite(h2[:4]),suite(h2[1:]),{'h':3,'y0':2,'y1':5,'y2':9,'y3':8,'y4':4,'s':1},['y0 != y4'])],consigne=None)
# --- O10 : forme 2uu′, facteur à ajuster ---
FA="Dérive ta primitive : tu ne retrouves pas la fonction. Ajuste le facteur."
F1="Tu as oublié de retrancher la valeur de la primitive en $%s$ : elle n'est pas nulle."
VF="Tu as pris les valeurs de la fonction, pas celles d'une primitive."
def uu(a,b,f,ans,er,vs,up,F_,val,h,dr,cond=(),extra=()):
    return V('$'+it(a,b,f)+'=?$'+VX,vs,[B(ans,*er)],["Avec "+up+", on reconnaît la forme $2uu'$, à un facteur près.","Une primitive de la fonction est $x\\mapsto "+F_+"$.","L'intégrale est $\\left["+F_+"\\right]_{ "+a+" }^{ "+b+" }$.","Elle vaut $"+val+"$"+("" if val==ans else ", c'est-à-dire $"+ans+"$")+"."],h,dr,cond,None,extra)
HU="Pose $u(x)=%s$. Quel est $u'(x)$ ? Une primitive de $2uu'$ est $u^2$ : ajuste ensuite le facteur."
U='(n^2+m)'
M(D,'O10c-forme-2uu-prime',"Calculer l'intégrale d'une fonction composée : cas 4","Forme 2uu′, facteur à ajuster.",NPR,'TCOMP-276',3,120,[
 uu('0','{{n}}',co('a')+'x\\left(x^2+{{m}}\\right)',ev('a*('+U+'^2-m^2)/4'),[(ev('a*('+U+'^2-m^2)'),'Facteur oublié',FA),(ev('a*('+U+'^2-m^2)/2'),'Facteur 1/2 oublié',FA),(ev('a*'+U+'^2/4'),'F(0) oublié',F1%'0'),(ev('a*n^2/2*(n^3/3+m*n)'),'Produit des primitives',"Le produit de deux primitives n'est pas une primitive du produit.")],
  {'a':'1|2|3|5|6|8','m':'1..9','n':'1|2'},"$u(x)=x^2+{{m}}$ et $u'(x)=2x$",'{{if:a==1|\\dfrac{ \\left(x^2+{{m}}\\right)^2 }{ 4 }|{{eval:a/4}}\\left(x^2+{{m}}\\right)^2}}','{{eval:a*(n^2+m)^2/4}}-{{eval:a*m^2/4}}',HU%'x^2+{{m}}',{'a':3,'m':2,'n':1}),
 uu('1',ex('{{p}}'),fr(co('a')+'\\ln x','x'),ev('a*p^2/2'),[(ev('a*p^2'),'Facteur oublié',FA),(fr('{{eval:a*p}}',ex('{{p}}')),'Fonction au lieu de sa primitive',VF)],
  {'a':'1..9','p':'2|3|4'},"$u(x)=\\ln x$ et $u'(x)=\\dfrac{1}{x}$",'\\dfrac{ '+co('a')+'\\left(\\ln x\\right)^2 }{ 2 }',fr('{{eval:a*p^2}}','2')+'-0',HU%'\\ln x',{'a':3,'p':2}),
 uu('1',e,fr('\\ln x+{{m}}','x'),fr('{{eval:2*m+1}}','2'),[('{{eval:2*m+1}}','Facteur oublié',FA),(ev('(m+1)^2/2'),'F(1) oublié',F1%'1'),(fr('{{eval:m+1}}',e)+'-{{m}}','Fonction au lieu de sa primitive',VF)],
  {'m':'1..9'},"$u(x)=\\ln x+{{m}}$ et $u'(x)=\\dfrac{1}{x}$",'\\dfrac{ \\left(\\ln x+{{m}}\\right)^2 }{ 2 }',fr('{{eval:(m+1)^2}}','2')+'-'+fr('{{eval:m^2}}','2'),HU%'\\ln x+{{m}}',{'m':3}),
 uu('0','1',ex('x')+'\\left('+ex('x')+'+{{m}}\\right)',fr('\\left('+e+'+{{m}}\\right)^2-{{eval:(m+1)^2}}','2'),[('\\left('+e+'+{{m}}\\right)^2-{{eval:(m+1)^2}}','Facteur oublié',FA),(fr('\\left('+e+'+{{m}}\\right)^2-{{eval:m^2}}','2'),'e⁰ = 0',"$\\mathrm{e}^0=1$ : en $0$, $u$ vaut ${{eval:m+1}}$."),(fr('\\left('+e+'+{{m}}\\right)^2','2'),'F(0) oublié',F1%'0')],
  {'m':'1..9'},"$u(x)=\\mathrm{e}^{ x }+{{m}}$ et $u'(x)=\\mathrm{e}^{ x }$",'\\dfrac{ \\left(\\mathrm{e}^{ x }+{{m}}\\right)^2 }{ 2 }',fr('\\left('+e+'+{{m}}\\right)^2','2')+'-'+fr('{{eval:m+1}}^2','2'),HU%('\\mathrm{e}^{ x }+{{m}}'),{'m':2},(),[('forme développée',['\\dfrac{\\mathrm{e}^2}{2}+2\\mathrm{e}-\\dfrac{5}{2}'],'ok')])],LIBRE)
# --- O21 : quantité finale (tiré de O31b de Tle spé, sans la primitive de √t) ---
H21="L'intégrale de la vitesse de variation donne la **variation** de la quantité. Que faut-il en faire pour trouver la quantité finale ?"
QI="C'est seulement la variation : ajoute la quantité présente au départ."
VI="Tu as pris la vitesse de variation à la fin. Pour trouver la variation, il faut l'intégrer sur toute la durée."
SG="Vérifie le signe de la variation : la quantité augmente-t-elle ou diminue-t-elle ?"
def IT(a,b,f,F_,r): return ["La variation est l'intégrale de la vitesse de variation, entre $"+a+"$ et $"+b+"$","$"+it(a,b,f,'t')+"=\\left["+F_+"\\right]_{ "+a+" }^{ "+b+" }$","Elle vaut $"+r+"$"]
def fin(txt,I_,vb,vs,dr,st,cond=()): return V(txt,vs,[B(ev('N+'+I_),(ev(I_),'Quantité initiale oubliée',QI),(ev('N+'+vb),'Vitesse au lieu de la variation',VI),(ev('N-'+I_),'Signe',SG))],st+["On ajoute la quantité de départ : ${{N}}{{eval:"+I_+";+}}={{eval:N+"+I_+"}}$ L"],H21,dr,cond)
M(D,'O21b-quantite-finale',"Calculer une grandeur avec une intégrale : cas 3","Quantité finale à partir d'une quantité initiale et d'une vitesse de variation.",NIA,'TCOMP-280',2,120,[
 fin("Une cuve contient ${{N}}$ litres d'eau à l'instant $t=0$. On la remplit : à l'instant $t$, en minutes, la vitesse de variation du volume est ${{eval:2*k}}t+{{c}}$, en litres par minute.\n\nVolume d'eau à l'instant $t={{T}}$ : $?$ L",'(k*T^2+c*T)','2*k*T+c',{'N':'20..90','k':'1..3','c':'3..9','T':'3..8'},{'N':50,'k':1,'c':4,'T':5},IT('0','{{T}}',pa('{{eval:2*k}}t+{{c}}'),co('k')+'t^2+{{c}}t',ev('k*T^2+c*T'))),
 fin("Un réservoir contient ${{N}}$ litres à l'instant $t=0$. Il se vide : à l'instant $t$, en minutes, la vitesse de variation du volume est ${{eval:2*k}}t-{{c}}$, en litres par minute.\n\nVolume restant à l'instant $t={{T}}$ : $?$ L",'(k*T^2-c*T)','2*k*T-c',{'N':'150..300','k':'1|2','c':'20..30','T':'2..5'},{'N':200,'k':1,'c':20,'T':4},IT('0','{{T}}',pa('{{eval:2*k}}t-{{c}}'),co('k')+'t^2-{{c}}t',ev('k*T^2-c*T'))),
 V("Une citerne contient ${{N}}$ litres à l'instant $t=0$. On la remplit de moins en moins vite : à l'instant $t$, en heures, la vitesse de variation du volume est ${{a}}\\mathrm{e}^{ -t }$, en litres par heure.\n\nVolume à l'instant $t={{T}}$ (valeur exacte) : $?$ L",{'N':'100..300','a':'20|30|40|50|60','T':'2..5'},
  [B('{{eval:N+a}}-{{a}}'+ex('-{{T}}'),('{{a}}-{{a}}'+ex('-{{T}}'),'Quantité initiale oubliée',QI),('{{N}}+{{a}}'+ex('-{{T}}'),'Vitesse au lieu de la variation',VI),('{{N}}-{{a}}'+ex('-{{T}}'),'e⁰ = 0',"$\\mathrm{e}^0=1$ : la valeur de la primitive en $0$ n'est pas nulle."))],
  IT('0','{{T}}','{{a}}\\mathrm{e}^{ -t }','-{{a}}\\mathrm{e}^{ -t }','-{{a}}'+ex('-{{T}}')+'+{{a}}')+["On ajoute la quantité de départ : ${{eval:N+a}}-{{a}}"+ex('-{{T}}')+"$ L"],H21,{'N':200,'a':30,'T':2},(),None,[('facteur gardé',['200+30\\left(1-\\mathrm{e}^{-2}\\right)'],'ok')])],LIBRE)
# --- O23 : indice de Gini ---
GI="On range la population d'un pays du plus pauvre au plus riche. $L(x)$ est la part du revenu total que reçoit la proportion $x$ la plus pauvre : la courbe de $L$ est la **courbe de Lorenz**.\n\nL'**indice de Gini** du pays est $G=1-2"+it('0','1','L(x)')+"$.\n\nDans ce pays, $L(x)=%s$ pour tout $x$ de $\\left[0\\,;1\\right]$, donc $G=?$ (valeur exacte)."
def gini(L_,I_,F_,vs,dr,cond=()):
    return V(GI%L_,vs,[B(ev('1-2*('+I_+')'),(ev(I_),'Intégrale seule',"C'est l'intégrale de $L$ : il reste à calculer $G$ avec la formule."),(ev('1-('+I_+')'),'2 oublié',"Dans la formule, l'intégrale est multipliée par $2$."),(ev('2*('+I_+')'),'1 oublié',"C'est le double de l'intégrale : relis la formule de $G$."))],
     ["$"+it('0','1','L(x)')+"=\\left["+F_+"\\right]_{ 0 }^{ 1 }={{eval:"+I_+"}}$","$G=1-2\\times{{eval:"+I_+"}}={{eval:1-2*("+I_+")}}$"],"Calcule d'abord l'intégrale de $L$ entre $0$ et $1$, puis remplace-la dans la formule.",dr,cond)
M(D,'O23a-indice-de-gini',"Calculer un indice de Gini : cas 1","Indice de Gini, courbe de Lorenz donnée par une expression, formule rappelée.",NIA,'TCOMP-280',2,120,[
 gini('x^{ {{k}} }','1/(k+1)',fr('x^{ {{eval:k+1}} }','{{eval:k+1}}'),{'k':'4..9'},{'k':4}),
 gini('{{eval:a/10;d}}x^2+{{eval:1-a/10;d}}x','a/30+(10-a)/20',fr('{{eval:a/10;d}}x^3','3')+'+'+fr('{{eval:1-a/10;d}}x^2','2'),{'a':'2..8'},{'a':6}),
 gini(fr('x^{ {{m}} }+x^{ {{n}} }','2'),'1/(2*(m+1))+1/(2*(n+1))',fr('x^{ {{eval:m+1}} }','{{eval:2*(m+1)}}')+'+'+fr('x^{ {{eval:n+1}} }','{{eval:2*(n+1)}}'),{'m':'2|3','n':'4..7'},{'m':2,'n':4},['1/(m+1)+1/(n+1) != 1/2'])])
