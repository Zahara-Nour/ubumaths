# Groupe 2 « Calculer une intégrale avec une primitive » : O5 à O8. Relancer : python3 g2.py
from lib import *
D='tspe-objectifs-integrales-primitive'
VX=' (valeur exacte)'
def cal(a,b,f,ans,er,vs,F,val,h,dr,cond=(),av=None):
    "F : une primitive ; val : F(b) − F(a) écrit, avant le résultat"
    return V('$'+it(a,b,f)+'=?$'+VX,vs,[B(ans,*er)],[av or "Une primitive de la fonction est $x\\mapsto "+F+"$.","L'intégrale est $\\left["+F+"\\right]_{ "+a+" }^{ "+b+" }$.","Elle vaut $"+val+"$"+("." if val==ans else ", c'est-à-dire $"+ans+"$.")],h,dr,cond)
pa=lambda f:'\\left('+f+'\\right)'
def par(x): return '{{if:%s<0|\\left({{eval:%s}}\\right)|{{eval:%s}}}}'%(x,x,x)
def coef(c): return '{{if:%s==1||{{eval:%s}}}}'%(c,c)
OF="Tu as oublié de retrancher la valeur de la primitive en ${{%s}}$."
OF1="Tu as oublié de retrancher la valeur de la primitive en $%s$ : elle n'est pas nulle."
AD="La valeur de la primitive en ${{eval:-m}}$ se retranche. Garde les parenthèses : c'est un nombre avec son signe."
OD="C'est la valeur en la borne du haut moins la valeur en la borne du bas, dans cet ordre."
H5="Trouve une primitive terme à terme, puis calcule $F(b)-F(a)$. Mets des parenthèses autour du nombre négatif et autour de $F(a)$."
# O5
Fn='(a*n^3/3+b*n^2/2+c*n)'; Fm='(-a*m^3/3+b*m^2/2-c*m)'
Gn='(a*n^4/4+b*n^3/3+c*n)'; Gm='(a*m^4/4-b*m^3/3-c*m)'
def ev(x,f=''): return '{{eval:%s%s}}'%(x,f)
def pol(f,F,P,Q,vs,dr,cond=()):
    return cal('{{eval:-m}}','{{n}}',pa(f),ev(P+'-'+Q),[(ev(P+'+'+Q),'F(a) ajouté',AD),(ev(P),'F(a) oublié',OF1%'{{eval:-m}}'),(ev(Q+'-'+P),'Ordre',OD)],vs,F,ev(P)+'-'+par(Q),H5,dr,list(cond)+[P+' != '+Q,Q+' != 0',P+' != 0',Q+' != 2*'+P])
M(D,'O5a-polynome',"Calculer l'intégrale d'un polynôme : cas 1","Polynôme de degré 2 ou 3, borne du bas négative.",NPR,'TSPE-487',2,90,[
 pol('{{a}}x^2{{b;+}}x{{c;+}}',coef('a/3')+'x^3{{eval:b/2;+}}x^2{{c;+}}x',Fn,Fm,{'a':'3|6','b':'4|6|8|-4|-6|-8','c':'2..5;±','m':'1|2','n':'1..3'},{'a':3,'b':-4,'c':5,'m':1,'n':2}),
 pol('{{a}}x^3{{b;+}}x^2{{c;+}}','{{eval:a/4}}x^4{{eval:b/3;+}}x^3{{c;+}}x',Gn,Gm,{'a':'8|12','b':'6|9|-6|-9','c':'2..5;±','m':'1|2','n':'1|2'},{'a':8,'b':6,'c':-3,'m':1,'n':2})])
# O6
T6="Calculer une intégrale avec 1/x, 1/xⁿ ou 1/√x : cas %d"
H6="Une primitive de $\\dfrac{1}{x}$ est $\\ln x$. N'oublie pas la valeur en $1$ : combien vaut $\\ln 1$ ?"
L10="$\\ln 1=0$, et non $1$."
OX="$x\\mapsto\\dfrac{1}{x}$ a pour primitive $\\ln$. Tu as pris les valeurs de la fonction elle-même."
LN=co('a')+'\\ln({{n}})'
M(D,'O6a-un-sur-x',T6%1,"Somme avec un terme en 1/x.",NPR,'TSPE-487',2,90,[
 cal('1','{{n}}',pa(fr('{{a}}','x')+'{{b;+}}'),LN+ev('b*(n-1)',';+'),[(LN+ev('b*(n-1)-a',';+'),'ln 1 = 1',L10),(LN+ev('b*n',';+'),'F(1) oublié',OF1%'1'),(ev('a/n-a'),'Fonction au lieu de sa primitive',OX)],{'a':'2..5','b':'2..6;±','n':'3..7'},co('a')+'\\ln x{{b;+}}x',pa(LN+ev('b*n',';+'))+'-'+par('b'),H6,{'a':3,'b':-2,'n':5},['b*(n-1) != a']),
 cal('1','{{n}}',pa('{{eval:2*b}}x'+si('a','+','-')+fr('{{eval:abs(a)}}','x')),ev('b*(n^2-1)')+si('a','+','-')+'{{eval:abs(a)}}\\ln({{n}})',[(ev('b*(n^2-1)-a')+si('a','+','-')+'{{eval:abs(a)}}\\ln({{n}})','ln 1 = 1',L10),(ev('b*n^2')+si('a','+','-')+'{{eval:abs(a)}}\\ln({{n}})','F(1) oublié',OF1%'1'),(ev('b*(n^2-1)+a/n-a'),'Fonction au lieu de sa primitive',OX)],{'a':'2..6;±','b':'2..4','n':'2|3|5'},'{{b}}x^2'+si('a','+','-')+'{{eval:abs(a)}}\\ln x',pa(ev('b*n^2')+si('a','+','-')+'{{eval:abs(a)}}\\ln({{n}})')+'-{{b}}',H6,{'a':-4,'b':3,'n':2},['b*(n^2-1) != a']),
 cal('1',e,pa(fr('{{a}}','x')+'{{b;+}}'),'{{b}}'+e+ev('a-b',';+'),[('{{b}}'+pa(e+'-1'),'ln 1 = 1',L10),('{{a}}{{b;+}}'+e,'F(1) oublié',OF1%'1'),(fr('{{a}}',e)+'-{{a}}','Fonction au lieu de sa primitive',OX)],{'a':'2..9','b':'2..5;±'},'{{a}}\\ln x{{b;+}}x',pa('{{a}}{{b;+}}'+e)+'-'+par('b'),H6+" Et $\\ln "+e+"$ ?",{'a':4,'b':2},['a != b']),
 cal('1','{{n}}',fr('x^2{{a;+}}','x'),ev('(n^2-1)/2')+si('a','+','-')+'{{eval:abs(a)}}\\ln({{n}})',[(ev('(n^2-1)/2-a')+si('a','+','-')+'{{eval:abs(a)}}\\ln({{n}})','ln 1 = 1',L10),(ev('n^2/2')+si('a','+','-')+'{{eval:abs(a)}}\\ln({{n}})','F(1) oublié',OF1%'1'),('\\left('+ev('(n^3-1)/3+a*(n-1)')+'\\right)\\ln({{n}})','Quotient des primitives',"Une primitive d'un quotient n'est pas le quotient des primitives. Sépare d'abord la fraction en deux.")],{'a':'2..6;±','n':'2|3|5'},'\\dfrac{x^2}{2}'+si('a','+','-')+'{{eval:abs(a)}}\\ln x',pa(ev('n^2/2')+si('a','+','-')+'{{eval:abs(a)}}\\ln({{n}})')+'-\\dfrac{1}{2}',"Sépare la fraction : $\\dfrac{x^2}{x}$ se simplifie. Prends ensuite une primitive de chaque terme.",{'a':3,'n':2},['(n^2-1)/2 != a'],"$\\dfrac{x^2{{a;+}}}{x}=x"+si('a','+','-')+"\\dfrac{ {{eval:abs(a)}} }{x}$.")])
H6b="Écris $\\dfrac{1}{x^n}$ sous la forme $x^{-n}$, ou rappelle-toi que $\\dfrac{1}{x}$ a pour dérivée $-\\dfrac{1}{x^2}$. Attention au signe."
SI="Vérifie le signe : la dérivée de $\\dfrac{1}{x}$ est $-\\dfrac{1}{x^2}$."
SI3="Vérifie le signe : la dérivée de $\\dfrac{1}{x^2}$ est $-\\dfrac{2}{x^3}$."
LNX="$\\ln$ ne sert que pour $\\dfrac{1}{x}$. Ici, le dénominateur est une puissance de $x$."
M(D,'O6b-un-sur-x-puissance-n',T6%2,"Somme avec un terme en 1/x² ou 1/x³.",NPR,'TSPE-487',2,90,[
 cal('1','{{n}}',pa(fr('{{a}}','x^2')+'{{b;+}}'),ev('a-a/n+b*(n-1)'),[(ev('a/n-a+b*(n-1)'),'Signe',SI),('{{a}}\\ln\\left('+ev('n^2')+'\\right)'+ev('b*(n-1)',';+'),'Logarithme',LNX),(ev('b*n-a/n'),'F(1) oublié',OF1%'1')],{'a':'2..9','b':'2..5;±','n':'2..5'},'-'+fr('{{a}}','x')+'{{b;+}}x',ev('b*n-a/n')+'-'+par('b-a'),H6b,{'a':6,'b':2,'n':3},['a != b','a-a/n+b*(n-1) != 0']),
 cal('1','{{n}}',pa('{{b}}x+'+fr('{{a}}','x^3')),ev('b*(n^2-1)/2+a/2-a/(2*n^2)'),[(ev('b*(n^2-1)/2-a/2+a/(2*n^2)'),'Signe',SI3),(ev('b*(n^2-1)/2')+'+{{a}}\\ln\\left('+ev('n^3')+'\\right)','Logarithme',LNX),(ev('b*n^2/2-a/(2*n^2)'),'F(1) oublié',OF1%'1')],{'a':'2|4|6|8','b':'2|4|6','n':'2|3'},'{{eval:b/2}}x^2-'.replace('{{eval:b/2}}',coef('b/2'))+fr('{{eval:a/2}}','x^2'),ev('b*n^2/2-a/(2*n^2)')+'-'+par('b/2-a/2'),H6b,{'a':4,'b':6,'n':2},['a != b'])])
H6c="La dérivée de $\\sqrt x$ est $\\dfrac{1}{2\\sqrt x}$ : quelle fonction a pour dérivée $\\dfrac{1}{\\sqrt x}$ ?"
R2="La dérivée de $\\sqrt x$ est $\\dfrac{1}{2\\sqrt x}$ : une primitive de $\\dfrac{1}{\\sqrt x}$ est donc $2\\sqrt x$."
P2='{{eval:p^2}}'; Q2='{{eval:q^2}}'
M(D,'O6c-un-sur-racine-de-x',T6%3,"Somme avec un terme en 1/√x.",NPR,'TSPE-487',2,90,[
 cal(P2,Q2,pa(fr('{{a}}','\\sqrt x')+'{{b;+}}'),ev('2*a*(q-p)+b*(q^2-p^2)'),[(ev('a*(q-p)+b*(q^2-p^2)'),'Facteur 2 oublié',R2),(ev('a*(q-p)/2+b*(q^2-p^2)'),'Divisé par 2',R2),(ev('2*a*q+b*q^2'),'F(a) oublié',OF1%P2)],{'a':'2..7','b':'1..5;±','p':'1..3','q':'2..5'},'{{eval:2*a}}\\sqrt x'+si('b','+','-')+'{{if:abs(b)==1||{{eval:abs(b)}}}}x',ev('2*a*q+b*q^2')+'-'+par('2*a*p+b*p^2'),H6c,{'a':3,'b':2,'p':1,'q':3},['p < q','2*a*(q-p)+b*(q^2-p^2) != 0','2*a+b*p != 0']),
 cal('1',Q2,pa('{{eval:2*b}}x-'+fr('{{a}}','\\sqrt x')),ev('b*(q^4-1)-2*a*(q-1)'),[(ev('b*(q^4-1)-a*(q-1)'),'Facteur 2 oublié',R2),(ev('b*(q^4-1)-a*(q-1)/2'),'Divisé par 2',R2),(ev('b*q^4-2*a*q'),'F(1) oublié',OF1%'1')],{'a':'2..7','b':'1..3','q':'2|3'},coef('b')+'x^2-{{eval:2*a}}\\sqrt x',ev('b*q^4-2*a*q')+'-'+par('b-2*a'),H6c,{'a':3,'b':1,'q':2},['b != 2*a'])])
# O7
T7="Calculer une intégrale avec eˣ, sin x ou cos x : cas %d"
E0_="$"+e+"^0=1$, et non $0$ : la valeur de la primitive en $0$ se retranche."
H7="La fonction exponentielle est sa propre primitive. Calcule bien la valeur en $0$ : combien vaut $"+e+"^0$ ?"
DV="Tu as pris les valeurs de la fonction, pas celles d'une primitive."
en=pe('n')
M(D,'O7a-exponentielle',T7%1,"Somme avec un terme en eˣ, borne du bas 0.",NPR,'TSPE-487',2,90,[
 cal('0','{{n}}',pa('{{a}}'+ex('x')+'{{eval:2*b;+}}x{{c;+}}'),'{{a}}'+en+ev('b*n^2+c*n-a',';+'),[('{{a}}'+en+ev('b*n^2+c*n',';+'),'e⁰ = 0',E0_),('{{a}}'+en+ev('2*b*n-a',';+'),'Fonction au lieu de sa primitive',DV),('{{a}}'+en+ev('b*n^2+c*n+a',';+'),'F(0) ajouté',"La valeur de la primitive en $0$ se retranche, elle ne s'ajoute pas.")],{'a':'2..6','b':'1..4;±','c':'1..5;±','n':'1..3'},'{{a}}'+ex('x')+si('b','+','-')+'{{if:abs(b)==1||{{eval:abs(b)}}}}x^2'+si('c','+','-')+'{{if:abs(c)==1||{{eval:abs(c)}}}}x',pa('{{a}}'+en+ev('b*n^2+c*n',';+'))+'-{{a}}',H7,{'a':3,'b':2,'c':-1,'n':2},['b*n^2+c*n != a','b*n^2+c*n != 0','b*n^2+c*n != -a','2*b*n != a','b*n+c != 2*b']),
 cal('0','{{n}}',pa('{{a}}'+ex('-x')+'{{c;+}}'),ev('a+c*n')+'-{{a}}'+ex('-{{n}}'),[(ev('c*n')+'-{{a}}'+ex('-{{n}}'),'e⁰ = 0',E0_),(ev('c*n-a')+'+{{a}}'+ex('-{{n}}'),'Signe',"La dérivée de $"+ex('-x')+"$ est $-"+ex('-x')+"$ : une primitive de $"+ex('-x')+"$ est $-"+ex('-x')+"$."),('{{a}}'+ex('-{{n}}')+'-{{a}}','Fonction au lieu de sa primitive',DV)],{'a':'2..6','c':'2..5;±','n':'2..4'},'-{{a}}'+ex('-x')+'{{c;+}}x',pa('-{{a}}'+ex('-{{n}}')+ev('c*n',';+'))+'-'+pa('-{{a}}'),"Quelle est la dérivée de $"+ex('-x')+"$ ? Déduis-en une primitive, avec le bon signe. Pense à la valeur en $0$.",{'a':2,'c':3,'n':2},['a+c*n != 0','c*n != a'])])
H7b="$\\sin$ a pour dérivée $\\cos$, et $\\cos$ a pour dérivée $-\\sin$ : attention au signe de la primitive de $\\sin$. Et combien vaut $\\cos 0$ ?"
SC="La dérivée de $\\cos$ est $-\\sin$ : une primitive de $\\sin$ est $-\\cos$."
C0="$\\cos 0=1$ : la valeur de la primitive en $0$ n'est pas nulle."
def cs(b,vb,ans,er,dr,cond=(),val=None,a='{{a}}'):
    return cal('0',b,pa('{{a}}\\cos x{{b;+}}\\sin x'),ans,er,{'a':'2..9','b':'2..9;±'},'{{a}}\\sin x{{eval:-b;+}}\\cos x',val,H7b,dr,cond)
M(D,'O7b-sinus-et-cosinus',T7%2,"Somme avec sin x et cos x, borne du bas 0.",NPR,'TSPE-487',2,90,[
 cs('\\frac{\\pi}{2}','',ev('a+b'),[(ev('a-b'),'Signe de la primitive de sin',SC),('{{a}}','cos 0 = 0',C0),(ev('b-a'),'Fonction au lieu de sa primitive',DV)],{'a':3,'b':5},['a != b','a != -b','b != 2*a'],'{{a}}-'+par('-b')),
 cs('\\pi','',ev('2*b'),[(ev('-2*b'),'Signe de la primitive de sin',SC),('{{b}}','cos 0 = 0',C0),(ev('-2*a'),'Fonction au lieu de sa primitive',DV)],{'a':3,'b':4},['a != b','a != -b','2*a != -b'],'{{b}}-'+par('-b')),
 cs('\\frac{\\pi}{3}','',fr('{{a}}\\sqrt3{{b;+}}','2'),[(fr('{{a}}\\sqrt3{{eval:-b;+}}','2'),'cos 0 ou signe',"Vérifie deux choses : une primitive de $\\sin$ est $-\\cos$, et $\\cos 0=1$."),(fr('{{b}}\\sqrt3{{eval:-a;+}}','2'),'Fonction au lieu de sa primitive',DV)],{'a':3,'b':5},['a != b','a != -b','mod(a*b,2) == 1'],pa('\\dfrac{ {{a}}\\sqrt3 }{2}{{eval:-b/2;+}}')+'-'+par('-b'))])
# O8
T8="Calculer l'intégrale d'une fonction composée : cas %d"
FO="Dérive ta primitive : le facteur devant l'exponentielle n'est pas le bon."
def H8(u,k): return "Pose $u(x)=%s$. Quel est $u'(x)$ ? Ajuste ensuite le facteur devant la primitive."%u
EA='{{if:mod(a,2)==0|%s|\\dfrac{ {{a}} }{2}}}'%coef('a/2')
M(D,'O8a-u-prime-exp-u',T8%1,"Forme u′eᵘ, facteur à ajuster.",NPR,'TSPE-487',2,105,[
 cal('0','1',co('a')+'x'+ex('x^2'),EA+pa(e+'-1'),[('{{a}}'+pa(e+'-1'),'Facteur 1/2 oublié',FO),(ev('2*a')+pa(e+'-1'),'Multiplié par 2',FO),(EA+e,'e⁰ = 0',E0_)],{'a':'3..9'},EA+ex('x^2'),EA+e+'-'+ev('a/2'),H8('x^2',''),{'a':3}),
 cal('0','1',ex('{{k}}x{{b;+}}'),fr('1','{{k}}')+pa(ex(ev('k+b'))+'-'+ex('{{b}}')),[(ex(ev('k+b'))+'-'+ex('{{b}}'),'Facteur 1/k oublié',FO),('{{k}}'+pa(ex(ev('k+b'))+'-'+ex('{{b}}')),'Multiplié par k',FO),(fr('1','{{k}}')+ex(ev('k+b')),'F(0) oublié',OF1%'0')],{'k':'2..4','b':'2..4;±'},fr('1','{{k}}')+ex('{{k}}x{{b;+}}'),fr('1','{{k}}')+ex(ev('k+b'))+'-'+fr('1','{{k}}')+ex('{{b}}'),H8('{{k}}x{{b;+}}',''),{'k':3,'b':2},['k+b != 0','k+b != 1']),
 cal('0','1',co('a')+'x'+ex('-x^2'),EA+pa('1-'+ex('-1')),[(EA+pa(ex('-1')+'-1'),'Signe',"La dérivée de $-x^2$ est $-2x$ : le facteur devant l'exponentielle est négatif."),('{{a}}'+pa('1-'+ex('-1')),'Facteur 1/2 oublié',FO),('-'+EA+ex('-1'),'e⁰ = 0',E0_)],{'a':'3..9'},'-'+EA+ex('-x^2'),'-'+EA+ex('-1')+'+'+ev('a/2'),H8('-x^2',''),{'a':4})])
FL="Dérive ta primitive : le facteur devant le logarithme n'est pas le bon."
LQ=lambda p,q:'\\ln\\left('+p+'\\right)'
Lh=LQ(ev('n^2+m'),''); Lb=LQ('{{m}}','')
M(D,'O8b-u-prime-sur-u',T8%2,"Forme u′/u, facteur à ajuster.",NPR,'TSPE-487',2,105,[
 cal('0','{{n}}',fr(co('a')+'x','x^2+{{m}}'),EA+LQ('{{eval:(n^2+m)/m}}',''),[('{{a}}'+LQ('{{eval:(n^2+m)/m}}',''),'Facteur 1/2 oublié',FL),(EA+Lh,'F(0) oublié',OF1%'0'),('-'+EA+LQ('{{eval:(n^2+m)/m}}',''),'Ordre',OD)],{'a':'3..7','m':'2..5','n':'1..3'},EA+'\\ln\\left(x^2+{{m}}\\right)',EA+Lh+'-'+EA+Lb,H8('x^2+{{m}}',''),{'a':3,'m':2,'n':1}),
 cal('0','1',fr(co('a')+ex('x'),ex('x')+'+{{m}}'),co('a')+LQ(fr(e+'+{{m}}',ev('m+1')),''),[(co('a')+LQ(fr(e+'+{{m}}','{{m}}'),''),'e⁰ = 0',"$"+e+"^0=1$ : en $0$, le dénominateur vaut ${{eval:m+1}}$."),(co('a')+LQ(e+'+{{m}}',''),'F(0) oublié',OF1%'0'),(fr(co('a')+e,e+'+{{m}}')+'-'+ev('a/(m+1)'),'Fonction au lieu de sa primitive',DV)],{'a':'1..5','m':'2..9'},co('a')+'\\ln\\left('+ex('x')+'+{{m}}\\right)',co('a')+LQ(e+'+{{m}}','')+'-'+co('a')+LQ(ev('m+1'),''),H8(ex('x')+'+{{m}}',''),{'a':2,'m':3})])
FP="Dérive ta primitive : le facteur devant la parenthèse n'est pas le bon."
u1='(m+1)'
M(D,'O8c-puissances-de-u',T8%3,"Forme u′uⁿ, u′/u² ou u′/√u, facteur à ajuster.",NPR,'TSPE-487',3,120,[
 cal('0','1',co('a')+'x\\left(x^2+{{m}}\\right)^{ {{n}} }',ev('a*((m+1)^(n+1)-m^(n+1))/(2*(n+1))'),[(ev('a*((m+1)^(n+1)-m^(n+1))/(n+1)'),'Facteur 1/2 oublié',FP),(ev('a*((m+1)^(n+1)-m^(n+1))/2'),'Division par n + 1 oubliée',FP),(ev('a*(m+1)^(n+1)/(2*(n+1))'),'F(0) oublié',OF1%'0')],{'a':'3..8','m':'1|2','n':'2|3'},ev('a/(2*(n+1))')+'\\left(x^2+{{m}}\\right)^{ {{eval:n+1}} }',ev('a*(m+1)^(n+1)/(2*(n+1))')+'-'+ev('a*m^(n+1)/(2*(n+1))'),H8('x^2+{{m}}',''),{'a':3,'m':1,'n':3},['a != 2*(n+1)']),
 cal('0','1',fr('{{a}}x','\\left(x^2+{{m}}\\right)^2'),ev('a/(2*m)-a/(2*(m+1))'),[(ev('a/(2*(m+1))-a/(2*m)'),'Signe',"La dérivée de $\\dfrac{1}{u}$ est $-\\dfrac{u'}{u^2}$ : vérifie le signe de ta primitive."),(ev('a/m-a/(m+1)'),'Facteur 1/2 oublié',"Dérive ta primitive : le facteur n'est pas le bon."),(ev('-a/(2*(m+1))'),'F(0) oublié',OF1%'0')],{'a':'3..9','m':'1..4'},'-'+fr('{{a}}','2\\left(x^2+{{m}}\\right)'),ev('-a/(2*(m+1))')+'-'+pa(ev('-a/(2*m)')),H8('x^2+{{m}}',''),{'a':6,'m':2}),
 cal('0','{{n}}',fr('{{a}}x','\\sqrt{x^2+{{m}}}'),ev('a*r'),[(ev('2*a*r'),'Multiplié par 2',"La dérivée de $\\sqrt u$ est $\\dfrac{u'}{2\\sqrt u}$ : dérive ta primitive pour vérifier le facteur."),(ev('a*r/2'),'Facteur 1/2 en trop',"La dérivée de $\\sqrt u$ est $\\dfrac{u'}{2\\sqrt u}$ : dérive ta primitive pour vérifier le facteur."),(ev('5*a'),'F(0) oublié',OF1%'0')],{'a':'2..9','n':'3|4','m':'eval:25-n^2','r':'eval:n-2'},'{{a}}\\sqrt{x^2+{{m}}}','{{a}}\\times5-{{a}}\\times{{eval:5-r}}',H8('x^2+{{m}}',''),{'a':3,'n':4})])
