# Groupe 2 « Trouver une primitive d'une fonction composée » : O8 à O12
from lib import *
D='tspe-objectifs-equa-diff-composees'
Fx="$F(x)=%s$ convient, comme toute fonction $F+k$ avec $k$ constante."
sn='\\left(\\sin x\\right)'; lx='\\left(\\ln x\\right)'; x2='x^2{{m;+}}'
# O8 : choisir la forme ; mêmes six choix partout, dans le même ordre
FO=["$u'u^n$, avec $n\\geqslant1$","$\\dfrac{u'}{u}$","$\\dfrac{u'}{u^2}$","$\\dfrac{u'}{\\sqrt{u}}$","$u'"+e+"^{u}$","$u'\\cos u$"]
W=["Dans $u'u^n$ avec $n\\geqslant1$, c'est une puissance de $u$ qui multiplie $u'$.","Dans $\\dfrac{u'}{u}$, le dénominateur est $u$ seul, sans carré ni racine carrée.","Dans $\\dfrac{u'}{u^2}$, le dénominateur est le carré de $u$.","Dans $\\dfrac{u'}{\\sqrt{u}}$, le dénominateur est la racine carrée de $u$.","Dans $u'"+e+"^{u}$, la fonction $u$ est l'exposant de l'exponentielle.","Dans $u'\\cos u$, on prend le cosinus de $u$."]
T8="Choisir la forme à reconnaître pour trouver une primitive : cas %d"
H8="Cherche d'abord $u$, puis regarde si sa dérivée $u'$ est en facteur, à un nombre près."
def forme(f,i,u,du,rac,vs,dr,dt=SR):
    return V("On cherche une primitive "+dt+" de la fonction $f$ définie par $f(x)="+f+"$.\n\nÀ un facteur constant près, quelle forme reconnaît-on ?\n\n"+choix(FO,fixe=True),vs,
     [B(str(i),*[(str(j),'Forme %d'%(j+1),W[j]) for j in range(6) if j!=i])],["On pose $u(x)="+u+"$, donc $u'(x)="+du+"$.","$f(x)="+rac+"$ : on reconnaît la forme "+FO[i].split(',')[0].rstrip('$')+"$."],H8,dr)
M(D,'O8a-quelle-forme-quotient',T8%1,"f est un quotient.",NC,'TSPE-468',2,60,[
 forme(fr('x',x2),1,x2,'2x','\\dfrac{1}{2}\\times\\dfrac{2x}{'+x2+'}',{'m':'1..9'},{'m':3}),
 forme(fr('x','('+x2+')^2'),2,x2,'2x','\\dfrac{1}{2}\\times\\dfrac{2x}{('+x2+')^2}',{'m':'1..9'},{'m':1}),
 forme(fr('x','\\sqrt{'+x2+'}'),3,x2,'2x','\\dfrac{1}{2}\\times\\dfrac{2x}{\\sqrt{'+x2+'}}',{'m':'1..9'},{'m':5}),
 forme(fr(ex('x'),ex('x')+'+{{m}}'),1,ex('x')+'+{{m}}',ex('x'),fr(ex('x'),ex('x')+'+{{m}}'),{'m':'1..9'},{'m':2}),
 forme(fr(lx+'^{ {{n}} }','x'),0,'\\ln x','\\dfrac{1}{x}','\\dfrac{1}{x}\\times'+lx+'^{ {{n}} }',{'n':'2..5'},{'n':3},R0)])
M(D,'O8b-quelle-forme-produit',T8%2,"f est un produit.",NC,'TSPE-468',2,60,[
 forme('x('+x2+')^{ {{n}} }',0,x2,'2x','\\dfrac{1}{2}\\times2x('+x2+')^{ {{n}} }',{'m':'1..9','n':'2..5'},{'m':1,'n':3}),
 forme('x'+ex(x2),4,x2,'2x','\\dfrac{1}{2}\\times2x'+ex(x2),{'m':'1..9;±'},{'m':1}),
 forme('x\\cos('+x2+')',5,x2,'2x','\\dfrac{1}{2}\\times2x\\cos('+x2+')',{'m':'1..9;±'},{'m':2}),
 forme('\\cos x\\times'+sn+'^{ {{n}} }',0,'\\sin x','\\cos x','\\cos x\\times'+sn+'^{ {{n}} }',{'n':'2..5'},{'n':2}),
 forme(ex('\\sin x')+'\\cos x',4,'\\sin x','\\cos x','\\cos x\\times'+ex('\\sin x'),{'z':'1'},{'z':1}),
 forme(ex('x')+'\\cos\\left('+ex('x')+'\\right)',5,ex('x'),ex('x'),ex('x')+'\\cos\\left('+ex('x')+'\\right)',{'z':'1'},{'z':1})])
def c(f,a,u,du,reg,vs,dr,faux,h,pos=False,dt=None,dom=None):
    return prim(f,a,vs,["Avec $u(x)="+u+"$, $u'(x)="+du+"$. "+reg,Fx%a],h,dr,faux,(),pos)
# O9 : u'u^n et u'/u²
T9="Trouver une primitive de la forme u′uⁿ ou u′/u² : cas %d"
R9="Une primitive de $u'u^{ {{n}} }$ est $\\dfrac{u^{ {{eval:n+1}} }}{ {{eval:n+1}} }$ : on ajuste le facteur constant."
H9="Reconnais $u'u^n$ : une primitive est $\\dfrac{u^{n+1}}{n+1}$. Ajuste ensuite le facteur constant."
M(D,'O9a-u-prime-u-puissance-n',T9%1,"Forme u′uⁿ, facteur à ajuster.",NC,'TSPE-468',2,90,[
 c('x('+x2+')^{ {{n}} }','\\dfrac{('+x2+')^{ {{eval:n+1}} }}{ {{eval:2*(n+1)}} }',x2,'2x',R9,{'m':'1..9;±','n':'2..5'},{'m':1,'n':3},[('u′ oublié','\\frac{(x^2+1)^4}{4}'),('dérivée','(x^2+1)^3+6x^2(x^2+1)^2'),('mauvais sens','\\frac{(x^2+1)^4}{2}')],H9),
 c('({{a}}x{{b;+}})^{ {{n}} }','\\dfrac{({{a}}x{{b;+}})^{ {{eval:n+1}} }}{ {{eval:a*(n+1)}} }','{{a}}x{{b;+}}','{{a}}',R9,{'a':'2..5','b':'1..9;±','n':'3..5'},{'a':2,'b':-1,'n':4},[('u′ oublié','\\frac{(2x-1)^5}{5}'),('dérivée','8(2x-1)^3')],H9),
 c('\\cos x\\times'+sn+'^{ {{n}} }','\\dfrac{'+sn+'^{ {{eval:n+1}} }}{ {{eval:n+1}} }','\\sin x','\\cos x',R9,{'n':'2..5'},{'n':2},[('produit des primitives','-\\sin x\\times\\frac{(\\cos x)^3}{3}'),('sans diviser',sn+'^3')],H9),
 c(fr(lx+'^{ {{n}} }','x'),'\\dfrac{'+lx+'^{ {{eval:n+1}} }}{ {{eval:n+1}} }','\\ln x','\\dfrac{1}{x}',R9,{'n':'2..5'},{'n':2},[('sans diviser',lx+'^3'),('exposant diminué',lx+'\\times2')],H9,True)],{'constraints':{'brackets':'off'}})
R9b="Une primitive de $\\dfrac{u'}{u^2}$ est $-\\dfrac{1}{u}$ : on ajuste le facteur constant."
H9b="Reconnais $\\dfrac{u'}{u^2}$ : une primitive est $-\\dfrac{1}{u}$. Ajuste ensuite le facteur constant."
M(D,'O9b-u-prime-sur-u-carre',T9%2,"Forme u′/u².",NC,'TSPE-468',2,90,[
 c('\\dfrac{ {{eval:k*a}} }{({{a}}x{{b;+}})^2}','-\\dfrac{ {{k}} }{ {{a}}x{{b;+}} }','{{a}}x{{b;+}}','{{a}}',R9b,{'a':'2..5','b':'1..9','k':'2..4'},{'a':2,'b':1,'k':3},[('signe','\\frac{3}{2x+1}'),('u′ oublié','-\\frac{6}{2x+1}'),('logarithme','6\\ln((2x+1)^2)')],H9b,True),
 c('\\dfrac{1}{({{a}}x{{b;+}})^2}','-\\dfrac{1}{ {{a}}({{a}}x{{b;+}}) }','{{a}}x{{b;+}}','{{a}}',R9b,{'a':'2..5','b':'1..9'},{'a':3,'b':2},[('signe','\\frac{1}{3(3x+2)}'),('u′ oublié','-\\frac{1}{3x+2}')],H9b,True),
 c(fr('x','(x^2+{{m}})^2'),'-\\dfrac{1}{2(x^2+{{m}})}','x^2+{{m}}','2x',R9b,{'m':'1..9'},{'m':1},[('signe','\\frac{1}{2(x^2+1)}'),('u′ oublié','-\\frac{1}{x^2+1}')],H9b),
 c(fr(ex('x'),'('+ex('x')+'+{{m}})^2'),'-\\dfrac{1}{'+ex('x')+'+{{m}}}',ex('x')+'+{{m}}',ex('x'),R9b,{'m':'1..9'},{'m':2},[('signe','\\frac{1}{'+ex('x')+'+2}'),('logarithme','\\ln('+ex('x')+'+2)')],H9b)])
# O10 : u'/u et u'/√u
T10="Trouver une primitive de la forme u′/u ou u′/√u : cas %d"
R10="Une primitive de $\\dfrac{u'}{u}$, avec $u>0$, est $\\ln u$ : on ajuste le facteur constant."
H10="Reconnais $\\dfrac{u'}{u}$ : si $u>0$, une primitive est $\\ln u$. Ajuste ensuite le facteur constant."
M(D,'O10a-u-prime-sur-u',T10%1,"Forme u′/u, facteur à ajuster.",NC,'TSPE-468',2,90,[
 c(fr('x','x^2+{{m}}'),'\\dfrac{1}{2}\\ln(x^2+{{m}})','x^2+{{m}}','2x',R10,{'m':'1..9'},{'m':3},[('u′ oublié','\\ln(x^2+3)'),('mauvais sens','2\\ln(x^2+3)'),('quotient des primitives','\\frac{x^2}{2}\\ln(x^2+3)')],H10),
 c(fr('{{k}}'+ex('x'),ex('x')+'+{{m}}'),'{{k}}\\ln\\left('+ex('x')+'+{{m}}\\right)',ex('x')+'+{{m}}',ex('x'),R10,{'m':'1..9','k':'2..5'},{'m':2,'k':3},[('facteur oublié','\\ln('+ex('x')+'+2)'),('un sur u','-\\frac{3}{'+ex('x')+'+2}')],H10),
 c('\\dfrac{1}{ {{a}}x{{b;+}} }','\\dfrac{1}{ {{a}} }\\ln({{a}}x{{b;+}})','{{a}}x{{b;+}}','{{a}}',R10,{'a':'2..6','b':'1..9'},{'a':2,'b':5},[('u′ oublié','\\ln(2x+5)'),('mauvais sens','2\\ln(2x+5)')],H10,True),
 c(fr('2x+{{p}}','x^2+{{p}}x+{{q}}'),'\\ln(x^2+{{p}}x+{{q}})','x^2+{{p}}x+{{q}}','2x+{{p}}',"Une primitive de $\\dfrac{u'}{u}$, avec $u>0$, est $\\ln u$.",{'p':'2..9','q':'1..9'},{'p':3,'q':1},[('un sur u','-\\frac{1}{x^2+3x+1}'),('quotient des primitives','\\frac{x^2+3x}{\\frac{x^3}{3}+x}')],H10,True)])
R10b="Une primitive de $\\dfrac{u'}{\\sqrt{u}}$ est $2\\sqrt{u}$ : on ajuste le facteur constant."
H10b="Reconnais $\\dfrac{u'}{\\sqrt{u}}$ : une primitive est $2\\sqrt{u}$. Ajuste ensuite le facteur constant."
M(D,'O10b-u-prime-sur-racine-de-u',T10%2,"Forme u′/√u.",NC,'TSPE-468',2,90,[
 c(fr('{{k}}x','\\sqrt{x^2+{{m}}}'),'{{k}}\\sqrt{x^2+{{m}}}','x^2+{{m}}','2x',R10b,{'m':'1..9','k':'2..6'},{'m':1,'k':3},[('double','6\\sqrt{x^2+1}'),('moitié','\\frac{3}{2}\\sqrt{x^2+1}'),('logarithme','3\\ln(\\sqrt{x^2+1})')],H10b),
 c('\\dfrac{1}{\\sqrt{ {{eval:2*a}}x{{b;+}} }}','\\dfrac{1}{ {{a}} }\\sqrt{ {{eval:2*a}}x{{b;+}} }','{{eval:2*a}}x{{b;+}}','{{eval:2*a}}',R10b,{'a':'2..5','b':'1..9'},{'a':2,'b':1},[('u′ oublié','2\\sqrt{4x+1}'),('2 oublié','\\frac{1}{4}\\sqrt{4x+1}')],H10b,True),
 c(fr(ex('x'),'\\sqrt{'+ex('x')+'+{{m}}}'),'2\\sqrt{'+ex('x')+'+{{m}}}',ex('x')+'+{{m}}',ex('x'),"Une primitive de $\\dfrac{u'}{\\sqrt{u}}$ est $2\\sqrt{u}$.",{'m':'1..9'},{'m':3},[('2 oublié','\\sqrt{'+ex('x')+'+3}'),('logarithme','\\ln(\\sqrt{'+ex('x')+'+3})')],H10b)])
# O11 : u'e^u
T11="Trouver une primitive de la forme u′eᵘ : cas %d"
R11="Une primitive de $u'"+e+"^{u}$ est $"+e+"^{u}$ : on ajuste le facteur constant."
H11="Reconnais $u'"+e+"^{u}$ : une primitive est $"+e+"^{u}$. Ajuste ensuite le facteur constant."
M(D,'O11a-exponentielle-d-une-fonction-affine',T11%1,"Exponentielle d'une fonction affine.",NC,'TSPE-468',1,60,[
 c(ex('{{a}}x{{b;+}}'),'\\dfrac{1}{ {{a}} }'+ex('{{a}}x{{b;+}}'),'{{a}}x{{b;+}}','{{a}}',R11,{'a':'2..6','b':'1..9;±'},{'a':3,'b':-1},[('u′ oublié',ex('3x-1')),('dérivée','3'+ex('3x-1')),('exposant augmenté','\\frac{'+ex('3x')+'}{3x}')],H11),
 c('{{eval:k*a}}'+ex('-{{a}}x'),'-{{k}}'+ex('-{{a}}x'),'-{{a}}x','-{{a}}',R11,{'a':'2..5','k':'2..5'},{'a':2,'k':3},[('signe','3'+ex('-2x')),('u′ oublié','6'+ex('-2x'))],H11),
 c(ex('x/{{k}}'),'{{k}}'+ex('x/{{k}}'),'\\dfrac{x}{ {{k}} }','\\dfrac{1}{ {{k}} }',R11,{'k':'2..6'},{'k':2},[('mauvais sens','\\frac{1}{2}'+ex('x/2')),('u′ oublié',ex('x/2'))],H11)])
M(D,'O11b-exponentielle-d-une-autre-fonction',T11%2,"Exponentielle d'une fonction non affine.",NC,'TSPE-468',2,90,[
 c('x'+ex('-x^2'),'-\\dfrac{1}{2}'+ex('-x^2'),'-x^2','-2x',R11,{'z':'1'},{'z':1},[('signe','\\frac{1}{2}'+ex('-x^2')),('u′ oublié',ex('-x^2')),('produit des primitives','\\frac{x^2}{2}'+ex('-x^2'))],H11),
 c('{{eval:2*k}}x'+ex('x^2{{m;+}}'),'{{k}}'+ex('x^2{{m;+}}'),'x^2{{m;+}}','2x',R11,{'k':'2..5','m':'1..9;±'},{'k':3,'m':1},[('facteur non ajusté','6'+ex('x^2+1')),('produit des primitives','3x^2'+ex('x^2+1'))],H11),
 c('x^2'+ex('x^3'),'\\dfrac{1}{3}'+ex('x^3'),'x^3','3x^2',R11,{'z':'1'},{'z':1},[('u′ oublié',ex('x^3')),('mauvais sens','3'+ex('x^3'))],H11),
 c(ex('\\sin x')+'\\cos x',ex('\\sin x'),'\\sin x','\\cos x',"Une primitive de $u'"+e+"^{u}$ est $"+e+"^{u}$.",{'z':'1'},{'z':1},[('produit des primitives','\\sin x\\times'+ex('\\sin x')),('signe','-'+ex('\\sin x'))],H11),
 c(fr(ex('1/x'),'x^2'),'-'+ex('1/x'),'\\dfrac{1}{x}','-\\dfrac{1}{x^2}',R11,{'z':'1'},{'z':1},[('signe',ex('1/x')),('produit des primitives','-\\frac{1}{x}'+ex('1/x'))],H11,True)])
# O12 : u'cos u, u'sin u
T12="Trouver une primitive de la forme u′ cos u ou u′ sin u : cas %d"
RC="Une primitive de $u'\\cos u$ est $\\sin u$ : on ajuste le facteur constant."; RS="Une primitive de $u'\\sin u$ est $-\\cos u$ : on ajuste le facteur constant."
H12="Reconnais $u'\\cos u$, de primitive $\\sin u$, ou $u'\\sin u$, de primitive $-\\cos u$. Ajuste ensuite le facteur constant."
ab='{{a}}x{{b;+}}'
M(D,'O12a-cos-et-sin-d-une-fonction-affine',T12%1,"Cosinus ou sinus d'une fonction affine.",NC,'TSPE-468',2,60,[
 c('\\cos('+ab+')','\\dfrac{1}{ {{a}} }\\sin('+ab+')',ab,'{{a}}',RC,{'a':'2..6','b':'1..9;±'},{'a':3,'b':1},[('u′ oublié','\\sin(3x+1)'),('mauvais sens','3\\sin(3x+1)'),('signe','-\\frac{1}{3}\\sin(3x+1)')],H12),
 c('\\sin('+ab+')','-\\dfrac{1}{ {{a}} }\\cos('+ab+')',ab,'{{a}}',RS,{'a':'2..6','b':'1..9;±'},{'a':2,'b':-3},[('signe','\\frac{1}{2}\\cos(2x-3)'),('u′ oublié','-\\cos(2x-3)')],H12),
 c('{{eval:k*a}}\\sin({{a}}x)','-{{k}}\\cos({{a}}x)','{{a}}x','{{a}}',RS,{'a':'2..5','k':'2..5'},{'a':2,'k':3},[('signe','3\\cos(2x)'),('u′ oublié','-6\\cos(2x)')],H12)])
M(D,'O12b-cos-et-sin-d-une-autre-fonction',T12%2,"Cosinus ou sinus d'une fonction non affine.",NC,'TSPE-468',2,90,[
 c('x\\sin(x^2{{m;+}})','-\\dfrac{1}{2}\\cos(x^2{{m;+}})','x^2{{m;+}}','2x',RS,{'m':'1..9;±'},{'m':1},[('signe','\\frac{1}{2}\\cos(x^2+1)'),('u′ oublié','-\\cos(x^2+1)'),('produit des primitives','-\\frac{x^2}{2}\\cos(x^2+1)')],H12),
 c('{{eval:2*k}}x\\cos(x^2)','{{k}}\\sin(x^2)','x^2','2x',RC,{'k':'2..6'},{'k':2},[('facteur non ajusté','4\\sin(x^2)'),('signe','-2\\sin(x^2)')],H12),
 c('x^2\\cos(x^3)','\\dfrac{1}{3}\\sin(x^3)','x^3','3x^2',RC,{'z':'1'},{'z':1},[('u′ oublié','\\sin(x^3)'),('mauvais sens','3\\sin(x^3)')],H12),
 c(ex('x')+'\\sin\\left('+ex('x')+'\\right)','-\\cos\\left('+ex('x')+'\\right)',ex('x'),ex('x'),"Une primitive de $u'\\sin u$ est $-\\cos u$.",{'z':'1'},{'z':1},[('signe','\\cos('+ex('x')+')'),('produit des primitives','-'+ex('x')+'\\cos('+ex('x')+')')],H12)])
