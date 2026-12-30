from lib import *
# Dériver une fonction composée (O11, O13, O15)
FP="\n\n$f'(x)=?$"
def der(expr,rep,errs,vs,steps,h,cond=(),dom='sur $\\mathbb{R}$'): return V(soit(expr,dom)+FP,vs,[B(rep,*errs)],steps,h,{},cond)
T="Dériver une fonction composée : cas %d"
af='{{a}}x{{b;+}}'; AF='\\left('+af+'\\right)'; AB={'a':'2..6;±','b':'1..9;±'}
FA="$g(ax+b)$ a pour dérivée $a\\,g'(ax+b)$"
H11="Repère la fonction appliquée à $"+af+"$, dérive-la, puis multiplie par le coefficient de $x$."
AO=lambda r:(r,'Coefficient de x oublié',"Il manque un facteur : multiplie par ${{a}}$, le coefficient de $x$.")
M('deriver','O11a-puissance-d-une-affine',T%4,"Puissance de ax + b.",FC,'TCOMP-341',1,60,[
 der(AF+'^{ {{n}} }','{{eval:n*a}}'+AF+'^{ {{eval:n-1}} }',[AO('{{n}}'+AF+'^{ {{eval:n-1}} }'),('{{a}}'+AF+'^{ {{eval:n-1}} }','n oublié',"L'exposant ${{n}}$ passe en facteur."),('{{eval:n*a}}'+AF+'^{ {{n}} }','Exposant non baissé',"L'exposant baisse de $1$ quand on dérive.")],{**AB,'n':'3..6'},
  ["$f(x)=g("+af+")$ avec $g(X)=X^{ {{n}} }$ et $g'(X)={{n}}X^{ {{eval:n-1}} }$.","On multiplie par ${{a}}$ : $f'(x)={{a;()}}\\times {{n}}"+AF+"^{ {{eval:n-1}} }={{eval:n*a}}"+AF+"^{ {{eval:n-1}} }$."],H11),
 der('{{k}}'+AF+'^{ {{n}} }','{{eval:k*n*a}}'+AF+'^{ {{eval:n-1}} }',[AO('{{eval:k*n}}'+AF+'^{ {{eval:n-1}} }'),('{{eval:n*a}}'+AF+'^{ {{eval:n-1}} }','Facteur oublié',"Le facteur ${{k}}$ reste devant quand on dérive."),('{{eval:k*n*a}}'+AF+'^{ {{n}} }','Exposant non baissé',"L'exposant baisse de $1$ quand on dérive.")],{**AB,'n':'3..5','k':'2..4;±'},
  ["$f(x)=g("+af+")$ avec $g(X)={{k}}X^{ {{n}} }$ et $g'(X)={{eval:k*n}}X^{ {{eval:n-1}} }$.","On multiplie par ${{a}}$ : $f'(x)={{eval:k*n*a}}"+AF+"^{ {{eval:n-1}} }$."],H11)],LIBRE)
DI='sur $'+w('\\left]{{eval:-b/a}}\\,;+\\infty\\right[','\\left]-\\infty\\,;{{eval:-b/a}}\\right[','a')+'$'
sg="{{if:a>0||-}}"; ng="{{if:a>0|-|}}"; q='{{eval:abs(a)}}'
RA='\\sqrt{ '+af+' }'
M('deriver','O11b-racine-ou-inverse-d-une-affine',T%5,"Racine carrée ou inverse de ax + b.",FC,'TCOMP-341',2,75,[
 der(RA,sg+fr(q,'2'+RA),[AO(fr('1','2'+RA)),(sg+fr(q,RA),'2 oublié',"La dérivée de la racine carrée a un facteur $2$ au dénominateur."),(sg+fr('1',RA) if 0 else fr('{{a}}','2\\sqrt{x}'),'Racine de x',"Garde $"+af+"$ sous la racine, pas $x$ seul.")],{'a':'3|5|7;±','b':'1..9;±'},
  ["$f(x)=g("+af+")$ avec $g(X)=\\sqrt{X}$ et $g'(X)=\\dfrac{1}{2\\sqrt{X}}$.","On multiplie par ${{a}}$ : $f'(x)="+sg+fr(q,'2'+RA)+"$."],H11,dom=DI),
 der(fr('1',af),ng+fr(q,AF+'^2'),[AO('-'+fr('1',AF+'^2')),(sg+fr(q,AF+'^2'),'Signe',"La dérivée de la fonction inverse est négative : il manque un signe moins."),(ng+fr(q,af),'Carré oublié',"Dans la dérivée de l'inverse, le dénominateur est au carré.")],{'a':'2..7;±','b':'1..9;±'},
  ["$f(x)=g("+af+")$ avec $g(X)=\\dfrac{1}{X}$ et $g'(X)=-\\dfrac{1}{X^2}$.","On multiplie par ${{a}}$ : $f'(x)="+ng+fr(q,AF+'^2')+"$."],H11,dom=DI)],LIBRE)
H13="Repère $u$, calcule $u'(x)$, puis utilise $\\left(u^2\\right)'=2\\,u'\\,u$."
def carre(u,up,rep,sans2,vs,cond=()):
    U='\\left('+u+'\\right)'; UP_=up if up.startswith('\\left(') else '\\left('+up+'\\right)'; nu=up.replace('\\left(','').replace('\\right)','')
    return der(U+'^2',rep+U,[('2'+U,"u′ oublié","Il manque le facteur $u'(x)$ : $\\left(u^2\\right)'=2\\,u'\\,u$."),(sans2+U,'2 oublié',"Il manque le facteur $2$ : $\\left(u^2\\right)'=2\\,u'\\,u$."),(UP_+'^2','Carré de la dérivée',"On ne dérive pas sous le carré : $\\left(u^2\\right)'=2\\,u'\\,u$.")],vs,
     ["$f=u^2$ avec $u(x)="+u+"$ et $u'(x)="+nu+"$.","$f'=2\\,u'\\,u$, donc $f'(x)="+rep+U+"$."],H13,cond)
e_=e+'^{x}'
M('deriver','O13a-carre-d-un-polynome',T%6,"Carré d'un polynôme.",FC,'TCOMP-343',2,75,[
 carre('{{a}}x^2{{b;+}}','{{eval:2*a}}x','{{eval:4*a}}x','{{eval:2*a}}x',{'a':'2..5;±','b':'1..9;±'}),
 carre('x^2{{b;+}}x{{c;+}}','\\left(2x{{b;+}}\\right)','2\\left(2x{{b;+}}\\right)','\\left(2x{{b;+}}\\right)',{'b':'2..7;±','c':'1..9;±'}),
 carre('x^3{{b;+}}','3x^2','6x^2','3x^2',{'b':'1..9;±'})],LIBRE)
M('deriver','O13b-carre-avec-une-exponentielle',T%7,"Carré d'une fonction avec une exponentielle.",FC,'TCOMP-343',2,75,[
 carre(e_+'{{b;+}}',e_,'2'+e_,e_,{'b':'1..9;±'}),
 carre(e_+'{{a;+}}x','\\left('+e_+'{{a;+}}\\right)','2\\left('+e_+'{{a;+}}\\right)','\\left('+e_+'{{a;+}}\\right)',{'a':'2..9;±'}),
 carre(ex('{{k}}x')+'{{b;+}}','{{k}}'+ex('{{k}}x'),'{{eval:2*k}}'+ex('{{k}}x'),'{{k}}'+ex('{{k}}x'),{'k':'2..5;±','b':'1..9;±'})],LIBRE)
# O15 : mêmes choix partout
CH=["$\\left(f(ax+b)\\right)'=a\\,f'(ax+b)$","$\\left(\\mathrm{e}^{u}\\right)'=u'\\,\\mathrm{e}^{u}$","$\\left(u^2\\right)'=2u'u$","$(uv)'=u'v+uv'$","$\\left(\\dfrac{u}{v}\\right)'=\\dfrac{u'v-uv'}{v^2}$"]
NO=[('ax + b',"Il faudrait une fonction appliquée à une expression de la forme $ax+b$."),('Exponentielle',"Il faudrait que toute la fonction soit une exponentielle."),('Carré',"Il faudrait que toute la fonction soit un carré."),('Produit',"Il n'y a pas ici de produit de deux fonctions de $x$."),('Quotient',"Il n'y a pas de fonction de $x$ au dénominateur.")]
H15="Quelle est la dernière opération que tu fais quand tu calcules $g(x)$ ?"
def c15(g,j,why,vs,cond=(),dom='',spec={}):
    return V("Sans faire le calcul, choisis la formule à utiliser en premier pour dériver la fonction $g$ définie "+(dom or 'sur $\\mathbb{R}$')+" par $g(x)="+g+"$.\n\n"+choix(CH,fixe=True),vs,[B(str(j),*[(str(i),NO[i][0],spec.get(i,NO[i][1])) for i in range(5) if i!=j])],[why],H15,{},cond)
T15="Choisir la formule pour dériver : cas %d"
M('deriver','O15a-choisir-f-de-ax-plus-b',T15%1,"Fonction appliquée à ax + b.",FC,'TCOMP-341',1,45,[
 c15(AF+'^{ {{n}} }',0,"On calcule $"+af+"$, puis on élève à la puissance ${{n}}$ : $g(x)=f("+af+")$ avec $f(X)=X^{ {{n}} }$.",{**AB,'n':'3|5|7'},spec={2:"L'exposant est ${{n}}$ : ce n'est pas un carré."}),
 c15(RA,0,"On calcule $"+af+"$, puis on prend la racine carrée : $g(x)=f("+af+")$ avec $f(X)=\\sqrt{X}$.",AB,dom=DI,spec={2:"C'est une racine carrée, pas un carré."})])
M('deriver','O15b-choisir-exponentielle-de-u',T15%2,"Exponentielle d'une fonction.",FC,'TCOMP-228',1,45,[
 c15(ex('{{a}}x^2{{b;+}}'),1,"On calcule $u(x)={{a}}x^2{{b;+}}$, puis on prend l'exponentielle : $g=\\mathrm{e}^u$.",{'a':'2..5;±','b':'1..9;±'},spec={0:"L'exposant contient $x^2$ : il n'est pas de la forme $ax+b$.",2:"Le carré ne porte que sur $x$, dans l'exposant."}),
 c15(ex('x^3{{b;+}}x'),1,"On calcule $u(x)=x^3{{b;+}}x$, puis on prend l'exponentielle : $g=\\mathrm{e}^u$.",{'b':'2..9;±'},spec={0:"L'exposant contient $x^3$ : il n'est pas de la forme $ax+b$."})])
M('deriver','O15c-choisir-carre-de-u',T15%3,"Carré d'une fonction.",FC,'TCOMP-343',1,45,[
 c15('\\left(x^2{{b;+}}\\right)^2',2,"On calcule $u(x)=x^2{{b;+}}$, puis on élève au carré : $g=u^2$.",{'b':'1..9;±'},spec={0:"Dans la parenthèse, il y a $x^2$ : ce n'est pas de la forme $ax+b$."}),
 c15('\\left('+e_+'{{b;+}}\\right)^2',2,"On calcule $u(x)="+e_+"{{b;+}}$, puis on élève au carré : $g=u^2$.",{'b':'1..9;±'},spec={0:"Dans la parenthèse, il y a une exponentielle : ce n'est pas de la forme $ax+b$.",1:"L'exponentielle est dans la parenthèse : la dernière opération est le carré."}),
 c15('\\left(x^3{{b;+}}x\\right)^2',2,"On calcule $u(x)=x^3{{b;+}}x$, puis on élève au carré : $g=u^2$.",{'b':'2..9;±'},spec={0:"Dans la parenthèse, il y a $x^3$ : ce n'est pas de la forme $ax+b$."})])
PX="L'exponentielle n'est qu'une partie de la fonction : regarde la dernière opération."
M('deriver','O15d-choisir-produit-ou-quotient',T15%4,"Produit ou quotient.",'Dérivation > opérations sur les dérivées','TCOMP-229',1,45,[
 c15(AF+e_,3,"On multiplie $"+af+"$ par $"+e_+"$ : c'est un produit de deux fonctions.",AB,spec={1:PX,0:"$"+af+"$ est un facteur, aucune fonction ne lui est appliquée."}),
 c15('\\left(x^2{{b;+}}\\right)'+ex('{{k}}x'),3,"On multiplie $x^2{{b;+}}$ par $"+ex('{{k}}x')+"$ : c'est un produit de deux fonctions.",{'b':'1..9;±','k':'2..5;±'},spec={1:PX,2:"Le carré ne porte que sur $x$, pas sur toute la fonction."}),
 c15(fr(e_,'x^2+{{c}}'),4,"On divise $"+e_+"$ par $x^2+{{c}}$ : c'est un quotient de deux fonctions.",{'c':'1..9'},spec={1:PX,2:"Le carré ne porte que sur $x$, au dénominateur.",3:"On divise les deux fonctions, on ne les multiplie pas."}),
 c15(fr(af,'x^2+{{c}}'),4,"On divise $"+af+"$ par $x^2+{{c}}$ : c'est un quotient de deux fonctions.",{**AB,'c':'1..9'},spec={0:"$"+af+"$ est au numérateur, aucune fonction ne lui est appliquée.",2:"Le carré ne porte que sur $x$, au dénominateur.",3:"On divise les deux fonctions, on ne les multiplie pas."})])
