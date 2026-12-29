# Groupe 1 « Trouver une primitive » : O1 à O7. Relancer : python3 g1.py (garde les id déjà écrits)
from lib import *
D='tspe-objectifs-equa-diff-primitives'
F_="Une primitive de $f$ est une fonction $F$ dont la dérivée est $f$ : dérive chaque proposition."
def quel(f,ch,vs,er,st,h,dr,cond=(),dt=SR):
    return V(soit(f,dt)+"\n\nLaquelle de ces fonctions est une primitive de $f$ "+dt+" ?\n\n"+choix(['$x\\mapsto '+c+'$' for c in ch]),vs,[B('0',*[(str(i+1),l,m) for i,(l,m) in enumerate(er)])],st,h,dr,cond)
# O1 : reconnaître une primitive
T1="Reconnaître une primitive d'une fonction : cas %d"
H1=F_+" Attention, ici la dérivée est celle d'un produit."
M(D,'O1a-primitive-produit',T1%1,"Quatre fonctions au choix, F est un produit.",NP,'TSPE-462',2,75,[
 quel('({{a}}x{{b;+}})'+ex('x'),['({{a}}x{{eval:b-a;+}})'+ex('x'),'({{a}}x{{b;+}})'+ex('x'),'({{a}}x{{eval:b+a;+}})'+ex('x'),'{{a}}'+ex('x')],{'a':'2..5','b':'1..9;±'},
  [('Comme pour exp seule',"Sa dérivée est $({{a}}x{{eval:b+a;+}})"+ex('x')+"$ : dans la dérivée d'un produit, il y a deux termes."),('Dérivée de f',"C'est la dérivée de $f$. On cherche une fonction dont la dérivée est $f$."),('Produit des dérivées',"Sa dérivée est $ {{a}}"+ex('x')+"$, pas $f(x)$.")],
  ["La dérivée de $x\\mapsto({{a}}x{{eval:b-a;+}})"+ex('x')+"$ est $x\\mapsto{{a}}"+ex('x')+"+({{a}}x{{eval:b-a;+}})"+ex('x')+"$.","$ {{a}}"+ex('x')+"+({{a}}x{{eval:b-a;+}})"+ex('x')+"=({{a}}x{{b;+}})"+ex('x')+"=f(x)$."],H1,{'a':2,'b':1},['b != a','b != -a']),
 quel('\\ln x+{{k}}',['x\\ln x+{{eval:k-1}}x','x\\ln x+{{k}}x','\\dfrac{1}{x}+{{k}}x','\\dfrac{1}{x}'],{'k':'3..9'},
  [('Dérivée du produit incomplète',"La dérivée de $x\\ln x$ est $\\ln x+1$ : celle de cette fonction est $\\ln x+{{eval:k+1}}$."),('ln dérivé',"$\\dfrac{1}{x}$ est la dérivée de $\\ln x$, pas une primitive."),('Dérivée de f',"C'est la dérivée de $f$. On cherche une fonction dont la dérivée est $f$.")],
  ["La dérivée de $x\\mapsto x\\ln x$ est $x\\mapsto 1\\times\\ln x+x\\times\\dfrac{1}{x}=\\ln x+1$.","La dérivée de $x\\mapsto x\\ln x+{{eval:k-1}}x$ est donc $x\\mapsto\\ln x+1+{{eval:k-1}}=\\ln x+{{k}}$."],H1,{'k':4},dt=R0),
 quel('{{a}}x\\cos x',['{{a}}x\\sin x+{{a}}\\cos x','{{a}}x\\sin x','{{a}}x\\sin x-{{a}}\\cos x','{{eval:a/2}}x^2\\sin x'],{'a':'4|6|8'},
  [('Un terme oublié',"Sa dérivée est ${{a}}\\sin x+{{a}}x\\cos x$ : il reste un terme en trop."),('Signe',"La dérivée de $\\cos x$ est $-\\sin x$ : ici, les deux termes en $\\sin x$ s'ajoutent au lieu de s'annuler."),('Produit des primitives',"Une primitive d'un produit n'est pas le produit des primitives : dérive pour t'en convaincre.")],
  ["La dérivée de $x\\mapsto{{a}}x\\sin x$ est $x\\mapsto{{a}}\\sin x+{{a}}x\\cos x$, celle de $x\\mapsto{{a}}\\cos x$ est $x\\mapsto-{{a}}\\sin x$.","La somme des deux est ${{a}}x\\cos x=f(x)$."],H1,{'a':4})])
H1b=F_+" Attention, ici la dérivée est celle d'une fonction composée : n'oublie pas $u'$."
M(D,'O1b-primitive-composee',T1%2,"Quatre fonctions au choix, F est une fonction composée.",NP,'TSPE-462',2,75,[
 quel(fr('x','x^2+{{c}}'),['\\dfrac{1}{2}\\ln(x^2+{{c}})','\\ln(x^2+{{c}})','2\\ln(x^2+{{c}})','x\\ln(x^2+{{c}})'],{'c':'1..9'},
  [("u′ oublié","Sa dérivée est $\\dfrac{2x}{x^2+{{c}}}$ : c'est le double de $f(x)$."),('Mauvais sens',"Sa dérivée est $\\dfrac{4x}{x^2+{{c}}}$ : il fallait diviser par $2$, pas multiplier."),('x gardé en facteur',"C'est un produit : sa dérivée contient encore un logarithme.")],
  ["La dérivée de $\\ln u$ est $\\dfrac{u'}{u}$, avec $u(x)=x^2+{{c}}$ et $u'(x)=2x$.","La dérivée de $x\\mapsto\\dfrac{1}{2}\\ln(x^2+{{c}})$ est donc $x\\mapsto\\dfrac{1}{2}\\times\\dfrac{2x}{x^2+{{c}}}=\\dfrac{x}{x^2+{{c}}}$."],H1b,{'c':3}),
 quel(ex('{{k}}x{{b;+}}'),['\\dfrac{1}{ {{k}} }'+ex('{{k}}x{{b;+}}'),ex('{{k}}x{{b;+}}'),'{{k}}'+ex('{{k}}x{{b;+}}'),ex('{{eval:k/2}}x^2{{b;+}}x')],{'k':'4|6|8','b':'2..5;±'},
  [("u′ oublié","Sa dérivée est ${{k}}"+ex('{{k}}x{{b;+}}')+"$ : le facteur ${{k}}$ est en trop."),('Dérivée de f',"C'est la dérivée de $f$. On cherche une fonction dont la dérivée est $f$."),("Primitive de l'exposant","On ne prend pas une primitive de l'exposant : la dérivée de $"+e+"^{u}$ est $u'"+e+"^{u}$.")],
  ["La dérivée de $"+e+"^{u}$ est $u'"+e+"^{u}$, avec $u(x)={{k}}x{{b;+}}$ et $u'(x)={{k}}$.","La dérivée de $x\\mapsto\\dfrac{1}{ {{k}} }"+ex('{{k}}x{{b;+}}')+"$ est donc $x\\mapsto\\dfrac{1}{ {{k}} }\\times{{k}}"+ex('{{k}}x{{b;+}}')+"=f(x)$."],H1b,{'k':4,'b':3}),
 quel('({{k}}x{{b;+}})^3',['\\dfrac{({{k}}x{{b;+}})^4}{ {{eval:4*k}} }','\\dfrac{({{k}}x{{b;+}})^4}{4}','{{eval:3*k}}({{k}}x{{b;+}})^2','({{k}}x{{b;+}})^4'],{'k':'2|3|5','b':'1..6;±'},
  [("u′ oublié","Sa dérivée est ${{k}}({{k}}x{{b;+}})^3$ : le facteur ${{k}}$ est en trop."),('Dérivée de f',"C'est la dérivée de $f$. On cherche une fonction dont la dérivée est $f$."),('Exposant augmenté seulement',"Sa dérivée est ${{eval:4*k}}({{k}}x{{b;+}})^3$ : il faut encore diviser.")],
  ["La dérivée de $u^4$ est $4u'u^3$, avec $u(x)={{k}}x{{b;+}}$ et $u'(x)={{k}}$.","La dérivée de $x\\mapsto\\dfrac{({{k}}x{{b;+}})^4}{ {{eval:4*k}} }$ est donc $x\\mapsto\\dfrac{4\\times{{k}}({{k}}x{{b;+}})^3}{ {{eval:4*k}} }=({{k}}x{{b;+}})^3$."],H1b,{'k':2,'b':1}),
 quel(fr('x','\\sqrt{x^2+{{c}}}'),['\\sqrt{x^2+{{c}}}','2\\sqrt{x^2+{{c}}}','\\dfrac{1}{2}\\sqrt{x^2+{{c}}}','\\ln\\left(\\sqrt{x^2+{{c}}}\\right)'],{'c':'1..9'},
  [('Double',"Sa dérivée est $\\dfrac{2x}{\\sqrt{x^2+{{c}}}}$ : c'est le double de $f(x)$."),('Moitié',"Sa dérivée est $\\dfrac{x}{2\\sqrt{x^2+{{c}}}}$ : c'est la moitié de $f(x)$."),('Logarithme',"Sa dérivée est $\\dfrac{x}{x^2+{{c}}}$ : la racine carrée a disparu.")],
  ["La dérivée de $\\sqrt{u}$ est $\\dfrac{u'}{2\\sqrt{u}}$, avec $u(x)=x^2+{{c}}$ et $u'(x)=2x$.","La dérivée de $x\\mapsto\\sqrt{x^2+{{c}}}$ est donc $x\\mapsto\\dfrac{2x}{2\\sqrt{x^2+{{c}}}}=\\dfrac{x}{\\sqrt{x^2+{{c}}}}$."],H1b,{'c':3})])
# O2 : d'une primitive à une autre
H2="Deux primitives d'une même fonction sur un intervalle diffèrent d'une constante : $G(x)=F(x)+k$. Trouve $k$ avec la valeur donnée."
def autre(F_x,x0,Fx0,vs,dr,cond,dt=SR,det=''):
    k='{{eval:y-(%s);+}}'%Fx0
    return V("La fonction $F$ définie "+dt+" par $F(x)="+F_x+"$ est une primitive d'une fonction $f$.\n\n$G$ est la primitive de $f$ "+dt+" telle que $G("+x0+")={{y}}$.\n\n$G(x)=?$",vs,
     [B(F_x+k,(F_x,'G = F',"$F("+x0+")={{eval:"+Fx0+"}}$, et pas ${{y}}$ : il faut ajouter une constante à $F$."),(F_x+'{{y;+}}','Constante = valeur imposée',"La constante n'est pas la valeur imposée : $F("+x0+")$ n'est pas nul."),(F_x+'{{eval:(%s)-y;+}}'%Fx0,'Différence dans le mauvais sens',"La constante est $G("+x0+")-F("+x0+")$, dans cet ordre."))],
     ["$F$ et $G$ sont deux primitives de $f$ sur un intervalle : $G(x)=F(x)+k$.","$F("+x0+")="+det+"{{eval:"+Fx0+"}}$ et $G("+x0+")={{y}}$, donc $k={{y}}-{{eval:"+Fx0+";()}}={{eval:y-("+Fx0+")}}$.","$G(x)="+F_x+k+"$."],H2,dr,cond)
M(D,'O2a-d-une-primitive-a-une-autre',"Trouver une primitive à partir d'une autre primitive","F donnée, G(a) donnée.",NP,'TSPE-602',2,75,[
 autre('({{a}}x{{b;+}})'+ex('x'),'0','b',{'a':'2..5','b':'1..6;±','y':'1..9;±'},{'a':2,'b':-1,'y':3},['y != b','y != 2*b','2*y != b'],det='({{a}}\\times0{{b;+}})'+e+'^{0}='),
 autre('x\\ln x-x','1','-1',{'y':'1..9;±'},{'y':3},['y != -1','y != -2'],R0,det='1\\times\\ln 1-1='),
 autre('{{a}}x\\sin x+{{a}}\\cos x','0','a',{'a':'2..5','y':'1..9;±'},{'a':2,'y':7},['y != a','y != 2*a','2*y != a'],det='0+{{a}}\\cos 0=')])
# O3 : variations d'une primitive
T3="Trouver les variations d'une primitive à partir d'une courbe : cas %d"
H3="$F'=f$ : les variations de $F$ se lisent sur le **signe** de $f$, donc sur la position de la courbe par rapport à l'axe des abscisses."
FEN="On admet qu'en dehors de la fenêtre, la courbe garde l'allure qu'elle a sur ses bords. Les nombres à lire sont entiers."
VF="Tu as lu les variations de $f$. Ce sont les signes de $f(x)$ qui donnent les variations de $F$."
AU="C'est l'autre intervalle : $F$ est croissante là où la courbe de $f$ est au-dessus de l'axe des abscisses, décroissante là où elle est en dessous."
def cf(x,y,expr,desc): return '```courbe\nx: %s\ny: %s\ngrille: 1 ; 1\nf(x) = %s   bleu   nom=C_f\ntaille: moyenne\ndescription: %s\n```'%(x,y,expr,desc)
VC="Voici la courbe d'une fonction $f$ dérivable sur $\\mathbb{R}$. "
PF="\n\n$F$ est une primitive de $f$ sur $\\mathbb{R}$."
M(D,'O3a-f-change-de-signe',T3%1,"La courbe de f coupe l'axe des abscisses.",NP,'TSPE-462',2,90,[
 V(VC+FEN+"\n\n"+cf('{{eval:r-3}} ; {{eval:r+7}}','-5 ; 5','{{s}}*3*(x-({{r}}))*exp(-(x-({{r}}))/2)',"Courbe {{if:s>0|en dessous puis au-dessus|au-dessus puis en dessous}} de l'axe des abscisses, qu'elle coupe en x = {{r}}, avec un sommet d'abscisse {{eval:r+2}}.")+PF+"\n\n$F$ est croissante sur $?$\n\n$F$ est décroissante sur $?$\n\n$F$ a un {{if:s>0|minimum|maximum}} en $x=?$",
  {'s':'1|-1','r':'-3..2'},[I(si('s',d_('{{r}}'),g_('{{r}}')),(si('s',g_('{{r}}'),d_('{{r}}')),'Autre côté',AU),(si('s',g_('{{eval:r+2}}'),d_('{{eval:r+2}}')),'Variations de f',VF)),
   I(si('s',g_('{{r}}'),d_('{{r}}')),(si('s',d_('{{r}}'),g_('{{r}}')),'Autre côté',AU),(si('s',d_('{{eval:r+2}}'),g_('{{eval:r+2}}')),'Variations de f',VF)),
   B('{{r}}',('{{eval:r+2}}','Extremum de f',"C'est l'abscisse du sommet de la courbe de $f$. $F$ a un extremum là où $f$ s'annule en changeant de signe."))],
  ["$F'=f$. La courbe de $f$ coupe l'axe des abscisses en ${{r}}$ : elle est {{if:s>0|en dessous avant, au-dessus après|au-dessus avant, en dessous après}}.","$F$ est croissante sur $"+si('s',d_('{{r}}'),g_('{{r}}'))+"$ et décroissante sur $"+si('s',g_('{{r}}'),d_('{{r}}'))+"$ : elle a un {{if:s>0|minimum|maximum}} en ${{r}}$."],H3,{'s':1,'r':-1}),
 V(VC+FEN+"\n\n"+cf('{{eval:p-3}} ; {{eval:p+7}}','-5 ; 5','{{s}}*((x-({{p}}))*(x-({{eval:p+4}})))',"Parabole tournée vers le {{if:s>0|haut|bas}}, qui coupe l'axe des abscisses en x = {{p}} et en x = {{eval:p+4}}.")+PF+"\n\n$F$ est {{if:s>0|décroissante|croissante}} sur $?$",
  {'s':'1|-1','p':'-5..1'},[I('[{{p}};{{eval:p+4}}]',(si('s',g_('{{eval:p+2}}'),g_('{{eval:p+2}}')),'Variations de f',VF),(']-\\infty;{{p}}]\\cup[{{eval:p+4}};+\\infty[','Autres intervalles',AU))],
  ["$F'=f$. La courbe de $f$ est {{if:s>0|en dessous|au-dessus}} de l'axe des abscisses entre ${{p}}$ et ${{eval:p+4}}$.","$f(x)$ y est {{if:s>0|négatif|positif}}, donc $F$ est {{if:s>0|décroissante|croissante}} sur $[{{p}};{{eval:p+4}}]$."],H3,{'s':1,'p':-1})])
P4=["$F$ est {{if:s>0|croissante|décroissante}} sur $\\mathbb{R}$","$F$ est {{if:s>0|décroissante|croissante}} sur $\\mathbb{R}$"]
def cst(expr,desc,sens):
    "sens : '1' si f est décroissante puis croissante quand s > 0"
    a="$F$ est décroissante sur $]-\\infty;{{h}}]$ et croissante sur $[{{h}};+\\infty[$"; b="$F$ est croissante sur $]-\\infty;{{h}}]$ et décroissante sur $[{{h}};+\\infty[$"
    c=[a,b]
    er=lambda i:(str(i),'Variations de f' ,"Ces variations en deux temps ne sont pas celles de $F$ : $f(x)$ ne change jamais de signe.")
    return V(VC+FEN+"\n\n"+cf('{{eval:h-4}} ; {{eval:h+4}}','-6 ; 6',expr,desc)+PF+"\n\nQuelle phrase est vraie ?\n\n"+choix(P4+c),{'s':'1|-1','h':'-2..2'},[B('0',('1','Signe',"La courbe de $f$ est toujours {{if:s>0|au-dessus|en dessous}} de l'axe des abscisses : $F'(x)$ est {{if:s>0|positif|négatif}}."),er(2),er(3))],
     ["$F'=f$. La courbe de $f$ est toujours {{if:s>0|au-dessus|en dessous}} de l'axe des abscisses : $f(x)$ est {{if:s>0|positif|négatif}} pour tout $x$.","$F$ est donc {{if:s>0|croissante|décroissante}} sur $\\mathbb{R}$, même si $f$ change de sens de variation en ${{h}}$."],H3,{'s':1,'h':1})
M(D,'O3b-f-garde-le-meme-signe',T3%2,"f garde un signe constant mais change de sens.",NP,'TSPE-462',2,60,[
 cst('{{s}}*((x-({{h}}))^2/2+1)',"Parabole tournée vers le {{if:s>0|haut|bas}}, de sommet ({{h}} ; {{s}}), qui ne coupe pas l'axe des abscisses.",1),
 cst('{{s}}*(4*exp(-(x-({{h}}))^2/2)+1)',"Courbe en forme de cloche {{if:s>0|vers le haut|vers le bas}}, de sommet ({{h}} ; {{eval:5*s}}), qui ne coupe pas l'axe des abscisses.",0)])
# O4 : polynômes
T4="Trouver une primitive d'un polynôme : cas %d"
H4="Prends une primitive de chaque terme : $x^n$ a pour primitive $\\dfrac{x^{n+1}}{n+1}$. Dérive ton résultat pour vérifier."
REG="Une primitive de $x\\mapsto x^n$ est $x\\mapsto\\dfrac{x^{n+1}}{n+1}$ : on cherche une primitive terme à terme."
Fx="$F(x)=%s$ convient, comme toute fonction $F+k$ avec $k$ constante."
def pol(f,a,vs,dr,faux,cond=()): return prim(f,a,vs,[REG,Fx%a],H4,dr,faux,cond)
M(D,'O4a-somme-de-termes',T4%1,"Somme de termes.",NR,'TSPE-463',1,60,[
 pol('{{a}}x^2{{b;+}}x{{c;+}}','{{eval:a/3}}x^3{{eval:b/2;+}}x^2{{c;+}}x',{'a':'2|4|5|7','b':'3|5|7|-3|-5|-7','c':'2..9;±'},{'a':2,'b':-3,'c':5},[('dérivée','4x-3'),('sans diviser','2x^3-3x^2+5x'),('constante oubliée','\\frac{2}{3}x^3-\\frac{3}{2}x^2+5')]),
 pol('{{a}}x^3{{b;+}}x{{c;+}}','{{eval:a/4}}x^4{{eval:b/2;+}}x^2{{c;+}}x',{'a':'2|3|5|6|8|12','b':'3..9;±','c':'2..9;±'},{'a':8,'b':3,'c':-2},[('dérivée','24x^2+3'),("divisé par l'ancien exposant",'\\frac{8}{3}x^4+3x^2-2x')]),
 pol('\\dfrac{x^2}{ {{p}} }{{b;+}}x{{c;+}}','\\dfrac{x^3}{ {{eval:3*p}} }{{eval:b/2;+}}x^2{{c;+}}x',{'p':'2|4|5','b':'4|6|8|-4|-6|-8','c':'2..9;±'},{'p':2,'b':4,'c':3},[('un demi oublié','\\frac{x^3}{3}+2x^2+3x'),('dérivée','x+4')]),
 pol('{{a}}x^{ {{n}} }{{c;+}}','{{eval:a/(n+1)}}x^{ {{eval:n+1}} }{{c;+}}x',{'n':'4..6','a':'2|3|10','c':'2..9;±'},{'n':4,'a':10,'c':-3},[('dérivée','40x^3'),('sans diviser','10x^5-3x')])])
H4b="Développe d'abord : on ne connaît pas de formule pour une primitive d'un produit."
PRO="Une primitive d'un produit n'est pas le produit des primitives : on développe d'abord."
M(D,'O4b-produit-a-developper',T4%2,"Produit à développer d'abord.",NR,'TSPE-463',2,90,[
 prim('(x{{p;+}})({{q}}x{{r;+}})','{{eval:q/3}}x^3{{eval:(r+p*q)/2;+}}x^2{{eval:p*r;+}}x',{'p':'1..4;±','q':'2|4|5','r':'1..5;±'},[PRO+" $f(x)={{q}}x^2{{eval:r+p*q;+}}x{{eval:p*r;+}}$.",Fx%'{{eval:q/3}}x^3{{eval:(r+p*q)/2;+}}x^2{{eval:p*r;+}}x'],H4b,{'p':1,'q':2,'r':-3},[('produit des primitives','(\\frac{x^2}{2}+x)(x^2-3x)'),('dérivée','4x-1')],['r+p*q != 0','abs(r+p*q) != 2','abs(p*r) != 1']),
 prim('x({{a}}x^2{{b;+}})','{{eval:a/4}}x^4{{eval:b/2;+}}x^2',{'a':'2|3|5|6|7|8','b':'3..9;±'},[PRO+" $f(x)={{a}}x^3{{b;+}}x$.",Fx%'{{eval:a/4}}x^4{{eval:b/2;+}}x^2'],H4b,{'a':3,'b':-5},[('produit des primitives','\\frac{x^2}{2}(x^3-5x)'),('dérivée','9x^2-5')]),
 prim('({{a}}x{{b;+}})^2','{{eval:a^2/3}}x^3{{eval:a*b;+}}x^2{{eval:b^2;+}}x',{'a':'2|3|4','b':'2..5;±'},["On développe : $f(x)={{eval:a^2}}x^2{{eval:2*a*b;+}}x{{eval:b^2;+}}$.",Fx%'{{eval:a^2/3}}x^3{{eval:a*b;+}}x^2{{eval:b^2;+}}x'],"Développe le carré, puis prends une primitive de chaque terme.",{'a':2,'b':-3},[('facteur oublié','\\frac{(2x-3)^3}{3}'),('dérivée','4(2x-3)')])])
# O5 : 1/x, 1/x^n, 1/√x
T5="Trouver une primitive avec 1/x, 1/xⁿ ou 1/√x : cas %d"
H5="Sur $\\left]0\\,;+\\infty\\right[$, une primitive de $\\dfrac{1}{x}$ est $\\ln x$. Prends une primitive de chaque terme."
L1="Sur $\\left]0\\,;+\\infty\\right[$, une primitive de $\\dfrac{1}{x}$ est $\\ln x$."
def p5(f,a,vs,st,h,dr,faux,cond=()): return prim(f,a,vs,[st,Fx%a],h,dr,faux,cond,True)
M(D,'O5a-un-sur-x',T5%1,"Terme en 1/x.",NR,'TSPE-467',1,60,[
 p5('\\dfrac{ {{a}} }{x}{{eval:2*b;+}}x{{c;+}}','{{a}}\\ln x{{b;+}}x^2{{c;+}}x',{'a':'2..9','b':'2..5;±','c':'2..9;±'},L1,H5,{'a':3,'b':2,'c':-5},[('dérivée','-\\frac{3}{x^2}+4'),('1/x gardé','\\frac{3}{x}+2x^2-5x')]),
 p5('{{b}}-\\dfrac{ {{a}} }{x}','{{b}}x-{{a}}\\ln x',{'a':'2..9','b':'2..9'},L1,H5,{'a':4,'b':3},[('signe','3x+4\\ln x'),('dérivée','\\frac{4}{x^2}')]),
 p5('\\dfrac{1}{ {{k}}x }{{c;+}}','\\dfrac{1}{ {{k}} }\\ln x{{c;+}}x',{'k':'2..6','c':'2..9;±'},"$\\dfrac{1}{ {{k}}x }=\\dfrac{1}{ {{k}} }\\times\\dfrac{1}{x}$, et une primitive de $\\dfrac{1}{x}$ est $\\ln x$.","Écris $\\dfrac{1}{ {{k}}x }$ comme un nombre fois $\\dfrac{1}{x}$.",{'k':2,'c':3},[('ln(2x)','\\ln(2x)+3x'),('2 ln x','2\\ln x+3x')])])
H5b="Écris $\\dfrac{1}{x^n}=x^{-n}$, puis augmente l'exposant de $1$ et divise par le nouvel exposant."
def L5(n,m): return "$\\dfrac{1}{x^{ %s }}=x^{ -%s }$, dont une primitive est $\\dfrac{x^{ -%s }}{-%s}$."%(n,n,m,m)
M(D,'O5b-un-sur-x-puissance-n',T5%2,"Terme en 1/xⁿ.",NR,'TSPE-463',2,75,[
 p5('\\dfrac{ {{a}} }{x^2}{{c;+}}','-\\dfrac{ {{a}} }{x}{{c;+}}x',{'a':'2..9','c':'2..9;±'},"Une primitive de $\\dfrac{1}{x^2}$ est $-\\dfrac{1}{x}$.",H5b,{'a':3,'c':2},[('signe','\\frac{3}{x}+2x'),('logarithme','3\\ln(x^2)+2x'),('dérivée','-\\frac{6}{x^3}')]),
 p5('\\dfrac{1}{x^3}{{eval:2*b;+}}x','-\\dfrac{1}{2x^2}{{b;+}}x^2',{'b':'2..9;±'},L5('3','2'),H5b,{'b':3},[('exposant diminué','-\\frac{1}{4x^4}+3x^2'),('un demi oublié','-\\frac{1}{x^2}+3x^2')]),
 p5('\\dfrac{ {{eval:k*(n-1)}} }{x^{ {{n}} }}{{c;+}}','-\\dfrac{ {{k}} }{x^{ {{eval:n-1}} }}{{c;+}}x',{'n':'4..6','k':'2..5','c':'2..9;±'},L5('{{n}}','{{eval:n-1}}'),H5b,{'n':4,'k':2,'c':-3},[('signe','\\frac{2}{x^3}-3x'),('exposant diminué','-\\frac{6}{5x^5}-3x')])])
H5c="La dérivée de $\\sqrt{x}$ est $\\dfrac{1}{2\\sqrt{x}}$ : par quoi faut-il multiplier $\\sqrt{x}$ ?"
L5c="La dérivée de $2\\sqrt{x}$ est $\\dfrac{1}{\\sqrt{x}}$ : une primitive de $\\dfrac{1}{\\sqrt{x}}$ est $2\\sqrt{x}$."
M(D,'O5c-un-sur-racine-de-x',T5%3,"Terme en 1/√x.",NR,'TSPE-603',2,75,[
 p5('\\dfrac{ {{a}} }{\\sqrt{x}}{{eval:2*b;+}}x','{{eval:2*a}}\\sqrt{x}{{b;+}}x^2',{'a':'2..7','b':'2..5;±'},L5c,H5c,{'a':3,'b':-2},[('2 oublié','3\\sqrt{x}-2x^2'),('divisé par 2','\\frac{3}{2}\\sqrt{x}-2x^2')]),
 p5('{{c}}-\\dfrac{ {{a}} }{\\sqrt{x}}','{{c}}x-{{eval:2*a}}\\sqrt{x}',{'a':'2..7','c':'2..9'},L5c,H5c,{'a':4,'c':5},[('signe','5x+8\\sqrt{x}'),('2 oublié','5x-4\\sqrt{x}')]),
 p5('\\dfrac{1}{ {{eval:2*k}}\\sqrt{x} }{{c;+}}','\\dfrac{1}{ {{k}} }\\sqrt{x}{{c;+}}x',{'k':'2..5','c':'2..9;±'},"$\\dfrac{1}{ {{eval:2*k}}\\sqrt{x} }=\\dfrac{1}{ {{k}} }\\times\\dfrac{1}{2\\sqrt{x}}$, et une primitive de $\\dfrac{1}{2\\sqrt{x}}$ est $\\sqrt{x}$.","Fais apparaître $\\dfrac{1}{2\\sqrt{x}}$, la dérivée de $\\sqrt{x}$.",{'k':2,'c':3},[('dénominateur gardé','\\frac{1}{4}\\sqrt{x}+3x'),('mauvais sens','2\\sqrt{x}+3x')])])
H5d="Sépare d'abord le quotient : $\\dfrac{a+b}{c}=\\dfrac{a}{c}+\\dfrac{b}{c}$."
QU="Une primitive d'un quotient n'est pas le quotient des primitives : on sépare d'abord."
def p5d(f,dev,a,vs,dr,faux,cond=()): return prim(f,a,vs,[QU+" $f(x)="+dev+"$.",Fx%a],H5d,dr,faux,cond,True)
M(D,'O5d-quotient-a-separer',T5%4,"Quotient à écrire comme une somme.",NR,'TSPE-467',3,90,[
 p5d(fr('{{eval:2*a}}x^2{{b;+}}x{{c;+}}','x'),'{{eval:2*a}}x{{b;+}}'+si('c','+','-')+'\\dfrac{ {{eval:abs(c)}} }{x}','{{a}}x^2{{b;+}}x{{c;+}}\\ln x',{'a':'2..4','b':'2..9;±','c':'2..9;±'},{'a':2,'b':-3,'c':5},[('quotient des primitives','(\\frac{4}{3}x^3-\\frac{3}{2}x^2+5x)\\times\\frac{2}{x^2}'),('signe','2x^2-3x-5\\ln x')]),
 p5d(fr('{{a}}x{{c;+}}','x^2'),'\\dfrac{ {{a}} }{x}'+si('c','+','-')+'\\dfrac{ {{eval:abs(c)}} }{x^2}','{{a}}\\ln x'+si('c','-','+')+'\\dfrac{ {{eval:abs(c)}} }{x}',{'a':'2..9','c':'2..9;±'},{'a':3,'c':2},[('signe','3\\ln x+\\frac{2}{x}'),('logarithme du dénominateur','(3x+2)\\ln(x^2)')]),
 p5d(fr('{{eval:2*a}}x^3{{c;+}}','x^2'),'{{eval:2*a}}x'+si('c','+','-')+'\\dfrac{ {{eval:abs(c)}} }{x^2}','{{a}}x^2'+si('c','-','+')+'\\dfrac{ {{eval:abs(c)}} }{x}',{'a':'2..5','c':'2..9;±'},{'a':2,'c':-3},[('signe','2x^2-\\frac{3}{x}'),('logarithme','2x^2-3\\ln(x^2)')])])
# O6 : exponentielle, sinus, cosinus
T6="Trouver une primitive avec eˣ, sin x ou cos x : cas %d"
H6="La fonction exponentielle est sa propre dérivée : elle est donc aussi sa propre primitive."
L6="Une primitive de $"+ex('x')+"$ est $"+ex('x')+"$, et on cherche une primitive des autres termes."
def p6(f,a,vs,st,h,dr,faux,cond=()): return prim(f,a,vs,[st,Fx%a],h,dr,faux,cond)
M(D,'O6a-exponentielle',T6%1,"Terme en eˣ.",NR,'TSPE-604',1,60,[
 p6('{{a}}'+ex('x')+'{{eval:2*b;+}}x{{c;+}}','{{a}}'+ex('x')+'{{b;+}}x^2{{c;+}}x',{'a':'2..9','b':'2..5;±','c':'2..9;±'},L6,H6,{'a':3,'b':2,'c':-4},[('dérivée','3'+ex('x')+'+4'),('exposant augmenté','3\\frac{'+ex('x+1')+'}{x+1}+2x^2-4x')]),
 p6('{{c}}-{{a}}'+ex('x'),'{{c}}x-{{a}}'+ex('x'),{'a':'2..9','c':'2..9'},L6,H6,{'a':2,'c':5},[('signe','5x+2'+ex('x')),('constante gardée','5-2'+ex('x'))]),
 p6(fr(ex('x'),'{{k}}')+'{{eval:3*b;+}}x^2',fr(ex('x'),'{{k}}')+'{{b;+}}x^3',{'k':'2..6','b':'2..4;±'},L6,H6,{'k':2,'b':-2},[('facteur inversé','2'+ex('x')+'-2x^3'),('dérivée',fr(ex('x'),'2')+'-12x')])])
H6b="$\\sin'=\\cos$ et $\\cos'=-\\sin$ : lis ces deux égalités à l'envers, en faisant attention au signe."
L6b="Une primitive de $\\cos$ est $\\sin$, une primitive de $\\sin$ est $-\\cos$."
M(D,'O6b-sinus-et-cosinus',T6%2,"Termes en sin x et cos x.",NR,'TSPE-605',2,60,[
 p6('{{a}}\\cos x+{{b}}\\sin x','{{a}}\\sin x-{{b}}\\cos x',{'a':'2..9','b':'2..9'},L6b,H6b,{'a':2,'b':3},[('signe de cos','2\\sin x+3\\cos x'),('dérivée','-2\\sin x+3\\cos x')]),
 p6('{{a}}\\sin x-{{b}}\\cos x','-{{a}}\\cos x-{{b}}\\sin x',{'a':'2..9','b':'2..9'},L6b,H6b,{'a':4,'b':5},[('signe de sin','4\\cos x-5\\sin x'),('dérivée','4\\cos x+5\\sin x')]),
 p6('{{eval:2*c}}x-{{a}}\\sin x','{{c}}x^2+{{a}}\\cos x',{'a':'2..9','c':'2..5'},L6b,H6b,{'a':3,'c':2},[('signe','2x^2-3\\cos x'),('dérivée','4-3\\cos x')])],)
# O7 : condition
T7="Trouver la primitive qui prend une valeur donnée : cas %d"
H7="Trouve d'abord une primitive, ajoute une constante $k$, puis calcule $k$ avec la valeur donnée."
def cd(f,G,x0,G0,vs,dr,errs=(),cond=(),dt=SR,det=''):
    "G : primitive sans constante, G0 : sa valeur en x0"
    k='{{eval:y-(%s);+}}'%G0
    return V(soit(f,dt)+"\n\nLa primitive $F$ de $f$ "+dt+" telle que $F("+x0+")={{y}}$ est définie par :\n\n$F(x)=?$",vs,
     [B(G+k,(G,'Condition oubliée',"Tu as oublié la condition $F("+x0+")={{y}}$ : il manque une constante."),(G+'{{y;+}}','Constante = valeur imposée',"La constante n'est pas la valeur imposée : remplace $x$ par $"+x0+"$ dans toute l'expression."),*errs)],
     ["Les primitives de $f$ sont les fonctions $x\\mapsto "+G+"+k$, avec $k$ constante.","$F("+x0+")="+det+"{{eval:"+G0+"}}+k={{y}}$, donc $k={{eval:y-("+G0+")}}$.","$F(x)="+G+k+"$."],H7,dr,['y != '+G0]+list(cond))
M(D,'O7a-condition-polynome',T7%1,"Polynôme, condition ailleurs qu'en 0.",NR,'TSPE-467',2,90,[
 cd('{{eval:3*a}}x^2{{eval:2*b;+}}x{{c;+}}','{{a}}x^3{{b;+}}x^2{{c;+}}x','{{m}}','a*m^3+b*m^2+c*m',{'a':'2..3','b':'2..4;±','c':'2..6;±','m':'-1|1|2','y':'1..9;±'},{'a':2,'b':-3,'c':4,'m':1,'y':5},
  [('{{eval:3*a}}x^3{{eval:2*b;+}}x^2{{c;+}}x{{eval:y-(3*a*m^3+2*b*m^2+c*m);+}}','Exposant augmenté sans diviser',"Il faut aussi diviser par le nouvel exposant : dérive ton résultat pour vérifier.")],['a*m^3+b*m^2+c*m != 0','3*a*m^3+2*b*m^2+c*m != y']),
 cd('{{eval:4*a}}x^3{{c;+}}','{{a}}x^4{{c;+}}x','{{m}}','a*m^4+c*m',{'a':'2..4','c':'2..9;±','m':'-1|1','y':'1..9;±'},{'a':2,'c':-3,'m':-1,'y':1},
  [('{{eval:4*a}}x^4{{c;+}}x{{eval:y-(4*a*m^4+c*m);+}}','Exposant augmenté sans diviser',"Il faut aussi diviser par le nouvel exposant : dérive ton résultat pour vérifier.")],['a*m^4+c*m != 0','4*a*m^4+c*m != y'])])
M(D,'O7b-condition-en-1',T7%2,"Avec ln x, 1/x ou √x, condition en 1.",NR,'TSPE-467',2,90,[
 cd('\\dfrac{ {{a}} }{x}{{b;+}}','{{a}}\\ln x{{b;+}}x','1','b',{'a':'2..9','b':'2..9;±','y':'1..9;±'},{'a':3,'b':2,'y':7},
  [('{{a}}\\ln x{{b;+}}x{{eval:y-a-b;+}}','ln 1 = 1',"$\\ln 1=0$, pas $1$ : recalcule la constante.")],['y != a+b','a+b != 0'],R0,det='{{a}}\\ln 1{{b;+}}+k='),
 cd('\\dfrac{ {{a}} }{x^2}','-\\dfrac{ {{a}} }{x}','1','-a',{'a':'2..9','y':'1..9;±'},{'a':4,'y':3},
  [('\\dfrac{ {{a}} }{x}{{eval:y-a;+}}','Signe',"Une primitive de $\\dfrac{1}{x^2}$ est $-\\dfrac{1}{x}$ : dérive ton résultat, le signe ne va pas.")],['y != a'],R0,det='-{{a}}+k='),
 cd('\\dfrac{ {{a}} }{\\sqrt{x}}','{{eval:2*a}}\\sqrt{x}','1','2*a',{'a':'2..6','y':'1..9;±'},{'a':2,'y':1},
  [('{{a}}\\sqrt{x}{{eval:y-a;+}}','2 oublié',"La dérivée de $\\sqrt{x}$ est $\\dfrac{1}{2\\sqrt{x}}$ : une primitive de $\\dfrac{1}{\\sqrt{x}}$ est $2\\sqrt{x}$.")],['y != a'],R0,det='{{eval:2*a}}\\sqrt{1}+k=')])
M(D,'O7c-condition-en-0',T7%3,"Avec eˣ, sin x ou cos x, condition en 0.",NR,'TSPE-467',2,90,[
 cd('{{a}}'+ex('x')+'{{b;+}}','{{a}}'+ex('x')+'{{b;+}}x','0','a',{'a':'2..9','b':'2..9;±','y':'1..9;±'},{'a':3,'b':2,'y':7},
  [('{{a}}'+ex('x')+'{{b;+}}x{{eval:a-y;+}}','Signe de la constante',"Écris $F(0)={{a}}+k={{y}}$, puis isole $k$ : vérifie son signe.")],['a != 2*y'],det='{{a}}'+e+'^{0}+k='),
 cd('{{a}}\\sin x{{b;+}}','-{{a}}\\cos x{{b;+}}x','0','-a',{'a':'2..9','b':'2..9;±','y':'1..9;±'},{'a':4,'b':3,'y':1},
  [('{{a}}\\cos x{{b;+}}x{{eval:y-a;+}}','Signe',"Une primitive de $\\sin$ est $-\\cos$ : dérive ton résultat, le signe ne va pas.")],['y != a'],det='-{{a}}\\cos 0+k='),
 cd('{{a}}'+ex('x')+'+{{b}}\\cos x','{{a}}'+ex('x')+'+{{b}}\\sin x','0','a',{'a':'2..9','b':'2..9','y':'1..9;±'},{'a':2,'b':3,'y':8},
  [('{{a}}'+ex('x')+'+{{b}}\\sin x{{eval:y-a-b;+}}','sin 0 = 1',"$\\sin 0=0$, pas $1$ : recalcule la constante.")],['y != a+b'],det='{{a}}'+e+'^{0}+{{b}}\\sin 0+k=')])
