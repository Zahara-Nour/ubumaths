from objectifs_2de_reels_commun import *
D='ensembles'
AP='Ensembles > Ensembles de nombres > appartenance et inclusion'
OP='Ensembles > Opérations sur les ensembles'
NB='Ensembles > Ensembles de nombres'
IV={'answerKind':'intervalles'}
Q='Complète par $\\in$, $\\notin$, $\\subset$ ou $\\not\\subset$.\n\n$$%s\\;\\ldots\\;%s$$\n\n'+ch('$\\in$','$\\notin$','$\\subset$','$\\not\\subset$')
H1="Ce qui est à gauche est-il un élément ou un ensemble ? Cela décide entre les deux familles de symboles."
E3='\\{ {{a}};{{b}};{{c}} \\}'
va={'a':'2..9','u':'2..6','b':'eval:(a)+(u)','w':'2..6','c':'eval:(b)+(w)'}
xa={'a':3,'u':4,'b':7,'w':3,'c':10}
nb="À gauche, il y a un nombre, pas un ensemble : ce symbole relie deux ensembles."
modele(D,'O1a-nombre-et-ensemble-fini','Choisir le bon symbole entre ∈, ∉, ⊂ et ⊄ : cas 1','Un nombre et un ensemble fini.',AP,'2-201',[
 V(Q%('{{b}}',E3),va,xa,[('0',{},[('1','Non-appartenance à tort',"Ce nombre est bien dans la liste des éléments.",'1'),('2','⊂ pour un nombre',nb,'2'),('3','⊄ pour un nombre',nb,'3')])],['0'],
   ["${{b}}$ est un nombre : on choisit entre $\\in$ et $\\notin$.","${{b}}$ est dans la liste : ${{b}}\\in"+E3+"$."],H1),
 V(Q%('{{x}}',E3),{**va,'x':'eval:(b)+1'},{**xa,'x':8},[('1',{},[('0','Appartenance à tort',"Ce nombre n'est pas dans la liste des éléments.",'0'),('2','⊂ pour un nombre',nb,'2'),('3','⊄ pour un nombre',nb,'3')])],['1'],
   ["${{x}}$ est un nombre : on choisit entre $\\in$ et $\\notin$.","${{x}}$ n'est pas dans la liste : ${{x}}\\notin"+E3+"$."],H1),
])
en="À gauche, il y a un ensemble (il est écrit entre accolades), pas un nombre."
modele(D,'O1b-deux-ensembles-finis','Choisir le bon symbole entre ∈, ∉, ⊂ et ⊄ : cas 2','Deux ensembles finis, singleton compris.',AP,'2-403',[
 V(Q%('\\{ {{a}};{{c}} \\}',E3),va,xa,[('2',{},[('0','∈ pour un ensemble',en,'0'),('1','∉ pour un ensemble',en,'1'),('3','Inclusion non vue',"Vérifie chaque élément de l'ensemble de gauche : ils sont tous dans celui de droite.",'3')])],['2'],
   ["À gauche, c'est un ensemble : on choisit entre $\\subset$ et $\\not\\subset$.","${{a}}$ et ${{c}}$ sont tous les deux dans l'ensemble de droite : $\\{ {{a}};{{c}} \\}\\subset"+E3+"$."],H1),
 V(Q%('\\{ {{b}} \\}',E3),va,xa,[('2',{},[('0','∈ pour un singleton',"Avec des accolades, c'est un ensemble à un seul élément, pas un nombre.",'0'),('1','∉ pour un singleton',"Avec des accolades, c'est un ensemble à un seul élément, pas un nombre.",'1'),('3','Inclusion non vue',"Le seul élément de l'ensemble de gauche est dans celui de droite.",'3')])],['2'],
   ["$\\{ {{b}} \\}$ est un ensemble à un seul élément : on choisit entre $\\subset$ et $\\not\\subset$.","Cet élément, ${{b}}$, est dans l'ensemble de droite : $\\{ {{b}} \\}\\subset"+E3+"$."],H1),
 V(Q%('\\{ {{a}};{{x}} \\}',E3),{**va,'x':'eval:(c)+1'},{**xa,'x':11},[('3',{},[('0','∈ pour un ensemble',en,'0'),('1','∉ pour un ensemble',en,'1'),('2','Un seul élément vérifié',"Il faut que tous les éléments de gauche soient à droite, pas un seul.",'2')])],['3'],
   ["À gauche, c'est un ensemble : on choisit entre $\\subset$ et $\\not\\subset$.","${{x}}$ n'est pas dans l'ensemble de droite : $\\{ {{a}};{{x}} \\}\\not\\subset"+E3+"$."],H1),
])
def sel(noms): # t=0..n
    s=noms[-1]
    for k in range(len(noms)-2,-1,-1): s='{{if:t==%d|%s|%s}}'%(k,noms[k],s)
    return s
N,Z,DD,QQ,R='\\mathbb{N}','\\mathbb{Z}','𝔻','\\mathbb{Q}','\\mathbb{R}'
pet=[N,Z,DD,QQ,N]; gra=[Z,DD,QQ,R,DD]
en2="Les deux sont des ensembles : ce symbole relie un nombre à un ensemble."
H1c="Range les ensembles de nombres du plus petit au plus grand, puis regarde lequel contient l'autre."
modele(D,'O1c-deux-ensembles-de-nombres','Choisir le bon symbole entre ∈, ∉, ⊂ et ⊄ : cas 3','Deux ensembles de nombres.',AP,'2-403',[
 V(Q%(sel(pet),sel(gra)),{'t':'0..4'},{'t':0},[('2',{},[('0','∈ entre deux ensembles',en2,'0'),('1','∉ entre deux ensembles',en2,'1'),('3','Inclusion non vue',"Tous les nombres de l'ensemble de gauche sont aussi dans celui de droite.",'3')])],['2'],
   ["$\\mathbb{N}\\subset\\mathbb{Z}\\subset𝔻\\subset\\mathbb{Q}\\subset\\mathbb{R}$ : chaque ensemble est inclus dans les suivants.","Donc $"+sel(pet)+"\\subset"+sel(gra)+"$."],H1c),
 V(Q%(sel(gra),sel(pet)),{'t':'0..4'},{'t':0},[('3',{},[('0','∈ entre deux ensembles',en2,'0'),('1','∉ entre deux ensembles',en2,'1'),('2','Inclusion à l\'envers',"C'est l'inverse : l'ensemble de gauche contient des nombres qui ne sont pas à droite.",'2')])],['3'],
   ["$\\mathbb{N}\\subset\\mathbb{Z}\\subset𝔻\\subset\\mathbb{Q}\\subset\\mathbb{R}$ : l'ensemble de gauche est le plus grand des deux.","{{if:t==0|Par exemple, $-1$|{{if:t==1|Par exemple, $0{,}5$|{{if:t==2|Par exemple, $\\dfrac{1}{3}$|{{if:t==3|Par exemple, $\\sqrt{2}$|Par exemple, $0{,}5$}}}}}}}} est dans l'ensemble de gauche, pas dans celui de droite : $"+sel(gra)+"\\not\\subset"+sel(pet)+"$."],H1c),
])
F="\n\nÉcris cet ensemble entre accolades, en séparant les éléments par des points-virgules (par exemple $\\{1;3;5\\}$).\n\n$%s=?$"
F0="\n\nÉcris cet ensemble entre accolades, en séparant les éléments par des points-virgules (par exemple $\\{1;3;5\\}$) ; l'ensemble vide s'écrit $\\varnothing$.\n\n$%s=?$"
v5={'a':'-5..-1','b':'eval:(a)+1','c':'eval:(a)+2','d':'eval:(a)+3','f':'eval:(a)+4'}
x5={'a':-2,'b':-1,'c':0,'d':1,'f':2}
def S(*x): return '\\{ '+';'.join('{{%s}}'%k if k.isalpha() else k for k in x)+' \\}'
def C(*x): return '\\{'+';'.join(map(str,x))+'\\}'
modele(D,'O2a-entiers-entre-deux-bornes',"Écrire la liste des éléments d'un ensemble : cas 1","Entiers relatifs entre deux bornes, l'une comprise, l'autre exclue.",AP,'2-201',[
 V("On note $E$ l'ensemble des entiers relatifs $n$ tels que ${{a}}\\leqslant n<{{f}}$."+F%'E',v5,x5,[(S('a','b','c','d'),IV,[
   (S('a','b','c','d','f'),'Borne exclue comptée',"La borne de droite est exclue : l'inégalité est stricte.",C(-2,-1,0,1,2)),
   (S('b','c','d'),'Borne comprise oubliée',"La borne de gauche est comprise : l'inégalité est large.",C(-1,0,1)),
   (S('b','c','d','f'),'Bornes échangées',"Tu as échangé les deux bornes : regarde laquelle des deux inégalités est stricte.",C(-1,0,1,2))])],[C(-2,-1,0,1)],
   ["${{a}}$ est compris (inégalité large), ${{f}}$ est exclu (inégalité stricte).","$E="+S('a','b','c','d')+"$."],"Regarde chaque inégalité : large, la borne est comprise ; stricte, elle est exclue."),
 V("On note $E$ l'ensemble des entiers relatifs $n$ tels que ${{a}}<n\\leqslant {{f}}$."+F%'E',v5,x5,[(S('b','c','d','f'),IV,[
   (S('a','b','c','d','f'),'Borne exclue comptée',"La borne de gauche est exclue : l'inégalité est stricte.",C(-2,-1,0,1,2)),
   (S('b','c','d'),'Borne comprise oubliée',"La borne de droite est comprise : l'inégalité est large.",C(-1,0,1)),
   (S('a','b','c','d'),'Bornes échangées',"Tu as échangé les deux bornes : regarde laquelle des deux inégalités est stricte.",C(-2,-1,0,1))])],[C(-1,0,1,2)],
   ["${{a}}$ est exclu (inégalité stricte), ${{f}}$ est compris (inégalité large).","$E="+S('b','c','d','f')+"$."],"Regarde chaque inégalité : large, la borne est comprise ; stricte, elle est exclue."),
])
Hd="Cherche les diviseurs deux par deux : chaque produit égal au nombre en donne deux. N'oublie pas le premier et le dernier."
def dv(n,l,vars,ex,prod,ev):
    al=S(*l); cl=C(*[ev[k] for k in l])
    return V("On note $D$ l'ensemble des diviseurs positifs de ${{n}}$."+F%'D',vars,ex,[(al,IV,[
      (S(*l[:-1]),'Le nombre lui-même oublié',"Un nombre est toujours un diviseur de lui-même.",C(*[ev[k] for k in l[:-1]])),
      (S(*l[1:]),'1 oublié',"1 divise tous les entiers.",C(*[ev[k] for k in l[1:]])),
      (S(*l[1:-1]),'1 et le nombre oubliés',"Il manque deux diviseurs, ceux que tout entier possède.",C(*[ev[k] for k in l[1:-1]]))])],[cl],
      [prod,"$D="+al+"$."],Hd)
modele(D,'O2b-diviseurs',"Écrire la liste des éléments d'un ensemble : cas 2",'Diviseurs positifs d\'un entier.',AP,'2-201',[
 dv(0,['1','p','c','q','r','n'],{'p':'2','q':'5|7|11|13','c':'eval:(p)*(p)','r':'eval:(p)*(q)','n':'eval:(c)*(q)'},{'p':2,'q':5,'c':4,'r':10,'n':20},"${{n}}=1\\times{{n}}={{p}}\\times{{r}}={{c}}\\times{{q}}$.",{'1':1,'p':2,'c':4,'q':5,'r':10,'n':20}),
 dv(0,['1','2','q','r','c','n'],{'q':'3|5|7|11','r':'eval:2*(q)','c':'eval:(q)*(q)','n':'eval:2*(c)'},{'q':5,'r':10,'c':25,'n':50},"${{n}}=1\\times{{n}}=2\\times{{c}}={{q}}\\times{{r}}$.",{'1':1,'2':2,'q':5,'r':10,'c':25,'n':50}),
])
vm={'k':'3..9','a':'eval:2*(k)','b':'eval:3*(k)','c':'eval:4*(k)','m':'eval:5*(k)'}; xm={'k':4,'a':8,'b':12,'c':16,'m':20}
z="0 est un multiple de tous les entiers."
Hm="Les multiples s'obtiennent en multipliant par 0, 1, 2, 3… Arrête-toi à la borne, en regardant si elle est comprise."
modele(D,'O2c-multiples',"Écrire la liste des éléments d'un ensemble : cas 3","Multiples d'un entier inférieurs à un nombre.",AP,'2-201',[
 V("On note $M$ l'ensemble des entiers naturels multiples de ${{k}}$ et strictement inférieurs à ${{m}}$."+F%'M',vm,xm,[(S('0','k','a','b','c'),IV,[
  (S('k','a','b','c'),'0 oublié',z,C(4,8,12,16)),(S('0','k','a','b','c','m'),'Borne comptée',"On veut les multiples strictement inférieurs au nombre donné : lui-même ne convient pas.",C(0,4,8,12,16,20)),(S('k','a','b','c','m'),'0 oublié et borne comptée',"Vérifie le premier et le dernier élément de ta liste.",C(4,8,12,16,20))])],[C(0,4,8,12,16)],
  ["$0\\times{{k}}=0$, puis ${{k}}$, ${{a}}$, ${{b}}$, ${{c}}$ ; le suivant, ${{m}}$, n'est pas strictement inférieur à ${{m}}$.","$M="+S('0','k','a','b','c')+"$."],Hm),
 V("On note $M$ l'ensemble des entiers naturels multiples de ${{k}}$ et inférieurs ou égaux à ${{c}}$."+F%'M',{x:vm[x] for x in 'kabc'},{x:xm[x] for x in 'kabc'},[(S('0','k','a','b','c'),IV,[
  (S('k','a','b','c'),'0 oublié',z,C(4,8,12,16)),(S('0','k','a','b'),'Borne oubliée',"Le nombre donné convient aussi : on veut les multiples inférieurs ou égaux.",C(0,4,8,12)),(S('k','a','b'),'0 et borne oubliés',"Vérifie le premier et le dernier élément de ta liste.",C(4,8,12))])],[C(0,4,8,12,16)],
  ["$0\\times{{k}}=0$, puis ${{k}}$, ${{a}}$, ${{b}}$ et ${{c}}$, qui est compris.","$M="+S('0','k','a','b','c')+"$."],Hm),
])
G="\n\nÉcris chaque ensemble entre accolades, en séparant les éléments par des points-virgules (par exemple $\\{1;3;5\\}$).\n\n"
H3="L'intersection garde les éléments qui sont dans les deux ensembles ; la réunion, ceux qui sont dans l'un ou dans l'autre."
mi="Tu as donné la réunion : l'intersection ne garde que les éléments communs."
mu="Tu as donné l'intersection : la réunion prend tous les éléments des deux ensembles."
def iu(st,vars,ex,I,Ic,U,Uc,steps,first='I',ei=(),eu=()):
    bi=(I,IV,[(U,'Réunion au lieu d\'intersection',mi,Uc),*ei]); bu=(U,IV,[(I,'Intersection au lieu de réunion',mu,Ic),*eu])
    li=["$A\\cap B=?$","$A\\cup B=?$"]; bl=[bi,bu]; g=[Ic,Uc]
    if first=='U': li.reverse(); bl.reverse(); g.reverse()
    return V(st+G+'\n\n'.join(li),vars,ex,bl,g,steps,H3)
vw={'a':'1..4','b':'eval:(a)+2','c':'eval:(a)+3','d':'eval:(a)+5','f':'eval:(a)+7','g':'eval:(a)+8','h':'eval:(a)+10'}
xw={'a':1,'b':3,'c':4,'d':6,'f':8,'g':9,'h':11}
AB="On considère les ensembles $A=%s$ et $B=%s$."
def L(o): return C(*[xw[k] for k in o])
modele(D,'O3a-ensembles-donnes-par-leur-liste',"Trouver la réunion et l'intersection de deux ensembles : cas 1",'Ensembles donnés par leur liste.',OP,'2-405',[
 iu(AB%(S('a','b','d','g'),S('b','c','d','f','h')),vw,xw,S('b','d'),L('bd'),S(*'abcdfgh'),L('abcdfgh'),
   ["Éléments communs à $A$ et $B$ : $A\\cap B="+S('b','d')+"$.","Tous les éléments, écrits une seule fois : $A\\cup B="+S(*'abcdfgh')+"$."],
   eu=[(S(*'acfgh'),'Éléments communs retirés',"Les éléments communs font aussi partie de la réunion.",L('acfgh'))]),
 iu(AB%(S(*'acdfh'),S(*'bdg')),vw,xw,S('d'),L('d'),S(*'abcdfgh'),L('abcdfgh'),
   ["Tous les éléments, écrits une seule fois : $A\\cup B="+S(*'abcdfgh')+"$.","Un seul élément commun : $A\\cap B="+S('d')+"$."],first='U',
   eu=[(S(*'abcfgh'),'Élément commun retiré',"L'élément commun fait aussi partie de la réunion.",L('abcfgh'))]),
])
def cas(A,B,txtA,txtB,first,eu=()):
    I=sorted(A&B);U=sorted(A|B)
    return iu("On note $A$ l'ensemble "+txtA+" et $B$ l'ensemble "+txtB+".",{},{},'\\{ '+';'.join(map(str,I))+' \\}',C(*I),'\\{ '+';'.join(map(str,U))+' \\}',C(*U),
      ["$A="+C(*sorted(A))+"$ et $B="+C(*sorted(B))+"$.","$A\\cap B="+C(*I)+"$ et $A\\cup B="+C(*U)+"$."],first=first)
dd=lambda n:{k for k in range(1,n+1) if n%k==0}
modele(D,'O3b-ensembles-decrits-par-une-phrase',"Trouver la réunion et l'intersection de deux ensembles : cas 2",'Ensembles décrits par une phrase.',OP,'2-404',[
 cas(dd(12),{2,4,6,8,10},"des diviseurs positifs de $12$","des entiers pairs compris entre $1$ et $10$",'I'),
 cas({0,3,6,9,12,15},dd(15),"des entiers naturels multiples de $3$ et inférieurs ou égaux à $15$","des diviseurs positifs de $15$",'U'),
 cas(dd(20),{1,3,5,7,9},"des diviseurs positifs de $20$","des entiers impairs compris entre $1$ et $10$",'I'),
 cas(dd(18),dd(12),"des diviseurs positifs de $18$","des diviseurs positifs de $12$",'U'),
 cas({0,4,8,12,16},{0,6,12,18},"des entiers naturels multiples de $4$ et inférieurs à $18$","des entiers naturels multiples de $6$ et inférieurs à $20$",'I'),
],delay=120)
zero="Cet ensemble a un élément, le nombre 0 : il n'est pas vide."
modele(D,'O4a-cocher-les-ensembles-vides','Reconnaître un ensemble vide : cas 1','Cocher les ensembles vides parmi plusieurs.',OP,'2-202',[
 V("Coche tous les ensembles vides.\n\n"+ch("$\\{0\\}$","l'ensemble des entiers $n$ tels que ${{a}}<n<{{b}}$","l'ensemble des entiers $n$ tels que ${{a}}\\leqslant n<{{b}}$","$\\{ {{c}};{{d}} \\}\\cap\\{ {{f}};{{g}} \\}$","l'ensemble des diviseurs pairs de ${{h}}$",plusieurs=True),
  {'a':'2..8','b':'eval:(a)+1','c':'1..4','d':'eval:(c)+4','f':'eval:(c)+1','g':'eval:(c)+6','h':'15|21|25|27|35'},{'a':2,'b':3,'c':1,'d':5,'f':2,'g':7,'h':15},
  [('1;3;4',{},[('0','{0} cru vide',zero,'0;1;3;4'),('2','Borne comprise oubliée',"Une des deux bornes est comprise : cet ensemble a un élément.",'1;2;3;4')])],['1;3;4'],
  ["Aucun entier n'est strictement compris entre ${{a}}$ et ${{b}}$ ; $\\{ {{c}};{{d}} \\}$ et $\\{ {{f}};{{g}} \\}$ n'ont aucun élément commun ; ${{h}}$ est impair, il n'a aucun diviseur pair.","$\\{0\\}$ contient $0$ et l'autre ensemble d'entiers contient ${{a}}$ : ils ne sont pas vides."],
  "Pour chaque ensemble, cherche un élément. Si tu en trouves un seul, l'ensemble n'est pas vide."),
 V("Coche tous les ensembles vides.\n\n"+ch("l'ensemble des réels $x$ tels que $x^2=0$","l'ensemble des réels $x$ tels que $x^2=-{{k}}$","$\\{ {{c}};{{d}} \\}\\cap\\{ {{d}};{{g}} \\}$","l'ensemble des entiers naturels strictement inférieurs à $0$","l'ensemble des entiers pairs diviseurs de ${{h}}$",plusieurs=True),
  {'k':'1..9','c':'1..4','d':'eval:(c)+4','g':'eval:(c)+6','h':'6|10|14|22'},{'k':4,'c':1,'d':5,'g':7,'h':10},
  [('1;3',{},[('0','Solution 0 crue vide',"Le nombre 0 convient : cet ensemble a un élément.",'0;1;3'),('2','Élément commun non vu',"Ces deux ensembles ont un élément commun.",'1;2;3'),('4','Diviseur pair non vu',"Ce nombre est pair : il a au moins un diviseur pair.",'1;3;4')])],['1;3'],
  ["Un carré n'est jamais négatif, et aucun entier naturel n'est strictement inférieur à $0$ : ces deux ensembles sont vides.","$x^2=0$ a une solution, $0$ ; ${{d}}$ est commun aux deux ensembles ; $2$ divise ${{h}}$ : les trois autres ne sont pas vides."],
  "Pour chaque ensemble, cherche un élément. Si tu en trouves un seul, l'ensemble n'est pas vide."),
],delay=90)
vn={'a':'-6..8','b':'eval:(a)+1','c':'eval:(a)+2'}; xn={'a':2,'b':3,'c':4}
H4="Cherche les éléments un par un. S'il n'y en a aucun, l'ensemble est vide."
EE="On note $E$ l'ensemble des entiers relatifs $n$ tels que %s."+F0%'E'
modele(D,'O4b-ecrire-un-ensemble-peut-etre-vide','Reconnaître un ensemble vide : cas 2',"Écrire un ensemble qui peut être vide.",OP,'2-202',[
 V(EE%'${{a}}<n<{{b}}$',{k:vn[k] for k in 'ab'},{k:xn[k] for k in 'ab'},[('\\varnothing',IV,[(S('a','b'),'Bornes comptées',"Les deux inégalités sont strictes : les bornes ne conviennent pas.",C(2,3))])],['\\varnothing'],
   ["${{a}}$ et ${{b}}$ sont deux entiers qui se suivent, et ils sont exclus.","Aucun entier ne convient : $E=\\varnothing$."],H4),
 V(EE%'${{a}}<n<{{c}}$',vn,xn,[(S('b'),IV,[('\\varnothing','Vide à tort',"Un entier convient : cherche entre les deux bornes.",'\\varnothing'),(S('a','b','c'),'Bornes comptées',"Les deux inégalités sont strictes : les bornes ne conviennent pas.",C(2,3,4))])],[C(3)],
   ["${{a}}$ et ${{c}}$ sont exclus ; entre les deux, il y a ${{b}}$.","$E="+S('b')+"$ : cet ensemble a un élément, il n'est pas vide."],H4),
 V(EE%'${{a}}\\leqslant n<{{b}}$',{k:vn[k] for k in 'ab'},{k:xn[k] for k in 'ab'},[(S('a'),IV,[('\\varnothing','Vide à tort',"Une des deux inégalités est large : une borne convient.",'\\varnothing'),(S('a','b'),'Borne exclue comptée',"Une des deux inégalités est stricte : cette borne ne convient pas.",C(2,3))])],[C(2)],
   ["${{a}}$ est compris, ${{b}}$ est exclu, et aucun entier n'est entre les deux.","$E="+S('a')+"$ : cet ensemble a un élément, il n'est pas vide."],H4),
 V("On note $A$ l'ensemble des diviseurs positifs de ${{n}}$ et $B$ l'ensemble des entiers pairs compris entre $1$ et $10$."+F0%'A\\cap B',{'p':'3|5','q':'7|11|13','n':'eval:(p)*(q)'},{'p':3,'q':7,'n':21},[('\\varnothing',IV,[('\\{0\\}','{0} au lieu de l\'ensemble vide',"Ton ensemble a un élément, le nombre 0 : il n'est pas vide.",'\\{0\\}')])],['\\varnothing'],
   ["Les diviseurs positifs de ${{n}}$ sont $1$, ${{p}}$, ${{q}}$ et ${{n}}$ : ils sont tous impairs.","Aucun élément commun : $A\\cap B=\\varnothing$."],H4),
])
