"""Dériver : 12 modèles (objectifs 9 à 14)."""
from lib import *
D='1spe-objectifs-exponentielle-deriver'
ED='Fonction exponentielle > dérivée'; TG='Dérivation > tangente'; P='1SPE-295'
def d_r(f,ans,errs,vs,st,h,d,cond=(),dom=SR,q="$f'(x)=?$"): return V(soit(f,dom)+"\n\n"+q,vs,[B(ans,*errs)],st,h,d,cond)
def co2(x): return '{{if:%s==1|+|{{if:%s==-1|-|{{%s;+}}}}}}'%(x,x,x)
AO_="La dérivée de $"+e+"^{ax+b}$ est $a"+e+"^{ax+b}$ : le nombre $a$ passe devant."
# O9
H9="La dérivée de $"+e+"^{ax+b}$ est $a"+e+"^{ax+b}$ : repère $a$, avec son signe."
u9='{{a}}x{{b;+}}'
M(D,'O9a-deriver-exponentielle-affine',"Dériver une fonction de la forme k e^(ax + b)","L'exposant est affine.",ED,P,1,45,[
 d_r('{{k}}'+ex(u9),'{{eval:k*a}}'+ex(u9),[('{{k}}'+ex(u9),'a oublié',AO_),('{{a}}'+ex(u9),'Coefficient oublié',"Le coefficient ${{k}}$ reste devant."),('{{eval:k*a}}'+ex('{{a}}'),'Exposant dérivé',"L'exposant ne change pas : il reste $"+u9+"$.")],{'k':'2..5;±','a':'2..6;±','b':'1..9;±'},
  ["La dérivée de $"+ex(u9)+"$ est ${{a}}"+ex(u9)+"$.","$f'(x)={{k}}\\times{{a;()}}"+ex(u9)+"={{eval:k*a}}"+ex(u9)+"$."],H9,{'k':3,'a':-2,'b':1},['k != a']),
 d_r(ex(u9),'{{a}}'+ex(u9),[(ex(u9),'a oublié',AO_),('({{a}}x{{b;+}})'+ex('{{a}}x{{eval:b-1;+}}'),'Formule des puissances',"Ce n'est pas une puissance de $x$ : l'exposant ne descend pas."),('{{a}}'+ex('{{a}}'),'Exposant dérivé',"L'exposant ne change pas : il reste $"+u9+"$.")],{'a':'2..9;±','b':'2..9;±'},
  ["L'exposant est $ax+b$ avec $a={{a}}$.","$f'(x)={{a}}"+ex(u9)+"$."],H9,{'a':4,'b':-3}),
 d_r('{{k}}'+ex('{{b}}-x'),'{{eval:-k}}'+ex('{{b}}-x'),[('{{k}}'+ex('{{b}}-x'),'Signe oublié',"Dans ${{b}}-x$, le nombre devant $x$ est $-1$."),('{{eval:-k}}'+ex('{{b}}+x'),'Exposant changé',"L'exposant ne change pas : il reste ${{b}}-x$."),('{{eval:k*b}}'+ex('{{b}}-x'),'Mauvais nombre',"C'est le nombre devant $x$ qui passe devant, pas ${{b}}$.")],{'k':'2..9','b':'2..9'},
  ["L'exposant est $ax+b$ avec $a=-1$.","$f'(x)={{k}}\\times(-1)"+ex('{{b}}-x')+"={{eval:-k}}"+ex('{{b}}-x')+"$."],H9,{'k':2,'b':5})],LIBRE)
# O10
H10="Dérive terme à terme. La dérivée de $"+e+"^{ax}$ est $a"+e+"^{ax}$."
CG="La dérivée d'un nombre seul est $0$."
M(D,'O10a-deriver-somme',"Dériver une somme avec une exponentielle","Polynôme et exponentielle.",ED,P,1,60,[
 d_r('{{a}}x^2{{b;+}}x{{k;+}}'+ex('{{m}}x'),'{{eval:2*a}}x{{b;+}}{{eval:k*m;+}}'+ex('{{m}}x'),[('{{eval:2*a}}x{{b;+}}{{k;+}}'+ex('{{m}}x'),"Dérivée de l'exponentielle",AO_),('{{a}}x{{b;+}}{{eval:k*m;+}}'+ex('{{m}}x'),'Dérivée du carré',"La dérivée de $x^2$ est $2x$ : il manque le $2$."),('{{eval:2*a}}x{{eval:k*m;+}}'+ex('{{m}}x'),'Terme oublié',"La dérivée de ${{b}}x$ est ${{b}}$.")],{'a':'2..5;±','b':'2..9;±','k':'2..5;±','m':'2..5;±'},
  ["La dérivée de ${{a}}x^2{{b;+}}x$ est ${{eval:2*a}}x{{b;+}}$, celle de ${{k}}"+ex('{{m}}x')+"$ est ${{eval:k*m}}"+ex('{{m}}x')+"$.","$f'(x)={{eval:2*a}}x{{b;+}}{{eval:k*m;+}}"+ex('{{m}}x')+"$."],H10,{'a':2,'b':-3,'k':4,'m':2}),
 d_r('{{k}}'+ex('{{m}}x')+'{{b;+}}x{{c;+}}','{{eval:k*m}}'+ex('{{m}}x')+'{{b;+}}',[('{{k}}'+ex('{{m}}x')+'{{b;+}}',"Dérivée de l'exponentielle",AO_),('{{eval:k*m}}'+ex('{{m}}x')+'{{b;+}}{{c;+}}','Constante gardée',CG),('{{eval:k*m}}'+ex('{{m}}')+'{{b;+}}','Exposant dérivé',"L'exposant ne change pas : il reste ${{m}}x$.")],{'k':'2..9;±','m':'2..5;±','b':'2..9;±','c':'1..9;±'},
  ["La dérivée de ${{k}}"+ex('{{m}}x')+"$ est ${{eval:k*m}}"+ex('{{m}}x')+"$, celle de ${{b}}x{{c;+}}$ est ${{b}}$.","$f'(x)={{eval:k*m}}"+ex('{{m}}x')+"{{b;+}}$."],H10,{'k':3,'m':-2,'b':5,'c':-1}),
 d_r('x^3{{b;+}}x-{{k}}'+ex('-x'),'3x^2{{b;+}}+{{k}}'+ex('-x'),[('3x^2{{b;+}}-{{k}}'+ex('-x'),'Signe',"La dérivée de $"+ex('-x')+"$ est $-"+ex('-x')+"$ : deux signes moins se suivent."),('x^2{{b;+}}+{{k}}'+ex('-x'),'Dérivée du cube',"La dérivée de $x^3$ est $3x^2$ : il manque le $3$."),('3x^2+{{k}}'+ex('-x'),'Terme oublié',"La dérivée de ${{b}}x$ est ${{b}}$.")],{'b':'2..9;±','k':'2..9'},
  ["La dérivée de $"+ex('-x')+"$ est $-"+ex('-x')+"$, donc celle de $-{{k}}"+ex('-x')+"$ est ${{k}}"+ex('-x')+"$.","$f'(x)=3x^2{{b;+}}+{{k}}"+ex('-x')+"$."],H10,{'b':-4,'k':2})],LIBRE)
# O11
T11="Dériver un produit avec une exponentielle : cas %d"
H11="C'est un produit : $(uv)'=u'v+uv'$, avec $v(x)=%s$."
UV="La dérivée d'un produit n'est pas le produit des dérivées : $(uv)'=u'v+uv'$."
PO="Il manque un terme : $(uv)'=u'v+uv'$."
KO="La dérivée de $"+ex('{{k}}x')+"$ est ${{k}}"+ex('{{k}}x')+"$ : n'oublie pas le ${{k}}$."
Mo="Dans $(uv)'=u'v+uv'$, les deux termes s'ajoutent."
X1=ex('x'); Xk=ex('{{k}}x')
M(D,'O11a-deriver-affine-fois-exponentielle',T11%1,"Expression affine et exponentielle.",ED,P,2,90,[
 d_r('({{a}}x{{b;+}})'+Xk,'({{eval:a*k}}x{{eval:a+b*k;+}})'+Xk,[('{{eval:a*k}}'+Xk,'Produit des dérivées',UV),('({{a}}x{{eval:a+b;+}})'+Xk,'k oublié',KO),('{{a}}'+Xk,'Terme oublié',PO)],{'a':'2..5;±','b':'1..9;±','k':'2..5;±'},
  ["$u(x)={{a}}x{{b;+}}$ et $v(x)="+Xk+"$ : $u'(x)={{a}}$ et $v'(x)={{k}}"+Xk+"$.","$f'(x)={{a}}"+Xk+"+({{a}}x{{b;+}})\\times{{k;()}}"+Xk+"$.","$f'(x)=({{eval:a*k}}x{{eval:a+b*k;+}})"+Xk+"$."],H11%Xk,{'a':2,'b':1,'k':3},['a+b*k != 0','a+b != 0']),
 d_r('({{b}}-{{a}}x)'+X1,'({{eval:b-a}}-{{a}}x)'+X1,[('-{{a}}'+X1,'Produit des dérivées',UV),('({{eval:b+a}}-{{a}}x)'+X1,"Signe de u'","La dérivée de ${{b}}-{{a}}x$ est $-{{a}}$."),('({{a}}x{{eval:-a-b;+}})'+X1,'Différence des termes',Mo)],{'a':'2..9','b':'1..9'},
  ["$u(x)={{b}}-{{a}}x$ et $v(x)="+X1+"$ : $u'(x)=-{{a}}$ et $v'(x)="+X1+"$.","$f'(x)=-{{a}}"+X1+"+({{b}}-{{a}}x)"+X1+"$.","$f'(x)=({{eval:b-a}}-{{a}}x)"+X1+"$."],H11%X1,{'a':2,'b':5},['a != b']),
 d_r('{{a}}x'+Xk,'({{eval:a*k}}x{{a;+}})'+Xk,[('{{eval:a*k}}'+Xk,'Produit des dérivées',UV),('({{a}}x{{a;+}})'+Xk,'k oublié',KO),('{{a}}'+Xk,'Terme oublié',PO)],{'a':'2..9','k':'2..5;±'},
  ["$u(x)={{a}}x$ et $v(x)="+Xk+"$ : $u'(x)={{a}}$ et $v'(x)={{k}}"+Xk+"$.","$f'(x)={{a}}"+Xk+"+{{a}}x\\times{{k;()}}"+Xk+"$.","$f'(x)=({{eval:a*k}}x{{a;+}})"+Xk+"$."],H11%Xk,{'a':4,'k':-2})],LIBRE)
M(D,'O11b-deriver-trinome-fois-exponentielle',T11%2,"Trinôme et exponentielle.",ED,P,2,90,[
 d_r('({{a}}x^2{{b;+}}x{{c;+}})'+X1,'({{a}}x^2{{eval:2*a+b;+}}x{{eval:b+c;+}})'+X1,[('({{eval:2*a}}x{{b;+}})'+X1,'Produit des dérivées',UV),('({{a}}x^2{{eval:a+b;+}}x{{eval:b+c;+}})'+X1,'Dérivée du carré',"La dérivée de ${{a}}x^2$ est ${{eval:2*a}}x$ : n'oublie pas le $2$."),('(-{{a}}x^2{{eval:2*a-b;+}}x{{eval:b-c;+}})'+X1,'Différence des termes',Mo)],{'a':'2..5','b':'2..9;±','c':'1..9;±'},
  ["$u(x)={{a}}x^2{{b;+}}x{{c;+}}$ et $v(x)="+X1+"$ : $u'(x)={{eval:2*a}}x{{b;+}}$ et $v'(x)="+X1+"$.","$f'(x)=({{eval:2*a}}x{{b;+}})"+X1+"+({{a}}x^2{{b;+}}x{{c;+}})"+X1+"$.","$f'(x)=({{a}}x^2{{eval:2*a+b;+}}x{{eval:b+c;+}})"+X1+"$."],H11%X1,{'a':2,'b':7,'c':-1},['abs(2*a+b) > 1','b+c != 0','abs(a+b) > 1','abs(2*a-b) > 1','b != c']),
 d_r('(x^2{{c;+}})'+X1,'(x^2+2x{{c;+}})'+X1,[('2x'+X1,'Produit des dérivées',UV),('(-x^2+2x{{eval:-c;+}})'+X1,'Différence des termes',Mo),('(x^2+x{{c;+}})'+X1,'Dérivée du carré',"La dérivée de $x^2$ est $2x$ : n'oublie pas le $2$.")],{'c':'1..9;±'},
  ["$u(x)=x^2{{c;+}}$ et $v(x)="+X1+"$ : $u'(x)=2x$ et $v'(x)="+X1+"$.","$f'(x)=2x"+X1+"+(x^2{{c;+}})"+X1+"$.","$f'(x)=(x^2+2x{{c;+}})"+X1+"$."],H11%X1,{'c':-3}),
 d_r('(x^2{{b;+}}x)'+X1,'(x^2{{eval:b+2;+}}x{{b;+}})'+X1,[('(2x{{b;+}})'+X1,'Produit des dérivées',UV),('(-x^2{{eval:2-b;+}}x{{b;+}})'+X1,'Différence des termes',Mo),('(x^2{{b;+}}x{{b;+}})'+X1,'Terme en x oublié',"Regroupe $2x$ et ${{b}}x$ : cela donne ${{eval:b+2}}x$.")],{'b':'4..9;±'},
  ["$u(x)=x^2{{b;+}}x$ et $v(x)="+X1+"$ : $u'(x)=2x{{b;+}}$ et $v'(x)="+X1+"$.","$f'(x)=(2x{{b;+}})"+X1+"+(x^2{{b;+}}x)"+X1+"$.","$f'(x)=(x^2{{eval:b+2;+}}x{{b;+}})"+X1+"$."],H11%X1,{'b':-5})],LIBRE)
# O12
T12="Dériver un quotient avec une exponentielle : cas %d"
H12="C'est un quotient : $\\left(\\dfrac{u}{v}\\right)'=\\dfrac{u'v-uv'}{v^2}$."
QD="La dérivée d'un quotient n'est pas le quotient des dérivées."; QO="Le numérateur est $u'v-uv'$, dans cet ordre."; QC="Le dénominateur est $v^2$ : n'oublie pas le carré."
QP="On soustrait tout le numérateur : le signe de chaque terme change."
M(D,'O12a-deriver-quotient-exponentielle-en-haut',T12%1,"Exponentielle au numérateur.",ED,P,2,120,[
 d_r(fr('{{k}}'+X1,'{{a}}x{{b;+}}'),fr('{{k}}({{a}}x{{eval:b-a;+}})'+X1,'({{a}}x{{b;+}})^2'),[(fr('{{k}}'+X1,'{{a}}'),'Quotient des dérivées',QD),(fr('{{k}}({{eval:-a}}x{{eval:a-b;+}})'+X1,'({{a}}x{{b;+}})^2'),'Ordre des termes',QO),(fr('{{k}}({{a}}x{{eval:b-a;+}})'+X1,'{{a}}x{{b;+}}'),'Carré oublié',QC)],{'k':'2..5','a':'2..5','b':'1..9;±'},
  ["$u(x)={{k}}"+X1+"$ et $v(x)={{a}}x{{b;+}}$ : $u'(x)={{k}}"+X1+"$ et $v'(x)={{a}}$.","$u'(x)v(x)-u(x)v'(x)={{k}}"+X1+"({{a}}x{{b;+}})-{{eval:a*k}}"+X1+"$.","$f'(x)="+fr('{{k}}({{a}}x{{eval:b-a;+}})'+X1,'({{a}}x{{b;+}})^2')+"$."],H12,{'k':3,'a':2,'b':5},['a != b','gcd(a,b) == 1'],dom='pour $x\\neq {{eval:-b/a}}$'),
 d_r(fr(X1,'x^2+{{c}}'),fr('(x^2-2x+{{c}})'+X1,'(x^2+{{c}})^2'),[(fr(X1,'2x'),'Quotient des dérivées',QD),(fr('(x^2+2x+{{c}})'+X1,'(x^2+{{c}})^2'),'Somme au numérateur',"Le numérateur est une différence : $u'v-uv'$."),(fr('(x^2-2x+{{c}})'+X1,'x^2+{{c}}'),'Carré oublié',QC)],{'c':'2..9'},
  ["$u(x)="+X1+"$ et $v(x)=x^2+{{c}}$ : $u'(x)="+X1+"$ et $v'(x)=2x$.","$u'(x)v(x)-u(x)v'(x)=(x^2+{{c}})"+X1+"-2x"+X1+"$.","$f'(x)="+fr('(x^2-2x+{{c}})'+X1,'(x^2+{{c}})^2')+"$."],H12,{'c':3}),
 d_r(fr('{{k}}'+X1,'x'),fr('{{k}}(x-1)'+X1,'x^2'),[('{{k}}'+X1,'Quotient des dérivées',QD),(fr('{{k}}(1-x)'+X1,'x^2'),'Ordre des termes',QO),(fr('{{k}}(x-1)'+X1,'x'),'Carré oublié',QC)],{'k':'2..9'},
  ["$u(x)={{k}}"+X1+"$ et $v(x)=x$ : $u'(x)={{k}}"+X1+"$ et $v'(x)=1$.","$f'(x)="+fr('{{k}}x'+X1+'-{{k}}'+X1,'x^2')+"="+fr('{{k}}(x-1)'+X1,'x^2')+"$."],H12,{'k':5},dom=RE)],LIBRE)
H12b=H12+" Tu peux ensuite simplifier par $"+X1+"$."
M(D,'O12b-deriver-quotient-exponentielle-en-bas',T12%2,"Exponentielle au dénominateur.",ED,P,2,120,[
 d_r(fr('{{a}}x{{b;+}}',X1),fr('{{eval:a-b}}-{{a}}x',X1),[(fr('{{a}}',X1),'Quotient des dérivées',QD),(fr('{{a}}x{{eval:b-a;+}}',X1),'Ordre des termes',QO),(fr('{{eval:a+b}}-{{a}}x',X1),'Parenthèses oubliées',QP)],{'a':'2..9','b':'1..9;±'},
  ["$u(x)={{a}}x{{b;+}}$ et $v(x)="+X1+"$ : $u'(x)={{a}}$ et $v'(x)="+X1+"$.","$f'(x)="+fr('{{a}}'+X1+'-({{a}}x{{b;+}})'+X1,'\\left('+X1+'\\right)^2')+"$.","On simplifie par $"+X1+"$ : $f'(x)="+fr('{{eval:a-b}}-{{a}}x',X1)+"$."],H12b,{'a':2,'b':5},['a != b','a+b != 0']),
 d_r(fr('{{a}}x^2{{b;+}}x{{c;+}}',X1),fr('-{{a}}x^2{{eval:2*a-b;+}}x{{eval:b-c;+}}',X1),[(fr('{{eval:2*a}}x{{b;+}}',X1),'Quotient des dérivées',QD),(fr('{{a}}x^2{{eval:b-2*a;+}}x{{eval:c-b;+}}',X1),'Ordre des termes',QO),(fr('-{{a}}x^2{{eval:2*a+b;+}}x{{eval:b+c;+}}',X1),'Parenthèses oubliées',QP)],{'a':'2..5','b':'2..9;±','c':'1..9;±'},
  ["$u(x)={{a}}x^2{{b;+}}x{{c;+}}$ et $v(x)="+X1+"$ : $u'(x)={{eval:2*a}}x{{b;+}}$ et $v'(x)="+X1+"$.","On simplifie par $"+X1+"$ : il reste $u'(x)-u(x)={{eval:2*a}}x{{b;+}}-\\left({{a}}x^2{{b;+}}x{{c;+}}\\right)$ au numérateur.","$f'(x)="+fr('-{{a}}x^2{{eval:2*a-b;+}}x{{eval:b-c;+}}',X1)+"$."],H12b,{'a':2,'b':-7,'c':4},['abs(2*a-b) > 1','abs(2*a+b) > 1','b != c','b+c != 0']),
 d_r(fr('{{k}}',X1+'+{{c}}'),'-'+fr('{{k}}'+X1,'\\left('+X1+'+{{c}}\\right)^2'),[('0','Quotient des dérivées',QD),(fr('{{k}}'+X1,'\\left('+X1+'+{{c}}\\right)^2'),'Signe',"$u'(x)=0$ : le numérateur est $-uv'$, avec un signe moins."),('-'+fr('{{k}}'+X1,X1+'+{{c}}'),'Carré oublié',QC)],{'k':'2..9','c':'1..9'},
  ["$u(x)={{k}}$ et $v(x)="+X1+"+{{c}}$ : $u'(x)=0$ et $v'(x)="+X1+"$.","$f'(x)="+fr('0-{{k}}'+X1,'\\left('+X1+'+{{c}}\\right)^2')+"=-"+fr('{{k}}'+X1,'\\left('+X1+'+{{c}}\\right)^2')+"$."],H12,{'k':3,'c':2})],LIBRE)
# O13
T13="Choisir la formule pour dériver avec une exponentielle : cas %d"
O4_=["la dérivée de $x\\mapsto "+e+"^{ax+b}$, multipliée par un nombre","la dérivée d'une somme, terme à terme","la dérivée d'un produit $uv$","la dérivée d'un quotient $\\dfrac{u}{v}$"]
N4=['Forme e^(ax + b)','Somme','Produit','Quotient']
W=["Cette fonction n'est pas seulement un nombre multiplié par $"+e+"^{ax+b}$.","Regarde la dernière opération du calcul de $f(x)$ : ce n'est ni une addition ni une soustraction.","Aucun produit de deux expressions qui contiennent toutes les deux $x$.","Il n'y a pas de $x$ au dénominateur : diviser par un nombre, c'est multiplier par son inverse."]
H13="Quelle opération fais-tu en dernier pour calculer $f(x)$ ? Les deux morceaux contiennent-ils $x$ ?"
def ch(f,ok,st,vs,dr,msg={}): return V("Pour dériver $f(x)="+f+"$, le plus direct est d'utiliser :\n\n"+choix(O4_,fixe=True),vs,[B(str(ok),*[(str(i),N4[i],msg.get(i,W[i])) for i in range(4) if i!=ok])],[st,"On utilise "+O4_[ok]+"."],H13,dr)
PQ_="C'est vrai pour une partie seulement : l'opération faite en dernier est une addition ou une soustraction."
PX={2:PQ_,0:PQ_}
FX="L'exponentielle est multipliée par une expression qui contient $x$, pas par un nombre."
M(D,'O13a-formule-somme',T13%1,"Quatre formules au choix.",ED,P,1,30,[
 ch('x^{ {{n}} }+'+ex('{{k}}x'),1,"$f(x)$ est la somme de $x^{ {{n}} }$ et de $"+Xk+"$.",{'n':'2..5','k':'2..5;±'},{'n':2,'k':3},PX),
 ch(fr('x^2+'+X1,'{{m}}'),1,"${{m}}$ est un nombre : $f(x)=\\dfrac{1}{ {{m}} }\\left(x^2+"+X1+"\\right)$, une somme multipliée par un nombre.",{'m':'2..9'},{'m':3},PX),
 ch('{{a}}x{{b;+}}-{{c}}'+Xk,1,"$f(x)$ est la différence de ${{a}}x{{b;+}}$ et de ${{c}}"+Xk+"$.",{'a':'2..9','b':'1..9;±','c':'2..9','k':'2..5;±'},{'a':4,'b':-1,'c':2,'k':3},PX)])
M(D,'O13b-formule-produit',T13%2,"Quatre formules au choix.",ED,P,1,30,[
 ch('({{a}}x{{b;+}})'+Xk,2,"$f(x)$ est le produit de ${{a}}x{{b;+}}$ et de $"+Xk+"$, qui contiennent tous les deux $x$.",{'a':'2..9','b':'1..9;±','k':'2..5;±'},{'a':2,'b':1,'k':-3},{0:FX}),
 ch('x^{ {{n}} }'+X1,2,"$f(x)$ est le produit de $x^{ {{n}} }$ et de $"+X1+"$, qui contiennent tous les deux $x$.",{'n':'2..5'},{'n':2},{0:FX}),
 ch('({{b}}-x^2)'+Xk,2,"$f(x)$ est le produit de ${{b}}-x^2$ et de $"+Xk+"$, qui contiennent tous les deux $x$.",{'b':'1..9','k':'2..5;±'},{'b':4,'k':2},{0:FX})])
QX="Il y a bien une exponentielle, mais aussi un dénominateur qui contient $x$."; QN="Un dénominateur contient $x$ : ce n'est pas un simple produit."
M(D,'O13c-formule-quotient',T13%3,"Quatre formules au choix.",ED,P,1,30,[
 ch(fr(X1,'x+{{a}}'),3,"$f(x)$ est le quotient de $"+X1+"$ par $x+{{a}}$, qui contiennent tous les deux $x$.",{'a':'1..9'},{'a':1},{0:QX,2:QN}),
 ch(fr('{{a}}x{{b;+}}',X1+'+{{c}}'),3,"$f(x)$ est le quotient de ${{a}}x{{b;+}}$ par $"+X1+"+{{c}}$, qui contiennent tous les deux $x$.",{'a':'2..9','b':'1..9;±','c':'1..9'},{'a':2,'b':3,'c':1},{0:QX,2:QN}),
 ch(fr(X1+'-{{a}}',X1+'+{{b}}'),3,"$f(x)$ est le quotient de $"+X1+"-{{a}}$ par $"+X1+"+{{b}}$, qui contiennent tous les deux $x$.",{'a':'1..9','b':'1..9'},{'a':1,'b':1},{0:QX,2:QN})])
M(D,'O13d-formule-exponentielle-affine',T13%4,"Quatre formules au choix.",ED,P,1,30,[
 ch('{{m}}'+ex('{{a}}x{{b;+}}'),0,"${{m}}$ est un nombre et l'exposant ${{a}}x{{b;+}}$ est de la forme $ax+b$.",{'m':'2..9;±','a':'2..5;±','b':'1..9;±'},{'m':5,'a':-2,'b':1}),
 ch(fr(ex('{{k}}x'),'{{m}}'),0,"${{m}}$ est un nombre : $f(x)=\\dfrac{1}{ {{m}} }"+Xk+"$.",{'k':'2..5;±','m':'2..9'},{'k':2,'m':5}),
 ch(fr('{{m}}',Xk),0,"$f(x)={{m}}"+ex('{{eval:-k}}x')+"$ : c'est un nombre multiplié par une exponentielle.",{'k':'2..5','m':'2..9'},{'k':3,'m':4},{3:"C'est possible, mais plus long : $\\dfrac{1}{"+Xk+"}="+ex('{{eval:-k}}x')+"$ supprime le quotient."})])
# O14
T14="Trouver l'équation d'une tangente avec une exponentielle : cas %d"
H14="La tangente au point d'abscisse $a$ a pour équation $y=f'(a)(x-a)+f(a)$ : calcule $f(a)$ et $f'(a)$."
AX="N'oublie pas $x-a$ : l'équation est $y=f'(a)(x-a)+f(a)$."; FF="$f(a)$ et $f'(a)$ sont échangés dans l'équation."
Ea=ex('{{a}}'); EXPO="La tangente à la courbe de la fonction exponentielle au point d'abscisse $%s$ a pour équation $y=?$."
M(D,'O14a-tangente-courbe-exponentielle',T14%1,"Courbe de la fonction exponentielle.",TG,P,2,90,[
 V(EXPO%'{{a}}',{'a':'-4|-3|-2|2|3|4|5','c':'eval:1-a'},[B(Ea+'x'+co2('c')+Ea,(Ea+'x+'+Ea,'x − a oublié',AX),(Ea+'x{{eval:1+a;+}}'+Ea,'Signe de a',"C'est $x-a$, avec $a={{a}}$ : développe $"+Ea+"\\left(x-{{a;()}}\\right)$."),('{{a}}'+Ea+'x'+co2('c')+Ea,"Dérivée de l'exponentielle","La fonction exponentielle est égale à sa dérivée : $f'({{a}})="+Ea+"$."))],
  ["$f'(x)=f(x)="+X1+"$, donc $f({{a}})=f'({{a}})="+Ea+"$.","$y="+Ea+"\\left(x-{{a;()}}\\right)+"+Ea+"$, soit $y="+Ea+"x"+co2('c')+Ea+"$."],H14,{'a':3},['a != 0']),
 V(EXPO%'0',{'z':'1'},[B('x+1',('x','f(0) oublié',"$f(0)="+e+"^{0}=1$ : ajoute $f(0)$."),(e+'x+1',"Valeur en 0","$f'(0)="+e+"^{0}=1$, pas $"+e+"$."),('1','Coefficient directeur nul',"$f'(0)="+e+"^{0}=1$, pas $0$."))],
  ["$f(0)=f'(0)="+e+"^{0}=1$.","$y=1\\times(x-0)+1$, soit $y=x+1$."],H14,{'z':1}),
 V(EXPO%'1',{'z':'1'},[B(e+'x',(e+'x+'+e,'x − a oublié',AX),('x+'+e,'Coefficient directeur',"$f'(1)="+e+"^{1}="+e+"$, pas $1$."),(e+'x+1',"Valeur en 0","$f(1)="+e+"$, et il faut développer $"+e+"(x-1)+"+e+"$."))],
  ["$f(1)=f'(1)="+e+"$.","$y="+e+"(x-1)+"+e+"$, soit $y="+e+"x$."],H14,{'z':1})],LIBRE)
def T0(f,m,p,errs,vs,st,d,cond): return d_r(f,'{{eval:%s}}x{{eval:%s;+}}'%(m,p),errs,vs,st,H14,d,cond,q="La tangente à la courbe de $f$ au point d'abscisse $0$ a pour équation $y=?$.")
def L_(m,p): return '{{eval:%s}}x{{eval:%s;+}}'%(m,p)
M(D,'O14b-tangente-affine-fois-exponentielle',T14%2,"Produit, au point d'abscisse 0.",TG,P,2,120,[
 T0('({{a}}x{{b;+}})'+Xk,'a+b*k','b',[(L_('a+b','b'),'k oublié',KO),(L_('a*k','b'),'Produit des dérivées',UV),(L_('b','a+b*k'),'Valeurs échangées',FF)],{'a':'2..5;±','b':'2..9;±','k':'2..5;±'},["$f'(x)={{a}}"+Xk+"+({{a}}x{{b;+}})\\times{{k;()}}"+Xk+"$, et $"+e+"^{0}=1$.","$f'(0)={{a}}{{if:b*k>0|+|-}}{{eval:abs(b*k)}}={{eval:a+b*k}}$ et $f(0)={{b}}$.","$y="+L_('a+b*k','b')+"$."],{'a':2,'b':3,'k':-4},['abs(a+b*k) > 1','abs(a+b) > 1','a*k != a+b*k','a+b*k != b']),
 T0('({{b}}-{{a}}x)'+X1,'b-a','b',[(L_('a+b','b'),"Signe de u'","La dérivée de ${{b}}-{{a}}x$ est $-{{a}}$."),(L_('-a','b'),'Produit des dérivées',UV),(L_('b','b-a'),'Valeurs échangées',FF)],{'a':'2..9','b':'2..9'},["$f'(x)=-{{a}}"+X1+"+({{b}}-{{a}}x)"+X1+"$, et $"+e+"^{0}=1$.","$f'(0)=-{{a}}+{{b}}={{eval:b-a}}$ et $f(0)={{b}}$.","$y="+L_('b-a','b')+"$."],{'a':5,'b':2},['abs(b-a) > 1'])],LIBRE)
