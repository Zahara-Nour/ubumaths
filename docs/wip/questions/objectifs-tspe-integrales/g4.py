# Groupe 4 « Intégrer un produit » : O13 à O16. Relancer : python3 g4.py
from lib import *
D='tspe-objectifs-integrales-produit'
# O13
T13="Choisir entre une primitive directe et une intégration par parties : cas %d"
FO_="reconnaître une forme composée, comme $u'"+e+"^u$, $u'\\cos u$ ou $u'u$"; DE_="développer, puis prendre une primitive de chaque terme"; PA_="intégrer par parties"
def dem(a,b,f,ordre,er,vs,st,h,dr,cond=()): return V("On veut calculer $"+it(a,b,f)+"$.\n\nQuelle démarche est la plus directe ?\n\n"+choix(ordre),vs,[B('0',*er_(er))],st,h,dr,cond)
H13="Cherche d'abord si un facteur est, à une constante près, la dérivée de ce qui est à l'intérieur de l'autre. Sinon, regarde si l'on peut développer."
IPP=[PA_,FO_,DE_]
ND="Il n'y a rien à développer : ce n'est pas un produit de polynômes."
M(D,'O13a-par-parties',T13%1,"Une intégration par parties convient.",NIP,'TSPE-488',2,45,[
 dem('0','1',co('a')+'x'+ex('{{k}}x'),IPP,[('Forme composée',"La dérivée de ${{k}}x$ est ${{k}}$ : le facteur $x$ est en trop, ce n'est pas la forme $u'"+e+"^u$."),('Développer',ND)],{'a':'1..5','k':'2..5;±'},
  ["Ce n'est pas la forme $u'"+e+"^u$ : la dérivée de ${{k}}x$ est une constante, pas un multiple de $x$.","En dérivant $x$, on obtient $1$ : l'intégration par parties fait disparaître le facteur $x$."],H13,{'a':1,'k':2}),
 dem('0','\\pi','\\left(x{{b;+}}\\right)'+si('s','\\cos x','\\sin x'),IPP,[('Forme composée',"À l'intérieur de "+si('s','$\\cos$','$\\sin$')+", il n'y a que $x$, de dérivée $1$ : le facteur $x{{b;+}}$ est en trop."),('Développer',"Développer laisse un terme en $x"+si('s','\\cos x','\\sin x')+"$, dont on ne connaît pas de primitive.")],{'b':'1..9;±','s':'1|-1'},
  ["Ce n'est pas une forme composée : à l'intérieur de "+si('s','$\\cos$','$\\sin$')+", il n'y a que $x$.","En dérivant $x{{b;+}}$, on obtient $1$ : l'intégration par parties fait disparaître ce facteur."],H13,{'b':2,'s':1}),
 dem('1',e,'x^{ {{n}} }\\ln x',IPP,[('Forme composée',"La dérivée de $\\ln x$ est $\\dfrac{1}{x}$, et le facteur est $x^{ {{n}} }$ : ce n'est pas la forme $u'u$."),('Développer',ND)],{'n':'2..6'},
  ["La dérivée de $\\ln x$ est $\\dfrac{1}{x}$, pas $x^{ {{n}} }$ : ce n'est pas la forme $u'u$.","En dérivant $\\ln x$, on obtient $\\dfrac{1}{x}$ : après une intégration par parties, il ne reste qu'une puissance de $x$."],H13,{'n':2})])
FOR=[FO_,PA_,DE_]
RL="Ce serait plus long, ou sans issue : un facteur est déjà, à une constante près, la dérivée de l'intérieur de l'autre."
M(D,'O13b-primitive-directe',T13%2,"Une primitive directe convient.",NIP,'TSPE-488',2,45,[
 dem('0','1',co('a')+'x'+ex(si('s','','-')+'x^2'),FOR,[('Par parties',RL),('Développer',ND)],{'a':'1..9','s':'1|-1'},["La dérivée de $"+si('s','','-')+"x^2$ est $"+si('s','','-')+"2x$ : à une constante près, c'est le facteur $x$.","On reconnaît la forme $u'"+e+"^u$, avec $u(x)="+si('s','','-')+"x^2$."],H13,{'a':3,'s':1}),
 dem('1',e,fr(co('a')+'\\ln x','x'),FOR,[('Par parties',RL),('Développer',ND)],{'a':'1..9'},["La dérivée de $\\ln x$ est $\\dfrac{1}{x}$, et $\\dfrac{\\ln x}{x}=\\dfrac{1}{x}\\times\\ln x$.","On reconnaît la forme $u'u$, avec $u(x)=\\ln x$."],H13,{'a':2}),
 dem('0','1',co('a')+'x\\cos\\left(x^2{{b;+}}\\right)',FOR,[('Par parties',RL),('Développer',ND)],{'a':'1..9','b':'1..5'},["La dérivée de $x^2{{b;+}}$ est $2x$ : à une constante près, c'est le facteur $x$.","On reconnaît la forme $u'\\cos u$, avec $u(x)=x^2{{b;+}}$."],H13,{'a':1,'b':1}),
 dem('0','1','\\left(x{{p;+}}\\right)\\left({{q}}x{{r;+}}\\right)',[DE_,PA_,FO_],[('Par parties',"Cela marcherait, mais c'est plus long : on obtient un polynôme en développant."),('Forme composée',"Aucun des deux facteurs n'est la dérivée de l'autre à une constante près.")],{'p':'1..5;±','q':'2..4','r':'1..5;±'},["C'est un produit de deux polynômes : en développant, on obtient un polynôme.","On sait alors écrire une primitive de chaque terme."],H13,{'p':1,'q':2,'r':-3})])
# O14
T14="Choisir u et v′ pour une intégration par parties : cas %d"
H14="Choisis pour $u$ la fonction qui se simplifie quand on la dérive, et pour $v'$ une fonction dont on connaît une primitive."
def uv(l): return choix(["$u(x)=%s$ et $v'(x)=%s$"%x for x in l])
def pos(a,b,f,l,er,vs,st,dr,cond=()): return V("On veut calculer $"+it(a,b,f)+"$ par une intégration par parties.\n\nQue pose-t-on ?\n\n"+uv(l),vs,[B('0',*er_(er))],st,H14,dr,cond)
PU="Ce choix est permis, mais il complique : en prenant une primitive du polynôme, son degré augmente."
PP="Vérifie : le produit $u(x)v'(x)$ doit être égal à la fonction à intégrer."
PL='\\left({{eval:a}}x{{b;+}}\\right)'; Pl='{{a}}x{{b;+}}'
M(D,'O14a-polynome-fois-exp-ou-trigo',T14%1,"Polynôme fois eˣ, cos x ou sin x.",NIP,'TSPE-488',1,45,[
 pos('0','1',PL+ex('{{k}}x'),[(Pl,ex('{{k}}x')),(ex('{{k}}x'),Pl),(Pl,PL+ex('{{k}}x'))],[('u et v′ inversés',PU),('Produit faux',PP)],{'a':'2..5','b':'1..9;±','k':'2..4;±'},
  ["En dérivant ${{a}}x{{b;+}}$, on obtient la constante ${{a}}$ : le polynôme disparaît.","On connaît une primitive de $x\\mapsto"+ex('{{k}}x')+"$ : c'est $x\\mapsto\\dfrac{1}{ {{k}} }"+ex('{{k}}x')+"$.".replace('\\dfrac{1}{ {{k}} }',si('k','\\dfrac{1}{ {{k}} }','-\\dfrac{1}{ {{eval:-k}} }'))],{'a':2,'b':1,'k':3}),
 pos('0','\\pi',PL+si('s','\\cos x','\\sin x'),[(Pl,si('s','\\cos x','\\sin x')),(si('s','\\cos x','\\sin x'),Pl),(Pl,PL+si('s','\\cos x','\\sin x'))],[('u et v′ inversés',PU),('Produit faux',PP)],{'a':'2..5','b':'1..9;±','s':'1|-1'},
  ["En dérivant ${{a}}x{{b;+}}$, on obtient la constante ${{a}}$ : le polynôme disparaît.","On connaît une primitive de $"+si('s','\\cos','\\sin')+"$ : c'est $"+si('s','\\sin','-\\cos')+"$."],{'a':3,'b':-1,'s':1})])
VL="Il faudrait une primitive de $\\ln$ : c'est justement ce qu'on ne connaît pas encore."
M(D,'O14b-avec-ln',T14%2,"Fonction qui contient ln x.",NIP,'TSPE-488',2,45,[
 pos('1','{{n}}','\\ln x',[('\\ln x','1'),('1','\\ln x'),('\\ln x','\\dfrac{1}{x}')],[('v′ = ln x',VL),('Produit faux',PP+" Ici, il vaut $\\dfrac{\\ln x}{x}$.")],{'n':'2..9'},["On écrit $\\ln x=\\ln x\\times1$.","En dérivant $\\ln x$, on obtient $\\dfrac{1}{x}$, et une primitive de $1$ est $x$ : leur produit est $1$, facile à intégrer."],{'n':3}),
 pos('1','{{m}}','x^{ {{n}} }\\ln x',[('\\ln x','x^{ {{n}} }'),('x^{ {{n}} }','\\ln x'),('x^{ {{n}} }\\ln x','1')],[('v′ = ln x',VL),('Tout dans u',"Le produit est bon, mais la dérivée de $x^{ {{n}} }\\ln x$ contient encore $\\ln x$ : on n'a rien simplifié.")],{'n':'2..6','m':'2..5'},["En dérivant $\\ln x$, on obtient $\\dfrac{1}{x}$ : le logarithme disparaît.","On connaît une primitive de $x\\mapsto x^{ {{n}} }$ : c'est $x\\mapsto\\dfrac{x^{ {{eval:n+1}} }}{ {{eval:n+1}} }$."],{'n':2,'m':3}),
 pos('1','{{m}}',pa('{{a}}x{{b;+}}')+'\\ln x',[('\\ln x',Pl),(Pl,'\\ln x'),('\\ln x',pa(Pl)+'\\ln x')],[('v′ = ln x',VL),('Produit faux',PP)],{'a':'2..6','b':'1..9;±','m':'2..5'},["En dérivant $\\ln x$, on obtient $\\dfrac{1}{x}$ : le logarithme disparaît.","On connaît une primitive du polynôme ${{a}}x{{b;+}}$."],{'a':2,'b':1,'m':3})])
# O15
T15="Calculer l'intégrale d'un produit comme xeˣ ou x cos x : cas %d"
H15="On ne connaît pas de primitive directe. Quel facteur se simplifie quand on le dérive ? N'oublie pas la valeur en $0$."
SO_="Vérifie le signe : dans l'intégration par parties, la seconde intégrale se **retranche**."
CR_="Tu n'as gardé que le crochet : il reste à retrancher la seconde intégrale."
PRP="Une primitive d'un produit n'est pas le produit des primitives."
def ipp(a,b,f,u,vp,up,v,cr,reste,ans,er,vs,h,dr,cond=()):
    return V('$'+it(a,b,f)+'=?$'+VX,vs,[B(ans,*er)],["On intègre par parties : $u(x)="+u+"$ et $v'(x)="+vp+"$, donc $u'(x)="+up+"$ et $v(x)="+v+"$.","L'intégrale cherchée est égale à $\\left["+cr+"\\right]_{ "+a+" }^{ "+b+" }"+reste+"$.","On calcule le crochet, puis la dernière intégrale : on trouve $"+ans+"$."],h,dr,cond)
A='((a+b)/k-a/k^2)'; Bb='(b/k-a/k^2)'
K1=si('k','{{if:k==1||\\dfrac{1}{ {{k}} }}}','-{{if:k==-1||\\dfrac{1}{ {{eval:-k}} }}}'); KX=ex('{{if:k==1||{{if:k==-1|-|{{k}}}}}}x'); KE=pe('k')
def xe(ks,dr): return ipp('0','1',PL+KX,Pl,KX,'{{a}}',K1+KX,K1+pa(Pl)+KX,'-'+it('0','1',si('k','','\\left(')+coef('a/k')+KX+si('k','','\\right)')),ev(A)+KE+ev('-1*'+Bb,';+'),
  [(ev('((a+b)/k+a/k^2)')+KE+ev('-1*(b/k+a/k^2)',';+'),'Signe',SO_),(ev('(a+b)/k')+KE+ev('-b/k',';+'),'Crochet seul',CR_),(ev('(a/2+b)/k')+KE,'Produit des primitives',PRP)],{'a':'2..5','b':'1..6;±','k':ks},H15,dr,['a+b != 0',A+' != 0','abs('+A+') != 1',Bb+' != 0','a/2+b != 0'])
M(D,'O15a-fois-une-exponentielle',T15%1,"Fonction affine fois une exponentielle.",NIP,'TSPE-488',3,150,[
 xe('1|1',{'a':2,'b':3,'k':1}),xe('-1|2|-2',{'a':2,'b':5,'k':2})])
def tr(b,f,v,cr,s2,ans,er,dr,cond=()): return ipp('0',b,PL+f,Pl,f,'{{a}}',v,cr,s2,ans,er,{'a':'2..6','b':'1..9;±'},H15,dr,cond)
AP='{{if:mod(a,2)==0|'+coef('a/2')+'\\pi|\\dfrac{ {{a}}\\pi }{2}}}'
CO='\\cos x'; SI_='\\sin x'; PH='\\frac{\\pi}{2}'
M(D,'O15b-fois-cos-ou-sin',T15%2,"Fonction affine fois cos x ou sin x.",NIP,'TSPE-488',3,150,[
 tr(PH,CO,SI_,PL+SI_,'-'+it('0',PH,'{{a}}'+SI_),AP+ev('b-a',';+'),[(AP+ev('b+a',';+'),'Signe',SO_),(AP+'{{b;+}}','Crochet seul',CR_),(fr('{{a}}\\pi^2','8')+'+'+fr('{{b}}\\pi','2'),'Produit des primitives',PRP)],{'a':2,'b':5},['a != b']),
 tr('\\pi',SI_,'-'+CO,'-'+PL+CO,'+'+it('0','\\pi','{{a}}'+CO),'{{a}}\\pi{{eval:2*b;+}}',[('-{{a}}\\pi{{eval:-2*b;+}}','Signe de v',"Une primitive de $\\sin$ est $-\\cos$ : vérifie le signe de $v$."),('{{a}}\\pi{{b;+}}','Valeur en 0 oubliée',"Le crochet n'est pas nul en $0$ : $\\cos 0=1$."),(fr('{{a}}\\pi^2','2')+si('b','+','-')+'{{eval:abs(b)}}\\pi','Produit des primitives',PRP)],{'a':3,'b':1},['a != 2*b']),
 tr(PH,SI_,'-'+CO,'-'+PL+CO,'+'+it('0',PH,'{{a}}'+CO),ev('a+b'),[(ev('b-a'),'Signe',"Vérifie les signes : $v(x)=-\\cos x$, et la seconde intégrale se retranche."),('{{b}}','Crochet seul',CR_),('{{a}}','Valeur en 0 oubliée',"Le crochet n'est pas nul en $0$ : $\\cos 0=1$.")],{'a':3,'b':4},['a != -b','b != 2*a','a != b'])])
# O16
T16="Calculer l'intégrale d'une fonction qui contient ln x : cas %d"
H16="On ne connaît pas de primitive de $\\ln$, mais on connaît sa dérivée. Quelle méthode permet de dériver un facteur du produit ?"
DE1="$\\dfrac{1}{x}$ est la dérivée de $\\ln x$, pas une primitive."
KL='{{k}}'
M(D,'O16a-ln-seul',T16%1,"k ln x.",NIP,'TSPE-488',2,120,[
 ipp('1','{{n}}',KL+'\\ln x',KL+'\\ln x','1','\\dfrac{ {{k}} }{x}','x',KL+'x\\ln x','-'+it('1','{{n}}',KL),ev('k*n')+'\\ln({{n}})'+ev('k-k*n',';+'),[(ev('k*n')+'\\ln({{n}})'+ev('k*n-k',';+'),'Signe',SO_),(ev('k*n')+'\\ln({{n}})','Crochet seul',CR_),(ev('k/n-k'),'Dérivée au lieu de primitive',DE1)],{'k':'2..6','n':'2..7'},H16,{'k':3,'n':2}),
 ipp('1',e,KL+'\\ln x',KL+'\\ln x','1','\\dfrac{ {{k}} }{x}','x',KL+'x\\ln x','-'+it('1',e,KL),KL,[(ev('2*k')+e+'-{{k}}','Signe',SO_),(KL+e,'Crochet seul',CR_),(fr('{{k}}',e)+'-{{k}}','Dérivée au lieu de primitive',DE1)],{'k':'2..9'},H16,{'k':4})])
N1='{{eval:n+1}}'; N2='{{eval:(n+1)^2}}'; EN_=ex(N1)
F1="Il faut retrancher la valeur en $1$ de la seconde primitive : elle n'est pas nulle."
XN='x^{ {{n}} }'; XM='x^{ '+N1+' }'
M(D,'O16b-puissance-fois-ln',T16%2,"xⁿ ln x.",NIP,'TSPE-488',3,150,[
 ipp('1',e,XN+'\\ln x','\\ln x',XN,'\\dfrac{1}{x}',fr(XM,N1),fr(XM+'\\ln x',N1),'-'+it('1',e,fr(XN,N1)),fr('{{n}}'+EN_+'+1',N2),[(fr('{{eval:n+2}}'+EN_+'-1',N2),'Signe',SO_),(fr(EN_,N1),'Crochet seul',CR_),(fr('{{n}}'+EN_,N2),'Valeur en 1 oubliée',F1)],{'n':'2..5'},H16,{'n':2}),
 ipp('1','{{m}}','{{eval:2*c}}x\\ln x','\\ln x','{{eval:2*c}}x','\\dfrac{1}{x}',co('c')+'x^2',co('c')+'x^2\\ln x','-'+it('1','{{m}}',co('c')+'x'),ev('c*m^2')+'\\ln({{m}})'+ev('-c*(m^2-1)/2',';+'),[(ev('c*m^2')+'\\ln({{m}})'+ev('c*(m^2-1)/2',';+'),'Signe',SO_),(ev('c*m^2')+'\\ln({{m}})','Crochet seul',CR_),(ev('c*m^2')+'\\ln({{m}})'+ev('-c*m^2/2',';+'),'Valeur en 1 oubliée',F1)],{'c':'1..4','m':'2..5'},H16,{'c':2,'m':3}),
 ipp('1','{{m}}',fr('\\ln x','x^2'),'\\ln x','\\dfrac{1}{x^2}','\\dfrac{1}{x}','-\\dfrac{1}{x}','-\\dfrac{\\ln x}{x}','+'+it('1','{{m}}','\\dfrac{1}{x^2}'),ev('1-1/m')+'-'+fr('\\ln({{m}})','{{m}}'),[(ev('1/m-1')+'-'+fr('\\ln({{m}})','{{m}}'),'Signe',"Vérifie les signes : $v(x)=-\\dfrac{1}{x}$, donc la seconde intégrale s'ajoute."),('-'+fr('\\ln({{m}})','{{m}}'),'Crochet seul',CR_.replace('retrancher','ajouter')),('-'+fr('1','{{m}}')+'-'+fr('\\ln({{m}})','{{m}}'),'Valeur en 1 oubliée',F1)],{'m':'3..8'},H16,{'m':3})])
