from lib import *
from g1 import eq
from g2 import two,U,sg
D='tspe-objectifs-limites-etudier'; AS=' > asymptotes'; LP=' > limite en un point'
dom='sur $\\mathbb{R}\\setminus\\left\\{ {{r}} \\right\\}$'
HA="Limite finie en l'infini : asymptote horizontale. Limite infinie en un nombre : asymptote verticale."
LH="Asymptote horizontale : $?$"; LVe="Asymptote verticale : $?$"
CO="La courbe de $f$ a deux asymptotes parallèles aux axes. Donne leurs équations.\n\n"
def ech(v,a,m): return ('%s=%s'%(v,a),'Axes échangés',m)
yv="Une asymptote horizontale a une équation de la forme $y=k$."; xv="Une asymptote verticale a une équation de la forme $x=k$."
sv=('x={{eval:-r}}','Signe',"Cherche la valeur de $x$ qui annule le dénominateur, avec son signe.")
M(D,'O19a-asymptotes-homographique',"Trouver les asymptotes d'une courbe : cas 1","Une horizontale, une verticale.",AS,'TSPE-404',2,75,[
 V(soit('\\dfrac{ {{a}}x{{b;+}} }{ {{c}}x{{eval:-c*r;+}} }',dom)+"\n\n"+CO+LH+"\n\n"+LVe,{'a':'2..9;±','b':'1..9;±','c':'2..5','r':'1..5;±','N':'eval:a*r+b'},
  [eq('y','{{eval:a/c}}',('y={{eval:-b/(c*r)}}','Termes constants',"En l'infini, ce sont les termes en $x$ qui comptent."),ech('x','{{eval:a/c}}',yv)),eq('x','{{r}}',sv,ech('y','{{r}}',xv))],
  ["En l'infini, on factorise par $x$ : $f(x)$ tend vers ${{eval:a/c}}$. L'asymptote horizontale a pour équation $y={{eval:a/c}}$.","Le dénominateur s'annule en ${{r}}$, où le numérateur vaut ${{N}}$ : la limite est infinie. L'asymptote verticale a pour équation $x={{r}}$."],HA,{'a':-3,'b':1,'c':2,'r':2},['N != 0']),
 V(soit('\\dfrac{ {{a}}x{{b;+}} }{ x{{eval:-r;+}} }',dom)+"\n\n"+CO+LH+"\n\n"+LVe,{'a':'2..9;±','b':'1..9;±','r':'1..9;±','N':'eval:a*r+b'},
  [eq('y','{{a}}',('y={{eval:-b/r}}','Termes constants',"En l'infini, ce sont les termes en $x$ qui comptent."),ech('x','{{a}}',yv)),eq('x','{{r}}',sv,ech('y','{{r}}',xv))],
  ["En l'infini, on factorise par $x$ : $f(x)$ tend vers ${{a}}$. L'asymptote horizontale a pour équation $y={{a}}$.","Le dénominateur s'annule en ${{r}}$, où le numérateur vaut ${{N}}$ : la limite est infinie. L'asymptote verticale a pour équation $x={{r}}$."],HA,{'a':-3,'b':1,'r':2},['N != 0']),
 V(soit('\\dfrac{ {{b}} }{ {{c}}x{{eval:-c*r;+}} }',dom)+"\n\n"+CO+LH+"\n\n"+LVe,{'b':'1..9;±','c':'2..5','r':'1..5;±'},
  [eq('y','0',('y={{eval:b/c}}','Coefficients divisés',"Le numérateur est constant et le dénominateur tend vers l'infini."),ech('x','0',yv)),eq('x','{{r}}',sv,ech('y','{{r}}',xv))],
  ["En l'infini, le dénominateur tend vers l'infini : $f(x)$ tend vers $0$. L'asymptote horizontale a pour équation $y=0$.","Le dénominateur s'annule en ${{r}}$ : la limite est infinie. L'asymptote verticale a pour équation $x={{r}}$."],HA,{'b':3,'c':2,'r':2})])
C3="La courbe de $f$ a trois asymptotes parallèles aux axes. Donne leurs équations.\n\n"+LH+"\n\nAsymptotes verticales, de gauche à droite : $?$ et $?$"
d2='sur $\\mathbb{R}\\setminus\\left\\{ -{{a}}\\,;{{a}} \\right\\}$'
def tr(ex,h,eh,vs,dr,ph,cond):
    og=('x={{a}}','Ordre',"L'asymptote la plus à gauche a la plus petite abscisse."); od=('x=-{{a}}','Ordre',"L'asymptote la plus à droite a la plus grande abscisse.")
    ca=('x={{eval:a^2}}','Racine oubliée',"Résous $x^2={{eval:a^2}}$.")
    return V(soit(ex,d2)+"\n\n"+C3,vs,[eq('y',h,*eh),eq('x','-{{a}}',og,('x={{eval:-a^2}}','Racine oubliée',"Résous $x^2={{eval:a^2}}$.")),eq('x','{{a}}',od,ca)],[ph,"$x^2-{{eval:a^2}}$ s'annule en $-{{a}}$ et en ${{a}}$, où le numérateur n'est pas nul : la limite est infinie en chacun. Les asymptotes verticales ont pour équations $x=-{{a}}$ et $x={{a}}$."],HA,dr,cond)
M(D,'O19b-asymptotes-deux-verticales',"Trouver les asymptotes d'une courbe : cas 2","Deux asymptotes verticales.",AS,'TSPE-404',2,90,[
 tr('\\dfrac{ {{c}}x{{d;+}} }{x^2-{{eval:a^2}}}','0',[('y={{c}}','Coefficient du numérateur',"Le degré du dénominateur est le plus grand : cherche la limite."),ech('x','0',yv)],{'a':'2..6','c':'2..9;±','d':'1..9;±'},{'a':3,'c':2,'d':1},"En l'infini, le degré du dénominateur est le plus grand : $f(x)$ tend vers $0$. L'asymptote horizontale a pour équation $y=0$.",['c*a+d != 0','d-c*a != 0']),
 tr('\\dfrac{ {{c}}x^2{{d;+}} }{x^2-{{eval:a^2}}}','{{c}}',[('y=0','Degrés égaux',"Le numérateur et le dénominateur ont le même degré : simplifie par $x^2$."),ech('x','{{c}}',yv)],{'a':'2..6','c':'2..9;±','d':'1..9;±'},{'a':3,'c':2,'d':1},"En l'infini, on simplifie par $x^2$ : $f(x)$ tend vers ${{c}}$. L'asymptote horizontale a pour équation $y={{c}}$.",['c*a^2+d != 0'])])
C2="La courbe de $f$ a deux asymptotes horizontales. Donne leurs équations.\n\nEn $-\\infty$ : $?$\n\nEn $+\\infty$ : $?$"
def dh(ex,g,d,vs,dr,st,cond,eg): return V(soit(ex)+"\n\n"+C2,vs,[eq('y',g,('y=%s'%d,'Côtés échangés',"C'est l'asymptote en $+\\infty$ : en $-\\infty$, l'exponentielle tend vers $0$."),*eg),eq('y',d,('y=%s'%g,'Côtés échangés',"C'est l'asymptote en $-\\infty$ : en $+\\infty$, l'exponentielle devient très grande."),ech('x',d,yv))],st,"Cherche la limite en $-\\infty$, puis en $+\\infty$ : l'exponentielle ne se comporte pas de la même façon.",dr,cond)
M(D,'O19c-asymptotes-deux-horizontales',"Trouver les asymptotes d'une courbe : cas 3","Deux asymptotes horizontales.",AS,'TSPE-404',2,75,[
 dh('\\dfrac{ {{a}}\\mathrm{e}^{x}{{b;+}} }{\\mathrm{e}^{x}+{{d}}}','{{m}}','{{a}}',{'a':'2..9;±','m':'1..5;±','d':'2..5','b':'eval:m*d'},{'a':3,'m':-2,'d':4},["En $-\\infty$, $\\mathrm{e}^x$ tend vers $0$ : $f(x)$ tend vers ${{m}}$, quotient de ${{b}}$ par ${{d}}$. L'asymptote a pour équation $y={{m}}$.","En $+\\infty$, on factorise par $\\mathrm{e}^x$ et on simplifie : $f(x)$ tend vers ${{a}}$. L'asymptote a pour équation $y={{a}}$."],['a != m'],[('y={{b}}','Dénominateur oublié',"Le dénominateur tend vers ${{d}}$ : il faut diviser.")]),
 dh('{{a}}{{if:k>0|+|-}}\\dfrac{ {{eval:abs(k)}} }{\\mathrm{e}^{x}+1}','{{eval:a+k}}','{{a}}',{'a':'1..9;±','k':'2..9;±'},{'a':3,'k':-5},["En $-\\infty$, $\\mathrm{e}^x$ tend vers $0$ : le dénominateur tend vers $1$, donc $f(x)$ tend vers ${{eval:a+k}}$. L'asymptote a pour équation $y={{eval:a+k}}$.","En $+\\infty$, le quotient tend vers $0$ : $f(x)$ tend vers ${{a}}$. L'asymptote a pour équation $y={{a}}$."],[],[('x={{eval:a+k}}','Axes échangés',yv)])])
# tableaux
T0="Voici son tableau de variations, sans ses limites. Complète-le.\n\n"
bt=lambda c:"{{if:%s>0|bottom|top}}"%c; tb=lambda c:"{{if:%s>0|top|bottom}}"%c; i_=lambda c:"{{if:%s>0|+inf|-inf}}"%c
def tab(domn,sign,var): return "```variation\nvariable: x\ndomain: "+domn+"\n\n"+("sign: f'(x)\n"+''.join('  %s\n'%s for s in sign)+"\n" if sign else '')+"variation: f(x)\n"+'\n'.join('  '+v for v in var)+"\n```"
vu=lambda t:t.replace('?+','+').replace('?-','-').replace('?0','0').replace('?{{','{{')
E0=B('',)
def lc(*e): return B('',*e)
ccm=lambda s:('0','Exponentielle écrasée',s)
va={'a':'2..5;±','m':'1..5;±','b':'eval:a*m','z':'eval:-m-1','v':'eval:1-m'}
def o20(ex,var,blanks,vs,dr,j,st,h,dm='-inf, {{z}}, +inf',dd='sur $\\mathbb{R}$',cond=()):
    t=tab(dm,[],var); return V(soit(ex,dd)+" "+T0+t,vs,blanks,st+[vu(t)],h,dr,cond,justes=j)
HE="Développe si besoin : en l'infini, l'exponentielle l'emporte sur les puissances de $x$."
M(D,'O20a-tableau-limites-exponentielle',"Compléter un tableau de variations avec les limites : cas 1","Avec une exponentielle.",'','TSPE-397',2,75,[
 o20('\\left({{a}}x{{b;+}}\\right)\\mathrm{e}^{x}',['-inf: ?0, '+tb('a'),'{{z}}: {{eval:-a}}\\mathrm{e}^{ {{z}} }, '+bt('a'),'+inf: ?'+i_('a')+', '+tb('a')],
  [lc(('{{if:a>0|-\\infty|+\\infty}}','Puissance qui gagne',"En $-\\infty$, c'est une forme $\\infty\\times0$ : l'exponentielle l'emporte."),('{{b}}','Constante',"${{b}}$ est multiplié par $\\mathrm{e}^x$, qui tend vers $0$.")),lc(('{{if:a>0|-\\infty|+\\infty}}','Signe',"En $+\\infty$, regarde le signe de ${{a}}x$."),('0','Limites échangées',"C'est en $-\\infty$ que l'exponentielle tend vers $0$."))],
  {'a':'2..5;±','m':'1..5;±','b':'eval:a*m','z':'eval:-m-1'},{'a':-2,'m':3},['0','-\\infty'],["En $-\\infty$, par croissances comparées, $f(x)$ tend vers $0$.","En $+\\infty$, les deux facteurs tendent vers l'infini : $f(x)$ tend vers ${{if:a>0|+\\infty|-\\infty}}$."],"Y a-t-il une forme indéterminée ? Si oui, l'exponentielle l'emporte."),
 o20('\\left({{a}}x{{b;+}}\\right)\\mathrm{e}^{-x}',['-inf: ?'+i_('-a')+', '+bt('a'),'{{v}}: {{a}}\\mathrm{e}^{ {{eval:m-1}} }, '+tb('a'),'+inf: ?0, '+bt('a')],
  [lc(('{{if:a>0|+\\infty|-\\infty}}','Signe',"En $-\\infty$, $\\mathrm{e}^{-x}$ tend vers $+\\infty$ : regarde le signe de ${{a}}x$."),('0','Limites échangées',"C'est en $+\\infty$ que $\\mathrm{e}^{-x}$ tend vers $0$.")),lc(('{{if:a>0|+\\infty|-\\infty}}','Puissance qui gagne',"En $+\\infty$, c'est une forme $\\infty\\times0$ : l'exponentielle l'emporte."))],
  {'a':'2..5;±','m':'3..6','b':'eval:a*m','v':'eval:1-m'},{'a':-2,'m':3},['+\\infty','0'],["En $-\\infty$, $\\mathrm{e}^{-x}$ tend vers $+\\infty$ : par produit, $f(x)$ tend vers ${{if:a>0|-\\infty|+\\infty}}$.","En $+\\infty$, par croissances comparées, $f(x)$ tend vers $0$."],"Y a-t-il une forme indéterminée ? Si oui, l'exponentielle l'emporte.",dm='-inf, {{v}}, +inf')])
M(D,'O20b-tableau-limites-inverse',"Compléter un tableau de variations avec les limites : cas 2","Sur ]0 ; +∞[.",LP,'TSPE-573',2,75,[
 o20('{{a}}x{{if:a>0|+|-}}\\dfrac{ {{eval:abs(a)*r^2}} }{x}',['0: ||, right, ?'+i_('a')+', '+tb('a'),'{{r}}: {{eval:2*a*r}}, '+bt('a'),'+inf: ?'+i_('a')+', '+tb('a')],
  [lc(('{{if:a>0|-\\infty|+\\infty}}','Signe',"Quand $x$ est proche de $0$ et positif, c'est le quotient qui l'emporte : regarde son signe."),('0','Quotient en 0',"Diviser par un nombre très proche de $0$ donne un très grand résultat.")),lc(('{{if:a>0|-\\infty|+\\infty}}','Signe',"En $+\\infty$, le quotient tend vers $0$ : regarde le signe de ${{a}}x$."),('0','Quotient seul',"Le quotient tend vers $0$, mais pas ${{a}}x$."))],
  {'a':'2..5;±','r':'2..5'},{'a':-2,'r':3},['-\\infty','-\\infty'],["Quand $x$ tend vers $0$ avec $x>0$, le quotient tend vers ${{if:a>0|+\\infty|-\\infty}}$ et ${{a}}x$ vers $0$.","En $+\\infty$, le quotient tend vers $0$ et ${{a}}x$ vers ${{if:a>0|+\\infty|-\\infty}}$."],"Cherche la limite de chaque terme, d'abord en $0$, puis en $+\\infty$.",dm='0, {{r}}, +inf',dd=R0),
 o20('x^2{{if:k>0|+}}{{if:k<0|+}}\\dfrac{ {{eval:2*k^3}} }{x}{{b;+}}'.replace('{{if:k>0|+}}{{if:k<0|+}}','+'),['0: ||, right, ?+inf, top','{{k}}: {{eval:3*k^2+b}}, bottom','+inf: ?+inf, top'],
  [lc((MI,'Signe',"Pour $x>0$, le quotient est positif."),('{{b}}','Quotient en 0',"Diviser par un nombre très proche de $0$ donne un très grand résultat.")),lc((MI,'Signe',"$x^2$ tend vers $+\\infty$."),('{{b}}','Quotient seul',"Le quotient tend vers $0$, mais pas $x^2$."))],
  {'k':'1..3','b':'1..9;±'},{'k':2,'b':-3},['+\\infty','+\\infty'],["Quand $x$ tend vers $0$ avec $x>0$, le quotient tend vers $+\\infty$ et les autres termes ont une limite finie.","En $+\\infty$, le quotient tend vers $0$ et $x^2$ vers $+\\infty$."],"Cherche la limite de chaque terme, d'abord en $0$, puis en $+\\infty$.",dm='0, {{k}}, +inf',dd=R0)])
# O21
CT="\n\nComplète son tableau de variations, limites comprises.\n\n"; s_=lambda c:"{{if:%s>0|+|-}}"%c; HD="Dérive $f$, étudie le signe de $f'(x)$, puis cherche les limites."
G,Dn='↗','↘'
def o21(ex,dd,dm,sign,var,blanks,vs,dr,j,st,cond=(),extra=()):
    t=tab(dm,sign,var); sol='\n'.join(l for l in re.sub(r'\?(?=[+\-{\d])','',t).split('\n') if '?flèche' not in l)
    return V(soit(ex,dd)+CT+t,vs,blanks,st+[sol],HD,dr,cond,justes=j,extra=extra)
pq="w*(2*%s^3-3*(p+q)*%s^2+6*p*q*%s)+k"
oz=lambda o:('{{%s}}'%o,'Ordre',"Les valeurs de $x$ se rangent dans l'ordre croissant.")
sz=lambda o:('{{eval:-%s}}'%o,'Signes',"Cherche la valeur de $x$ qui annule $f'(x)$, avec son signe.")
im=lambda o:('{{%s}}'%o,'Images échangées',"C'est l'image de l'autre valeur.")
lh=lambda c:lc(('{{if:%s>0|-\\infty|+\\infty}}'%c,'Signe',"Regarde le signe du terme de plus haut degré."))
M(D,'O21a-tableau-complet-degre-trois',"Dresser un tableau de variations avec les limites : cas 1","Polynôme de degré 3.",'','TSPE-581',3,300,[
 o21('{{eval:2*w*x^3-3*w*(p+q)*x^2+6*w*p*q*x+k}}','sur $\\mathbb{R}$','-inf, ?{{p}}, ?{{q}}, +inf',
  ['-inf,{{p}}: ?'+s_('w'),'{{p}}: z','{{p}},{{q}}: ?'+s_('-w'),'{{q}}: z','{{q}},+inf: ?'+s_('w')],
  ['-inf: ?'+i_('-w')+', '+bt('w'),'{{p}}: ?{{y}}, '+tb('w'),'{{q}}: ?{{v}}, '+bt('w'),'+inf: ?'+i_('w')+', '+tb('w'),'-inf,{{p}}: ?flèche','{{p}},{{q}}: ?flèche','{{q}},+inf: ?flèche'],
  [B('',oz('q'),sz('q')),B('',oz('p'),sz('p')),E0,E0,E0,lh('-w'),E0,B('',im('v'),acceptDecimal=True),E0,B('',im('y'),acceptDecimal=True),E0,lh('w')],
  {'x':'x|x','w':'1|-1','p':'-3..2','d':'1..3','q':'eval:p+d','k':'1..5;±','y':'eval:'+pq%(('p',)*3),'v':'eval:'+pq%(('q',)*3)},{'w':1,'p':1,'d':1,'k':2},
  ['1','2','+','-','+',MI,G,'7',Dn,'6',G,PI],
  ["$f'(x)={{eval:6*w*x^2-6*w*(p+q)*x+6*w*p*q}}$ : ce trinôme a pour racines ${{p}}$ et ${{q}}$. Il est {{if:w>0|positif|négatif}} à l'extérieur des racines, {{if:w>0|négatif|positif}} entre elles.","En l'infini, $f(x)$ a la même limite que ${{eval:2*w*x^3}}$ : ${{if:w>0|-\\infty|+\\infty}}$ en $-\\infty$ et ${{if:w>0|+\\infty|-\\infty}}$ en $+\\infty$."],
  ['p != 0','q != 0','p + q != 0','q <= 3'],[('limites échangées',['1','2','+','-','+',PI,G,'7',Dn,'6',G,MI])])])
de=lambda c:"{{if:%s>0|négatif|positif}}"%c
M(D,'O21b-tableau-complet-quotient',"Dresser un tableau de variations avec les limites : cas 2","Quotient avec une valeur interdite.",LP,'TSPE-573',3,240,[
 o21('\\dfrac{ {{a}}x{{b;+}} }{x{{eval:-r;+}}}',dom,'-inf, {{r}}, +inf',
  ['-inf,{{r}}: ?'+s_('-N'),'{{r}}: ||','{{r}},+inf: ?'+s_('-N')],
  ['-inf: ?{{a}}, '+tb('N'),'{{r}}: ||, ?'+i_('-N')+', '+bt('N')+', ?'+i_('N')+', '+tb('N'),'+inf: ?{{a}}, '+bt('N'),'-inf,{{r}}: ?flèche','{{r}},+inf: ?flèche'],
  [E0,E0,lc(('{{eval:-b/r}}','Termes constants',"En l'infini, ce sont les termes en $x$ qui comptent."),(PI,'Un seul étage',"Le numérateur et le dénominateur tendent tous les deux vers l'infini : factorise par $x$.")),E0,lc(('{{if:N>0|+\\infty|-\\infty}}','Signe',"À gauche de ${{r}}$, le dénominateur est négatif.")),lc(('{{if:N>0|-\\infty|+\\infty}}','Signe',"À droite de ${{r}}$, le dénominateur est positif.")),E0,lc(('{{eval:-b/r}}','Termes constants',"En l'infini, ce sont les termes en $x$ qui comptent."))],
  {'a':'1..6;±','b':'1..9;±','r':'1..5;±','N':'eval:a*r+b'},{'a':3,'b':1,'r':2},
  ['-','-','3',Dn,MI,PI,Dn,'3'],
  ["$f'(x)=\\dfrac{ {{eval:-N}} }{\\left(x{{eval:-r;+}}\\right)^2}$, toujours {{if:N>0|négative|positive}}.","En l'infini, on factorise par $x$ : $f(x)$ tend vers ${{a}}$.","Quand $x$ tend vers ${{r}}$, le numérateur tend vers ${{N}}$ ; le dénominateur est négatif à gauche et positif à droite."],
  ['N != 0','abs(a) != 1'],[('variations inversées',['+','+','3',G,PI,MI,G,'3'])])])
M(D,'O21c-tableau-complet-exponentielle',"Dresser un tableau de variations avec les limites : cas 3","Fonction de la forme (ax + b)eˣ.",'','TSPE-581',3,240,[
 o21('\\left({{a}}x{{b;+}}\\right)\\mathrm{e}^{x}','sur $\\mathbb{R}$','-inf, ?{{z}}, +inf',
  ['-inf,{{z}}: ?'+s_('-a'),'{{z}}: z','{{z}},+inf: ?'+s_('a')],
  ['-inf: ?0, '+tb('a'),'{{z}}: ?{{eval:-a}}\\mathrm{e}^{ {{z}} }, '+bt('a'),'+inf: ?'+i_('a')+', '+tb('a'),'-inf,{{z}}: ?flèche','{{z}},+inf: ?flèche'],
  [B('',('{{eval:-m}}','Zéro de f',"C'est la valeur qui annule $f(x)$ : cherche celle qui annule $f'(x)$.")),E0,E0,lc(('{{if:a>0|-\\infty|+\\infty}}','Puissance qui gagne',"En $-\\infty$, c'est une forme $\\infty\\times0$ : l'exponentielle l'emporte.")),E0,lc(('{{eval:-a}}','Exponentielle oubliée',"Multiplie par $\\mathrm{e}^{ {{z}} }$.")),E0,lc(('{{if:a>0|-\\infty|+\\infty}}','Signe',"En $+\\infty$, regarde le signe de ${{a}}x$."))],
  {'a':'2..5;±','m':'1..5;±','b':'eval:a*m','z':'eval:-m-1'},{'a':2,'m':1},
  ['-2','-','+','0',Dn,'-2\\mathrm{e}^{-2}',G,PI],
  ["$f'(x)={{a}}\\mathrm{e}^x+\\left({{a}}x{{b;+}}\\right)\\mathrm{e}^x=\\left({{a}}x{{eval:a+b;+}}\\right)\\mathrm{e}^x$, du signe de ${{a}}x{{eval:a+b;+}}$, qui s'annule en ${{z}}$.","En $-\\infty$, par croissances comparées, $f(x)$ tend vers $0$. En $+\\infty$, $f(x)$ tend vers ${{if:a>0|+\\infty|-\\infty}}$."],
  ['z != 0'],[('variations inversées',['-2','+','-','0',G,'-2\\mathrm{e}^{-2}',Dn,PI])])])
# O22
def ctx(txt,var,f,rep,errs,ch,cerr,vs,dr,st,h,cond=()):
    return V(txt+"\n\n"+lim(PI,var,f)+"\n\nCela signifie que :\n\n"+choix(ch),vs,[B(rep,*errs,acceptDecimal=True),B('0',*[(str(i+1),'Lecture %d'%(i+1),m) for i,m in enumerate(cerr)])],st,h,dr,cond)
he="Que devient l'exponentielle quand $t$ devient très grand ?"
dep=lambda e:(e,'Valeur au départ',"C'est la valeur pour $t=0$ : ici, $t$ devient très grand.")
z=('0','Limite nulle',"L'exponentielle tend vers $0$, mais pas toute l'expression."); n0="La limite n'est pas $0$."; nf="La limite est un nombre : la grandeur ne grandit pas sans fin."; nd="C'est la valeur de départ, pas la limite."
M(D,'O22a-interpreter-stabilisation',"Interpréter une limite : cas 1","Une grandeur qui se stabilise.",'','TSPE-581',2,75,[
 ctx("On sort un yaourt du réfrigérateur. Sa température, en degrés Celsius, au bout de $t$ minutes est $T(t)={{a}}-{{d}}\\mathrm{e}^{-{{eval:k/100;d}}t}$.",'t','T(t)','{{a}}',[dep('{{eval:a-d}}'),z],["le yaourt finit par prendre la température de la pièce, ${{a}}~\\unit{°C}$","le yaourt se réchauffe sans jamais s'arrêter","le yaourt garde sa température de départ","le yaourt finit par geler"],[nf,nd,n0],{'a':'19..25','d':'14..17','k':'2|3|4|5'},{'a':20,'d':15,'k':4},["L'exponentielle tend vers $0$, donc $T(t)$ tend vers ${{a}}$.","Au bout d'un long moment, le yaourt est à la température de la pièce."],he),
 ctx("Un élève apprend à taper au clavier. Après $t$ heures d'entraînement, sa vitesse, en mots par minute, est $V(t)={{a}}-{{d}}\\mathrm{e}^{-{{eval:k/100;d}}t}$.",'t','V(t)','{{a}}',[dep('{{eval:a-d}}'),z],["avec beaucoup d'entraînement, sa vitesse se rapproche de ${{a}}$ mots par minute","sa vitesse augmente sans limite","sa vitesse ne change pas","il finit par ne plus savoir taper"],[nf,nd,n0],{'a':'50|60|70|80','d':'30|35|40','k':'2|3|4|5'},{'a':60,'d':40,'k':4},["L'exponentielle tend vers $0$, donc $V(t)$ tend vers ${{a}}$.","L'élève progresse de moins en moins vite, et sa vitesse se rapproche de ${{a}}$ mots par minute."],he),
 ctx("Dans une ville, le nombre de foyers équipés d'un composteur, en milliers, au bout de $t$ années est $N(t)=\\dfrac{ {{a}} }{1+{{b}}\\mathrm{e}^{-{{eval:k/10;d}}t}}$.",'t','N(t)','{{a}}',[dep('{{eval:a/(1+b)}}'),('0','Limite nulle',"L'exponentielle est au dénominateur, qui tend vers $1$."),(PI,'Dénominateur nul',"Le dénominateur tend vers $1$, pas vers $0$.")],["à long terme, environ ${{a}}$ milliers de foyers seront équipés","le nombre de foyers équipés augmente sans limite","le nombre de foyers équipés ne change pas","plus aucun foyer ne sera équipé"],[nf,nd,n0],{'a':'10..30','b':'4|9|19','k':'3..8'},{'a':20,'b':4,'k':5},["L'exponentielle tend vers $0$, donc le dénominateur tend vers $1$ et $N(t)$ vers ${{a}}$.","À long terme, le nombre de foyers équipés se stabilise vers ${{a}}$ milliers."],he)])
hq="C'est un quotient de polynômes : compare les degrés."
M(D,'O22b-interpreter-quotient',"Interpréter une limite : cas 2","Un quotient.",'','TSPE-581',2,90,[
 ctx("On ajoute $x$ litres d'eau à ${{b}}~\\unit{L}$ de jus qui contiennent ${{a}}~\\unit{g}$ de sucre. La concentration en sucre du mélange, en grammes par litre, est $C(x)=\\dfrac{ {{a}} }{x+{{b}}}$.",'x','C(x)','0',[('{{eval:a/b}}','Valeur au départ',"C'est la concentration avant d'ajouter de l'eau."),('{{a}}','Numérateur',"La masse de sucre ne change pas, mais on la divise par un volume très grand.")],["plus on ajoute d'eau, plus la concentration se rapproche de $0$","la concentration augmente sans limite","la concentration ne change pas","le sucre finit par disparaître du mélange"],["La limite est $0$, pas $+\\infty$.","La limite n'est pas la concentration de départ.","La masse de sucre reste ${{a}}$ grammes : c'est la concentration qui se rapproche de $0$."],{'b':'2..5','a':'100|120|150|180|200'},{'b':2,'a':150},["Le dénominateur tend vers $+\\infty$ et le numérateur est constant : $C(x)$ tend vers $0$.","Le sucre est toujours là, mais de plus en plus dilué."],"Que devient le dénominateur quand $x$ devient très grand ?"),
 ctx("Une classe organise une sortie en car. Pour $x$ participants, le prix par personne, en euros, est $P(x)=\\dfrac{ {{a}}x+{{b}} }{x}$.",'x','P(x)','{{a}}',[('0','Limite nulle',"Seule la part de ${{b}}$ euros par personne tend vers $0$."),(PI,'Un seul étage',"Le numérateur et le dénominateur tendent tous les deux vers l'infini : factorise par $x$."),('{{eval:a+b}}','Un seul participant',"C'est $P(1)$ : ici, $x$ devient très grand.")],["avec beaucoup de participants, le prix par personne se rapproche de ${{a}}$ euros","avec beaucoup de participants, la sortie devient gratuite","le prix par personne augmente sans limite","le prix par personne ne dépend pas du nombre de participants"],[n0,"La limite est un nombre : le prix n'augmente pas sans fin.","Le prix par personne change avec $x$ : il se rapproche de sa limite."],{'a':'5..20','b':'300|400|500|600'},{'a':12,'b':400},["$P(x)$ est la somme de ${{a}}$ et de $\\dfrac{ {{b}} }{x}$, qui tend vers $0$ : la limite est ${{a}}$.","Le prix du car se partage entre de plus en plus de personnes."],hq),
 ctx("On injecte un médicament à un patient. Au bout de $t$ heures, sa concentration dans le sang, en milligrammes par litre, est $C(t)=\\dfrac{ {{a}}t }{t^2+{{b}}}$.",'t','C(t)','0',[('{{a}}','Coefficient',"Le degré du dénominateur est le plus grand."),(PI,'Un seul étage',"Le numérateur et le dénominateur tendent tous les deux vers l'infini : factorise.")],["au bout d'un long moment, il ne reste presque plus de médicament dans le sang","la concentration augmente sans limite","la concentration se stabilise à ${{a}}~\\unit{mg/L}$","la concentration ne change pas"],["La limite est $0$, pas $+\\infty$.","La limite est $0$, pas ${{a}}$.","La concentration change avec $t$ : elle se rapproche de $0$."],{'a':'5..20','b':'1..9'},{'a':12,'b':4},["Le degré du dénominateur est le plus grand : $C(t)$ tend vers $0$.","Le médicament est peu à peu éliminé."],hq),
 ctx("Un étang est peuplé de carpes. Leur nombre au bout de $t$ années est $N(t)=\\dfrac{ {{eval:a*c}}t+{{b}} }{ {{c}}t+1 }$.",'t','N(t)','{{a}}',[('{{b}}','Valeur au départ',"C'est la valeur pour $t=0$ : ici, $t$ devient très grand."),('0','Limite nulle',"Le numérateur et le dénominateur ont le même degré : simplifie par $t$."),(PI,'Un seul étage',"Le numérateur et le dénominateur tendent tous les deux vers l'infini : factorise par $t$.")],["à long terme, il y aura environ ${{a}}$ carpes dans l'étang","le nombre de carpes augmente sans limite","les carpes finissent par disparaître","le nombre de carpes reste égal à ${{b}}$"],[nf,n0,nd],{'a':'300|400|500|600','b':'50|80|100','c':'2..5'},{'a':400,'b':50,'c':2},["On factorise par $t$ en haut et en bas, puis on simplifie : $N(t)$ tend vers ${{a}}$, quotient de ${{eval:a*c}}$ par ${{c}}$.","La population se stabilise vers ${{a}}$ carpes."],hq)])
