from lib import *
D='tspe-objectifs-convexite-calcul'
S2="\n\n$f''(x)=?$"; T11="Calculer une dérivée seconde : cas %d"
H11="Calcule d'abord $f'(x)$, puis dérive encore une fois."
fp="C'est $f'(x)$ : dérive encore une fois."
def sec(f,f1,f2,errs,vs,dr,st,h=H11,cond=()): return V(soit(f)+S2,vs,[B(f2,(f1,'Dérivée première',fp),*errs)],st,h,dr,cond)
kk='-4|-3|-2|2|3|4'
E1=ex('{{k}}x')
M(D,'O11a-derivee-seconde-exponentielle',"Calculer une dérivée seconde avec une exponentielle simple","Fonctions a·e^(kx) et a·e^(kx) + bx².",DS,'TSPE-409',2,75,[
 sec('{{a}}'+E1,'{{eval:a*k}}'+E1,'{{eval:a*k^2}}'+E1,[('{{a}}'+E1,'Coefficient k oublié',"Chaque dérivation multiplie par ${{k}}$ : la dérivée de $"+E1+"$ est ${{k}}"+E1+"$.")],{'a':'2..5;±','k':kk},{'a':3,'k':-2},["$f'(x)={{eval:a*k}}"+E1+"$.","On dérive encore : $f''(x)={{eval:a*k^2}}"+E1+"$."]),
 sec('{{a}}'+E1+'{{b;+}}x^2','{{eval:a*k}}'+E1+'{{eval:2*b;+}}x','{{eval:a*k^2}}'+E1+'{{eval:2*b;+}}',[('{{eval:a*k^2}}'+E1,'Terme en x² oublié',"La dérivée de ${{b}}x^2$ est ${{eval:2*b}}x$, puis ${{eval:2*b}}$.")],{'a':'2..5;±','k':kk,'b':'2..5;±'},{'a':3,'k':-2,'b':4},["$f'(x)={{eval:a*k}}"+E1+"{{eval:2*b;+}}x$.","On dérive encore : $f''(x)={{eval:a*k^2}}"+E1+"{{eval:2*b;+}}$."])],LIBRE)
M(D,'O11b-derivee-seconde-polynome',T11%1,"Polynôme.",DS,'TSPE-409',1,75,[
 sec('{{a}}x^3{{b;+}}x^2{{c;+}}x{{d;+}}','{{eval:3*a}}x^2{{eval:2*b;+}}x{{c;+}}','{{eval:6*a}}x{{eval:2*b;+}}',[('{{eval:6*a}}x{{b;+}}','Terme en x²',"La dérivée de ${{b}}x^2$ est ${{eval:2*b}}x$, puis ${{eval:2*b}}$.")],{'a':'2..5;±','b':'2..9;±','c':'2..9;±','d':'1..9;±'},{'a':2,'b':-3,'c':5,'d':1},["$f'(x)={{eval:3*a}}x^2{{eval:2*b;+}}x{{c;+}}$.","On dérive encore : $f''(x)={{eval:6*a}}x{{eval:2*b;+}}$."]),
 sec('{{a}}x^4{{b;+}}x^3{{c;+}}x^2','{{eval:4*a}}x^3{{eval:3*b;+}}x^2{{eval:2*c;+}}x','{{eval:12*a}}x^2{{eval:6*b;+}}x{{eval:2*c;+}}',[('{{eval:12*a}}x^2{{eval:6*b;+}}x','Terme en x² oublié',"La dérivée de ${{c}}x^2$ est ${{eval:2*c}}x$, puis ${{eval:2*c}}$.")],{'a':'2..4;±','b':'2..5;±','c':'2..9;±'},{'a':2,'b':-3,'c':5},["$f'(x)={{eval:4*a}}x^3{{eval:3*b;+}}x^2{{eval:2*c;+}}x$.","On dérive encore : $f''(x)={{eval:12*a}}x^2{{eval:6*b;+}}x{{eval:2*c;+}}$."])],LIBRE)
P1='\\left({{a}}x{{b;+}}\\right)'+E1; Q1='\\left({{eval:a*k}}x{{eval:a+b*k;+}}\\right)'+E1; Q2='\\left({{eval:a*k^2}}x{{eval:2*a*k+b*k^2;+}}\\right)'+E1
M(D,'O11c-derivee-seconde-produit',T11%2,"Fonction de la forme (ax + b)e^(kx).",DS,'TSPE-409',3,150,[
 sec(P1,Q1,Q2,[('{{eval:a*k^2}}'+E1,'Produit des dérivées',"À chaque étape, c'est un produit : $(uv)'=u'v+uv'$."),('\\left({{eval:a*k^2}}x{{eval:a*k+b*k^2;+}}\\right)'+E1,'Terme oublié',"Dans la seconde dérivation, dérive aussi ${{eval:a*k}}x$.")],{'a':'2..4;±','b':'1..5;±','k':'-3|-2|2|3'},{'a':2,'b':1,'k':-3},["$f'(x)={{a}}"+E1+"{{k;+}}"+P1+"$, soit $f'(x)="+Q1+"$.","On dérive encore ce produit : $f''(x)={{eval:a*k}}"+E1+"{{k;+}}"+Q1+"$, soit $f''(x)="+Q2+"$."],"À chaque étape, dérive un produit, puis mets l'exponentielle en facteur.",['a+b*k != 0','2*a+b*k != 0'])],LIBRE)
def tri(u,up,upp,u2,vs,dr):
    G=ex(u); return sec(G,'\\left('+up+'\\right)'+G,u2+G,[('{{eval:%s}}'%upp+G,'Produit des dérivées',"$f'(x)$ est un produit : $(uv)'=u'v+uv'$."),('\\left('+up+'\\right)^2'+G,'Terme oublié',"Il manque la dérivée du facteur $"+up+"$.")],vs,dr,["$f'(x)="+("\\left("+up+"\\right)" if ";+" in up else up)+G+"$.","C'est un produit : $f''(x)={{eval:%s}}"%upp+G+"+\\left("+up+"\\right)^2"+G+"$, soit $f''(x)="+u2+G+"$."],"Dérive $"+e+"^u$, puis dérive le produit obtenu.")
M(D,'O11d-derivee-seconde-exponentielle-trinome',T11%3,"Exponentielle d'un trinôme.",DS,'TSPE-409',3,150,[
 tri('{{a}}x^2','{{eval:2*a}}x','2*a','\\left({{eval:4*a^2}}x^2{{eval:2*a;+}}\\right)',{'a':'2..4;±'},{'a':-2}),
 tri('{{a}}x^2{{b;+}}x','{{eval:2*a}}x{{b;+}}','2*a','\\left({{eval:4*a^2}}x^2{{eval:4*a*b;+}}x{{eval:b^2+2*a;+}}\\right)',{'a':'2..3;±','b':'2..5;±'},{'a':-2,'b':3})],LIBRE)
# O12
CV="Trouver où une fonction est convexe ou concave : cas %d"
dv="deux fois dérivable sur "
SF="C'est l'autre intervalle : $f$ est convexe quand $f'$ est croissante, concave quand $f'$ est décroissante."
def br(a,b): return '[{{%s}};{{%s}}]'%(a,b)
def ce(c): return si(c,'concave','convexe')
H12="$f$ est convexe quand $f'$ est croissante, concave quand $f'$ est décroissante."
M(D,'O12a-convexite-variations-de-f-prime',CV%1,"Tableau de variations de f′.",CA,'TSPE-585',2,60,[
 V("Soit $f$ une fonction "+dv+"$\\left[{{A}}\\,;{{Z}}\\right]$. Voici le tableau de variations de sa dérivée $f'$.\n\n"+tab('{{A}}, {{r}}, {{Z}}',(),['{{A}}: {{u}}, '+tb('w'),'{{r}}: {{m}}, '+bt('w'),'{{Z}}: {{v}}, '+tb('w')],"f'(x)")+"\n\n"+CCV,
  {'w':'1|-1','r':'-2..3','g':'2..5','j':'2..5','A':'eval:r-g','Z':'eval:r+j','m':'-4..4','h':'1..4','l':'5..7','u':'eval:m+w*h','v':'eval:m+w*l'},
  [I(si('w',br('r','Z'),br('A','r')),(si('w',br('A','r'),br('r','Z')),'Autre côté',SF),(br('A','Z'),'Tout l\'intervalle',"$f'$ change de sens de variation en ${{r}}$.")),I(si('w',br('A','r'),br('r','Z')),(si('w',br('r','Z'),br('A','r')),'Autre côté',SF),(br('A','Z'),'Tout l\'intervalle',"$f'$ change de sens de variation en ${{r}}$."))],
  ["$f'$ est croissante sur $"+si('w',br('r','Z'),br('A','r'))+"$ : $f$ y est convexe.","$f'$ est décroissante sur $"+si('w',br('A','r'),br('r','Z'))+"$ : $f$ y est concave."],H12,{'w':1,'r':1,'g':3,'j':4,'m':-1,'h':2,'l':5}),
 V("Soit $f$ une fonction "+dv+"$\\mathbb{R}$. Voici le tableau de variations de sa dérivée $f'$.\n\n"+tab('-inf, {{p}}, {{q}}, +inf',(),['-inf: '+i_('-w')+', '+bt('w'),'{{p}}: {{u}}, '+tb('w'),'{{q}}: {{v}}, '+bt('w'),'+inf: '+i_('w')+', '+tb('w')],"f'(x)")+"\n\nLe plus grand intervalle sur lequel $f$ est "+ce('w')+" est $?$",
  {'w':'1|-1','p':'-5..1','d':'2..5','q':'eval:p+d','m':'-3..3','h':'1..4','u':'eval:m+w*h','v':'eval:m-w*h'},
  [I(br('p','q'),(g_('{{p}}'),'Autre côté',SF),(d_('{{q}}'),'Autre côté, à droite',SF),(si('w',br('v','u'),br('u','v')),'Valeurs de f′',"Un intervalle se lit sur la ligne de $x$, pas sur celle de $f'(x)$."))],
  ["$f'$ est "+si('w','décroissante','croissante')+" sur $"+br('p','q')+"$ : $f$ y est "+ce('w')+"."],H12,{'w':1,'p':-1,'d':3,'m':1,'h':4},['p != m-h','p != 0','q != 0'])],OPT)
def ts(dm,l): return tab(dm,[("f''(x)",l)])
S12="Soit $f$ une fonction "+dv+"$\\mathbb{R}$. Voici le tableau de signes de $f''(x)$.\n\n"
H2="$f$ est convexe quand $f''(x)$ est positif, concave quand $f''(x)$ est négatif."
M(D,'O12b-convexite-signe-de-f-seconde',CV%2,"Tableau de signes de f″.",CA,'TSPE-586',2,60,[
 V(S12+ts('-inf, {{r}}, +inf',['-inf,{{r}}: '+s_('-w'),'{{r}}: z','{{r}},+inf: '+s_('w')])+"\n\n"+CCV,{'w':'1|-1','r':'1..9;±'},deux('w','{{r}}'),["$f''(x)$ est positif sur $"+si('w',d_('{{r}}'),g_('{{r}}'))+"$ : $f$ y est convexe.","$f''(x)$ est négatif sur $"+si('w',g_('{{r}}'),d_('{{r}}'))+"$ : $f$ y est concave."],H2,{'w':-1,'r':3}),
 V(S12+ts('-inf, {{p}}, {{q}}, +inf',['-inf,{{p}}: '+s_('w'),'{{p}}: z','{{p}},{{q}}: '+s_('-w'),'{{q}}: z','{{q}},+inf: '+s_('w')])+"\n\nLe plus grand intervalle sur lequel $f$ est "+ce('w')+" est $?$",{'w':'1|-1','p':'-6..2','d':'2..6','q':'eval:p+d'},
  [I(br('p','q'),(g_('{{p}}'),'Autre côté',AUTRE),(d_('{{q}}'),'Autre côté, à droite',AUTRE))],["$f''(x)$ est "+si('w','négatif','positif')+" sur $"+br('p','q')+"$ : $f$ y est "+ce('w')+"."],H2,{'w':1,'p':-1,'d':3}),
 V(S12+ts('-inf, {{p}}, {{q}}, +inf',['-inf,{{p}}: '+s_('-w'),'{{p}}: z','{{p}},{{q}}: '+s_('-w'),'{{q}}: z','{{q}},+inf: '+s_('w')])+"\n\n"+CCV,{'w':'1|-1','p':'-6..2','d':'2..6','q':'eval:p+d'},
  deux('w','{{q}}',('{{p}}','Zéro sans changement de signe',"En ${{p}}$, $f''(x)$ s'annule sans changer de signe : la convexité ne change pas.")),["En ${{p}}$, $f''(x)$ s'annule sans changer de signe : seul ${{q}}$ compte.","$f$ est convexe sur $"+si('w',d_('{{q}}'),g_('{{q}}'))+"$ et concave sur $"+si('w',g_('{{q}}'),d_('{{q}}'))+"$."],H2,{'w':1,'p':-1,'d':3})],OPT)
# O13
T13="Étudier la convexité d'une fonction : cas %d"
H13="Calcule $f''(x)$, puis étudie son signe."
F3='{{eval:a*x^3-3*a*r*x^2+c*x+d}}'
sr=lambda r:('{{eval:-%s}}'%r,'Signe de la racine',"$f''(x)$ s'annule en ${{%s}}$ : attention au signe."%r)
M(D,'O13a-convexite-degre-trois',T13%1,"Polynôme de degré 3.",CA,'TSPE-586',2,120,[
 V(soit(F3)+"\n\n"+CCV,{**X,'a':'1..3;±','r':'1..5;±','c':'1..9;±','d':'1..9;±'},deux('a','{{r}}',sr('r'),('{{eval:2*r}}','Terme en x²',"La dérivée de ${{eval:-3*a*r}}x^2$ est ${{eval:-6*a*r}}x$, puis ${{eval:-6*a*r}}$.")),
  ["$f'(x)={{eval:3*a*x^2-6*a*r*x+c}}$ et $f''(x)={{eval:6*a*x-6*a*r}}$, qui s'annule en ${{r}}$.","$f''(x)$ est {{if:a>0|négatif avant ${{r}}$, positif après|positif avant ${{r}}$, négatif après}} : $f$ est convexe sur $"+si('a',d_('{{r}}'),g_('{{r}}'))+"$ et concave sur $"+si('a',g_('{{r}}'),d_('{{r}}'))+"$."],H13,{'a':-2,'r':3,'c':1,'d':5})],OPT)
F4='{{eval:a*x^4-2*a*(p+q)*x^3+6*a*p*q*x^2+c*x}}'
M(D,'O13b-convexite-degre-quatre',T13%2,"Polynôme de degré 4.",CA,'TSPE-586',3,180,[
 V(soit(F4)+"\n\nLe plus grand intervalle sur lequel $f$ est "+ce('a')+" est $?$",{**X,'a':'1|-1','p':'-4..2','d':'1..5','q':'eval:p+d','c':'1..9;±'},
  [I(br('p','q'),(g_('{{p}}'),'Autre côté',AUTRE),(d_('{{q}}'),'Autre côté, à droite',AUTRE),('[{{eval:-q}};{{eval:-p}}]','Signe des racines',"Les racines de $f''(x)$ sont ${{p}}$ et ${{q}}$ : attention aux signes."))],
  ["$f'(x)={{eval:4*a*x^3-6*a*(p+q)*x^2+12*a*p*q*x+c}}$ et $f''(x)={{eval:12*a*x^2-12*a*(p+q)*x+12*a*p*q}}$.","Ce trinôme a pour racines ${{p}}$ et ${{q}}$. Entre elles, il est "+si('a','négatif','positif')+" : $f$ est "+ce('a')+" sur $"+br('p','q')+"$."],"$f''(x)$ est un trinôme : cherche ses racines, puis son signe.",{'a':1,'p':-1,'d':3,'c':5},['p != 0','q != 0','p+q != 0'])],OPT)
KZ={**X,'k':'-3|-2|2|3','c':'1..3;±','z':'1..3;±','n':'eval:k*c'}
G3='\\left({{eval:k*c*x-c*(k*z+2)}}\\right)'+E1; G31='\\left({{eval:k^2*c*x-k*c*(k*z+1)}}\\right)'+E1; G32='\\left({{eval:k^3*c*x-k^3*c*z}}\\right)'+E1
D32="$f'(x)="+G31+"$ et $f''(x)="+G32+"$."
zp=('{{eval:z+1/k}}','Zéro de f′',"C'est la valeur qui annule $f'(x)$ : la convexité se lit sur $f''(x)$.")
M(D,'O13c-convexite-produit-exponentielle',T13%3,"Produit avec une exponentielle.",CA,'TSPE-586',3,210,[
 V(soit(G3)+"\n\n"+CCV,KZ,deux('n','{{z}}',zp,sr('z')),[D32,"L'exponentielle est strictement positive : $f''(x)$ est du signe de ${{eval:k^3*c*x-k^3*c*z}}$, qui s'annule en ${{z}}$.","$f$ est convexe sur $"+si('n',d_('{{z}}'),g_('{{z}}'))+"$ et concave sur $"+si('n',g_('{{z}}'),d_('{{z}}'))+"$."],"Dérive deux fois, avec l'exponentielle en facteur, puis étudie le signe de l'autre facteur.",{'k':-2,'c':3,'z':2},['k*z+2 != 0'])],OPT)
# O14
T14="Trouver un point d'inflexion par le calcul : cas %d"
XY="La courbe de $f$ a un point d'inflexion. Ses coordonnées sont :\n\n$x=?$\n\n$y=?$"
H14="Le point d'inflexion est là où $f''(x)$ s'annule en changeant de signe."
M(D,'O14a-point-d-inflexion-degre-trois',T14%1,"Degré 3 : abscisse et ordonnée.",PIF,'TSPE-412',2,150,[
 V(soit('{{eval:a*x^3-3*a*r*x^2+(3*a*r^2+m)*x+n-a*r^3-m*r}}')+"\n\n"+XY,{**X,'a':'1|-1|2','r':'1..3;±','m':'1..5;±','n':'2..9;±'},
  [B('{{r}}',('{{eval:-r}}','Signe',"Résous $f''(x)=0$ : attention au signe."),('{{eval:2*r}}','Terme en x²',"La dérivée de ${{eval:-3*a*r}}x^2$ est ${{eval:-6*a*r}}x$, puis ${{eval:-6*a*r}}$.")),B('{{n}}',('0',"Valeur de f″","C'est $f''({{r}})$ : l'ordonnée du point est $f({{r}})$."),('{{m}}','Valeur de f′',"C'est $f'({{r}})$ : l'ordonnée du point est $f({{r}})$."))],
  ["$f'(x)={{eval:3*a*x^2-6*a*r*x+3*a*r^2+m}}$ et $f''(x)={{eval:6*a*x-6*a*r}}$.","$f''(x)$ s'annule en changeant de signe en ${{r}}$.","L'ordonnée est $f({{r}})={{n}}$."],H14,{'a':1,'r':2,'m':-3,'n':4},['m != n','3*a*r^2+m != 0','n-a*r^3-m*r != 0'])],LIBRE)
rd=lambda p:('%s'%p,'Zéro sans changement de signe',"En $%s$, $f''(x)$ s'annule sans changer de signe : ce n'est pas un point d'inflexion."%p)
UN="\n\nLa courbe de $f$ a un seul point d'inflexion. Son abscisse est $x=?$"
M(D,'O14b-f-seconde-sans-changement-de-signe',T14%2,"f″ s'annule deux fois, mais ne change de signe qu'une fois.",PIF,'TSPE-412',3,150,[
 V(soit('{{eval:a*x^5-5*a*s*x^4+c*x}}')+UN,{**X,'a':'1..3;±','s':'1..3;±','c':'1..9;±'},[B('{{eval:3*s}}',rd('0'),('{{eval:-3*s}}','Signe',"Résous $f''(x)=0$ : attention au signe."),('{{eval:4*s}}','Zéro de f′ sans le terme en x',"Calcule $f''(x)$, pas $f'(x)$."))],
  ["$f'(x)={{eval:5*a*x^4-20*a*s*x^3+c}}$ et $f''(x)={{eval:20*a*x^3-60*a*s*x^2}}={{eval:20*a}}x^2(x{{eval:-3*s;+}})$.","$f''(x)$ s'annule en $0$ et en ${{eval:3*s}}$. Comme $x^2$ est positif, il ne change de signe qu'en ${{eval:3*s}}$."],"Factorise $f''(x)$, puis cherche où il change de signe.",{'a':1,'s':2,'c':3}),
 V("Soit $f$ une fonction "+dv+"$\\mathbb{R}$, avec $f''(x)=(x{{eval:-p;+}})^2({{eval:a*x-a*q}})"+e+"^{x}$."+UN,{**X,'p':'1..6;±','q':'1..6;±','a':'2..5;±'},[B('{{q}}',rd('{{p}}'),('{{eval:-q}}','Signe',"Résous ${{a}}x{{eval:-a*q;+}}=0$ : attention au signe."))],
  ["$f''(x)$ s'annule en ${{p}}$ et en ${{q}}$.","Un carré et une exponentielle sont positifs : $f''(x)$ ne change de signe qu'en ${{q}}$."],"Cherche où chaque facteur s'annule, puis lequel change de signe.",{'p':3,'q':-2,'a':2},['p != q','p != -q'])],LIBRE)
M(D,'O14c-point-d-inflexion-exponentielle',T14%3,"Produit avec une exponentielle.",PIF,'TSPE-412',3,240,[
 V(soit(G3)+"\n\n"+XY,KZ,[B('{{z}}',('{{eval:z+1/k}}','Zéro de f′',"C'est la valeur qui annule $f'(x)$ : le point d'inflexion se cherche avec $f''(x)$."),('{{eval:z+2/k}}','Zéro de f',"C'est la valeur qui annule $f(x)$ : le point d'inflexion se cherche avec $f''(x)$."),('{{eval:-z}}','Signe',"Résous $f''(x)=0$ : attention au signe.")),
  B('{{eval:-2*c}}'+ex('{{eval:k*z}}'),('0','Valeur de f″',"C'est $f''({{z}})$ : l'ordonnée du point est $f({{z}})$."),('{{eval:-2*c}}','Exponentielle oubliée',"Multiplie par l'exponentielle : $"+ex('{{eval:k*z}}')+"$."))],
  [D32,"L'exponentielle est strictement positive : $f''(x)$ s'annule en changeant de signe en ${{z}}$.","L'ordonnée est $f({{z}})={{eval:-2*c}}"+ex('{{eval:k*z}}')+"$."],H14,{'k':-2,'c':3,'z':2},['k*z+2 != 0','k*z+1 != 0'])],LIBRE)
