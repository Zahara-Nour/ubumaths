# Les 13 modèles neufs des objectifs « Primitives et équations différentielles » (Tle complémentaires).
# Repris des objectifs de Tle spé, sans ce qui est hors programme (cos, sin, u'u^n, u'/u², u'/√u, y' = ay + f).
# Relancer : ./tour.sh (garde les id déjà écrits)
from lib import *
P1='tcomp-objectifs-equa-diff-primitives'; P2='tcomp-objectifs-equa-diff-composees'; P3='tcomp-objectifs-equa-diff-resoudre'
# --- O1 : reconnaître une primitive ---
F_="Une primitive de $f$ est une fonction $F$ dont la dérivée est $f$ : dérive chaque proposition."
def quel(f,ch,vs,er,st,h,dr,cond=(),dt=SR):
    return V(soit(f,dt)+"\n\nLaquelle de ces fonctions est une primitive de $f$ "+dt+" ?\n\n"+choix(['$x\\mapsto '+c+'$' for c in ch]),vs,[B('0',*[(str(i+1),l,m) for i,(l,m) in enumerate(er)])],st,h,dr,cond)
T1="Vérifier si une fonction est une primitive d'une autre : cas %d"
H1=F_+" Attention, ici la dérivée est celle d'un produit."
DF=('Dérivée de f',"C'est la dérivée de $f$. On cherche une fonction dont la dérivée est $f$.")
M(P1,'O1a-primitive-produit',T1%1,"Quatre fonctions au choix, F est un produit.",NP,'TCOMP-246',2,75,[
 quel('({{a}}x{{b;+}})'+ex('x'),['({{a}}x{{eval:b-a;+}})'+ex('x'),'({{a}}x{{b;+}})'+ex('x'),'({{a}}x{{eval:b+a;+}})'+ex('x'),'{{a}}'+ex('x')],{'a':'2..5','b':'1..9;±'},
  [('Comme pour exp seule',"Sa dérivée est $({{a}}x{{eval:b+a;+}})"+ex('x')+"$ : dans la dérivée d'un produit, il y a deux termes."),DF,('Produit des dérivées',"Sa dérivée est $ {{a}}"+ex('x')+"$, pas $f(x)$.")],
  ["La dérivée de $x\\mapsto({{a}}x{{eval:b-a;+}})"+ex('x')+"$ est $x\\mapsto{{a}}"+ex('x')+"+({{a}}x{{eval:b-a;+}})"+ex('x')+"$.","$ {{a}}"+ex('x')+"+({{a}}x{{eval:b-a;+}})"+ex('x')+"=({{a}}x{{b;+}})"+ex('x')+"=f(x)$."],H1,{'a':2,'b':1},['b != a','b != -a']),
 quel('\\ln x+{{k}}',['x\\ln x+{{eval:k-1}}x','x\\ln x+{{k}}x','\\dfrac{1}{x}+{{k}}x','\\dfrac{1}{x}'],{'k':'3..9'},
  [('Dérivée du produit incomplète',"La dérivée de $x\\ln x$ est $\\ln x+1$ : celle de cette fonction est $\\ln x+{{eval:k+1}}$."),('ln dérivé',"$\\dfrac{1}{x}$ est la dérivée de $\\ln x$, pas une primitive."),DF],
  ["La dérivée de $x\\mapsto x\\ln x$ est $x\\mapsto 1\\times\\ln x+x\\times\\dfrac{1}{x}=\\ln x+1$.","La dérivée de $x\\mapsto x\\ln x+{{eval:k-1}}x$ est donc $x\\mapsto\\ln x+1+{{eval:k-1}}=\\ln x+{{k}}$."],H1,{'k':4},dt=R0),
 quel('({{a}}x{{b;+}})'+ex('-x'),['(-{{a}}x{{eval:-a-b;+}})'+ex('-x'),'(-{{a}}x{{eval:-b;+}})'+ex('-x'),'(-{{a}}x{{eval:a-b;+}})'+ex('-x'),'(-{{eval:a/2}}x^2{{eval:-b;+}}x)'+ex('-x')],{'a':'4|6|8','b':'2|3;±'},
  [('Un terme oublié',"Sa dérivée est $({{a}}x{{eval:b-a;+}})"+ex('-x')+"$ : dans la dérivée d'un produit, il y a deux termes."),('Signe',"Sa dérivée est $({{a}}x{{eval:b-2*a;+}})"+ex('-x')+"$ : vérifie le signe du nombre ajouté."),('Produit des primitives',"Une primitive d'un produit n'est pas le produit des primitives : dérive pour t'en convaincre.")],
  ["La dérivée de $x\\mapsto"+ex('-x')+"$ est $x\\mapsto-"+ex('-x')+"$.","Celle de $x\\mapsto(-{{a}}x{{eval:-a-b;+}})"+ex('-x')+"$ est $x\\mapsto-{{a}}"+ex('-x')+"-(-{{a}}x{{eval:-a-b;+}})"+ex('-x')+"$.","On factorise par $"+ex('-x')+"$ et on trouve $({{a}}x{{b;+}})"+ex('-x')+"=f(x)$."],H1,{'a':4,'b':3})])
H1b=F_+" Attention, ici la dérivée est celle d'une fonction composée : n'oublie pas $u'$."
M(P1,'O1b-primitive-composee',T1%2,"Quatre fonctions au choix, F est une fonction composée.",NP,'TCOMP-246',2,75,[
 quel(fr('x','x^2+{{c}}'),['\\dfrac{1}{2}\\ln(x^2+{{c}})','\\ln(x^2+{{c}})','2\\ln(x^2+{{c}})','x\\ln(x^2+{{c}})'],{'c':'1..9'},
  [("u′ oublié","Sa dérivée est $\\dfrac{2x}{x^2+{{c}}}$ : c'est le double de $f(x)$."),('Mauvais sens',"Sa dérivée est $\\dfrac{4x}{x^2+{{c}}}$ : il fallait diviser par $2$, pas multiplier."),('x gardé en facteur',"C'est un produit : sa dérivée contient encore un logarithme.")],
  ["La dérivée de $\\ln u$ est $\\dfrac{u'}{u}$, avec $u(x)=x^2+{{c}}$ et $u'(x)=2x$.","La dérivée de $x\\mapsto\\ln(x^2+{{c}})$ est donc $x\\mapsto\\dfrac{2x}{x^2+{{c}}}$, le double de $f(x)$.","En divisant par $2$, on trouve bien $f(x)$."],H1b,{'c':3}),
 quel(ex('{{k}}x{{b;+}}'),['\\dfrac{1}{ {{k}} }'+ex('{{k}}x{{b;+}}'),ex('{{k}}x{{b;+}}'),'{{k}}'+ex('{{k}}x{{b;+}}'),ex('{{eval:k/2}}x^2{{b;+}}x')],{'k':'4|6|8','b':'2..5;±'},
  [("u′ oublié","Sa dérivée est ${{k}}"+ex('{{k}}x{{b;+}}')+"$ : le facteur ${{k}}$ est en trop."),DF,("Primitive de l'exposant","On ne prend pas une primitive de l'exposant : la dérivée de $"+e+"^{u}$ est $u'"+e+"^{u}$.")],
  ["La dérivée de $"+e+"^{u}$ est $u'"+e+"^{u}$, avec $u(x)={{k}}x{{b;+}}$ et $u'(x)={{k}}$.","La dérivée de $x\\mapsto"+ex('{{k}}x{{b;+}}')+"$ est donc $x\\mapsto{{k}}"+ex('{{k}}x{{b;+}}')+"$.","En divisant par ${{k}}$, on trouve bien $f(x)$."],H1b,{'k':4,'b':3}),
 quel('({{k}}x{{b;+}})^3',['\\dfrac{({{k}}x{{b;+}})^4}{ {{eval:4*k}} }','\\dfrac{({{k}}x{{b;+}})^4}{4}','{{eval:3*k}}({{k}}x{{b;+}})^2','({{k}}x{{b;+}})^4'],{'k':'2|3|5','b':'1..6;±'},
  [("Facteur oublié","Sa dérivée est ${{k}}({{k}}x{{b;+}})^3$ : le facteur ${{k}}$ est en trop."),DF,('Exposant augmenté seulement',"Sa dérivée est ${{eval:4*k}}({{k}}x{{b;+}})^3$ : il faut encore diviser.")],
  ["La dérivée de $x\\mapsto({{k}}x{{b;+}})^4$ est $x\\mapsto{{k}}\\times4({{k}}x{{b;+}})^3={{eval:4*k}}({{k}}x{{b;+}})^3$.","En divisant par ${{eval:4*k}}$, on trouve bien $f(x)=({{k}}x{{b;+}})^3$."],F_+" Pour une puissance de ${{k}}x{{b;+}}$, n'oublie pas de multiplier par ${{k}}$.",{'k':2,'b':1})])
# --- O2 : d'une primitive à une autre ---
H2="Deux primitives d'une même fonction sur un intervalle diffèrent d'une constante : $G(x)=F(x)+k$. Trouve $k$ avec la valeur donnée."
def autre(F_x,x0,Fx0,vs,dr,cond,dt=SR,det=''):
    k='{{eval:y-(%s);+}}'%Fx0
    return V("La fonction $F$ définie "+dt+" par $F(x)="+F_x+"$ est une primitive d'une fonction $f$.\n\n$G$ est la primitive de $f$ "+dt+" telle que $G("+x0+")={{y}}$.\n\n$G(x)=?$",vs,
     [B(F_x+k,(F_x,'G = F',"$F("+x0+")={{eval:"+Fx0+"}}$, et pas ${{y}}$ : il faut ajouter une constante à $F$."),(F_x+'{{y;+}}','Constante = valeur imposée',"La constante n'est pas la valeur imposée : $F("+x0+")$ n'est pas nul."),(F_x+'{{eval:(%s)-y;+}}'%Fx0,'Différence dans le mauvais sens',"La constante est $G("+x0+")-F("+x0+")$, dans cet ordre."))],
     ["$F$ et $G$ sont deux primitives de $f$ sur un intervalle : $G(x)=F(x)+k$.","$F("+x0+")="+det+"{{eval:"+Fx0+"}}$ et $G("+x0+")={{y}}$, donc $k={{y}}-{{eval:"+Fx0+";()}}={{eval:y-("+Fx0+")}}$.","$G(x)="+F_x+k+"$."],H2,dr,cond)
M(P1,'O2a-d-une-primitive-a-une-autre',"Trouver une autre primitive d'une fonction","F donnée, G(a) donnée.",NP,'TCOMP-247',2,75,[
 autre('({{a}}x{{b;+}})'+ex('x'),'0','b',{'a':'2..5','b':'1..6;±','y':'1..9;±'},{'a':2,'b':-1,'y':3},['y != b','y != 2*b','2*y != b'],det='({{a}}\\times0{{b;+}})'+e+'^{0}='),
 autre('x\\ln x-x','1','-1',{'y':'1..9;±'},{'y':3},['y != -1','y != -2'],R0,det='1\\times\\ln 1-1='),
 autre('\\dfrac{ {{a}} }{x^2+1}','0','a',{'a':'2..9','y':'1..9;±'},{'a':2,'y':7},['y != a','y != 2*a','2*y != a'],det='\\dfrac{ {{a}} }{0^2+1}=')])
# --- O7 : la primitive qui prend une valeur donnée, avec e^x ---
H7="Trouve d'abord une primitive, ajoute une constante $k$, puis calcule $k$ avec la valeur donnée."
def cd(f,G_,G0,vs,dr,err,cond,det):
    k='{{eval:y-(%s);+}}'%G0
    return V(soit(f)+"\n\nLa primitive $F$ de $f$ "+SR+" telle que $F(0)={{y}}$ est définie par :\n\n$F(x)=?$",vs,
     [B(G_+k,(G_,'Condition oubliée',"Tu as oublié la condition $F(0)={{y}}$ : il manque une constante."),(G_+'{{y;+}}','Constante = valeur imposée',"La constante n'est pas la valeur imposée : $"+e+"^{0}=1$, pas $0$."),err)],
     ["Les primitives de $f$ sont les fonctions $x\\mapsto "+G_+"+k$, avec $k$ constante.","$F(0)="+det+"{{eval:"+G0+"}}+k={{y}}$.","On en déduit $k={{eval:y-("+G0+")}}$ et on conclut.","$F(x)="+G_+k+"$."],H7,dr,['y != '+G0]+cond)
sg=lambda z:"Écris $F(0)="+z+"+k={{y}}$, puis isole $k$ : vérifie son signe."
M(P1,'O7a-condition-avec-exponentielle',"Trouver la primitive qui vérifie une condition : cas 3","Avec eˣ, condition en 0.",NR,'TCOMP-251',2,90,[
 cd('{{a}}'+ex('x')+'{{b;+}}','{{a}}'+ex('x')+'{{b;+}}x','a',{'a':'2..9','b':'2..9;±','y':'1..9;±'},{'a':3,'b':2,'y':7},('{{a}}'+ex('x')+'{{b;+}}x{{eval:a-y;+}}','Signe de la constante',sg('{{a}}')),['a != 2*y'],'{{a}}'+e+'^{0}+k='),
 cd('{{a}}'+ex('x')+'{{eval:2*b;+}}x','{{a}}'+ex('x')+'{{b;+}}x^2','a',{'a':'2..9','b':'2..5;±','y':'1..9;±'},{'a':4,'b':3,'y':1},('{{a}}'+ex('x')+'{{eval:2*b;+}}x^2{{eval:y-a;+}}','Exposant augmenté sans diviser',"Une primitive de $x$ est $\\dfrac{x^2}{2}$ : dérive ton résultat pour vérifier."),[],'{{a}}'+e+'^{0}+k='),
 cd('{{c}}-{{a}}'+ex('x'),'{{c}}x-{{a}}'+ex('x'),'-a',{'a':'2..9','c':'2..9','y':'1..9;±'},{'a':2,'c':3,'y':5},('{{c}}x-{{a}}'+ex('x')+'{{eval:-a-y;+}}','Signe de la constante',sg('-{{a}}')),['a != -2*y'],'-{{a}}'+e+'^{0}+k=')])
# --- O8 : choisir la forme ; mêmes quatre choix, dans le même ordre ---
lx='\\left(\\ln x\\right)'; x2='x^2{{m;+}}'
FO=["$2uu'$","$\\dfrac{u'}{u}$","$u'"+e+"^{u}$","Aucune de ces trois formes"]
W=["Dans $2uu'$, la fonction $u$ est multipliée par sa dérivée $u'$.","Dans $\\dfrac{u'}{u}$, $u$ est au dénominateur et sa dérivée $u'$ est au numérateur.","Dans $u'"+e+"^{u}$, la fonction $u$ est l'exposant de l'exponentielle.","L'une des trois formes convient : cherche une fonction $u$ dont la dérivée est en facteur, à un nombre près."]
T8="Choisir entre les formes 2uu′, u′/u et u′eᵘ : cas %d"
H8="Cherche d'abord $u$, puis regarde si sa dérivée $u'$ est en facteur, à un nombre près."
def forme(f,i,steps,vs,dr,dt=SR):
    return V("On cherche une primitive "+dt+" de la fonction $f$ définie par $f(x)="+f+"$.\n\nÀ un facteur constant près, quelle forme reconnaît-on ?\n\n"+choix(FO,fixe=True),vs,
     [B(str(i),*[(str(j),'Forme %d'%(j+1) if j<3 else 'Aucune',W[j]) for j in range(4) if j!=i])],steps,H8,dr)
def oui(f,i,u,du,rac,vs,dr,dt=SR): return forme(f,i,["On pose $u(x)="+u+"$, donc $u'(x)="+du+"$.","On écrit $f(x)="+rac+"$.","On reconnaît la forme "+FO[i]+"."],vs,dr,dt)
def non(f,dev,quoi,vs,dr,dt=SR): return forme(f,3,[quoi+" : $f(x)="+dev+"$.","On trouve alors une primitive terme à terme : aucune des trois formes n'est utile."],vs,dr,dt)
M(P2,'O8a-quelle-forme-quotient',T8%1,"f est un quotient.",NC,'TCOMP-351',2,60,[
 oui(fr('x',x2),1,x2,'2x','\\dfrac{1}{2}\\times\\dfrac{2x}{'+x2+'}',{'m':'1..9'},{'m':3}),
 oui(fr(ex('x'),ex('x')+'+{{m}}'),1,ex('x')+'+{{m}}',ex('x'),fr(ex('x'),ex('x')+'+{{m}}'),{'m':'1..9'},{'m':2}),
 oui(fr('{{k}}\\ln x','x'),0,'\\ln x','\\dfrac{1}{x}','\\dfrac{ {{k}} }{2}\\times2\\ln x\\times\\dfrac{1}{x}',{'k':'3|5|7|9'},{'k':3},R0),
 oui(fr(ex('1/x'),'x^2'),2,'\\dfrac{1}{x}','-\\dfrac{1}{x^2}','-\\left(-\\dfrac{1}{x^2}\\right)'+ex('1/x'),{'z':'1'},{'z':1},R0),
 non(fr('x^2+{{m}}','x'),'x+\\dfrac{ {{m}} }{x}','On sépare le quotient',{'m':'2..9'},{'m':3},R0)])
M(P2,'O8b-quelle-forme-produit',T8%2,"f est un produit.",NC,'TCOMP-252',2,60,[
 oui('x('+x2+')',0,x2,'2x','\\dfrac{1}{4}\\times2('+x2+')\\times2x',{'m':'1..9'},{'m':1}),
 oui(ex('x')+'\\left('+ex('x')+'+{{m}}\\right)',0,ex('x')+'+{{m}}',ex('x'),'\\dfrac{1}{2}\\times2\\left('+ex('x')+'+{{m}}\\right)\\times'+ex('x'),{'m':'1..9'},{'m':2}),
 oui('x'+ex(x2),2,x2,'2x','\\dfrac{1}{2}\\times2x'+ex(x2),{'m':'1..9;±'},{'m':1}),
 oui('(2x{{p;+}})'+ex('x^2{{p;+}}x'),2,'x^2{{p;+}}x','2x{{p;+}}','(2x{{p;+}})'+ex('x^2{{p;+}}x'),{'p':'2..9;±'},{'p':3}),
 non('x^2(x{{m;+}})','x^3{{m;+}}x^2','On développe',{'m':'2..9;±'},{'m':3})])
# --- O9 : 2uu' ---
Fx="$F(x)=%s$ convient, comme toute fonction $F+k$ avec $k$ constante."
def c(f,a,u,du,reg,vs,dr,faux,h,pos=False): return prim(f,a,vs,["Avec $u(x)="+u+"$, $u'(x)="+du+"$. "+reg,Fx%a],h,dr,faux,(),pos)
T9="Trouver une primitive de la forme 2uu′ : cas %d"
R9="Une primitive de $2uu'$ est $u^2$ : on ajuste le facteur constant."
H9="Reconnais $2uu'$ : une primitive est $u^2$. Ajuste ensuite le facteur constant."
BR={'constraints':{'brackets':'off'}}
M(P2,'O9a-u-polynome',T9%1,"Forme 2uu′, u polynôme, facteur à ajuster.",NC,'TCOMP-252',2,90,[
 c('x('+x2+')','\\dfrac{('+x2+')^2}{4}',x2,'2x',R9,{'m':'1..9;±'},{'m':1},[('facteur oublié','(x^2+1)^2'),('divisé par 2 seulement','\\frac{(x^2+1)^2}{2}'),('produit des primitives','\\frac{x^2}{2}\\left(\\frac{x^3}{3}+x\\right)')],H9),
 c('(2x{{p;+}})(x^2{{p;+}}x{{q;+}})','\\dfrac{(x^2{{p;+}}x{{q;+}})^2}{2}','x^2{{p;+}}x{{q;+}}','2x{{p;+}}',R9,{'p':'2..9;±','q':'1..9;±'},{'p':3,'q':-1},[('facteur oublié','(x^2+3x-1)^2'),('mauvais sens','2(x^2+3x-1)^2')],H9),
 c('x^2(x^3{{m;+}})','\\dfrac{(x^3{{m;+}})^2}{6}','x^3{{m;+}}','3x^2',R9,{'m':'1..9;±'},{'m':2},[('facteur oublié','(x^3+2)^2'),('u′ oublié','\\frac{(x^3+2)^2}{2}')],H9)],BR)
M(P2,'O9b-u-avec-ln-ou-exponentielle',T9%2,"Forme 2uu′, u avec ln ou eˣ.",NC,'TCOMP-252',2,90,[
 c(ex('x')+'\\left('+ex('x')+'+{{m}}\\right)','\\dfrac{\\left('+ex('x')+'+{{m}}\\right)^2}{2}',ex('x')+'+{{m}}',ex('x'),R9,{'m':'1..9'},{'m':2},[('facteur oublié','('+ex('x')+'+2)^2'),('produit des primitives',ex('x')+'('+ex('x')+'+2x)')],H9),
 c(fr('{{eval:2*a}}\\ln x','x'),'{{a}}'+lx+'^2','\\ln x','\\dfrac{1}{x}',R9,{'a':'2..6'},{'a':3},[('facteur non ajusté','6'+lx+'^2'),('quotient des primitives','\\frac{6}{x}')],H9,True),
 c(fr('\\ln x+{{m}}','x'),'\\dfrac{\\left(\\ln x+{{m}}\\right)^2}{2}','\\ln x+{{m}}','\\dfrac{1}{x}',R9,{'m':'1..9'},{'m':1},[('facteur oublié','(\\ln x+1)^2'),('constante laissée','\\frac{(\\ln x)^2}{2}+x')],H9,True)],BR)
# --- O11 : u'e^u, u non affine ---
R11="Une primitive de $u'"+e+"^{u}$ est $"+e+"^{u}$ : on ajuste le facteur constant."
H11="Reconnais $u'"+e+"^{u}$ : une primitive est $"+e+"^{u}$. Ajuste ensuite le facteur constant."
M(P2,'O11a-exponentielle-d-une-autre-fonction',"Reconnaître u′eᵘ pour trouver une primitive : cas 2","Exponentielle d'une fonction non affine.",NC,'TCOMP-350',2,90,[
 c('x'+ex('-x^2'),'-\\dfrac{1}{2}'+ex('-x^2'),'-x^2','-2x',R11,{'z':'1'},{'z':1},[('signe','\\frac{1}{2}'+ex('-x^2')),('u′ oublié',ex('-x^2')),('produit des primitives','\\frac{x^2}{2}'+ex('-x^2'))],H11),
 c('{{eval:2*k}}x'+ex('x^2{{m;+}}'),'{{k}}'+ex('x^2{{m;+}}'),'x^2{{m;+}}','2x',R11,{'k':'2..5','m':'1..9;±'},{'k':3,'m':1},[('facteur non ajusté','6'+ex('x^2+1')),('produit des primitives','3x^2'+ex('x^2+1'))],H11),
 c('x^2'+ex('x^3'),'\\dfrac{1}{3}'+ex('x^3'),'x^3','3x^2',R11,{'z':'1'},{'z':1},[('u′ oublié',ex('x^3')),('mauvais sens','3'+ex('x^3'))],H11),
 c(fr(ex('1/x'),'x^2'),'-'+ex('1/x'),'\\dfrac{1}{x}','-\\dfrac{1}{x^2}',R11,{'z':'1'},{'z':1},[('signe',ex('1/x')),('produit des primitives','-\\frac{1}{x}'+ex('1/x'))],H11,True)])
# --- O13 : y' = f ---
H13="Résoudre $y'=f$, c'est trouver **toutes** les primitives de $f$ : n'oublie pas la constante."
S13="Les solutions sont les primitives de la fonction $x\\mapsto %s$."
axe=ex('{{a}}x')
M(P3,'O13a-y-prime-egal-f',"Trouver toutes les solutions de y′ = f : cas 1","y′ = f, toutes les solutions.",NP,'TCOMP-246',1,60,[
 gen("y'={{eval:3*a}}x^2{{eval:2*b;+}}x{{c;+}}",'{{a}}x^3{{b;+}}x^2{{c;+}}x+C',{'a':'2..4','b':'2..5;±','c':'2..9;±'},[S13%'{{eval:3*a}}x^2{{eval:2*b;+}}x{{c;+}}',"$f(x)={{a}}x^3{{b;+}}x^2{{c;+}}x+C$."],H13,{'a':2,'b':-3,'c':4},[('constante oubliée','2x^3-3x^2+4x'),('dérivée','12x-6+C'),('sans diviser','6x^3-6x^2+4x+C')],vrai=[('autre lettre','2x^3-3x^2+4x+k')]),
 gen("y'=\\dfrac{ {{a}} }{x}{{b;+}}",'{{a}}\\ln x{{b;+}}x+C',{'a':'2..9','b':'2..9;±'},[S13%'\\dfrac{ {{a}} }{x}{{b;+}}',"Sur $\\left]0\\,;+\\infty\\right[$, une primitive de $\\dfrac{1}{x}$ est $\\ln x$.","$f(x)={{a}}\\ln x{{b;+}}x+C$."],H13,{'a':3,'b':-2},[('constante oubliée','3\\ln x-2x'),('constante en facteur','C(3\\ln x-2x)')],dt=R0),
 gen("y'=\\dfrac{ {{a}} }{x^2}{{b;+}}",'-\\dfrac{ {{a}} }{x}{{b;+}}x+C',{'a':'2..9','b':'2..9;±'},[S13%'\\dfrac{ {{a}} }{x^2}{{b;+}}',"Une primitive de $\\dfrac{1}{x^2}$ est $-\\dfrac{1}{x}$.","$f(x)=-\\dfrac{ {{a}} }{x}{{b;+}}x+C$."],H13,{'a':3,'b':2},[('signe','\\frac{3}{x}+2x+C'),('constante oubliée','-\\frac{3}{x}+2x')],dt=R0),
 gen("y'="+axe+"{{b;+}}",'\\dfrac{1}{ {{a}} }'+axe+'{{b;+}}x+C',{'a':'2..5','b':'2..9;±'},[S13%(axe+'{{b;+}}'),"Une primitive de $x\\mapsto"+axe+"$ est $x\\mapsto\\dfrac{1}{ {{a}} }"+axe+"$.","$f(x)=\\dfrac{1}{ {{a}} }"+axe+"{{b;+}}x+C$."],H13,{'a':2,'b':3},[("comme y′ = ay",'C'+ex('2x')+'+3x'),('u′ oublié',ex('2x')+'+3x+C')])])
# --- O18 : choisir la démarche ; mêmes trois choix, dans le même ordre ---
CE="$x\\mapsto C"+e+"^{ax}$"
DE=["Chercher les primitives d'une fonction","Écrire directement les fonctions "+CE,"Chercher la solution constante, puis lui ajouter les fonctions "+CE]
WD=["On cherche des primitives quand l'équation s'écrit $y'=f$, sans $y$.","On écrit directement ces fonctions quand l'équation s'écrit $y'=ay$, sans autre terme.","Il y a une solution constante non nulle quand l'équation s'écrit $y'=ay+b$, avec $b$ un nombre non nul."]
FE=["y'=f","y'=ay","y'=ay+b"]
H18="Isole d'abord $y'$. Regarde ensuite s'il reste $y$ dans le second membre, et ce qui s'y ajoute."
def dm(eq,i,iso,vs,dr):
    return V("On considère l'équation différentielle (E) :\n\n$$"+eq+"$$\n\nQuelle est la démarche la plus directe pour trouver toutes les solutions de (E) "+SR+" ?\n\n"+choix(DE,fixe=True),vs,[B(str(i),*[(str(j),'Démarche %d'%(j+1),WD[j]) for j in range(3) if j!=i])],[("On isole $y'$ : $"+iso+"$. " if iso else "")+"L'équation s'écrit $"+FE[i]+"$.",DE[i]+"."],H18,dr)
T18="Choisir la démarche pour y′ = f, y′ = ay ou y′ = ay + b : cas %d"
M(P3,'O18a-equation-y-prime-egal-f',T18%1,"Équation y′ = f.",NP,'TCOMP-246',2,45,[
 dm("y'={{a}}x"+ex('x^2'),0,'',{'a':'2..9'},{'a':3}),
 dm("y'-{{a}}"+ex('x')+"={{b}}",0,"y'={{a}}"+ex('x')+"+{{b}}",{'a':'2..9','b':'2..9'},{'a':3,'b':2}),
 dm("{{p}}y'+{{eval:p*a}}x={{eval:p*b}}",0,"y'={{eval:-a}}x+{{b}}",{'p':'2..5','a':'2..5','b':'2..5'},{'p':2,'a':3,'b':4})])
M(P3,'O18b-equation-y-prime-egal-ay',T18%2,"Équation y′ = ay.",NA,'TCOMP-253',2,45,[
 dm("y'={{a}}y",1,'',{'a':'2..9;±'},{'a':-3}),
 dm("y'+{{a}}y=0",1,"y'={{eval:-a}}y",{'a':'2..9'},{'a':4}),
 dm("{{p}}y'={{eval:p*a}}y",1,"y'={{a}}y",{'p':'2..5','a':'2..5;±'},{'p':2,'a':3})])
M(P3,'O18c-equation-y-prime-egal-ay-plus-b',T18%3,"Équation y′ = ay + b.",NB,'TCOMP-248',2,45,[
 dm("y'={{a}}y{{b;+}}",2,'',{'a':'2..9;±','b':'2..9;±'},{'a':-3,'b':5}),
 dm("y'+{{a}}y={{b}}",2,"y'={{eval:-a}}y{{b;+}}",{'a':'2..9','b':'2..9;±'},{'a':4,'b':3}),
 dm("{{p}}y'-{{eval:p*b}}={{eval:p*a}}y",2,"y'={{a}}y+{{b}}",{'p':'2..5','a':'2..5;±','b':'2..5'},{'p':2,'a':3,'b':4})])
