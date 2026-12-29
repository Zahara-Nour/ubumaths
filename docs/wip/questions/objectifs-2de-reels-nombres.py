from objectifs_2de_reels_commun import *
D='nombres'
NN='Ensembles > Ensembles de nombres > ℕ, ℤ, 𝔻, ℚ, ℝ'
IR='Ensembles > Ensembles de nombres > nombres irrationnels'
ENS=["$\\mathbb{N}$","$\\mathbb{Z}$","$𝔻$","$\\mathbb{Q}$","$\\mathbb{R}$"]
DEC={'blankDefaults':{'acceptDecimal':True}}
T5="Soit $x=%s$.\n\nÀ quels ensembles le nombre $x$ appartient-il ?\n\n"+ch(*ENS,plusieurs=True).replace('plusieurs: oui\n','plusieurs: oui\nmelanger: non\n')
T6="Soit $x=%s$.\n\nLe plus petit ensemble de nombres qui contient $x$ est :\n\n"+ch(*ENS)
hf="Simplifie d'abord la fraction. Est-ce un entier ? Sinon, regarde les facteurs premiers du dénominateur."
hr="Le nombre sous la racine est-il le carré d'un entier ? Regarde aussi le signe."
M5={0:('ℕ à tort',"Un entier naturel est un entier positif ou nul : ce n'est pas le cas ici."),1:('ℤ à tort',"Ce nombre n'est pas un entier."),2:('𝔻 à tort',"L'écriture décimale de ce nombre ne s'arrête pas."),3:('ℚ à tort',"Ce nombre ne s'écrit pas comme quotient de deux entiers.")}
def tous(x,vars,ex,k,steps,h,cond=()):
    good=';'.join(map(str,range(k,5)))
    return V(T5%x,vars,ex,[(good,{},[(str(j),M5[j][0],M5[j][1],str(j)+';'+good) for j in range(k)])],[good],steps,h,cond)
NM=['\\mathbb{N}','\\mathbb{Z}','𝔻','\\mathbb{Q}','\\mathbb{R}']
def petit(x,vars,ex,k,steps,h,cond=()):
    er=[]
    for j in range(5):
        if j==k: continue
        er.append((str(j),'Ensemble trop grand' if j>k else 'Ensemble trop petit',"Ce nombre est bien dans cet ensemble, mais un ensemble plus petit le contient aussi." if j>k else M5[j][1],str(j)))
    return V(T6%x,vars,ex,[(str(k),{},er)],[str(k)],steps,h,cond)
sg='{{if:s==1|-}}'
vd={'s':'0|1','q':'4|5|8|20|25','p':'1..39'}; vq={'s':'0|1','q':'3|6|7|9|11','p':'1..39'}
fr=sg+'\\dfrac{ {{p}} }{ {{q}} }'
sd="La fraction est irréductible et ${{q}}$ n'a que des facteurs premiers égaux à $2$ ou $5$ : $x={{if:s==1|-}}{{eval:p/q;d}}$."
sq="La fraction est irréductible et ${{q}}$ a un facteur premier autre que $2$ et $5$ : l'écriture décimale de $x$ ne s'arrête pas."
modele(D,'O5a-fraction-non-entiere','Trouver tous les ensembles de nombres auxquels un nombre appartient : cas 1',"Fraction qui n'est pas un entier, décimale ou non.",NN,'2-247',[
 tous(fr,vd,{'s':0,'q':4,'p':7},2,[sd,"$x$ est décimal, donc aussi rationnel et réel : $𝔻$, $\\mathbb{Q}$ et $\\mathbb{R}$."],hf,['gcd(p,q) == 1']),
 tous(fr,vq,{'s':0,'q':3,'p':5},3,[sq,"$x$ est rationnel et réel : $\\mathbb{Q}$ et $\\mathbb{R}$."],hf,['gcd(p,q) == 1'])])
vk={'k':'2..9','q':'3..9','p':'eval:(k)*(q)'};xk={'k':3,'q':4,'p':12}
modele(D,'O5b-fraction-egale-a-un-entier','Trouver tous les ensembles de nombres auxquels un nombre appartient : cas 2','Fraction qui se simplifie en un entier.',NN,'2-248',[
 tous('-\\dfrac{ {{p}} }{ {{q}} }',vk,xk,1,["$x=-{{k}}$ : c'est un entier négatif.","$x$ est dans $\\mathbb{Z}$, $𝔻$, $\\mathbb{Q}$ et $\\mathbb{R}$, mais pas dans $\\mathbb{N}$."],hf),
 tous('\\dfrac{ {{p}} }{ {{q}} }',vk,xk,0,["$x={{k}}$ : c'est un entier naturel.","$\\mathbb{N}$ est inclus dans tous les autres : $x$ est dans les cinq ensembles."],hf)])
vr={'k':'2..12','n':'eval:(k)*(k)'};xr={'k':7,'n':49}; vs={'n':'2|3|5|6|7|8|10|11|13|15|17|19'}
ra='\\sqrt{ {{n}} }'
s4="${{n}}$ n'est pas le carré d'un entier : $\\sqrt{ {{n}} }$ est irrationnel."
modele(D,'O5c-racine-carree','Trouver tous les ensembles de nombres auxquels un nombre appartient : cas 3',"Racine carrée, d'un carré parfait ou non.",NN,'2-243',[
 tous(ra,vr,xr,0,["$x={{k}}$, car ${{k}}^2={{n}}$ : c'est un entier naturel.","$\\mathbb{N}$ est inclus dans tous les autres : $x$ est dans les cinq ensembles."],hr),
 tous(ra,vs,{'n':7},4,[s4,"$x$ est seulement dans $\\mathbb{R}$."],hr),
 tous('-'+ra,vr,xr,1,["$x=-{{k}}$, car ${{k}}^2={{n}}$ : c'est un entier négatif.","$x$ est dans $\\mathbb{Z}$, $𝔻$, $\\mathbb{Q}$ et $\\mathbb{R}$, mais pas dans $\\mathbb{N}$."],hr)])
modele(D,'O6a-fraction','Trouver le plus petit ensemble de nombres qui contient un nombre : cas 1','Une fraction.',NN,'2-248',[
 petit(fr,vd,{'s':0,'q':4,'p':7},2,[sd,"Le plus petit ensemble qui contient $x$ est $𝔻$."],hf,['gcd(p,q) == 1']),
 petit(fr,vq,{'s':0,'q':3,'p':5},3,[sq,"Le plus petit ensemble qui contient $x$ est $\\mathbb{Q}$."],hf,['gcd(p,q) == 1']),
 petit('-\\dfrac{ {{p}} }{ {{q}} }',vk,xk,1,["$x=-{{k}}$ : c'est un entier négatif.","Le plus petit ensemble qui contient $x$ est $\\mathbb{Z}$."],hf)])
modele(D,'O6b-racine-carree','Trouver le plus petit ensemble de nombres qui contient un nombre : cas 2','Une racine carrée.',NN,'2-243',[
 petit(ra,vr,xr,0,["$x={{k}}$, car ${{k}}^2={{n}}$ : c'est un entier naturel.","Le plus petit ensemble qui contient $x$ est $\\mathbb{N}$."],hr),
 petit(ra,vs,{'n':7},4,[s4,"Le plus petit ensemble qui contient $x$ est $\\mathbb{R}$."],hr),
 petit('-'+ra,vr,xr,1,["$x=-{{k}}$, car ${{k}}^2={{n}}$ : c'est un entier négatif.","Le plus petit ensemble qui contient $x$ est $\\mathbb{Z}$."],hr)])
hc="Calcule d'abord $x$, puis regarde le résultat, pas les nombres de départ."
modele(D,'O6c-resultat-d-un-calcul','Trouver le plus petit ensemble de nombres qui contient un nombre : cas 3',"Le résultat d'un calcul.",NN,'2-243',[
 petit('\\dfrac{ {{a}} }{ {{q}} }+\\dfrac{ {{b}} }{ {{q}} }',{'q':'3|7|9','k':'2..4','a':'1..8','b':'eval:(k)*(q)-(a)'},{'q':3,'k':2,'a':2,'b':4},0,["$x=\\dfrac{ {{eval:(a)+(b)}} }{ {{q}} }={{k}}$ : c'est un entier naturel.","Le plus petit ensemble qui contient $x$ est $\\mathbb{N}$."],hc,['gcd(a,q) == 1','b > 0']),
 petit('\\sqrt{ {{k}} }\\times\\sqrt{ {{k}} }',{'k':'2|3|5|6|7|10|11'},{'k':5},0,["$x=\\left(\\sqrt{ {{k}} }\\right)^2={{k}}$ : c'est un entier naturel.","Le plus petit ensemble qui contient $x$ est $\\mathbb{N}$."],hc),
 petit('\\dfrac{ {{a}} }{ {{q}} }-\\dfrac{ {{b}} }{ {{q}} }',{'q':'3|7|9','k':'1..4','a':'1..8','b':'eval:(k)*(q)+(a)'},{'q':3,'k':2,'a':2,'b':8},1,["$x=\\dfrac{ {{eval:(a)-(b)}} }{ {{q}} }=-{{k}}$ : c'est un entier négatif.","Le plus petit ensemble qui contient $x$ est $\\mathbb{Z}$."],hc,['gcd(a,q) == 1']),
 petit('\\dfrac{ {{a}} }{ {{q}} }+\\dfrac{ {{b}} }{ {{q}} }',{'q':'6|12','k':'1|3|5|7','m':'eval:(k)*(q)/2','a':'1|5|7|11','b':'eval:(m)-(a)'},{'q':6,'k':3,'m':9,'a':5,'b':4},2,["$x=\\dfrac{ {{m}} }{ {{q}} }=\\dfrac{ {{k}} }{2}={{eval:k/2;d}}$ : c'est un décimal qui n'est pas entier.","Le plus petit ensemble qui contient $x$ est $𝔻$."],hc,['b > 0'])])
def fz(n,d): return '$\\dfrac{ %s }{ %s }$'%(n,d)
m7="Le dénominateur de la fraction irréductible a un facteur premier autre que 2 et 5."
h7="Une fraction irréductible est un nombre décimal si son dénominateur n'a que des facteurs premiers égaux à 2 ou 5."
h7b="Simplifie chaque fraction avant de regarder son dénominateur."
def coche(vars,ex,opts,ok,steps,h,cond=()):
    g=';'.join(map(str,ok)); bad=[j for j in range(len(opts)) if j not in ok]
    return V("Coche tous les nombres décimaux.\n\n"+ch(*opts,plusieurs=True),vars,ex,[(g,{},[(str(j),'Fraction non décimale cochée',m7,';'.join(map(str,sorted(ok+[j])))) for j in bad])],[g],steps,h,cond)
modele(D,'O7a-fractions-irreductibles','Dire si une fraction est un nombre décimal : cas 1','Fractions irréductibles.',NN,'2-247',[
 coche({'a':'1|3|5|7|9|11','b':'2|3|4|6|7|9','c':'1|2|4|5|7|8','d':'1|5|7|11|13','f':'1|2|3|4|5|6'},{'a':3,'b':7,'c':4,'d':5,'f':2},
  [fz('{{a}}','8'),fz('{{b}}','25'),fz('{{c}}','3'),fz('{{d}}','6'),fz('{{f}}','7')],[0,1],["$8=2^3$ et $25=5^2$ : $\\dfrac{ {{a}} }{8}={{eval:a/8;d}}$ et $\\dfrac{ {{b}} }{25}={{eval:b/25;d}}$ sont des nombres décimaux.","$3$, $6=2\\times3$ et $7$ ont un facteur premier autre que $2$ et $5$ : les trois autres ne sont pas des nombres décimaux."],h7),
 coche({'a':'1|3|7|9|11|13','b':'1|2|4|5|7|8','c':'1|3|5|7|9','d':'1|5|7|11','f':'1|2|4|7|8','g':'1|2|3|4|6|7'},{'a':7,'b':5,'c':3,'d':7,'f':4,'g':6},
  [fz('{{a}}','20'),fz('{{b}}','9'),fz('{{c}}','4'),fz('{{d}}','12'),fz('{{f}}','15'),fz('{{g}}','5')],[0,2,5],["$20=2^2\\times5$, $4=2^2$ et $5$ n'ont que des facteurs premiers égaux à $2$ ou $5$ : ces trois fractions sont des nombres décimaux.","$9$, $12$ et $15$ ont le facteur premier $3$ : les trois autres ne sont pas des nombres décimaux."],h7)],delay=90)
modele(D,'O7b-fractions-a-simplifier','Dire si une fraction est un nombre décimal : cas 2','Fractions à simplifier d\'abord.',NN,'2-247',[
 coche({'a':'1|2|4','b':'1|2|4','c':'1|3|5','d':'1|2|5'},{'a':2,'b':2,'c':3,'d':2},
  [fz('{{eval:3*(a)}}','15'),fz('{{eval:5*(b)}}','15'),fz('{{eval:3*(c)}}','12'),fz('{{eval:4*(d)}}','12')],[0,2],["$\\dfrac{ {{eval:3*(a)}} }{15}=\\dfrac{ {{a}} }{5}$ et $\\dfrac{ {{eval:3*(c)}} }{12}=\\dfrac{ {{c}} }{4}$ : ce sont des nombres décimaux.","$\\dfrac{ {{eval:5*(b)}} }{15}=\\dfrac{ {{b}} }{3}$ et $\\dfrac{ {{eval:4*(d)}} }{12}=\\dfrac{ {{d}} }{3}$ : ce ne sont pas des nombres décimaux."],h7b),
 coche({'a':'1|3|5','b':'1..6','c':'1|3|5|7','d':'1|2|4'},{'a':3,'b':3,'c':3,'d':2},
  [fz('{{eval:7*(a)}}','14'),fz('{{eval:2*(b)}}','14'),fz('{{eval:3*(c)}}','24'),fz('{{eval:8*(d)}}','24')],[0,2],["$\\dfrac{ {{eval:7*(a)}} }{14}=\\dfrac{ {{a}} }{2}$ et $\\dfrac{ {{eval:3*(c)}} }{24}=\\dfrac{ {{c}} }{8}$ : ce sont des nombres décimaux.","$\\dfrac{ {{eval:2*(b)}} }{14}=\\dfrac{ {{b}} }{7}$ et $\\dfrac{ {{eval:8*(d)}} }{24}=\\dfrac{ {{d}} }{3}$ : ce ne sont pas des nombres décimaux."],h7b)],delay=90)
NR={'status':'unoptimal_form','constraintViolations':['reducedFractions']}
A8="Donne le résultat sous la forme d'une fraction irréductible.\n\n$%s=?$"
h8="Lis le nombre : combien de dixièmes, de centièmes ou de millièmes ? Écris la fraction, puis simplifie-la."
F='\\frac{ {{p}} }{ {{q}} }'
v8={'a':'1..9','b':'2|4|5|6|8','n':'eval:10*(a)+(b)','g':'eval:gcd(n,10)','p':'eval:(n)/(g)','q':'eval:10/(g)'}
x8={'a':2,'b':4,'n':24,'g':2,'p':12,'q':5}
s8="${{a}}{,}{{b}}=\\dfrac{ {{n}} }{10}$, et on simplifie par ${{g}}$ : $\\dfrac{ {{p}} }{ {{q}} }$."
e8=lambda s,sc:[(s+'\\frac{ {{n}} }{100}','Dénominateur 100',"Il y a un seul chiffre après la virgule : ce sont des dixièmes.",sc+'\\frac{24}{100}'),(s+'\\frac{ {{b}} }{10}','Partie entière oubliée',"Tu as gardé seulement les chiffres après la virgule.",sc+'\\frac{4}{10}')]
modele(D,'O8a-un-chiffre-apres-la-virgule',"Écrire un nombre décimal sous la forme d'une fraction irréductible : cas 1",'Un chiffre après la virgule, signe compris.',NN,'2-248',[
 V("Écris $-{{a}}{,}{{b}}$ sous la forme d'une fraction irréductible.\n\n$-{{a}}{,}{{b}}=?$",v8,x8,[('-'+F,{},[(F,'Signe oublié',"Ta fraction est positive : garde le signe du nombre.",'\\frac{12}{5}'),*e8('-','-')])],['-\\frac{12}{5}'],["Le signe reste devant la fraction.",s8.replace('${{a}}','$-{{a}}').replace('=\\dfrac','=-\\dfrac').replace(': $\\dfrac',': $-\\dfrac')],h8,extra=[('non simplifiée',['-\\frac{24}{10}'],NR)]),
 V("Écris ${{a}}{,}{{b}}$ sous la forme d'une fraction irréductible.\n\n${{a}}{,}{{b}}=?$",v8,x8,[(F,{},e8('',''))],['\\frac{12}{5}'],[s8],h8,extra=[('non simplifiée',['\\frac{24}{10}'],NR)])])
v9={'c':'1..9','d':'2|4|5|6|8','n':'eval:10*(c)+(d)','g':'eval:gcd(n,1000)','p':'eval:(n)/(g)','q':'eval:1000/(g)'}
x9={'c':7,'d':5,'n':75,'g':25,'p':3,'q':40}
v10={'a':'1..9','d':'2|4|5|6|8','n':'eval:100*(a)+(d)','g':'eval:gcd(n,100)','p':'eval:(n)/(g)','q':'eval:100/(g)'}
x10={'a':3,'d':4,'n':304,'g':4,'p':76,'q':25}
modele(D,'O8b-avec-un-zero',"Écrire un nombre décimal sous la forme d'une fraction irréductible : cas 2",'Deux ou trois chiffres après la virgule, avec un zéro.',NN,'2-248',[
 V("Écris $0{,}0{{c}}{{d}}$ sous la forme d'une fraction irréductible.\n\n$0{,}0{{c}}{{d}}=?$",v9,x9,[(F,{},[('\\frac{ {{n}} }{100}','Zéro oublié',"Compte tous les chiffres après la virgule, le zéro compris.",'\\frac{75}{100}')])],['\\frac{3}{40}'],["Il y a trois chiffres après la virgule, ce sont des millièmes : $0{,}0{{c}}{{d}}=\\dfrac{ {{n}} }{1000}$.","On simplifie par ${{g}}$ : $\\dfrac{ {{p}} }{ {{q}} }$."],h8),
 V("Écris ${{a}}{,}0{{d}}$ sous la forme d'une fraction irréductible.\n\n${{a}}{,}0{{d}}=?$",v10,x10,[(F,{},[('\\frac{ {{eval:10*(a)+(d)}} }{10}','Zéro oublié',"Compte tous les chiffres après la virgule, le zéro compris.",'\\frac{34}{10}'),('\\frac{ {{d}} }{100}','Partie entière oubliée',"Tu as gardé seulement les chiffres après la virgule.",'\\frac{4}{100}')])],['\\frac{76}{25}'],["Il y a deux chiffres après la virgule, ce sont des centièmes : ${{a}}{,}0{{d}}=\\dfrac{ {{n}} }{100}$.","On simplifie par ${{g}}$ : $\\dfrac{ {{p}} }{ {{q}} }$."],h8)])
RI="\n\nCette longueur est un nombre :\n\n"+ch('rationnel','irrationnel')
def nat(k): return (str(k),{},[(str(1-k),'Nature du nombre',"Un nombre rationnel s'écrit comme quotient de deux entiers. Est-ce le cas ici ?",str(1-k))])
TR="Dans un triangle rectangle, les côtés de l'angle droit mesurent ${{a}}$ cm et ${{b}}$ cm.\n\nLa longueur exacte de l'hypoténuse, en cm, est $?$."+RI
hp="Utilise le théorème de Pythagore. Le nombre sous la racine est-il le carré d'un entier ?"
def hyp(a,b,xa,xb):
    n=xa*xa+xb*xb
    return V(TR,{'a':a,'b':b,'n':'eval:(a)^2+(b)^2'},{'a':xa,'b':xb,'n':n},[('\\sqrt{ {{n}} }',{},[('{{n}}','Racine oubliée',"Tu as donné le carré de la longueur : il reste à prendre la racine carrée.",str(n)),('{{eval:(a)+(b)}}','Côtés additionnés',"On n'additionne pas les longueurs : on additionne leurs carrés.",str(xa+xb))]),nat(1)],['\\sqrt{%d}'%n,'1'],
      ["D'après le théorème de Pythagore, le carré de l'hypoténuse vaut ${{a}}^2+{{b}}^2={{n}}$ : elle mesure $\\sqrt{ {{n}} }$ cm.","${{n}}$ n'est pas le carré d'un entier : $\\sqrt{ {{n}} }$ est irrationnel."],hp)
modele(D,'O9a-hypotenuse',"Donner la valeur exacte d'une longueur et dire si elle est rationnelle ou irrationnelle : cas 1","Hypoténuse d'un triangle rectangle.",IR,'2-422',[
 hyp('1','2|3|4|5|6',1,2),hyp('2','3|5|7',2,3),
 V(TR,{'k':'1..4','a':'eval:3*(k)','b':'eval:4*(k)','c':'eval:5*(k)','n':'eval:(c)^2'},{'k':2,'a':6,'b':8,'c':10,'n':100},[('{{c}}',{},[('{{n}}','Racine oubliée',"Tu as donné le carré de la longueur : il reste à prendre la racine carrée.",'100'),('{{eval:(a)+(b)}}','Côtés additionnés',"On n'additionne pas les longueurs : on additionne leurs carrés.",'14')]),nat(0)],['10','0'],
  ["D'après le théorème de Pythagore, le carré de l'hypoténuse vaut ${{a}}^2+{{b}}^2={{n}}$ : elle mesure $\\sqrt{ {{n}} }={{c}}$ cm.","${{c}}$ est un entier, donc un nombre rationnel."],hp)],delay=90)
CA="Un carré a pour aire $%s$ cm².\n\nLa longueur exacte de son côté, en cm, est $?$."+RI
hq="Quel nombre positif, multiplié par lui-même, donne cette aire ? S'écrit-il sans racine carrée ?"
modele(D,'O9b-cote-d-un-carre',"Donner la valeur exacte d'une longueur et dire si elle est rationnelle ou irrationnelle : cas 2","Côté d'un carré d'aire donnée.",IR,'2-422',[
 V(CA%'{{n}}',{'n':'2|3|5|6|7|10|11|13|14|15'},{'n':6},[('\\sqrt{ {{n}} }',{},[('\\frac{ {{n}} }{4}','Aire divisée par 4',"Tu as divisé par 4, comme pour un périmètre : ici, c'est l'aire qui est donnée.",'\\frac{6}{4}'),('\\frac{ {{n}} }{2}','Aire divisée par 2',"Prendre la racine carrée, ce n'est pas diviser par deux.",'3')]),nat(1)],['\\sqrt{6}','1'],["Le côté $c$ vérifie $c^2={{n}}$ : il mesure $\\sqrt{ {{n}} }$ cm.","${{n}}$ n'est pas le carré d'un entier : $\\sqrt{ {{n}} }$ est irrationnel."],hq),
 V(CA%'{{n}}',{'k':'5..12','n':'eval:(k)^2'},{'k':6,'n':36},[('{{k}}',{},[('\\frac{ {{n}} }{4}','Aire divisée par 4',"Tu as divisé par 4, comme pour un périmètre : ici, c'est l'aire qui est donnée.",'9'),('\\frac{ {{n}} }{2}','Aire divisée par 2',"Prendre la racine carrée, ce n'est pas diviser par deux.",'18')]),nat(0)],['6','0'],["Le côté $c$ vérifie $c^2={{n}}$ : il mesure $\\sqrt{ {{n}} }={{k}}$ cm.","${{k}}$ est un entier, donc un nombre rationnel."],hq),
 V(CA%'{{eval:t*t/100;d}}',{'t':'11|12|13|15|25'},{'t':12},[('{{eval:t/10;d}}',{},[('{{eval:t*t/400;d}}','Aire divisée par 4',"Tu as divisé par 4, comme pour un périmètre : ici, c'est l'aire qui est donnée.",'0.36'),('{{eval:t*t/200;d}}','Aire divisée par 2',"Prendre la racine carrée, ce n'est pas diviser par deux.",'0.72')]),nat(0)],['1.2','0'],["${{eval:t/10;d}}^2={{eval:t*t/100;d}}$ : le côté mesure ${{eval:t/10;d}}$ cm.","${{eval:t/10;d}}=\\dfrac{ {{t}} }{10}$ est un quotient de deux entiers : c'est un nombre rationnel."],hq)],delay=90)
hpi="Retrouve la formule du périmètre, puis demande-toi si π s'écrit comme quotient de deux entiers."
modele(D,'O9c-perimetre-d-un-cercle',"Donner la valeur exacte d'une longueur et dire si elle est rationnelle ou irrationnelle : cas 3","Périmètre d'un cercle.",IR,'2-422',[
 V("Un cercle a pour rayon ${{r}}$ cm.\n\nLa valeur exacte de son périmètre, en cm, est $?$."+RI,{'r':'3..12','d':'eval:2*(r)'},{'r':5,'d':10},[('{{d}}\\pi',{},[('{{r}}\\pi','Rayon au lieu du diamètre',"Tu as multiplié π par le rayon : le périmètre est π fois le diamètre.",'5\\pi'),('{{eval:(r)^2}}\\pi','Aire au lieu du périmètre',"Tu as calculé l'aire du disque, pas le périmètre du cercle.",'25\\pi')]),nat(1)],['10\\pi','1'],["Le périmètre vaut $2\\times\\pi\\times{{r}}={{d}}\\pi$ cm.","$\\pi$ est irrationnel, donc ${{d}}\\pi$ aussi."],hpi),
 V("Un cercle a pour diamètre ${{d}}$ cm.\n\nLa valeur exacte de son périmètre, en cm, est $?$."+RI,{'d':'3..15'},{'d':8},[('{{d}}\\pi',{},[('{{eval:2*(d)}}\\pi','Diamètre pris pour le rayon',"Tu as pris le diamètre pour le rayon : le périmètre est π fois le diamètre.",'16\\pi')]),nat(1)],['8\\pi','1'],["Le périmètre vaut $\\pi\\times{{d}}={{d}}\\pi$ cm.","$\\pi$ est irrationnel, donc ${{d}}\\pi$ aussi."],hpi)])
AB='Logique > Raisonnements > par l\'absurde'
ha="On suppose le contraire de ce qu'on veut démontrer, puis on cherche une impossibilité."
def dep(p,opts,vars,ex,neg):
    return V("On veut démontrer par l'absurde : « "+p+" ».\n\nLa démonstration commence par :\n\n"+ch(*opts,melanger=True),vars,ex,[('0',{},[('1','Propriété supposée vraie',"Tu supposes ce qu'on veut démontrer : il faut supposer le contraire.",'1'),('2','Exemples',"Essayer quelques valeurs ne démontre rien.",'2'),('3','Autre propriété',"Ce n'est pas le contraire de la propriété à démontrer.",'3')])],['0'],
     ["Un raisonnement par l'absurde suppose le contraire de ce qu'on veut démontrer.",neg],ha)
modele(D,'O10a-phrase-de-depart',"Compléter un raisonnement par l'absurde : cas 1",'Choisir la phrase de départ.',AB,'2-217',[
 dep("$\\sqrt{ {{p}} }$ est irrationnel",["« Supposons que $\\sqrt{ {{p}} }$ est rationnel. »","« Supposons que $\\sqrt{ {{p}} }$ est irrationnel. »","« Calculons des valeurs approchées de $\\sqrt{ {{p}} }$. »","« Supposons que $\\sqrt{ {{p}} }$ est un entier. »"],{'p':'3|5|7|11'},{'p':3},"Le contraire de « irrationnel » est « rationnel »."),
 dep("$\\dfrac{1}{ {{q}} }$ n'est pas un nombre décimal",["« Supposons que $\\dfrac{1}{ {{q}} }$ est un nombre décimal. »","« Supposons que $\\dfrac{1}{ {{q}} }$ n'est pas un nombre décimal. »","« Calculons les premières décimales de $\\dfrac{1}{ {{q}} }$. »","« Supposons que $\\dfrac{1}{ {{q}} }$ est un nombre entier. »"],{'q':'3|7|9|11'},{'q':7},"Le contraire de « n'est pas un nombre décimal » est « est un nombre décimal »."),
 dep("il n'existe pas de plus grand entier naturel",["« Supposons qu'il existe un plus grand entier naturel. »","« Supposons qu'il n'existe pas de plus grand entier naturel. »","« Prenons un très grand entier naturel et ajoutons-lui $1$. »","« Supposons qu'il existe un plus petit entier naturel. »"],{},{},"Le contraire de « il n'existe pas » est « il existe »."),
 dep("aucun entier $n$ ne vérifie $2n={{m}}$",["« Supposons qu'il existe un entier $n$ tel que $2n={{m}}$. »","« Supposons que, pour tout entier $n$, $2n\\neq {{m}}$. »","« Vérifions que $n=1$, $n=2$ et $n=3$ ne conviennent pas. »","« Supposons que, pour tout entier $n$, $2n={{m}}$. »"],{'m':'15|17|19|21|23'},{'m':17},"Le contraire de « aucun entier ne vérifie » est « il existe un entier qui vérifie »."),
])
def rg(intro,et,vars,ex,steps):
    return V(intro+"\n\nRemets les étapes de la démonstration par l'absurde dans l'ordre.\n\n```ranger\nsigne: aucun\n"+''.join('- '+k+'\n' for k in et)+"```",vars,ex,[],['3','0','1','2'],steps,"On commence par supposer le contraire de ce qu'on veut démontrer, et on finit par la conclusion.",extra=[('départ et conclusion échangés',['2','0','1','3'],'incorrect'),('étapes du milieu échangées',['3','1','0','2'],'incorrect')])
modele(D,'O10b-remettre-dans-l-ordre',"Compléter un raisonnement par l'absurde : cas 2",'Remettre les étapes dans l\'ordre.',AB,'2-217',[
 rg("On veut démontrer qu'il n'existe pas de plus grand entier naturel.",["Supposons qu'il existe un plus grand entier naturel, noté $n$.","On considère alors l'entier naturel $n+1$.","Il est plus grand que $n$ : c'est impossible, puisque $n$ est le plus grand.","L'hypothèse est donc fausse : il n'existe pas de plus grand entier naturel."],{},{},["On suppose qu'il existe un plus grand entier naturel, puis on en trouve un encore plus grand.","Cette impossibilité montre que l'hypothèse de départ est fausse."]),
 rg("Soit $x$ un nombre irrationnel. On veut démontrer que $x+{{k}}$ est irrationnel.",["Supposons que $x+{{k}}$ est rationnel : $x+{{k}}=\\dfrac{a}{b}$, avec $a$ et $b$ entiers.","On soustrait ${{k}}$ : $x=\\dfrac{a-{{k}}b}{b}$.","Ainsi, $x$ est un quotient de deux entiers : il serait rationnel.","C'est impossible, donc $x+{{k}}$ est irrationnel."],{'k':'2..9'},{'k':3},["On suppose que $x+{{k}}$ est rationnel, et on en déduit que $x$ l'est aussi.","C'est contraire à la donnée : $x$ est irrationnel. L'hypothèse de départ est fausse."]),
 rg("Soit $n$ un entier dont le carré $n^2$ est pair. On veut démontrer que $n$ est pair.",["Supposons que $n$ est impair : $n=2k+1$, avec $k$ entier.","On calcule son carré : $n^2=4k^2+4k+1=2(2k^2+2k)+1$.","Ainsi, $n^2$ serait impair.","C'est impossible, car $n^2$ est pair. Donc $n$ est pair."],{},{},["On suppose que $n$ est impair, et on en déduit que $n^2$ l'est aussi.","C'est contraire à la donnée : $n^2$ est pair. L'hypothèse de départ est fausse."]),
],delay=120)
