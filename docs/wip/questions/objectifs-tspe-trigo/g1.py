from lib import *
D='tspe-objectifs-trigo-courbes'
P8=[1,2,4,5,-1,-2,-4,-5]; PV='1|2|4|5|-1|-2|-4|-5'
AP=lambda v:sel(v,{p:pf(p,6) for p in P8})
_s={1:'\\frac{1}{2}',2:'\\frac{\\sqrt{3}}{2}',4:'\\frac{\\sqrt{3}}{2}',5:'\\frac{1}{2}'}
_c={1:'\\frac{\\sqrt{3}}{2}',2:'\\frac{1}{2}',4:'-\\frac{1}{2}',5:'-\\frac{\\sqrt{3}}{2}'}
neg=lambda t:t[1:] if t[0]=='-' else '-'+t
SI={p:(_s[p] if p>0 else neg(_s[-p])) for p in P8}; CO={p:_c[abs(p)] for p in P8}
CERCLE="```trig\npreset: all\nlabels: false\npoints: M = {{p}}*pi/6\n```"
def crb(f,q,nom): return ('```courbe\nx: -pi ; pi\ny: -1.5 ; 1.5\ngrille: pi/6 ; 0.5\nf(x) = %s(x)   bleu\npoints: P({{%s}}*pi/6 ; f({{%s}}*pi/6))\ntaille: petite\ndescription: Courbe de la fonction %s entre −π et π, avec un point P marqué sur la courbe.\n```'%(f,q,q,nom)).replace('\n','\n  ')
VS1={'p':PV,'b':'eval:-p','c':'eval:mod(12-p,12)-6','d':'eval:mod(9-p,12)-6'}
H1="Le point $P$ a pour abscisse le réel $x$ lui-même. Son ordonnée se lit sur le cercle : l'ordonnée de $M$ pour le sinus, l'abscisse de $M$ pour le cosinus."
ABS="$P$ doit avoir pour abscisse le réel associé à $M$."
SENS="Regarde le sens de rotation : au-dessus de l'axe des abscisses, $x$ est positif ; en dessous, $x$ est négatif."
def o1(f,nom,k,lire,TAB):
    err=[('1','Signe du réel',SENS),('2','Point symétrique sur le cercle',"Ce point correspond à un autre réel : vérifie de quel côté de l'axe des ordonnées se trouve $M$."),('3','Axes échangés',"Mesure l'angle depuis l'axe des abscisses, pas depuis l'axe des ordonnées.")]
    q="Sur quelle figure le point $P$ de la courbe de la fonction %s correspond-il au point $M$ ?\n\n````choix\n"%nom+'\n'.join('- '+crb(f,z,nom) for z in 'pbcd')+'\n````'
    st=["$M$ est associé au réel $x="+AP('p')+"$ : le point $P$ a pour abscisse $"+AP('p')+"$.","Son ordonnée est "+lire+" de $M$, soit $\\"+f+"\\left("+AP('p')+"\\right)="+sel('p',TAB)+"$."]
    M(D,'O1%s-choisir-la-figure-%s'%('ab'[k],nom),"Passer du cercle à la courbe : cas %d"%(k+1),"Choisir la figure, fonction %s."%nom,CS,'TSPE-455',2,60,[
     V("Le point $M$ du cercle trigonométrique est associé au réel $x="+AP('p')+"$.\n\n"+CERCLE+"\n\n"+q,VS1,[B('0',*err)],st,H1,{'p':-4 if k else -2}),
     V("Le point $M$ du cercle trigonométrique est associé à un réel $x$ de $\\left]-\\pi\\,;\\pi\\right]$.\n\n"+CERCLE+"\n\n"+q,VS1,[B('0',*err)],["Deux graduations voisines, tous les $\\frac{\\pi}{6}$, permettent de lire $x$."]+st if 0 else st,H1,{'p':5 if k else 4})])
o1('sin','sinus',0,"l'ordonnée",SI); o1('cos','cosinus',1,"l'abscisse",CO)
def o1c(f,nom,TAB,AUT,coord,autre):
    return V("Le point $M$ du cercle trigonométrique est associé à un réel $x$ de $\\left]-\\pi\\,;\\pi\\right]$. Les points marqués sur le cercle sont ceux des angles remarquables.\n\n"+CERCLE+"\n\nLe point $P$ de la courbe de la fonction "+nom+" qui correspond à $M$ a pour coordonnées $x_P=?$ et $y_P=?$ (valeurs exactes).",
     VS1,[B(AP('p'),(AP('b'),'Signe du réel',SENS),(AP('c'),'Point symétrique sur le cercle',"Vérifie de quel côté de l'axe des ordonnées se trouve $M$."),(sel('p',TAB),'Ordonnée à la place',"L'abscisse de $P$ est le réel $x$, pas une coordonnée de $M$.")),
          B(sel('p',TAB),(sel('p',AUT),'Sinus et cosinus échangés',"L'ordonnée de $P$ est "+coord+" de $M$, pas "+autre+"."),(sel('p',{k:neg(t) for k,t in TAB.items()}),'Signe',"Vérifie le signe : regarde où se trouve $M$ par rapport aux axes."))],
     ["On lit sur le cercle $x="+AP('p')+"$ : c'est l'abscisse de $P$.","L'ordonnée de $P$ est "+coord+" de $M$ : $\\"+f+"\\left("+AP('p')+"\\right)="+sel('p',TAB)+"$."],H1,{'p':-5 if f=='sin' else 4})
M(D,'O1c-coordonnees-du-point',"Passer du cercle à la courbe : cas 3","Écrire les coordonnées du point de la courbe.",CS,'TSPE-455',3,90,[
 o1c('sin','sinus',SI,CO,"l'ordonnée","l'abscisse"),o1c('cos','cosinus',CO,SI,"l'abscisse","l'ordonnée")])

# O2
def cb(expr,desc,t='moyenne',x='-pi ; 2*pi',y='-6 ; 6',g='pi/2 ; 1',ind=''):
    return ('```courbe\nx: %s\ny: %s\ngrille: %s\nf(x) = %s   bleu\ntaille: %s\ndescription: %s\n```'%(x,y,g,expr,t,desc)).replace('\n','\n'+ind)
DG="Courbe d'une fonction f, en forme de vague."
QE="Voici la courbe d'une fonction $f$.\n\n%s\n\nL'expression de $f(x)$ est :\n\n"
def o2(c,ex_,vs,er,st,h,dr,cond=()): return V(QE%c+choix(['$'+x+'$' for x in ex_]),vs,[B('0',*er)],st,h,dr,cond)
H2="Lis $f(0)$, puis un maximum et un minimum, et compare avec ce que donne chaque expression."
A2={'a':'2|3|-2|-3','k':'1|2|-1|-2'}
def o2a(f,g,ref,vf,dr):
    return o2(cb('{{a}}*%s(x)+({{k}})'%f,DG),['{{a}}\\%s x{{k;+}}'%f,'{{eval:-a}}\\%s x{{k;+}}'%f,'{{a}}\\%s x{{eval:-k;+}}'%f,'{{a}}\\%s x{{k;+}}'%g],A2,
     [('1','Signe de a',"Remplace $x$ par $"+ref+"$ : l'expression que tu as choisie donne ${{eval:-a+k}}$, la courbe donne ${{eval:a+k}}$."),
      ('2','Signe de k',"La courbe oscille autour de la droite d'équation $y={{k}}$ : regarde le milieu entre le maximum et le minimum."),
      ('3','Sinus ou cosinus',"Regarde $f(0)$ : $\\cos 0=1$ et $\\sin 0=0$.")],
     ["La courbe oscille entre ${{eval:k-abs(a)}}$ et ${{eval:k+abs(a)}}$, autour de la droite d'équation $y={{k}}$.",
      "On lit $f(0)="+vf+"$ et $f\\left("+ref+"\\right)={{eval:a+k}}$ : $f(x)={{a}}\\"+f+" x{{k;+}}$."],H2,dr)
M(D,'O2a-amplitude-et-decalage-vertical',"Reconnaître une courbe avec cos ou sin : cas 1","De la courbe à l'expression, a cos x + k ou a sin x + k.",FT,'TSPE-599',2,60,[
 o2a('cos','sin','0','{{eval:a+k}}',{'a':2,'k':-1}),o2a('sin','cos','\\dfrac{\\pi}{2}','{{k}}',{'a':-3,'k':2})])
H2b="Compare avec la courbe de $\\cos$ ou de $\\sin$ : la vague est-elle plus serrée, plus étirée, ou seulement décalée ?"
MU="Un nombre qui multiplie $%s$ change la hauteur de la vague, pas sa période."
O01="Regarde $f(0)$ : $\\cos 0=1$ et $\\sin 0=0$."
def dec(f,sg,autre):
    # f(x + sg*pi/n)
    s,o=('-','+') if sg<0 else ('+','-'); pn='\\dfrac{\\pi}{ {{n}} }'
    p0=('' if sg<0 else '-')+pn
    return o2(cb(f+'(x%spi/{{n}})'%s,DG,y='-2 ; 2',g='pi/{{n}} ; 0.5'),['\\%s\\left(x%s%s\\right)'%(f,s,pn),'\\%s\\left(x%s%s\\right)'%(f,o,pn),'\\%s x%s%s'%(f,s,pn),'\\%s\\left(x%s%s\\right)'%(autre,o,pn)],{'n':'3|4'},
     [('1','Sens du décalage',"Remplace $x$ par $"+p0+"$ : la parenthèse $\\left(x"+s+pn+"\\right)$ vaut alors $0$. La vague est décalée vers la "+('droite' if sg<0 else 'gauche')+"."),
      ('2','Décalage vertical',"La courbe oscille toujours entre $-1$ et $1$ : elle est décalée horizontalement, pas verticalement."),
      ('3','Sinus ou cosinus',"Regarde la valeur en $"+p0+"$ : $\\cos 0=1$ et $\\sin 0=0$.")],
     ["C'est la vague de $\\"+f+"$, décalée de $"+pn+"$ vers la "+('droite' if sg<0 else 'gauche')+".","En $x="+p0+"$, $f$ vaut $\\"+f+" 0="+('0' if f=='sin' else '1')+"$ : $f(x)=\\"+f+"\\left(x"+s+pn+"\\right)$."],H2b,{'n':3 if sg<0 else 4})
M(D,'O2b-periode-et-decalage-horizontal',"Reconnaître une courbe avec cos ou sin : cas 2","De la courbe à l'expression, période changée ou décalage horizontal.",FT,'TSPE-599',3,60,[
 o2(cb('cos({{m}}*x)',DG,y='-4 ; 4'),['\\cos\\left({{m}}x\\right)','\\cos\\left(\\dfrac{x}{ {{m}} }\\right)','{{m}}\\cos x','\\sin\\left({{m}}x\\right)'],{'m':'2|3'},
  [('1','Étirée ou serrée',"La vague est plus serrée que celle de $\\cos$ : le coefficient de $x$ est plus grand que $1$."),('2','Hauteur au lieu de période',MU%'\\cos x'),('3','Sinus ou cosinus',O01)],
  ["La courbe oscille entre $-1$ et $1$, et $f(0)=1$ : c'est un cosinus.","Il y a ${{m}}$ vagues entre $0$ et $2\\pi$ : $f(x)=\\cos\\left({{m}}x\\right)$."],H2b,{'m':2}),
 o2(cb('sin(x/{{m}})',DG,x='-{{m}}*pi ; {{eval:2*m}}*pi',y='-4 ; 4',g='pi ; 1'),['\\sin\\left(\\dfrac{x}{ {{m}} }\\right)','\\sin\\left({{m}}x\\right)','\\dfrac{1}{ {{m}} }\\sin x','\\cos\\left(\\dfrac{x}{ {{m}} }\\right)'],{'m':'2|3'},
  [('1','Étirée ou serrée',"La vague est plus étirée que celle de $\\sin$ : le coefficient de $x$ est plus petit que $1$."),('2','Hauteur au lieu de période',MU%'\\sin x'),('3','Sinus ou cosinus',O01)],
  ["La courbe oscille entre $-1$ et $1$, et $f(0)=0$ : c'est un sinus.","Une vague complète s'étend de $0$ à ${{eval:2*m}}\\pi$ : $f(x)=\\sin\\left(\\dfrac{x}{ {{m}} }\\right)$."],H2b,{'m':2}),
 dec('sin',-1,'cos'),dec('cos',1,'sin')])
def ch4(l,**k): return '````choix\n'+'\n'.join('- '+cb(a,b,t='petite',ind='  ',**k) for a,b in l)+'\n````'
def o2c(e_,l,vs,er,st,dr,**k): return V("La courbe de la fonction $f$ définie sur $\\mathbb{R}$ par $f(x)="+e_+"$ est :\n\n"+ch4(l,**k),vs,[B('0',*er)],st,"Calcule $f(0)$, cherche les valeurs extrêmes de $f(x)$, puis la longueur d'une vague complète.",dr)
va=lambda s:"Courbe en forme de vague, "+s
M(D,'O2c-de-l-expression-a-la-courbe',"Reconnaître une courbe avec cos ou sin : cas 3","De l'expression à la courbe.",FT,'TSPE-599',2,60,[
 o2c('{{a}}\\cos x',[('{{a}}*cos(x)',va("qui passe par le point (0 ; {{a}}).")),('{{eval:-a}}*cos(x)',va("qui passe par le point (0 ; {{eval:-a}}).")),('{{a}}*sin(x)',va("qui passe par l'origine et oscille entre -{{eval:abs(a)}} et {{eval:abs(a)}}.")),('cos({{a}}*x)',va("qui passe par le point (0 ; 1) et oscille entre -1 et 1."))],{'a':'2|3|-2|-3'},
  [('1','Signe',"$f(0)={{a}}\\cos 0={{a}}$."),('2','Sinus ou cosinus',"$f(0)={{a}}\\cos 0={{a}}$ : la courbe ne passe pas par l'origine."),('3','Période au lieu de hauteur',"${{a}}$ multiplie le cosinus : il change la hauteur de la vague, pas sa période.")],
  ["$f(0)={{a}}\\cos 0={{a}}$, et $f(x)$ reste entre $-{{eval:abs(a)}}$ et ${{eval:abs(a)}}$.","La période est $2\\pi$, comme pour $\\cos$."],{'a':-2},y='-4 ; 4'),
 o2c('\\sin x{{k;+}}',[('sin(x)+({{k}})',va("qui oscille autour de la droite d'équation y = {{k}} et passe par le point (0 ; {{k}}).")),('sin(x)-({{k}})',va("qui oscille autour de la droite d'équation y = {{eval:-k}}.")),('cos(x)+({{k}})',va("qui oscille autour de la droite d'équation y = {{k}} et passe par le point (0 ; {{eval:k+1}}).")),('{{k}}*sin(x)',va("qui passe par l'origine et oscille entre -2 et 2."))],{'k':'2|-2'},
  [('1','Signe de k',"$f(0)=\\sin 0{{k;+}}={{k}}$."),('2','Sinus ou cosinus',"$f(0)=\\sin 0{{k;+}}={{k}}$ : la courbe passe par $(0\\,;{{k}})$."),('3','Produit au lieu de somme',"${{k}}$ s'ajoute à $\\sin x$ : toute la courbe monte ou descend.")],
  ["$f(0)=\\sin 0{{k;+}}={{k}}$.","$\\sin x$ reste entre $-1$ et $1$ : $f(x)$ reste entre ${{eval:k-1}}$ et ${{eval:k+1}}$."],{'k':-2},y='-4 ; 4'),
 o2c('\\cos\\left(2x\\right)',[('cos(2*x)',va("qui passe par le point (0 ; 1), de période π.")),('cos(x/2)',va("qui passe par le point (0 ; 1), de période 4π.")),('2*cos(x)',va("qui passe par le point (0 ; 2), de période 2π.")),('sin(2*x)',va("qui passe par l'origine, de période π."))],{'z':'1'},
  [('1','Étirée ou serrée',"$2x$ grandit deux fois plus vite que $x$ : la vague est plus serrée, pas plus étirée."),('2','Hauteur au lieu de période',"$2$ multiplie $x$, pas le cosinus : la courbe reste entre $-1$ et $1$."),('3','Sinus ou cosinus',"$f(0)=\\cos 0=1$ : la courbe ne passe pas par l'origine.")],
  ["$f(0)=\\cos 0=1$ et $f(x)$ reste entre $-1$ et $1$.","La période est $\\dfrac{2\\pi}{2}=\\pi$ : il y a deux vagues entre $0$ et $2\\pi$."],{'z':1},y='-3 ; 3'),
 o2c('\\sin\\left(x-\\dfrac{\\pi}{2}\\right)',[('sin(x-pi/2)',va("qui passe par le point (0 ; -1).")),('sin(x+pi/2)',va("qui passe par le point (0 ; 1).")),('sin(x)',va("qui passe par l'origine en montant.")),('-sin(x)',va("qui passe par l'origine en descendant."))],{'z':'1'},
  [('1','Sens du décalage',"$f(0)=\\sin\\left(-\\dfrac{\\pi}{2}\\right)=-1$ : la vague de $\\sin$ est décalée vers la droite."),('2','Décalage oublié',"$f(0)=\\sin\\left(-\\dfrac{\\pi}{2}\\right)=-1$ : la courbe ne passe pas par l'origine."),('3','Signe au lieu de décalage',"$f(0)=\\sin\\left(-\\dfrac{\\pi}{2}\\right)=-1$ : la courbe ne passe pas par l'origine.")],
  ["$f(0)=\\sin\\left(-\\dfrac{\\pi}{2}\\right)=-1$.","C'est la vague de $\\sin$, décalée de $\\dfrac{\\pi}{2}$ vers la droite : $f\\left(\\dfrac{\\pi}{2}\\right)=\\sin 0=0$."],{'z':1},y='-2 ; 2')])

# O3
PIN=choix(['paire','impaire','ni paire ni impaire'],fixe=True)
H3="Calcule $f(-x)$ avec $\\cos(-x)=\\cos x$ et $\\sin(-x)=-\\sin x$, puis compare avec $f(x)$ et $-f(x)$."
MP="$f(-x)$ n'est pas égal à $f(x)$ : vérifie les signes, $\\sin(-x)=-\\sin x$."
MI_="$f(-x)$ n'est pas égal à $-f(x)$ : vérifie le signe de chaque terme."
MN="$f(-x)$ se simplifie : compare-le terme à terme avec $f(x)$ et avec $-f(x)$."
def o3(e_,r,vs,st,dr,dom='sur $\\mathbb{R}$',cond=()):
    er=[('0','Paire',MP),('1','Impaire',MI_),('2','Ni paire ni impaire',MN)]; del er[r]
    return V(soit(e_,dom)+"\n\nLa fonction $f$ est :\n\n"+PIN,vs,[B(str(r),*er)],st,H3,dr,cond)
fin=lambda r:["$f(-x)=f(x)$ pour tout $x$ : $f$ est paire.","$f(-x)=-f(x)$ pour tout $x$ : $f$ est impaire."][r]
NIP="$f$ n'est donc ni paire ni impaire."
M(D,'O3a-parite-d-une-somme',"Trouver la parité d'une fonction avec cos ou sin : cas 1","Somme.",PP,'TSPE-597',2,60,[
 o3('{{b}}x^4-{{a}}\\cos x',0,{'a':'2..6','b':'2..5'},["$f(-x)={{b}}(-x)^4-{{a}}\\cos(-x)={{b}}x^4-{{a}}\\cos x$.",fin(0)],{'a':3,'b':2}),
 o3('{{a}}\\cos\\left({{k}}x\\right){{b;+}}',0,{'a':'2..5','k':'2..5','b':'1..9;±'},["$f(-x)={{a}}\\cos\\left(-{{k}}x\\right){{b;+}}={{a}}\\cos\\left({{k}}x\\right){{b;+}}$.",fin(0)],{'a':3,'k':2,'b':-1}),
 o3('{{a}}\\sin x{{b;+}}x',1,{'a':'2..6','b':'2..5;±'},["$f(-x)={{a}}\\sin(-x){{b;+}}\\times(-x)$","$f(-x)=-{{a}}\\sin x{{eval:-b;+}}x$.",fin(1)],{'a':3,'b':-2}),
 o3('\\sin\\left({{k}}x\\right)-{{a}}x^3',1,{'k':'2..5','a':'2..5'},["$f(-x)=\\sin\\left(-{{k}}x\\right)-{{a}}(-x)^3$","$f(-x)=-\\sin\\left({{k}}x\\right)+{{a}}x^3$.",fin(1)],{'k':2,'a':3}),
 o3('{{a}}\\sin x{{b;+}}',2,{'a':'2..6','b':'1..9;±'},["$f(-x)=-{{a}}\\sin x{{b;+}}$ : le premier terme change de signe, pas le second.","Par exemple $f\\left(\\dfrac{\\pi}{2}\\right)={{eval:a+b}}$ et $f\\left(-\\dfrac{\\pi}{2}\\right)={{eval:b-a}}$.",NIP],{'a':3,'b':1}),
 o3('{{a}}\\cos x{{b;+}}x',2,{'a':'2..6','b':'2..5;±'},["$f(-x)={{a}}\\cos x{{eval:-b;+}}x$ : le second terme change de signe, pas le premier.","Par exemple $f\\left(\\pi\\right)=-{{a}}{{b;+}}\\pi$ et $f\\left(-\\pi\\right)=-{{a}}{{eval:-b;+}}\\pi$.",NIP],{'a':3,'b':2}),
 o3('\\cos x+{{a}}\\sin x',2,{'a':'2..6'},["$f(-x)=\\cos x-{{a}}\\sin x$ : le second terme change de signe, pas le premier.","Par exemple $f\\left(\\dfrac{\\pi}{2}\\right)={{a}}$ et $f\\left(-\\dfrac{\\pi}{2}\\right)=-{{a}}$, donc $f$ n'est pas paire ; $f(0)=1$, donc $f$ n'est pas impaire.",NIP],{'a':2})])
RET='sur $\\mathbb{R}^*$'
M(D,'O3b-parite-d-un-produit-ou-d-un-quotient',"Trouver la parité d'une fonction avec cos ou sin : cas 2","Produit ou quotient.",PP,'TSPE-597',2,60,[
 o3('{{a}}x\\sin\\left({{k}}x\\right)',0,{'a':'2..6','k':'2..5'},["$f(-x)={{a}}\\times(-x)\\times\\sin\\left(-{{k}}x\\right)$","$\\sin\\left(-{{k}}x\\right)=-\\sin\\left({{k}}x\\right)$ : les deux signes moins se compensent, $f(-x)={{a}}x\\sin\\left({{k}}x\\right)$.",fin(0)],{'a':3,'k':2}),
 o3('\\dfrac{ {{a}}\\sin x }{ x^3 }',0,{'a':'2..9'},["$f(-x)=\\dfrac{ -{{a}}\\sin x }{ -x^3 }=\\dfrac{ {{a}}\\sin x }{ x^3 }$.",fin(0)],{'a':3},RET),
 o3('{{a}}x^2\\sin x',1,{'a':'2..9'},["$f(-x)={{a}}\\times(-x)^2\\times\\sin(-x)=-{{a}}x^2\\sin x$.",fin(1)],{'a':3}),
 o3('\\dfrac{ {{a}}\\cos x }{ x }',1,{'a':'2..9'},["$f(-x)=\\dfrac{ {{a}}\\cos x }{ -x }=-\\dfrac{ {{a}}\\cos x }{ x }$.",fin(1)],{'a':3},RET),
 o3('\\left(x{{a;+}}\\right)\\sin x',2,{'a':'1..6;±'},["$f(-x)=\\left(-x{{a;+}}\\right)\\times\\left(-\\sin x\\right)=\\left(x{{eval:-a;+}}\\right)\\sin x$.","Par exemple $f\\left(\\dfrac{\\pi}{2}\\right)=\\dfrac{\\pi}{2}{{a;+}}$ et $f\\left(-\\dfrac{\\pi}{2}\\right)=\\dfrac{\\pi}{2}{{eval:-a;+}}$.",NIP],{'a':2}),
 o3('\\left({{a}}+\\sin x\\right)\\cos x',2,{'a':'2..9'},["$f(-x)=\\left({{a}}-\\sin x\\right)\\cos x$ : la parenthèse n'est ni égale, ni opposée à celle de $f(x)$.","$f(0)={{a}}$, donc $f$ n'est pas impaire. Les nombres $f\\left(\\dfrac{\\pi}{4}\\right)$ et $f\\left(-\\dfrac{\\pi}{4}\\right)$ sont différents, donc $f$ n'est pas paire.",NIP],{'a':2})])

# O4
H4="La courbe est-elle symétrique par rapport à l'axe des ordonnées ? par rapport à l'origine du repère ?"
YP="La courbe n'est pas symétrique par rapport à l'axe des ordonnées : compare les hauteurs en $1$ et en $-1$."
YI="La courbe n'est pas symétrique par rapport à l'origine : une fonction impaire définie en $0$ vérifie $f(0)=0$ et $f(-x)=-f(x)$."
YN="Plie en pensée la figure le long de l'axe des ordonnées, puis fais-lui faire un demi-tour autour de l'origine : une des deux courbes obtenues est la même."
def o4(expr,r,vs,dr,y='-5 ; 5'):
    er=[('0','Paire',YP),('1','Impaire',YI),('2','Ni paire ni impaire',YN)]; del er[r]
    st=[["La courbe est symétrique par rapport à l'axe des ordonnées : $f$ semble paire."],["La courbe est symétrique par rapport à l'origine du repère : $f$ semble impaire."],["La courbe n'est symétrique ni par rapport à l'axe des ordonnées, ni par rapport à l'origine : $f$ ne semble ni paire ni impaire."]][r]
    return V("Voici la courbe d'une fonction $f$ définie sur $\\mathbb{R}$.\n\n"+cb(expr,"Courbe d'une fonction f, tracée pour x de −2π à 2π.",x='-2*pi ; 2*pi',y=y)+"\n\nD'après la courbe, $f$ semble :\n\n"+PIN,vs,[B(str(r),*er)],st,H4,dr)
M(D,'O4-parite-sur-la-courbe',"Reconnaître la parité sur une courbe avec cos ou sin","Courbe donnée, trois réponses possibles.",PP,'TSPE-456',1,45,[
 o4('{{a}}*x*sin(x)/2',0,{'a':'1|2|-1|-2'},{'a':1}),
 o4('{{a}}*cos(2*x)+({{b}})',0,{'a':'2|-2','b':'1|-1'},{'a':2,'b':-1}),
 o4('sin(3*x)+({{a}})*sin(x)',1,{'a':'2|3|-2|-3'},{'a':2}),
 o4('x/2+({{a}})*sin(x)',1,{'a':'1|2|-1|-2'},{'a':-1}),
 o4('{{a}}*sin(x)+({{b}})',2,{'a':'2|3|-2|-3','b':'1|-1'},{'a':2,'b':1}),
 o4('{{a}}*cos(x-pi/4)',2,{'a':'2|3|-2|-3'},{'a':2})])

# O5
QT="Voici la courbe d'une fonction périodique $f$.\n\n%s\n\nLa plus petite période strictement positive de $f$ est $T=?$."
H5="Pars d'un point facile à repérer, comme un maximum, et cherche le prochain point à partir duquel toute la courbe se répète."
DM='Demi-période'; DMm="D'un maximum au minimum suivant, il n'y a qu'une demi-période : va jusqu'au maximum suivant."
R2=('2\\pi','2π récité',"Lis la période sur la courbe : elle ne se répète pas tous les $2\\pi$.")
def o5(c,vs,r,er,st,dr,h=H5): return V(QT%c,vs,[B(r,*er)],st,h,dr)
DP="Courbe périodique d'une fonction f."
K5=['On lit l\'écart entre deux maximums consécutifs.']
M(D,'O5a-periode-d-une-vague',"Lire une période sur une courbe : cas 1","Vagues régulières, axe gradué en π ou en nombres.",PP,'TSPE-601',1,45,[
 o5(cb('{{a}}*sin({{k}}*x)+1',DP,x='-pi ; 2*pi',y='-3 ; 5',g='pi/4 ; 1'),{'a':'2|3|-2|-3','k':'2|4'},sel('k',{2:'\\pi',4:'\\frac{\\pi}{2}'}),[(sel('k',{2:'\\frac{\\pi}{2}',4:'\\frac{\\pi}{4}'}),DM,DMm),R2],
  K5+["L'axe des abscisses est gradué de $\\dfrac{\\pi}{4}$ en $\\dfrac{\\pi}{4}$ : on compte "+sel('k',{2:'$4$',4:'$2$'})+" graduations, donc $T="+sel('k',{2:'\\pi',4:'\\frac{\\pi}{2}'})+"$."],{'a':2,'k':2}),
 o5(cb('{{a}}*cos(2*x/3)',DP,x='-3*pi ; 3*pi',y='-4 ; 4',g='pi/2 ; 1'),{'a':'2|3|-2|-3'},'3\\pi',[('\\frac{3\\pi}{2}',DM,DMm),R2],
  K5+["L'axe des abscisses est gradué de $\\dfrac{\\pi}{2}$ en $\\dfrac{\\pi}{2}$ : on compte $6$ graduations, donc $T=3\\pi$."],{'a':2}),
 o5(cb('{{a}}*cos(2*pi*x/{{T}})+({{b}})',DP,x='-6 ; 8',y='-5 ; 5',g='1 ; 1'),{'a':'2|3|-2|-3','T':'3|4|5|6','b':'1|-1'},'{{T}}',[('{{eval:T/2}}',DM,DMm),R2],
  K5+["L'axe des abscisses est gradué de $1$ en $1$ : $T={{T}}$."],{'a':2,'T':4,'b':1})])
H5b="Deux sommets voisins ne suffisent pas : ils n'ont pas la même hauteur. Cherche le motif entier qui se répète."
SV='Deux sommets voisins'; SVm="Ces deux sommets n'ont pas la même hauteur : la courbe ne se répète pas encore."
DB='Deux motifs'; DBm="La courbe se répète déjà avant : on demande la plus petite période."
K5b=["Un motif entier contient deux sommets de hauteurs différentes."]
M(D,'O5b-periode-d-un-motif',"Lire une période sur une courbe : cas 2","Motif à plusieurs bosses.",PP,'TSPE-601',2,60,[
 o5(cb('{{a}}*cos({{k}}*x)+2*cos({{eval:2*k}}*x)',DP,x='{{if:k==1|-2*pi ; 2*pi|-pi ; pi}}',y='-4 ; 4',g='pi/4 ; 1'),{'a':'1|-1','k':'1|2'},sel('k',{1:'2\\pi',2:'\\pi'}),[(sel('k',{1:'\\pi',2:'\\frac{\\pi}{2}'}),SV,SVm),(sel('k',{1:'4\\pi',2:'2\\pi'}),DB,DBm)],
  K5b+["Entre deux sommets de même hauteur, l'écart le plus petit est $T="+sel('k',{1:'2\\pi',2:'\\pi'})+"$."],{'a':1,'k':1},H5b),
 o5(cb('{{a}}*cos(2*pi*x/{{T}})+2*cos(4*pi*x/{{T}})',DP,x='-8 ; 8',y='-4 ; 4',g='1 ; 1'),{'a':'1|-1','T':'4|6|8'},'{{T}}',[('{{eval:T/2}}',SV,SVm),('{{eval:2*T}}',DB,DBm)],
  K5b+["Entre deux sommets de même hauteur, l'écart le plus petit est $T={{T}}$."],{'a':1,'T':4},H5b)])

# O6
H6="La fonction $x\\mapsto\\cos(ax+b)$, comme $x\\mapsto\\sin(ax+b)$, a pour période $T=\\dfrac{2\\pi}{ \\lvert a\\rvert }$. Repère le coefficient de $x$."
def o6(e_,vs,r,er,st,dr): return V(soit(e_)+"\n\nLa plus petite période strictement positive de $f$ est $T=?$.",vs,[B(r,*er)],st,H6,dr)
TT=lambda v:sel(v,{a:pf(2,a) for a in range(2,9)}); UU=lambda v:sel(v,{a:pf(1,a) for a in range(2,9)})
ER6=lambda v:[('2\\pi','2π récité',"Le coefficient de $x$ change la période : divise $2\\pi$ par ce coefficient."),('{{eval:2*%s}}\\pi'%v,'Multiplié au lieu de divisé',"La période se divise par le coefficient de $x$ : quand il est grand, la vague est serrée."),(UU(v),'π au lieu de 2π',"La période de $\\cos$ et de $\\sin$ est $2\\pi$, pas $\\pi$.")]
M(D,'O6a-coefficient-entier',"Calculer une période : cas 1","Coefficient entier.",PP,'TSPE-598',1,45,[
 o6('{{c}}\\sin\\left({{a}}x{{b;+}}\\right)',{'c':'2..5;±','a':'2..8','b':'1..9;±'},TT('a'),ER6('a'),["Le coefficient de $x$ est ${{a}}$ ; ni ${{c}}$ ni ${{b}}$ ne changent la période.","$T=\\dfrac{2\\pi}{ {{a}} }"+sel('a',{a:('='+pf(2,a) if a%2==0 else '') for a in range(2,9)})+"$."],{'c':3,'a':6,'b':1}),
 o6('\\cos\\left({{a}}x\\right){{b;+}}',{'a':'2..8','b':'1..9;±'},TT('a'),ER6('a'),["Le coefficient de $x$ est ${{a}}$ ; ajouter ${{b}}$ ne change pas la période.","$T=\\dfrac{2\\pi}{ {{a}} }"+sel('a',{a:('='+pf(2,a) if a%2==0 else '') for a in range(2,9)})+"$."],{'a':5,'b':-2}),
 o6('\\cos\\left({{b}}-{{a}}x\\right)',{'a':'2..8','b':'1..9'},TT('a'),[('-'+TT('a'),'Période négative',"On demande une période strictement positive : prends la valeur absolue du coefficient de $x$.")]+ER6('a')[:2],["Le coefficient de $x$ est $-{{a}}$, de valeur absolue ${{a}}$.","$T=\\dfrac{2\\pi}{ {{a}} }"+sel('a',{a:('='+pf(2,a) if a%2==0 else '') for a in range(2,9)})+"$."],{'a':4,'b':1})])
FR={1:(2,3),2:(3,2),3:(3,4),4:(2,5),5:(4,3),6:(5,2)}
M(D,'O6b-coefficient-fractionnaire-ou-avec-pi',"Calculer une période : cas 2","Coefficient fractionnaire ou avec π.",PP,'TSPE-598',2,60,[
 o6('\\sin\\left(\\dfrac{x}{ {{a}} }{{b;+}}\\right)',{'a':'2..9','b':'1..9;±'},'{{eval:2*a}}\\pi',[('\\frac{2\\pi}{ {{a}} }','Divisé au lieu de multiplié',"Le coefficient de $x$ est $\\dfrac{1}{ {{a}} }$ : diviser par ce nombre revient à multiplier par ${{a}}$."),('2\\pi','2π récité',"Le coefficient de $x$ change la période."),('{{a}}\\pi','π au lieu de 2π',"La période de $\\sin$ est $2\\pi$, pas $\\pi$.")],["Le coefficient de $x$ est $\\dfrac{1}{ {{a}} }$.","$T=2\\pi\\div\\dfrac{1}{ {{a}} }=2\\pi\\times{{a}}={{eval:2*a}}\\pi$."],{'a':3,'b':1}),
 o6('\\cos\\left('+sel('n',{k:'\\dfrac{%dx}{%d}'%v for k,v in FR.items()})+'\\right)',{'n':'1..6'},sel('n',{k:pf(2*q,p) for k,(p,q) in FR.items()}),[(sel('n',{k:pf(2*p,q) for k,(p,q) in FR.items()}),'Multiplié au lieu de divisé',"Divise $2\\pi$ par le coefficient de $x$ : diviser par une fraction, c'est multiplier par son inverse."),('2\\pi','2π récité',"Le coefficient de $x$ change la période."),(sel('n',{k:pf(q,p) for k,(p,q) in FR.items()}),'π au lieu de 2π',"La période de $\\cos$ est $2\\pi$, pas $\\pi$.")],
  ["Le coefficient de $x$ est $"+sel('n',{k:'\\dfrac{%d}{%d}'%v for k,v in FR.items()})+"$.","$T=2\\pi\\times"+sel('n',{k:'\\dfrac{%d}{%d}'%(q,p) for k,(p,q) in FR.items()})+"="+sel('n',{k:pf(2*q,p) for k,(p,q) in FR.items()})+"$."],{'n':1}),
 o6('{{c}}\\sin\\left(\\dfrac{\\pi x}{ {{a}} }\\right)',{'c':'2..5','a':'2..9'},'{{eval:2*a}}',[('{{eval:2*a}}\\pi','π oublié',"Le coefficient de $x$ est $\\dfrac{\\pi}{ {{a}} }$ : les $\\pi$ se simplifient."),('{{a}}','π au lieu de 2π',"La période de $\\sin$ est $2\\pi$, pas $\\pi$."),('\\frac{2}{ {{a}} }','Divisé au lieu de multiplié',"Diviser par $\\dfrac{\\pi}{ {{a}} }$ revient à multiplier par $\\dfrac{ {{a}} }{ \\pi }$.")],["Le coefficient de $x$ est $\\dfrac{\\pi}{ {{a}} }$.","$T=2\\pi\\times\\dfrac{ {{a}} }{ \\pi }={{eval:2*a}}$."],{'c':3,'a':6}),
 o6('\\cos\\left(\\dfrac{2\\pi x}{ {{a}} }\\right){{b;+}}',{'a':'3|5|7|9','b':'1..5;±'},'{{a}}',[('{{a}}\\pi','π oublié',"Le coefficient de $x$ est $\\dfrac{2\\pi}{ {{a}} }$ : les $\\pi$ se simplifient."),('{{eval:2*a}}','2 oublié',"Le coefficient de $x$ est $\\dfrac{2\\pi}{ {{a}} }$, pas $\\dfrac{\\pi}{ {{a}} }$."),('\\frac{1}{ {{a}} }','Fraction renversée',"Diviser par $\\dfrac{2\\pi}{ {{a}} }$ revient à multiplier par $\\dfrac{ {{a}} }{ 2\\pi }$.")],["Le coefficient de $x$ est $\\dfrac{2\\pi}{ {{a}} }$.","$T=2\\pi\\times\\dfrac{ {{a}} }{ 2\\pi }={{a}}$."],{'a':5,'b':1})])

# O7
def fdef(par,T): return "Une fonction $f$ définie sur $\\mathbb{R}$ est "+(par+" et " if par else '')+"périodique, de période $"+T+"$."
H7a="Ajouter ou retirer plusieurs fois la période ne change pas la valeur de $f$ : ramène le nombre à une valeur connue."
VK={'T':'4..9','a':'1..3','k':'2..5','v':'2..9;±','w':'2..9;±'}; CK=['a+1 < T','v != w','v != k*v']
VAL=lambda b:("{{w}}",'Autre valeur',b)
M(D,'O7a-valeur-par-la-periode',"Trouver d'autres valeurs avec la parité et la période : cas 1","Période seule.",PP,'TSPE-598',1,60,[
 V(fdef('','{{T}}')+" On sait que $f({{a}})={{v}}$ et $f({{eval:a+1}})={{w}}$.\n\n$f({{eval:a+k*T}})=?$",VK,[B('{{v}}',VAL("${{eval:a+k*T}}={{eval:a+1}}+{{eval:k*T-1}}$, et ${{eval:k*T-1}}$ n'est pas un multiple de la période."),('{{eval:v*k}}','Valeur multipliée',"Ajouter la période ne change pas la valeur de $f$, il n'y a rien à multiplier."),('{{eval:v+k*T}}','Période ajoutée à la valeur',"C'est à $x$ qu'on ajoute la période : la valeur de $f$ ne change pas."))],
  ["${{eval:a+k*T}}={{a}}+{{k}}\\times{{T}}$.","$f$ a pour période ${{T}}$, donc $f({{eval:a+k*T}})=f({{a}})={{v}}$."],H7a,{'T':5,'a':2,'k':3,'v':4,'w':-3},['a+1 < T','v != w']),
 V(fdef('','{{T}}')+" On sait que $f({{a}})={{v}}$ et $f({{eval:a+1}})={{w}}$.\n\n$f({{eval:a+1-k*T}})=?$",VK,[B('{{w}}',("{{v}}",'Autre valeur',"Cherche combien de fois il faut ajouter ${{T}}$ à ${{eval:a+1-k*T}}$ pour tomber sur une valeur connue."),('{{eval:-w}}','Signe changé',"Rien ne dit que $f$ est impaire : utilise seulement la période."),('{{eval:w-k*T}}','Période retirée à la valeur',"C'est à $x$ qu'on retire la période : la valeur de $f$ ne change pas."))],
  ["${{eval:a+1-k*T}}={{eval:a+1}}-{{k}}\\times{{T}}$.","$f$ a pour période ${{T}}$, donc $f({{eval:a+1-k*T}})=f({{eval:a+1}})={{w}}$."],H7a,{'T':5,'a':1,'k':2,'v':4,'w':3},['a+1 < T','v != w']),
 V(fdef('','2\\pi')+" On sait que $f\\left(\\dfrac{\\pi}{ {{n}} }\\right)={{v}}$ et $f\\left(-\\dfrac{\\pi}{ {{n}} }\\right)={{w}}$.\n\n$f\\left(\\dfrac{ {{eval:2*k*n+1}}\\pi }{ {{n}} }\\right)=?$",{'n':'3..8','k':'1..4','v':'2..9;±','w':'2..9;±'},[B('{{v}}',("{{w}}",'Autre valeur',"Écris le nombre sous la forme $\\dfrac{\\pi}{ {{n}} }$ plus un multiple de $2\\pi$."),('{{eval:v*(2*k*n+1)}}','Valeur multipliée',"$f$ n'est pas proportionnelle à $x$ : utilise la période."))],
  ["$\\dfrac{ {{eval:2*k*n+1}}\\pi }{ {{n}} }=\\dfrac{\\pi}{ {{n}} }+{{eval:2*k}}\\pi$, et ${{eval:2*k}}\\pi$ est un multiple de $2\\pi$.","$f$ a pour période $2\\pi$, donc la valeur cherchée est $f\\left(\\dfrac{\\pi}{ {{n}} }\\right)={{v}}$."],H7a,{'n':5,'k':2,'v':4,'w':-1},['v != w'])])
H7b="Commence par la période, pour revenir à un nombre proche de $0$. Utilise ensuite $f(-x)=f(x)$ si $f$ est paire, $f(-x)=-f(x)$ si $f$ est impaire."
VB={'T':'5..9','a':'1..2','k':'2..4','v':'2..9;±'}
SP="$f$ est paire : $f(-x)=f(x)$, le signe ne change pas."; SO="$f$ est impaire : $f(-x)=-f(x)$, le signe change."
def o7b(par,dr):
    im=par=='impaire'; r='{{eval:-v}}' if im else '{{v}}'; o='{{v}}' if im else '{{eval:-v}}'
    return V(fdef(par,'{{T}}')+" On sait que $f({{a}})={{v}}$.\n\n$f({{eval:k*T-a}})=?$",VB,[B(r,(o,'Parité',SO if im else SP),('{{eval:%sv*(k*T-a)}}'%('-' if im else ''),'Valeur multipliée',"$f$ n'est pas proportionnelle à $x$ : utilise la période et la parité."))],
     ["${{eval:k*T-a}}=-{{a}}+{{k}}\\times{{T}}$, donc $f({{eval:k*T-a}})=f(-{{a}})$.","$f$ est "+par+", donc $f(-{{a}})="+('-' if im else '')+"f({{a}})="+r+"$."],H7b,dr)
def o7p(par,dr):
    im=par=='impaire'; r='{{eval:-v}}' if im else '{{v}}'; o='{{v}}' if im else '{{eval:-v}}'
    return V(fdef(par,'\\pi')+" On sait que $f\\left(\\dfrac{\\pi}{ {{n}} }\\right)={{v}}$.\n\n$f\\left(\\dfrac{ {{eval:n-1}}\\pi }{ {{n}} }\\right)=?$",{'n':'3..9','v':'2..9;±'},[B(r,(o,'Parité',SO if im else SP),('{{eval:%sv*(n-1)}}'%('-' if im else ''),'Valeur multipliée',"$f$ n'est pas proportionnelle à $x$ : utilise la période et la parité."))],
     ["$\\dfrac{ {{eval:n-1}}\\pi }{ {{n}} }=-\\dfrac{\\pi}{ {{n}} }+\\pi$, donc la valeur cherchée est $f\\left(-\\dfrac{\\pi}{ {{n}} }\\right)$.","$f$ est "+par+", donc $f\\left(-\\dfrac{\\pi}{ {{n}} }\\right)="+('-' if im else '')+"f\\left(\\dfrac{\\pi}{ {{n}} }\\right)="+r+"$."],H7b,dr)
M(D,'O7b-valeur-par-la-parite-et-la-periode',"Trouver d'autres valeurs avec la parité et la période : cas 2","Parité et période.",PP,'TSPE-597',2,75,[
 o7b('paire',{'T':6,'a':1,'k':2,'v':4}),o7b('impaire',{'T':7,'a':2,'k':2,'v':-3}),o7p('paire',{'n':5,'v':-2}),o7p('impaire',{'n':7,'v':6}),
 V(fdef('impaire','{{T}}')+" On sait que $f({{a}})={{v}}$.\n\n$f({{eval:k*T}})=?$",VB,[B('0',('{{v}}','Valeur donnée',"${{eval:k*T}}$ est un multiple de la période : ramène-le à $0$, pas à ${{a}}$."),('{{eval:v*k}}','Valeur multipliée',"$f$ n'est pas proportionnelle à $x$ : utilise la période, puis $f(0)$."))],
  ["${{eval:k*T}}={{k}}\\times{{T}}$, donc $f({{eval:k*T}})=f(0)$.","$f$ est impaire : $f(-0)=-f(0)$, donc $f(0)=0$."],H7b,{'T':5,'a':1,'k':3,'v':4})])
F7=[('{{a}}*sin(x)+sin(2*x)'),('abs(sin(x))*({{a}}+2*cos(x))'),('{{a}}*abs(sin(x))+sin(2*x)'),('{{a}}*sin(x)+2*abs(sin(x))*cos(x)')]
D7=["Courbe symétrique par rapport à l'origine.","Courbe symétrique par rapport à l'axe des ordonnées.","Courbe dont le morceau tracé entre 0 et π se répète tous les π.","Courbe dont le morceau tracé entre 0 et π est retourné entre −π et 0, puis se répète tous les 2π."]
H7c="Trace d'abord le morceau entre $-\\pi$ et $0$ avec la symétrie : axe des ordonnées si $f$ est paire, origine du repère si $f$ est impaire. Répète ensuite tous les $2\\pi$."
def o7c(par,dr):
    im=par=='impaire'; o=[0,1,2,3] if im else [1,0,2,3]
    kw=dict(x='-2*pi ; 2*pi',y='-5 ; 5')
    er=[('1','Mauvaise symétrie',"$f$ est "+par+" : sa courbe est symétrique par rapport à "+("l'origine du repère, pas à l'axe des ordonnées." if im else "l'axe des ordonnées, pas à l'origine du repère.")),
        ('2','Période π',"$f$ a pour période $2\\pi$ : le morceau entre $0$ et $\\pi$ ne se répète pas tel quel entre $\\pi$ et $2\\pi$."),
        ('3','Translation retournée',"Entre $-\\pi$ et $0$, utilise la symétrie : ce qui est proche de $0$ à droite reste proche de $0$ à gauche.")]
    return V("Une fonction $f$ définie sur $\\mathbb{R}$ est "+par+" et périodique, de période $2\\pi$. Voici sa courbe sur $\\left[0\\,;\\pi\\right]$.\n\n"+cb('{{a}}*sin(x)+sin(2*x) sur [0 ; pi]',"Morceau de courbe tracé seulement entre 0 et π.",**kw)+"\n\nLa courbe complète de $f$ est :\n\n````choix\n"+'\n'.join('- '+cb(F7[i],D7[i],t='petite',ind='  ',**kw) for i in o)+'\n````',{'a':'2|3|-2|-3'},[B('0',*er)],
     ["$f$ est "+par+" : on complète entre $-\\pi$ et $0$ par symétrie par rapport à "+("l'origine du repère." if im else "l'axe des ordonnées."),"$f$ a pour période $2\\pi$ : le morceau entre $-\\pi$ et $\\pi$ se répète ensuite à droite et à gauche."],H7c,dr)
M(D,'O7c-completer-la-courbe',"Trouver d'autres valeurs avec la parité et la période : cas 3","Compléter la courbe.",PP,'TSPE-456',2,60,[o7c('paire',{'a':2}),o7c('impaire',{'a':-3})])
def pas(par,dr):
    im=par=='impaire'; r='{{eval:-v}}' if im else '{{v}}'; o='{{v}}' if im else '{{eval:-v}}'
    b=lambda:B(r,(o,'Parité',SO if im else SP))
    c=lambda:B(r,(o,'Signe',"Ajouter la période ne change pas la valeur : reprends celle de $f(-{{a}})$."))
    return V(fdef(par,'{{T}}')+" On sait que $f({{a}})={{v}}$.\n\nAvec la parité : $f(-{{a}})=?$\n\nEn ajoutant une fois la période à $-{{a}}$ : $f({{eval:T-a}})=?$\n\nEn ajoutant ${{k}}$ fois la période à $-{{a}}$ : $f({{eval:k*T-a}})=?$",VB,[b(),c(),c()],
     ["$f$ est "+par+" : $f(-{{a}})="+('-' if im else '')+"f({{a}})="+r+"$.","${{eval:T-a}}=-{{a}}+{{T}}$, donc $f({{eval:T-a}})=f(-{{a}})="+r+"$.","${{eval:k*T-a}}=-{{a}}+{{k}}\\times{{T}}$, donc $f({{eval:k*T-a}})=f(-{{a}})="+r+"$."],"Si $f$ est paire, $f(-x)=f(x)$ ; si $f$ est impaire, $f(-x)=-f(x)$. Ajouter la période ne change pas la valeur.",dr)
M(D,'O7p-pas-a-pas',"Trouver d'autres valeurs avec la parité et la période : pas à pas","Trois étapes guidées.",PP,'TSPE-598',1,90,[pas('paire',{'T':6,'a':1,'k':2,'v':4}),pas('impaire',{'T':7,'a':2,'k':3,'v':5})])
