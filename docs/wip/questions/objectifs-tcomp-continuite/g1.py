from lib import *
# Limites (O6) et exponentielle (O9, O10)
def interp(txt,fx,a,errs,ch,ms,vs,steps,h,v='x',to='+\\infty',cond=()):
    q=lim(to,v,fx) if to else fx
    return V(txt+"\n\n"+q+"\n\nCela signifie que :\n\n"+choix(ch),vs,[B(a,*errs),B('0',*[(str(i+1),l,m) for i,(l,m) in enumerate(ms)])],steps,h,{},cond)
AUG=('Limite infinie',"Une limite infinie voudrait dire cela : relis la limite que tu as trouvée.")
M('limites','O6b-interpreter-quotient',"Interpréter une limite : cas 3","Coût moyen, dilution : quotient, sans forme indéterminée.",'Limites de fonctions','TCOMP-378',2,75,[
 interp("Une entreprise fabrique des jouets. Quand elle en fabrique $x$, le coût moyen d'un jouet est égal à $C(x)={{a}}+\\dfrac{ {{b}} }{x}$ euros.",'C(x)','{{a}}',
  [('0','Constante oubliée',"C'est le quotient qui tend vers $0$ : il reste ${{a}}$."),(PI,'Quotient',"Un nombre fixe divisé par un nombre de plus en plus grand tend vers $0$.")],
  ["pour une très grosse production, un jouet coûte environ ${{a}}$ euros","pour une très grosse production, un jouet ne coûte presque rien","le coût moyen d'un jouet augmente sans limite","la production totale coûte environ ${{a}}$ euros"],
  [('Limite nulle',"Le coût moyen se rapproche de ${{a}}$ euros, pas de $0$."),AUG,('Coût total',"$C(x)$ est le coût moyen d'un seul jouet, pas le coût total.")],
  {'a':'2..12','n':'3..30','b':'eval:100*n'},["Quand $x$ tend vers $+\\infty$, le quotient tend vers $0$, donc $C(x)$ tend vers ${{a}}$.","Pour une très grosse production, les frais fixes sont partagés entre tous les jouets : chacun coûte environ ${{a}}$ euros."],"Que devient ${{b}}$ divisé par un nombre très grand ?"),
 interp("On verse $x$ centilitres d'eau dans un verre de sirop. La concentration en sucre, en grammes par centilitre, est alors $C(x)=\\dfrac{ {{a}} }{x+{{b}}}$.",'C(x)','0',
  [('{{eval:a/b}}','Valeur en 0',"C'est la concentration avant d'ajouter de l'eau : ici, $x$ tend vers $+\\infty$."),(PI,'Dénominateur',"C'est le dénominateur qui tend vers $+\\infty$, pas le quotient.")],
  ["avec beaucoup d'eau, la boisson n'est presque plus sucrée","avec beaucoup d'eau, la boisson est de plus en plus sucrée","la concentration en sucre ne change pas quand on ajoute de l'eau","il n'y a plus d'eau dans le verre"],
  [AUG,('Constante',"La concentration change : elle se rapproche de $0$."),('Mauvaise grandeur',"$C(x)$ est la concentration en sucre, pas la quantité d'eau.")],
  {'a':'12..60','b':'5..12'},["Le dénominateur tend vers $+\\infty$, donc $C(x)$ tend vers $0$.","Avec beaucoup d'eau, la concentration en sucre devient presque nulle : la boisson n'est presque plus sucrée."],"Que devient ${{a}}$ divisé par un nombre très grand ?"),
 interp("Un atelier fabrique $x$ litres de peinture par jour, avec $x>0$. Le coût moyen d'un litre, en euros, est $C(x)={{a}}+\\dfrac{ {{b}} }{x}$.","Quand $x$ tend vers $0$, $C(x)$ tend vers $?$.",PI,
  [('{{a}}','Mauvais côté',"C'est la limite pour une très grosse production. Ici, on divise par un nombre très proche de $0$."),('0','Quotient',"Diviser par un nombre positif très proche de $0$ donne un nombre très grand.")],
  ["pour une toute petite production, un litre coûte extrêmement cher","pour une toute petite production, un litre ne coûte presque rien","pour une toute petite production, un litre coûte environ ${{a}}$ euros","quand l'atelier ne produit rien, il ne dépense rien"],
  [('Limite nulle',"Le coût moyen devient très grand, pas très petit."),('Mauvais côté',"C'est ce qui se passe pour une très grosse production."),('Coût total',"$C(x)$ est le coût moyen d'un litre, pas la dépense totale.")],
  {'a':'2..12','n':'3..30','b':'eval:10*n'},["Quand $x$ est positif et tend vers $0$, le quotient tend vers $+\\infty$, donc $C(x)$ aussi.","Pour une toute petite production, les frais fixes sont partagés entre très peu de litres : chacun coûte extrêmement cher."],"Calcule ${{b}}$ divisé par $0{,}1$, puis par $0{,}01$ : que se passe-t-il ?",to=None),
 interp("La carte d'une piscine coûte ${{b}}$ euros par an ; avec elle, chaque entrée coûte ${{a}}$ euros. Pour $x$ entrées dans l'année, le prix moyen d'une entrée est $P(x)=\\dfrac{ {{b}} }{x}+{{a}}$.",'P(x)','{{a}}',
  [('0','Constante oubliée',"C'est le quotient qui tend vers $0$ : il reste ${{a}}$."),('{{eval:a+b}}','Valeur en 1',"C'est le prix pour une seule entrée : ici, $x$ tend vers $+\\infty$.")],
  ["en venant très souvent, on paie environ ${{a}}$ euros par entrée","en venant très souvent, on ne paie presque plus rien par entrée","le prix moyen d'une entrée augmente sans limite","dans l'année, on paie environ ${{a}}$ euros en tout"],
  [('Limite nulle',"Le prix moyen se rapproche de ${{a}}$ euros, pas de $0$."),AUG,('Prix total',"$P(x)$ est le prix moyen d'une seule entrée, pas la dépense de l'année.")],
  {'a':'2..6','b':'20..60'},["Quand $x$ tend vers $+\\infty$, le quotient tend vers $0$, donc $P(x)$ tend vers ${{a}}$.","En venant très souvent, le prix de la carte est partagé entre toutes les entrées : chacune revient à environ ${{a}}$ euros."],"Que devient ${{b}}$ divisé par un nombre très grand ?"),
])
# O9, O10
HQ="Écris d'abord le membre de gauche avec une seule exponentielle : %s."
E1='\\mathrm{e}^{ {{m}}x }\\times\\mathrm{e}^{ {{a}} }'; D1='\\mathrm{e}^{ {{c}}x{{b;+}} }'
E2='\\dfrac{ \\mathrm{e}^{ {{m}}x } }{ \\mathrm{e}^{ {{c}}-x } }'; D2='\\mathrm{e}^{ {{d}} }'
E3='\\left(\\mathrm{e}^{ x{{a;+}} }\\right)^{ {{n}} }'; D3='\\mathrm{e}^{ {{p}}x{{b;+}} }'
h1,h2,h3=HQ%"dans un produit, les exposants s'ajoutent",HQ%"dans un quotient, les exposants se soustraient",HQ%"pour une puissance, on multiplie l'exposant"
R1,R2,R3='(b-a)/(m-c)','(c+d)/(m+1)','(b-n*a)/(n-p)'
V1={'m':'2..7','a':'2..9;±','c':'2..6;±','b':'1..9;±'}; C1=['abs(m-c) > 1','b != a','a+b != 0']
V2={'m':'2..6','c':'2..9','d':'1..9;±'}; C2=['c+d != 0','c != d']
V3={'n':'2..5','a':'1..5;±','p':'-4..7','b':'1..9;±'}; C3=['p != 0','p != 1','p != -1','n != p','b != n*a','abs(n-p) > 1']
s1=lambda r:["Le membre de gauche est égal à $\\mathrm{e}^{ {{m}}x{{a;+}} }$.","On compare les exposants : ${{m}}x{{a;+}}%s {{c}}x{{b;+}}$, soit ${{eval:m-c}}x%s {{eval:b-a}}$."%(r,r)]
s2=lambda r:["Le membre de gauche est égal à $\\mathrm{e}^{ {{eval:m+1}}x-{{c}} }$, car ${{m}}x-({{c}}-x)={{eval:m+1}}x-{{c}}$.","On compare les exposants : ${{eval:m+1}}x-{{c}}%s {{d}}$, soit ${{eval:m+1}}x%s {{eval:c+d}}$."%(r,r)]
s3=lambda r:["Le membre de gauche est égal à $\\mathrm{e}^{ {{n}}x{{eval:n*a;+}} }$.","On compare les exposants : ${{n}}x{{eval:n*a;+}}%s {{p}}x{{b;+}}$, soit ${{eval:n-p}}x%s {{eval:b-n*a}}$."%(r,r)]
SG="En passant dans l'autre membre, un nombre change de signe."
def acc(r): return '\\left\\{ {{eval:%s}} \\right\\}'%r
def eq(g,d,r,vs,cond,st,h,errs): return V('$$'+g+'='+d+'$$\n\n$S=?$',vs,[S(acc(r),*[(acc(x),l,m) for x,l,m in errs])],st('=')+["La solution est ${{eval:%s}}$."%r],h,{},cond)
EXA=('(b-a-n)/(1-p)','Exposants ajoutés',"Pour une puissance d'exponentielle, on multiplie l'exposant par ${{n}}$, on ne l'ajoute pas.")
EXN=('(b-a)/(n-p)','Exposant à moitié multiplié',"C'est tout l'exposant $x{{a;+}}$ qui est multiplié par ${{n}}$.")
EXM=('(c+d)/(m-1)','Signe de x',"Tu soustrais tout l'exposant du dénominateur : soustraire $-x$, c'est ajouter $x$.")
EXC=('(d-c)/(m+1)','Signe de c',SG)
EXS=('(b+a)/(m-c)','Signe de a',SG)
EX='Fonction exponentielle > équations et inéquations'
M('exponentielle','O9e-equation-regrouper-avant',"Résoudre une équation avec des exponentielles : cas 5","Produit, quotient ou puissance à regrouper avant de résoudre.",EX,'TCOMP-237',2,90,[
 eq(E1,D1,R1,V1,C1+['m*a != c'],s1,h1,[EXS,('b/(m*a-c)','Exposants multipliés',"Dans un produit d'exponentielles, les exposants s'ajoutent, ils ne se multiplient pas.")]),
 eq(E2,D2,R2,V2,C2,s2,h2,[EXM,EXC]),
 eq(E3,D3,R3,V3,C3,s3,h3,[EXN,EXA])],consigne='Résous.')
def dem(c,r,sens,large):
    a,b=(']-\\infty;{{eval:%s}}'%r+(']' if large else '[')),(('[' if large else ']')+'{{eval:%s}};+\\infty['%r)
    if sens=='>': a,b=b,a
    return '{{if:%s>0|%s|%s}}'%(c,a,b) if c else a
OPS={'\\leqslant':('<',1,'\\geqslant'),'\\geqslant':('>',1,'\\leqslant'),'<':('<',0,'>'),'>':('>',0,'<')}
def ineq(g,d,op,c,cf,r,vs,cond,st,h,errs):
    s,l,inv=OPS[op]; o='<' if s=='>' else '>'
    fin="On divise par ${{eval:%s}}$, qui est positif : $x%s {{eval:%s}}$."%(cf,op,r) if not c else "On divise par ${{eval:%s}}$, qui est {{if:%s>0|positif|négatif : le sens change}}. Donc $x{{if:%s>0|%s|%s}} {{eval:%s}}$."%(cf,c,c,op,inv,r)
    return V('$$'+g+op+' '+d+'$$\n\n$S=?$',vs,[S(dem(c,r,s,l),(dem(c,r,o,l),'Sens',"Vérifie le sens : il change seulement quand on divise par un nombre négatif."),(dem(c,r,s,not l),'Borne',"L'inégalité est large : la borne est comprise." if l else "L'inégalité est stricte : la borne est exclue."),*[(dem(c,x,s,l),lb,m) for x,lb,m in errs])],
      st(op)+[fin],h+" L'exponentielle est strictement croissante : les exposants sont dans le même ordre.",{},cond)
M('exponentielle','O10d-inequation-regrouper-avant',"Résoudre une inéquation avec des exponentielles : cas 4","Produit, quotient ou puissance à regrouper avant de résoudre.",EX,'TCOMP-344',3,105,[
 ineq(E1,D1,'\\leqslant','m-c','m-c',R1,{**V1,'c':'2..9'},C1,s1,h1,[EXS]),
 ineq(E2,D2,'<',None,'m+1',R2,V2,C2,s2,h2,[EXM]),
 ineq(E3,D3,'\\geqslant','n-p','n-p',R3,V3,C3,s3,h3,[EXN])],consigne='Résous.')
