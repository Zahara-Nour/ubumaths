from lib import *
D='tspe-objectifs-convexite-composer'
e='\\mathrm{e}'
def ex(p): return e+'^{ '+p+' }'
# O1
UV="On considère les fonctions $u$ et $v$ définies sur $\\mathbb{R}$ par $u(x)=%s$ et $v(x)=%s$.\n\n"
HK="Commence par la fonction écrite juste avant la parenthèse du nombre."
vk={'a':'2..5;±','b':'1..9;±','k':'-3..3'}
ordre=lambda o,v:"Dans $(%s)({{k}})$, on applique d'abord $%s$."%(o,v)
M(D,'O1a-image-par-une-composee',"Calculer l'image d'un nombre par une fonction composée","v∘u ou u∘v en un nombre.",FC,'TSPE-407',1,60,[
 V(UV%('{{a}}x{{b;+}}','x^2')+"$(v\\circ u)({{k}})=?$",vk,[B('{{eval:(a*k+b)^2}}',('{{eval:a*k^2+b}}','Ordre inversé',ordre('v\\circ u','u')),('{{eval:a*k+b}}','v oubliée',"C'est $u({{k}})$ : il reste à lui appliquer $v$."))],
  ["On calcule d'abord $u({{k}})={{eval:a*k+b}}$, puis $v({{eval:a*k+b}})={{eval:(a*k+b)^2}}$."],HK,{'a':2,'b':5,'k':-1},['k != 0','a*k+b != 0','a*k+b != 1','(a*k+b)^2 != a*k^2+b']),
 V(UV%('{{a}}x{{b;+}}','x^2')+"$(u\\circ v)({{k}})=?$",vk,[B('{{eval:a*k^2+b}}',('{{eval:(a*k+b)^2}}','Ordre inversé',ordre('u\\circ v','v')),('{{eval:k^2}}','u oubliée',"C'est $v({{k}})$ : il reste à lui appliquer $u$."))],
  ["On calcule d'abord $v({{k}})={{eval:k^2}}$, puis $u({{eval:k^2}})={{eval:a*k^2+b}}$."],HK,{'a':2,'b':5,'k':-1},['k != 0','(a*k+b)^2 != a*k^2+b','k^2 != a*k^2+b']),
 V(UV%('{{a}}x{{b;+}}','{{c}}x{{d;+}}')+"$(v\\circ u)({{k}})=?$",{**vk,'c':'2..5;±','d':'1..9;±'},[B('{{eval:c*(a*k+b)+d}}',('{{eval:a*(c*k+d)+b}}','Ordre inversé',ordre('v\\circ u','u')),('{{eval:(a*k+b)*(c*k+d)}}','Produit',"$v\\circ u$ n'est pas un produit : on applique $v$ au résultat de $u$."))],
  ["On calcule d'abord $u({{k}})={{eval:a*k+b}}$, puis $v({{eval:a*k+b}})={{eval:c*(a*k+b)+d}}$."],HK,{'a':2,'b':5,'k':-1,'c':3,'d':4},['k != 0','c*(a*k+b)+d != a*(c*k+d)+b','c*(a*k+b)+d != (a*k+b)*(c*k+d)'])])
HX="Dans $(v\\circ u)(x)$, remplace $x$ par $u(x)$ dans l'expression de $v$."
def o1b(v,vu,uv,pr,vs,dr,cond=()):
    return V(UV%('{{a}}x{{b;+}}',v)+"$(v\\circ u)(x)=?$\n\n$(u\\circ v)(x)=?$",vs,
     [B(vu,(uv,'Ordre inversé',"C'est $(u\\circ v)(x)$ : ici, on applique d'abord $u$."),(pr,'Produit',"$v\\circ u$ n'est pas un produit : on applique $v$ au résultat de $u$.")),
      B(uv,(vu,'Ordre inversé',"C'est $(v\\circ u)(x)$ : ici, on applique d'abord $v$."),(pr,'Produit',"$u\\circ v$ n'est pas un produit : on applique $u$ au résultat de $v$."))],
     ["$(v\\circ u)(x)=v\\left({{a}}x{{b;+}}\\right)="+vu+"$ : on applique d'abord $u$, puis $v$.","$(u\\circ v)(x)=u\\left("+v+"\\right)="+uv+"$ : on applique d'abord $v$, puis $u$."],HX,dr,cond)
ab={'a':'2..6;±','b':'1..9;±'}; dab={'a':2,'b':-3}
aff='{{a}}x{{b;+}}'
M(D,'O1b-expression-des-deux-composees',"Calculer l'expression d'une fonction composée","v∘u et u∘v, avec une fonction affine.",FC,'TSPE-407',1,75,[
 o1b('x^2','\\left('+aff+'\\right)^2','{{a}}x^2{{b;+}}','x^2\\left('+aff+'\\right)',ab,dab),
 o1b('x^3','\\left('+aff+'\\right)^3','{{a}}x^3{{b;+}}','x^3\\left('+aff+'\\right)',ab,dab),
 o1b(e+'^x',ex(aff),'{{a}}'+e+'^{x}{{b;+}}','\\left('+aff+'\\right)'+e+'^{x}',ab,dab)],LIBRE)
# O2
HU="Pars de $x$ : qu'est-ce qu'on calcule en premier ? C'est $u(x)$."
SW="C'est l'ordre inverse : on calculerait $u\\circ v$."
def o2(f,items,m,vs,dr,ph):
    c=choix(["$u(x)=%s$ et $v(x)=%s$"%i for i in items])
    return V("La fonction $f$ est définie sur $\\mathbb{R}$ par $f(x)="+f+"$. On écrit $f=v\\circ u$ avec :\n\n"+c,vs,[B('0',('1','Ordre inversé',SW),*[(str(i+2),'Mauvais découpage',t) for i,t in enumerate(m)])],[ph],HU,dr)
M(D,'O2a-ecrire-comme-une-composee',"Écrire une fonction comme une composée","Choisir u et v.",FC,'TSPE-407',1,45,[
 o2(ex('{{a}}x^2{{b;+}}'),[('{{a}}x^2{{b;+}}',e+'^x'),(e+'^x','{{a}}x^2{{b;+}}'),('{{a}}x^2',e+'^x{{b;+}}'),('{{a}}x^2{{b;+}}','x\\,'+e+'^x')],["${{b}}$ serait ajouté après l'exponentielle, pas dans l'exposant.","On obtiendrait un produit : ici, il n'y a qu'une exponentielle."],{'a':'2..5;±','b':'1..9;±'},{'a':2,'b':3},"On calcule d'abord ${{a}}x^2{{b;+}}$, puis on prend l'exponentielle du résultat."),
 o2('\\left({{a}}x{{b;+}}\\right)^{ {{n}} }',[(aff,'x^{ {{n}} }'),('x^{ {{n}} }',aff),('{{a}}x','x^{ {{n}} }{{b;+}}'),(aff,'{{n}}x')],["${{b}}$ serait ajouté après la puissance, pas dans la parenthèse.","On multiplierait par ${{n}}$ au lieu d'élever à la puissance ${{n}}$."],{'a':'2..5;±','b':'1..9;±','n':'3..6'},{'a':2,'b':3,'n':4},"On calcule d'abord ${{a}}x{{b;+}}$, puis on élève le résultat à la puissance ${{n}}$."),
 o2('\\sqrt{x^2+{{c}}}',[('x^2+{{c}}','\\sqrt{x}'),('\\sqrt{x}','x^2+{{c}}'),('x^2','\\sqrt{x}+{{c}}'),('x+{{c}}','\\sqrt{x^2}')],["${{c}}$ serait ajouté après la racine carrée, pas dessous.","Le carré porterait sur $x+{{c}}$ tout entier."],{'c':'2..9'},{'c':3},"On calcule d'abord $x^2+{{c}}$, puis on prend la racine carrée du résultat."),
 o2('\\dfrac{1}{x^2+{{c}}}',[('x^2+{{c}}','\\dfrac{1}{x}'),('\\dfrac{1}{x}','x^2+{{c}}'),('x^2','\\dfrac{1}{x}+{{c}}'),('x^2+{{c}}','\\dfrac{1}{x^2}')],["${{c}}$ serait ajouté après l'inverse, pas au dénominateur.","Le dénominateur serait élevé au carré une fois de trop."],{'c':'2..9'},{'c':3},"On calcule d'abord $x^2+{{c}}$, puis on prend l'inverse du résultat.")])
# O3
FP="\n\n$f'(x)=?$"
def der(expr,rep,errs,vs,dr,steps,h,cond=(),dom='sur $\\mathbb{R}$'):
    return V(soit(expr,dom)+FP,vs,[B(rep,*errs)],steps,h,dr,cond)
def puis(u,up,k,upk,vs,dr,cond=()):
    U='\\left('+u+'\\right)'
    return der(U+'^{ {{n}} }',upk+U+'^{ {{eval:n-1}} }',[('{{n}}'+U+'^{ {{eval:n-1}} }',"u′ oublié","Il manque le facteur $u'(x)$ : la dérivée de $u^n$ est $n\\,u'\\,u^{n-1}$."),(upk+U+'^{ {{n}} }','Exposant non baissé',"L'exposant baisse de $1$ : la dérivée de $u^n$ est $n\\,u'\\,u^{n-1}$."),(k+U+'^{ {{eval:n-1}} }','n oublié',"L'exposant ${{n}}$ passe en facteur.")],vs,dr,
     ["$f=u^{ {{n}} }$ avec $u(x)="+u+"$ et $u'(x)="+up+"$.","$f'={{n}}\\,u'\\,u^{ {{eval:n-1}} }$, donc $f'(x)="+upk+U+"^{ {{eval:n-1}} }$."],"Repère $u$, calcule $u'(x)$, puis applique la formule de la dérivée de $u^n$.",cond)
T3="Dériver une fonction composée : cas %d"
M(D,'O3a-deriver-une-puissance',T3%1,"Puissance d'une fonction.",FC,'TSPE-413',2,75,[
 puis(aff,'{{a}}','{{a}}','{{eval:n*a}}',{'a':'2..5;±','b':'1..9;±','n':'3..5'},{'a':-2,'b':3,'n':4}),
 puis('x^2{{b;+}}','2x','2x','{{eval:2*n}}x',{'b':'1..9;±','n':'3..5'},{'b':-3,'n':4}),
 puis('x^2{{b;+}}x{{c;+}}','2x{{b;+}}','\\left(2x{{b;+}}\\right)','{{n}}\\left(2x{{b;+}}\\right)',{'b':'2..6;±','c':'1..9;±','n':'3..5'},{'b':-3,'c':1,'n':4})],LIBRE)
HE="Repère $u$ dans l'exposant, calcule $u'(x)$, puis applique la formule de la dérivée de $"+e+"^u$."
def expo(u,up,vs,dr,cond=()):
    E=ex(u); return der(E,up+E,[(E,"u′ oublié","Il manque le facteur $u'(x)$ : la dérivée de $"+e+"^u$ est $u'"+e+"^u$."),(up,'Exponentielle oubliée',"C'est seulement $u'(x)$ : l'exponentielle reste en facteur.")],vs,dr,
     ["$f="+e+"^u$ avec $u(x)="+u+"$ et $u'(x)="+up.replace("\\left(","").replace("\\right)","")+"$.","$f'=u'"+e+"^u$, donc $f'(x)="+up+E+"$."],HE,cond)
M(D,'O3b-deriver-une-exponentielle',T3%2,"Exponentielle d'une fonction.",FC,'TSPE-413',2,75,[
 expo(aff,'{{a}}',ab,dab),
 expo('{{a}}x^2{{b;+}}','{{eval:2*a}}x',{'a':'2..5;±','b':'1..9;±'},{'a':-2,'b':3}),
 expo('{{a}}x^2{{b;+}}x','\\left({{eval:2*a}}x{{b;+}}\\right)',{'a':'2..4;±','b':'2..9;±'},{'a':-2,'b':3})],LIBRE)
HR="Repère $u$ sous la racine, calcule $u'(x)$, puis applique la formule de la dérivée de $\\sqrt{u}$."
def rac(u,up,rep,sans2,vs,dr,cond=(),dom='sur $\\mathbb{R}$',fin=None):
    R_='\\sqrt{ '+u+' }'; q=lambda n,d='':'\\dfrac{ '+n+' }{ '+d+R_+' }'
    st=["$f=\\sqrt{u}$ avec $u(x)="+u+"$ et $u'(x)="+up+"$.","$f'=\\dfrac{u'}{2\\sqrt{u}}$, donc $f'(x)="+q(up,'2')+("="+rep if fin else '')+"$."]
    return der(R_,rep,[(q('1','2'),"u′ oublié","Il manque $u'(x)$ au numérateur : la dérivée de $\\sqrt{u}$ est $\\dfrac{u'}{2\\sqrt{u}}$."),(q(up),'2 oublié',"Il manque le $2$ au dénominateur : la dérivée de $\\sqrt{u}$ est $\\dfrac{u'}{2\\sqrt{u}}$.")],vs,dr,st,HR,cond,dom)
q1=lambda n,u,d='':'\\dfrac{ '+n+' }{ '+d+'\\sqrt{ '+u+' } }'
M(D,'O3c-deriver-une-racine-carree',T3%3,"Racine carrée d'une fonction.",FC,'TSPE-413',2,75,[
 rac('{{a}}x^2+{{c}}','{{eval:2*a}}x',q1('{{a}}x','{{a}}x^2+{{c}}'),'',{'a':'2..6','c':'1..9'},{'a':3,'c':5},fin=1),
 rac(aff,'{{a}}',q1('{{a}}',aff,'2'),'',{'a':'3|5|7','b':'1..9;±'},{'a':3,'b':-5},['gcd(a,abs(b)) = 1'.replace(' = ',' == ')],dom='sur $\\left]{{eval:-b/a}}\\,;+\\infty\\right[$'),
 rac(e+'^{x}+{{c}}',e+'^{x}',q1(e+'^{x}',e+'^{x}+{{c}}','2'),'',{'c':'1..9'},{'c':3})],LIBRE)
# O4
T4="Dériver un produit ou un quotient avec une composée : cas %d"
HP="C'est un produit : applique $(uv)'=u'v+uv'$, sans oublier que l'un des facteurs est une composée."
PD="La dérivée d'un produit n'est pas le produit des dérivées : $(uv)'=u'v+uv'$."
CO="Le facteur composé est mal dérivé : multiplie par la dérivée de ce qu'il contient."
E1=ex('{{k}}x'); kk='-4|-3|-2|2|3|4'
M(D,'O4a-produit-avec-une-exponentielle',T4%1,"Produit avec une exponentielle.",FC,'TSPE-413',3,120,[
 der('\\left('+aff+'\\right)'+E1,'\\left({{eval:k*a}}x{{eval:a+k*b;+}}\\right)'+E1,[('{{eval:a*k}}'+E1,'Produit des dérivées',PD),('\\left({{a}}x{{eval:a+b;+}}\\right)'+E1,'Composée mal dérivée',CO)],{'a':'2..5;±','b':'1..5;±','k':kk},{'a':2,'b':3,'k':-3},
  ["$u(x)="+aff+"$ et $u'(x)={{a}}$ ; $v(x)="+E1+"$ et $v'(x)={{k}}"+E1+"$.","$f'(x)={{a}}"+E1+"+\\left("+aff+"\\right)\\times{{k;()}}"+E1+"$, soit $f'(x)=\\left({{eval:k*a}}x{{eval:a+k*b;+}}\\right)"+E1+"$."],HP,['a+k*b != 0','a+b != 0']),
 der('x^2'+E1,'\\left({{k}}x^2+2x\\right)'+E1,[('{{eval:2*k}}x'+E1,'Produit des dérivées',PD),('\\left(x^2+2x\\right)'+E1,'Composée mal dérivée',CO)],{'k':kk},{'k':-3},
  ["$u(x)=x^2$ et $u'(x)=2x$ ; $v(x)="+E1+"$ et $v'(x)={{k}}"+E1+"$.","$f'(x)=2x"+E1+"+x^2\\times{{k;()}}"+E1+"$, soit $f'(x)=\\left({{k}}x^2+2x\\right)"+E1+"$."],HP),
 der('x'+ex('{{a}}x^2'),'\\left({{eval:2*a}}x^2+1\\right)'+ex('{{a}}x^2'),[('{{eval:2*a}}x'+ex('{{a}}x^2'),'Produit des dérivées',PD),('\\left(x+1\\right)'+ex('{{a}}x^2'),'Composée mal dérivée',CO)],{'a':'2..5;±'},{'a':-2},
  ["$u(x)=x$ et $u'(x)=1$ ; $v(x)="+ex('{{a}}x^2')+"$ et $v'(x)={{eval:2*a}}x"+ex('{{a}}x^2')+"$.","$f'(x)="+ex('{{a}}x^2')+"+x\\times\\left({{eval:2*a}}x\\right)"+ex('{{a}}x^2')+"$, soit $f'(x)=\\left({{eval:2*a}}x^2+1\\right)"+ex('{{a}}x^2')+"$."],HP)],LIBRE)
P='\\left('+aff+'\\right)'; Pn=P+'^{ {{n}} }'; Pm=P+'^{ {{eval:n-1}} }'
def pp(fac,facd,somme,vs,dr,cond=()):
    return der(fac+Pn,Pn+'{{eval:n*a;+}}'+facd+Pm,[('{{eval:n*a}}'+Pm,'Produit des dérivées',PD),(Pn+'+{{n}}'+facd+Pm,'Composée mal dérivée',CO)],vs,dr,
     ["$u(x)="+facd.replace('\\left(','').replace('\\right)','')+"$ et $u'(x)=1$ ; $v(x)="+Pn+"$ et $v'(x)={{eval:n*a}}"+Pm+"$.","$f'(x)="+Pn+"{{eval:n*a;+}}"+facd+Pm+"$.","On peut factoriser : $f'(x)="+Pm+"\\left("+somme+"\\right)$."],HP,cond)
M(D,'O4b-produit-avec-une-puissance',T4%2,"Produit avec une puissance.",FC,'TSPE-413',3,120,[
 pp('x','x','{{eval:(n+1)*a}}x{{b;+}}',{'a':'2..4;±','b':'1..5;±','n':'3..5'},{'a':2,'b':-3,'n':4}),
 pp('\\left(x{{c;+}}\\right)','\\left(x{{c;+}}\\right)','{{eval:(n+1)*a}}x{{eval:b+n*a*c;+}}',{'a':'2..4;±','b':'1..5;±','c':'1..5;±','n':'3..5'},{'a':2,'b':-3,'c':1,'n':4},['b != a*c'])],LIBRE)
HQ="C'est un quotient : applique $\\left(\\dfrac{u}{v}\\right)'=\\dfrac{u'v-uv'}{v^2}$, sans oublier la composée."
QD="La dérivée d'un quotient n'est pas le quotient des dérivées."
SG="Au numérateur, l'ordre compte : c'est $u'v-uv'$."
def fr(n,d): return '\\dfrac{ '+n+' }{ '+d+' }'
C='x^2+{{c}}'
M(D,'O4c-quotient-avec-une-composee',T4%3,"Quotient avec une composée.",FC,'TSPE-413',3,150,[
 der(fr(E1,'x'),fr('\\left({{k}}x-1\\right)'+E1,'x^2'),[(fr('\\left(1{{eval:-k;+}}x\\right)'+E1,'x^2'),'Signe',SG),(fr('\\left(x-1\\right)'+E1,'x^2'),'Composée mal dérivée',CO),('{{k}}'+E1,'Quotient des dérivées',QD)],{'k':kk},{'k':-3},
  ["$u(x)="+E1+"$ et $u'(x)={{k}}"+E1+"$ ; $v(x)=x$ et $v'(x)=1$.","$f'(x)="+fr("{{k}}x"+E1+"-"+E1,'x^2')+"="+fr('\\left({{k}}x-1\\right)'+E1,'x^2')+"$."],HQ,dom=RE),
 der(fr(E1,C),fr('\\left({{k}}x^2-2x{{eval:k*c;+}}\\right)'+E1,'\\left('+C+'\\right)^2'),[(fr('\\left(x^2-2x+{{c}}\\right)'+E1,'\\left('+C+'\\right)^2'),'Composée mal dérivée',CO),(fr('{{k}}'+E1,'2x'),'Quotient des dérivées',QD)],{'k':kk,'c':'1..9'},{'k':-3,'c':2},
  ["$u(x)="+E1+"$ et $u'(x)={{k}}"+E1+"$ ; $v(x)="+C+"$ et $v'(x)=2x$.","$f'(x)="+fr('{{k}}'+E1+'\\left('+C+'\\right)-2x'+E1,'\\left('+C+'\\right)^2')+"$.","On factorise par l'exponentielle : $f'(x)="+fr('\\left({{k}}x^2-2x{{eval:k*c;+}}\\right)'+E1,'\\left('+C+'\\right)^2')+"$."],HQ),
 der(fr('x','\\left('+C+'\\right)^2'),fr('{{c}}-3x^2','\\left('+C+'\\right)^3'),[(fr('3x^2-{{c}}','\\left('+C+'\\right)^3'),'Signe',SG),(fr('x^2+{{c}}-2x','\\left('+C+'\\right)^3'),'Composée mal dérivée',CO)],{'c':'1..9'},{'c':2},
  ["$u(x)=x$ et $u'(x)=1$ ; $v(x)=\\left("+C+"\\right)^2$ et $v'(x)=4x\\left("+C+"\\right)$.","$f'(x)="+fr('\\left('+C+'\\right)^2-4x^2\\left('+C+'\\right)','\\left('+C+'\\right)^4')+"$.","On simplifie par $"+C+"$ : $f'(x)="+fr('{{c}}-3x^2','\\left('+C+'\\right)^3')+"$."],HQ)],LIBRE)
# O5
C5=choix(["la dérivée d'une somme","la dérivée d'un produit","la dérivée d'un quotient","la dérivée d'une fonction composée"],fixe=True)
LB=['Somme','Produit','Quotient','Composée']
def meth(j,liste):
    r=[]
    for f,m,vs,dr,ph,*o in liste:
        r.append(V("On veut dériver la fonction définie "+(o[0] if o else 'sur $\\mathbb{R}$')+" par $f(x)="+f+"$.\n\nLa première formule à utiliser est :\n\n"+C5,vs,[B(str(j),*[(str(k),LB[k],m[k]) for k in range(4) if k!=j])],[ph],"Imagine que tu calcules $f(2)$ : quelle est la dernière opération ?",dr))
    return r
ns="La dernière opération n'est pas une addition ni une soustraction."; np_="La dernière opération n'est pas une multiplication."; nq="La dernière opération n'est pas une division."; nc="Il y a bien une composée dans l'expression, mais ce n'est pas la dernière opération."
W={0:ns,1:np_,2:nq,3:nc}; T5="Choisir la formule pour dériver avec une composée : cas %d"
v2={'a':'2..9','b':'2..9'}; d2={'a':3,'b':5}
M(D,'O5a-formule-somme',T5%1,"Réponse : somme.",FC,'TSPE-413',2,40,meth(0,[
 ('{{a}}x^2+'+ex('{{b}}x'),W,v2,d2,"On ajoute ${{a}}x^2$ et $"+ex('{{b}}x')+"$ : c'est une somme. L'exponentielle se dérive ensuite comme une composée."),
 ('\\left(x^2+{{a}}\\right)^3-{{b}}x',W,v2,d2,"On soustrait ${{b}}x$ en dernier : c'est une somme. La puissance se dérive ensuite comme une composée."),
 ('\\sqrt{x^2+{{a}}}+{{b}}x',W,v2,d2,"On ajoute ${{b}}x$ en dernier : c'est une somme. La racine carrée se dérive ensuite comme une composée.")]))
M(D,'O5b-formule-produit',T5%2,"Réponse : produit.",FC,'TSPE-413',2,40,meth(1,[
 ('\\left({{a}}x+{{b}}\\right)'+ex('-x^2'),W,v2,d2,"On multiplie ${{a}}x+{{b}}$ par une exponentielle : c'est un produit. L'exponentielle se dérive ensuite comme une composée."),
 ('x\\sqrt{x^2+{{a}}}',W,{'a':'2..9'},{'a':3},"On multiplie $x$ par une racine carrée : c'est un produit. La racine carrée se dérive ensuite comme une composée."),
 ('\\left(x^2+{{a}}\\right)^3'+e+'^x',W,{'a':'2..9'},{'a':3},"On multiplie une puissance par $"+e+"^x$ : c'est un produit. La puissance se dérive ensuite comme une composée.")]))
M(D,'O5c-formule-quotient',T5%3,"Réponse : quotient.",FC,'TSPE-413',2,40,meth(2,[
 (fr(ex('{{a}}x'),'x^2+{{b}}'),W,v2,d2,"On divise une exponentielle par $x^2+{{b}}$ : c'est un quotient. L'exponentielle se dérive ensuite comme une composée."),
 (fr('{{a}}x+{{b}}','\\left(x^2+1\\right)^3'),W,v2,d2,"On divise ${{a}}x+{{b}}$ par une puissance : c'est un quotient. La puissance se dérive ensuite comme une composée."),
 (fr('x','\\sqrt{x^2+{{a}}}'),W,{'a':'2..9'},{'a':3},"On divise $x$ par une racine carrée : c'est un quotient. La racine carrée se dérive ensuite comme une composée.")]))
Z={0:"Il y a bien une somme dans l'expression, mais ce n'est pas la dernière opération.",1:"Il n'y a pas de multiplication en dernier : on applique une fonction au résultat d'une autre.",2:"Il n'y a pas de division en dernier : on applique une fonction au résultat d'une autre."}
M(D,'O5d-formule-composee',T5%4,"Réponse : fonction composée.",FC,'TSPE-413',2,40,meth(3,[
 (ex('{{a}}x^2+{{b}}x'),Z,v2,d2,"On calcule ${{a}}x^2+{{b}}x$, puis son exponentielle : c'est une composée."),
 ('\\left({{a}}x^2+{{b}}\\right)^4',Z,v2,d2,"On calcule ${{a}}x^2+{{b}}$, puis on élève à la puissance $4$ : c'est une composée."),
 ('\\sqrt{x^2+{{a}}x+{{b}}}',Z,{'a':'2..4','b':'5..9'},{'a':3,'b':5},"On calcule $x^2+{{a}}x+{{b}}$, puis sa racine carrée : c'est une composée."),
 ('\\left(x'+e+'^{x}+{{a}}\\right)^2',{**Z,1:"Il y a bien un produit dans l'expression, mais la dernière opération est le carré."},{'a':'2..9'},{'a':3},"On calcule $x"+e+"^x+{{a}}$, puis on l'élève au carré : c'est une composée.")]))
