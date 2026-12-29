from objectifs_2de_reels_commun import *
D='valeur-absolue'
DE='Fonctions > Fonction valeur absolue > définition et distance'
EQ='Fonctions > Fonction valeur absolue > équations et inéquations'
IV={'answerKind':'intervalles'}
SD={'blankDefaults':{'acceptDecimal':True},'cleanCoefficients':True}
OS={'constraints':{'spaces':'off'}}
av=lambda s:'\\lvert '+s+'\\rvert'
DI="La distance entre les nombres $%s$ et $%s$ est $?$."
neg=lambda t,c:(t,'Distance négative',"Une distance n'est jamais négative.",c)
h18="Place les deux nombres de part et d'autre de $0$ ou du même côté : quel écart y a-t-il entre eux ?"
def dist(x,y,vars,ex,r,rc,errs,steps,cond=()): return V(DI%(x,y),vars,ex,[(r,{},errs)],[rc],steps,h18,cond)
v={'a':'2..15','b':'2..15'};x={'a':3,'b':8}
so=('{{eval:abs((a)-(b))}}','Signes oubliés',"Un des deux nombres est négatif : ils sont de part et d'autre de zéro.",'5')
modele(D,'O18a-signes-contraires','Calculer la distance entre deux nombres : cas 1','Deux nombres de signes contraires.',DE,'2-420',[
 dist('-{{a}}','{{b}}',v,x,'{{eval:(a)+(b)}}','11',[so,neg('{{eval:-(a)-(b)}}','-11')],["$"+av('{{b}}-(-{{a}})')+"="+av('{{b}}+{{a}}')+"={{eval:a+b}}$.","Les deux nombres sont de part et d'autre de $0$ : leurs distances à $0$ s'ajoutent."],['a != b']),
 dist('{{a}}','-{{b}}',v,x,'{{eval:(a)+(b)}}','11',[so,neg('{{eval:-(a)-(b)}}','-11')],["$"+av('{{a}}-(-{{b}})')+"="+av('{{a}}+{{b}}')+"={{eval:a+b}}$.","Les deux nombres sont de part et d'autre de $0$ : leurs distances à $0$ s'ajoutent."],['a != b'])],shared=SD)
w={'a':'2..15','l':'2..12','b':'eval:(a)+(l)'};xw={'a':3,'l':5,'b':8}
s2=('{{eval:(a)+(b)}}','Distances ajoutées',"Les deux nombres sont du même côté de zéro : leurs distances à zéro ne s'ajoutent pas.",'11')
modele(D,'O18b-deux-negatifs','Calculer la distance entre deux nombres : cas 2','Deux nombres négatifs.',DE,'2-420',[
 dist('-{{b}}','-{{a}}',w,xw,'{{l}}','5',[s2,neg('{{eval:-(l)}}','-5')],["$"+av('-{{b}}-(-{{a}})')+"="+av('-{{b}}+{{a}}')+"="+av('-{{l}}')+"={{l}}$.","Les deux nombres sont du même côté de $0$ : on soustrait leurs distances à $0$."]),
 dist('-{{a}}','-{{b}}',w,xw,'{{l}}','5',[s2,neg('{{eval:-(l)}}','-5')],["$"+av('-{{a}}-(-{{b}})')+"="+av('-{{a}}+{{b}}')+"={{l}}$.","Les deux nombres sont du même côté de $0$ : on soustrait leurs distances à $0$."])],shared=SD)
f=lambda n,d:'\\frac{ {{eval:%s}} }{ {{eval:%s}} }'%(n,d)
df=lambda n,d:'\\dfrac{ {{eval:%s}} }{ {{eval:%s}} }'%(n,d)
vm={'m':'2..6','n':'2..6'};xm={'m':2,'n':3}
modele(D,'O18c-fractions','Calculer la distance entre deux nombres : cas 3','Deux fractions.',DE,'2-420',[
 dist('-\\dfrac{1}{ {{m}} }','\\dfrac{1}{ {{n}} }',vm,xm,f('(m)+(n)','(m)*(n)'),'\\frac{5}{6}',[(f('abs((m)-(n))','(m)*(n)'),'Signes oubliés',"Un des deux nombres est négatif : ils sont de part et d'autre de zéro.",'\\frac{1}{6}'),('-'+f('(m)+(n)','(m)*(n)'),'Distance négative',"Une distance n'est jamais négative.",'-\\frac{5}{6}')],
  ["$"+av('\\dfrac{1}{ {{n}} }+\\dfrac{1}{ {{m}} }')+"="+'\\dfrac{ {{m}} }{ {{eval:m*n}} }+\\dfrac{ {{n}} }{ {{eval:m*n}} }'+"="+df('m+n','m*n')+"$.","Les deux nombres sont de part et d'autre de $0$ : leurs distances à $0$ s'ajoutent."],['gcd(m,n) == 1']),
 dist('\\dfrac{ {{p}} }{ {{m}} }','\\dfrac{1}{ {{n}} }',{'m':'3..6','p':'eval:(m)-1','n':'2..6'},{'m':4,'p':3,'n':3},f('(p)*(n)-(m)','(m)*(n)'),'\\frac{5}{12}',[(f('(p)*(n)+(m)','(m)*(n)'),'Somme',"Les deux nombres sont positifs : la distance est leur différence, pas leur somme.",'\\frac{13}{12}'),('-'+f('(p)*(n)-(m)','(m)*(n)'),'Distance négative',"Une distance n'est jamais négative.",'-\\frac{5}{12}')],
  ["Au même dénominateur : "+"$\\dfrac{ {{p}} }{ {{m}} }="+df('p*n','m*n')+"$ et $\\dfrac{1}{ {{n}} }=\\dfrac{ {{m}} }{ {{eval:m*n}} }$.","La distance est la différence : $"+df('p*n-m','m*n')+"$."],['gcd(m,n) == 1'])],delay=90)
h19="Calcule d'abord ce qu'il y a entre les barres. Si le résultat est négatif, prends son opposé."
sn=lambda t,c:(t,'Signe gardé',"Une valeur absolue n'est jamais négative.",c)
def calc(e,vars,ex,r,rc,errs,steps,cond=(),h=h19): return V("$$"+e+"=?$$",vars,ex,[(r,{},errs)],[rc],steps,h,cond)
def modc(*a,ci='Calcule.',**k):
    modele(*a,**k); p=W+'2de-objectifs-reels-'+a[0]+'/'+a[1]+'.json'; d=json.load(open(p)); o={}
    for q,z in d.items():
        if q=='variations': o['exerciseInstruction']=ci
        o[q]=z
    json.dump(o,open(p,'w'),ensure_ascii=False,indent='\t'); open(p,'a').write('\n')
sp=('{{eval:(a)+(b)}}','Barres mises sur chaque nombre',"On calcule d'abord entre les barres : ne rends pas positif chaque nombre séparément.",'11')
modc(D,'O19a-calcul-entre-les-barres','Calculer une valeur absolue : cas 1','Un calcul entre les barres.',DE,'2-245',[
 calc(av('{{a}}-{{b}}'),w,xw,'{{l}}','5',[sn('{{eval:-(l)}}','-5'),sp],["${{a}}-{{b}}=-{{l}}$, qui est négatif.","$"+av('-{{l}}')+"={{l}}$."]),
 calc(av('-{{a}}-{{b}}'),w,xw,'{{eval:(a)+(b)}}','11',[sn('{{eval:-(a)-(b)}}','-11'),('{{l}}','Erreur de calcul',"On part d'un nombre négatif et on soustrait encore : on s'éloigne de zéro.",'5')],["$-{{a}}-{{b}}=-{{eval:a+b}}$, qui est négatif.","$"+av('-{{eval:a+b}}')+"={{eval:a+b}}$."]),
 calc(av('{{a}}-{{b}}\\times {{c}}'),{'a':'2..9','b':'3..6','c':'3..6'},{'a':2,'b':4,'c':5},'{{eval:(b)*(c)-(a)}}','18',[sn('{{eval:(a)-(b)*(c)}}','-18'),('{{eval:abs((a)-(b))*(c)}}','Priorité oubliée',"La multiplication se fait avant la soustraction.",'10')],["${{a}}-{{b}}\\times {{c}}={{a}}-{{eval:b*c}}={{eval:a-b*c}}$, qui est négatif.","$"+av('{{eval:a-b*c}}')+"={{eval:b*c-a}}$."],['a < b*c','a != b']),
 calc(av('{{a}}-{{b}}')+'-'+av('-{{c}}'),{'a':'2..9','l':'2..9','b':'eval:(a)+(l)','c':'2..9'},{'a':3,'l':5,'b':8,'c':2},'{{eval:(l)-(c)}}','3',[('{{eval:-(l)-(c)}}','Première valeur absolue négative',"Une valeur absolue n'est jamais négative : reprends la première.",'-7'),('{{eval:(l)+(c)}}','Signe de la seconde',"La seconde valeur absolue est soustraite.",'7')],["$"+av('{{a}}-{{b}}')+"="+av('-{{l}}')+"={{l}}$ et $"+av('-{{c}}')+"={{c}}$.","${{l}}-{{c}}={{eval:l-c}}$."],['l != c'],"Calcule séparément chaque valeur absolue, puis la différence.")])
VE="La valeur exacte de $%s$ est $?$."
hr="Cherche le signe de la différence à l'aide d'une valeur approchée. Si elle est négative, prends son opposé."
ad="Donne la valeur exacte, sans la calculatrice."
def exa(e,vars,ex,r,rc,o,oc,s,sc,steps,cond=()):
    return V(VE%e,vars,ex,[(r,{},[(o,'Signe non étudié',"Ton résultat est négatif : une valeur absolue ne l'est jamais.",oc),(s,'Moins changé en plus',"On ne change pas le moins en plus au milieu : on prend l'opposé de toute la différence.",sc)])],[rc],steps,hr,cond)
rn='\\sqrt{ {{n}} }'
modele(D,'O19b-avec-une-racine-ou-pi','Calculer une valeur absolue : cas 2','Une racine carrée ou π entre les barres ; valeur exacte.',DE,'2-245',[
 exa(av(rn+'-{{k}}'),{'n':'2|3|5|6|7','k':'2..6'},{'n':2,'k':2},'{{k}}-'+rn,'2-\\sqrt{2}',rn+'-{{k}}','\\sqrt{2}-2',rn+'+{{k}}','\\sqrt{2}+2',["${{n}}<{{eval:k^2}}$, donc $"+rn+"<{{k}}$ : la différence est négative.","On prend son opposé : ${{k}}-"+rn+"$."],['k*k > n']),
 exa(av('{{k}}-'+rn),{'n':'5|6|7|10|11|13','k':'1..3'},{'n':5,'k':2},rn+'-{{k}}','\\sqrt{5}-2','{{k}}-'+rn,'2-\\sqrt{5}',rn+'+{{k}}','\\sqrt{5}+2',["${{n}}>{{eval:k^2}}$, donc $"+rn+">{{k}}$ : la différence est négative.","On prend son opposé : $"+rn+"-{{k}}$."],['k*k < n']),
 exa(av('\\pi-{{k}}'),{'k':'4..9'},{'k':4},'{{k}}-\\pi','4-\\pi','\\pi-{{k}}','\\pi-4','\\pi+{{k}}','\\pi+4',["$\\pi\\approx3{,}14$, donc $\\pi<{{k}}$ : la différence est négative.","On prend son opposé : ${{k}}-\\pi$."]),
 exa(av('{{k}}-\\pi'),{'k':'1..3'},{'k':3},'\\pi-{{k}}','\\pi-3','{{k}}-\\pi','3-\\pi','\\pi+{{k}}','\\pi+3',["$\\pi\\approx3{,}14$, donc $\\pi>{{k}}$ : la différence est négative.","On prend son opposé : $\\pi-{{k}}$."])])
A={'a':'2..12'};xA={'a':3}
h20="La distance entre $x$ et $a$ s'écrit $\\lvert x-a\\rvert$ : fais apparaître une soustraction."
LI="Pour tout réel $x$, $%s$ est la distance entre $x$ et le nombre $?$."
ze=('0','Zéro',"La distance entre x et zéro s'écrit sans rien ajouter ni retrancher.",'0')
modele(D,'O20a-distance-entre-x-et-quel-nombre','Lire une valeur absolue comme une distance : cas 1','Trouver le nombre à partir de la valeur absolue.',DE,'2-245',[
 V(LI%av('x-{{a}}'),A,xA,[('{{a}}',{},[('-{{a}}','Signe',"Relis le signe entre x et le nombre : c'est déjà une soustraction.",'-3'),ze])],['3'],["$"+av('x-a')+"$ est la distance entre $x$ et $a$.","Ici, $a={{a}}$."],h20),
 V(LI%av('x+{{a}}'),A,xA,[('-{{a}}',{},[('{{a}}','Signe',"Une distance est une différence : écris l'addition comme la soustraction d'un nombre négatif.",'3'),ze])],['-3'],["$"+av('x+{{a}}')+"="+av('x-(-{{a}})')+"$.","C'est la distance entre $x$ et $-{{a}}$."],h20),
 V(LI%av('{{a}}-x'),A,xA,[('{{a}}',{},[('-{{a}}','Signe',"L'ordre de la soustraction ne change pas la distance.",'-3'),ze])],['3'],["$"+av('{{a}}-x')+"="+av('x-{{a}}')+"$.","C'est la distance entre $x$ et ${{a}}$."],h20)])
DX="Pour tout réel $x$, la distance entre $x$ et $%s$ est égale à :\n\n"
m2=('2','Pas de valeur absolue',"Cette expression peut être négative : une distance ne l'est jamais.",'2')
m3=('3','Valeur absolue mal placée',"Les barres entourent toute la différence, pas seulement x.",'3')
modele(D,'O20b-ecrire-une-distance','Lire une valeur absolue comme une distance : cas 2','Écrire la distance entre x et un nombre.',DE,'2-420',[
 V(DX%'-{{a}}'+ch('$'+av('x+{{a}}')+'$','$'+av('x-{{a}}')+'$','$x+{{a}}$','$'+av('x')+'+{{a}}$',melanger=True),A,xA,[('0',{},[('1','Signe',"Soustraire un nombre négatif revient à ajouter son opposé.",'1'),m2,m3])],['0'],["La distance entre $x$ et $-{{a}}$ est $"+av('x-(-{{a}})')+"$.","C'est $"+av('x+{{a}}')+"$."],h20),
 V(DX%'{{a}}'+ch('$'+av('x-{{a}}')+'$','$'+av('x+{{a}}')+'$','$x-{{a}}$','$'+av('x')+'-{{a}}$',melanger=True),A,xA,[('0',{},[('1','Signe',"Une distance est une différence, pas une somme.",'1'),m2,m3])],['0'],["La distance entre $x$ et $a$ est $"+av('x-a')+"$.","Ici, c'est $"+av('x-{{a}}')+"$."],h20)])
ar={'a':'2..9','r':'2..9'};xr={'a':3,'r':5}
def phr(t,opts,steps):
    return V(t+"\n\nCette phrase se traduit par :\n\n"+ch(*['$'+o+'$' for o in opts],melanger=True),ar,xr,[('0',{},[('1','Signe',"Vérifie de quel nombre on mesure la distance : son signe est changé.",'1'),('2','Sens de l\'inégalité',"Relis la phrase : la distance est-elle plus petite ou plus grande que ce nombre ?",'2'),('3','Nombre et distance échangés',"Tu as échangé le nombre fixe et la distance.",'3')])],['0'],steps,h20,['a != r'])
modele(D,'O20c-traduire-une-phrase','Lire une valeur absolue comme une distance : cas 3','Traduire une phrase par une inéquation.',EQ,'2-246',[
 phr("La distance entre $x$ et ${{a}}$ est inférieure ou égale à ${{r}}$.",[av('x-{{a}}')+'\\leqslant {{r}}',av('x+{{a}}')+'\\leqslant {{r}}',av('x-{{a}}')+'\\geqslant {{r}}',av('x-{{r}}')+'\\leqslant {{a}}'],["La distance entre $x$ et ${{a}}$ est $"+av('x-{{a}}')+"$.","Elle est inférieure ou égale à ${{r}}$ : $"+av('x-{{a}}')+"\\leqslant {{r}}$."]),
 phr("La distance entre $x$ et $-{{a}}$ est strictement inférieure à ${{r}}$.",[av('x+{{a}}')+'<{{r}}',av('x-{{a}}')+'<{{r}}',av('x+{{a}}')+'>{{r}}',av('x+{{r}}')+'<{{a}}'],["La distance entre $x$ et $-{{a}}$ est $"+av('x-(-{{a}})')+"="+av('x+{{a}}')+"$.","Elle est strictement inférieure à ${{r}}$ : $"+av('x+{{a}}')+"<{{r}}$."]),
 phr("Le nombre $x$ est à une distance de $-{{a}}$ d'au plus ${{r}}$.",[av('x+{{a}}')+'\\leqslant {{r}}',av('x-{{a}}')+'\\leqslant {{r}}',av('x+{{a}}')+'\\geqslant {{r}}',av('x+{{r}}')+'\\leqslant {{a}}'],["La distance entre $x$ et $-{{a}}$ est $"+av('x-(-{{a}})')+"="+av('x+{{a}}')+"$.","« Au plus ${{r}}$ » veut dire inférieure ou égale à ${{r}}$ : $"+av('x+{{a}}')+"\\leqslant {{r}}$."])],delay=90)
h21="Pars du nombre et déplace-toi de la distance donnée, à droite puis à gauche."
br=lambda *t:'\\{'+';'.join(t)+'\\}'
PH="L'ensemble des nombres situés à une distance ${{r}}$ du nombre $%s$ est $?$. Écris-le entre accolades, en séparant les éléments par un point-virgule."
un="Il y a deux nombres à cette distance : un de chaque côté."
def deux(st,sg,h,steps):
    c='(a)' if sg>0 else '-(a)'; C=3*sg
    e=lambda t:'{{eval:%s}}'%t
    return V(st,ar,xr,[(br(e(c+'-(r)'),e(c+'+(r)')),IV,[(br(e(c+'+(r)')),'Un seul nombre',un,br(str(C+5))),(br(e(c+'-(r)')),'Un seul nombre, à gauche',un,br(str(C-5))),(br(e('-('+c+')-(r)'),e('-('+c+')+(r)')),'Signe du nombre',"Tu es parti du nombre opposé : vérifie le signe.",br(str(-C-5),str(-C+5)))])],[br(str(C-5),str(C+5))],steps,h,['a != r'])
modele(D,'O21a-question-en-phrase',"Trouver les nombres situés à une distance donnée d'un nombre : cas 1",'Question posée par une phrase.',DE,'2-420',[
 deux(PH%'{{a}}',1,h21,["À droite de ${{a}}$ : ${{a}}+{{r}}={{eval:a+r}}$ ; à gauche : ${{a}}-{{r}}={{eval:a-r}}$.","L'ensemble est $\\{ {{eval:a-r}};{{eval:a+r}} \\}$."]),
 deux(PH%'-{{a}}',-1,h21,["À droite de $-{{a}}$ : $-{{a}}+{{r}}={{eval:r-a}}$ ; à gauche : $-{{a}}-{{r}}={{eval:-a-r}}$.","L'ensemble est $\\{ {{eval:-a-r}};{{eval:r-a}} \\}$."])],options=OS)
EQN="$$%s={{r}}$$\n\n$S=?$"
h21b="Lis l'équation comme une distance : $x$ est à une distance donnée de quel nombre ?"
modc(D,'O21b-equation',"Trouver les nombres situés à une distance donnée d'un nombre : cas 2",'Question posée par une équation.',EQ,'2-246',[
 deux(EQN%av('x+{{a}}'),-1,h21b,["$"+av('x+{{a}}')+"="+av('x-(-{{a}})')+"$ : $x$ est à une distance ${{r}}$ de $-{{a}}$.","$x=-{{a}}-{{r}}={{eval:-a-r}}$ ou $x=-{{a}}+{{r}}={{eval:r-a}}$ : $S=\\{ {{eval:-a-r}};{{eval:r-a}} \\}$."]),
 deux(EQN%av('x-{{a}}'),1,h21b,["$"+av('x-{{a}}')+"$ est la distance entre $x$ et ${{a}}$ : elle vaut ${{r}}$.","$x={{a}}-{{r}}={{eval:a-r}}$ ou $x={{a}}+{{r}}={{eval:a+r}}$ : $S=\\{ {{eval:a-r}};{{eval:a+r}} \\}$."])],options=OS,ci='Résous.')
EN="Écris l'ensemble des réels $x$ tels que $%s$ sous la forme d'un intervalle.\n\n$?$"
h22="Lis l'inéquation comme une distance : $x$ est à moins d'une certaine distance de quel nombre ?"
mbk="Vérifie les crochets : l'inégalité est-elle large ou stricte ?"
modele(D,'O22a-inegalite-large',"Résoudre une inéquation avec une valeur absolue : cas 1",'|x − a| ⩽ r.',EQ,'2-246',[
 V(EN%(av('x-{{a}}')+'\\leqslant {{r}}'),ar,xr,[('[{{eval:(a)-(r)}};{{eval:(a)+(r)}}]',IV,[(']{{eval:(a)-(r)}};{{eval:(a)+(r)}}[','Crochets',mbk,']-2;8['),('[-{{r}};{{r}}]','Centre oublié',"Ton intervalle est centré en zéro : regarde de quel nombre on mesure la distance.",'[-5;5]'),('[{{eval:-(a)-(r)}};{{eval:(r)-(a)}}]','Signe du centre',"Tu as pris le nombre opposé comme centre.",'[-8;2]')])],['[-2;8]'],
   ["$"+av('x-{{a}}')+"$ est la distance entre $x$ et ${{a}}$ : elle est d'au plus ${{r}}$.","$x$ est entre ${{a}}-{{r}}$ et ${{a}}+{{r}}$, bornes comprises : $[{{eval:a-r}}\\,;\\,{{eval:a+r}}]$."],h22)],shared={'cleanCoefficients':True})
modele(D,'O22b-inegalite-stricte',"Résoudre une inéquation avec une valeur absolue : cas 2",'|x + a| < r.',EQ,'2-246',[
 V(EN%(av('x+{{a}}')+'<{{r}}'),ar,xr,[(']{{eval:-(a)-(r)}};{{eval:(r)-(a)}}[',IV,[('[{{eval:-(a)-(r)}};{{eval:(r)-(a)}}]','Crochets',mbk,'[-8;2]'),(']-{{r}};{{r}}[','Centre oublié',"Ton intervalle est centré en zéro : regarde de quel nombre on mesure la distance.",']-5;5['),(']{{eval:(a)-(r)}};{{eval:(a)+(r)}}[','Signe du centre',"Tu as pris le nombre opposé comme centre.",']-2;8[')])],[']-8;2['],
   ["$"+av('x+{{a}}')+"="+av('x-(-{{a}})')+"$ est la distance entre $x$ et $-{{a}}$ : elle est strictement inférieure à ${{r}}$.","$x$ est entre $-{{a}}-{{r}}$ et $-{{a}}+{{r}}$, bornes exclues : $]{{eval:-a-r}}\\,;\\,{{eval:r-a}}[$."],h22)],shared={'cleanCoefficients':True})
RG="Représente sur la droite graduée l'ensemble des réels $x$ tels que $%s$.\n\n```line\nstart: -6\nend: 6\nstep: 1\nrepresenter: %s\n```"
v3={'a':'1..3','r':'1..4'}
modele(D,'O22c-representer-les-solutions',"Résoudre une inéquation avec une valeur absolue : cas 3",'Représenter les solutions sur une droite graduée.',EQ,'2-246',[
 V(RG%(av('x-{{a}}')+'\\leqslant {{r}}','[{{eval:(a)-(r)}}, {{eval:(a)+(r)}}]'),v3,{'a':1,'r':2},[],['[-1 ; 3]'],["$"+av('x-{{a}}')+"$ est la distance entre $x$ et ${{a}}$ : elle est d'au plus ${{r}}$.","On va de ${{a}}-{{r}}={{eval:a-r}}$ à ${{a}}+{{r}}={{eval:a+r}}$, bornes comprises."],h22,['a + r <= 5'],[('crochets',[']-1 ; 3['],'incorrect'),('centre opposé',['[-3 ; 1]'],'incorrect')]),
 V(RG%(av('x+{{a}}')+'<{{r}}',']{{eval:-(a)-(r)}}, {{eval:(r)-(a)}}['),v3,{'a':1,'r':2},[],[']-3 ; 1['],["$"+av('x+{{a}}')+"$ est la distance entre $x$ et $-{{a}}$ : elle est strictement inférieure à ${{r}}$.","On va de $-{{a}}-{{r}}={{eval:-a-r}}$ à $-{{a}}+{{r}}={{eval:r-a}}$, bornes exclues."],h22,['a + r <= 5'],[('crochets',['[-3 ; 1]'],'incorrect'),('centre opposé',[']-1 ; 3['],'incorrect')])],delay=90)
h23="Le centre est le milieu des deux bornes ; le rayon est la distance du centre à une borne."
c23={'a':'-6..6','r':'2..7'};xc={'a':2,'r':3}
ce=('{{eval:(a)+(r)}}','Borne au lieu du centre',"Tu as donné une borne : on cherche le milieu.",'5')
dl=('{{eval:2*(r)}}','Longueur au lieu du rayon',"Tu as donné la longueur de l'intervalle : le rayon en est la moitié.",'6')
I='[{{eval:(a)-(r)}}\\,;\\,{{eval:(a)+(r)}}]'
s23=["Centre : $\\dfrac{ {{eval:a-r}}+{{if:a+r<0|({{eval:a+r}})|{{eval:a+r}}}} }{2}={{a}}$.","Rayon : ${{eval:a+r}}-{{if:a<0|({{a}})|{{a}}}}={{r}}$."]
modele(D,'O23a-centre-et-rayon',"Trouver le centre et le rayon d'un intervalle","Le milieu des bornes, puis la distance du centre à une borne.",EQ,'2-246',[
 V("L'intervalle $"+I+"$ a pour centre $?$ et pour rayon $?$.",c23,xc,[('{{a}}',{},[ce,('{{eval:2*(a)}}','Somme non divisée par 2',"Tu as additionné les bornes : il reste à diviser par deux.",'4')]),('{{r}}',{},[dl])],['2','3'],s23,h23,['a != 0','a != r','a != -r'])])
modele(D,'O23b-donner-a-et-r',"Écrire un intervalle à l'aide d'une valeur absolue : cas 1",'Donner a et r.',EQ,'2-246',[
 V("L'intervalle $"+I+"$ est l'ensemble des réels $x$ tels que $"+av('x-a')+"\\leqslant r$, avec $a=?$ et $r=?$.",c23,xc,[('{{a}}',{},[('-{{a}}','Signe du centre',"Vérifie le signe : le centre est dans l'intervalle, à égale distance des deux bornes.",'-2'),ce]),('{{r}}',{},[dl])],['2','3'],["$a$ est le centre de l'intervalle, le milieu des bornes : $a={{a}}$.","$r$ est la distance du centre à une borne : $r={{r}}$."],h23,['a > 0','a != r'])]+[
 V("L'intervalle $"+I+"$ est l'ensemble des réels $x$ tels que $"+av('x-a')+"\\leqslant r$, avec $a=?$ et $r=?$.",{'c':'1..6','a':'eval:-(c)','r':'2..7'},{'c':1,'a':-1,'r':4},[('{{a}}',{},[('{{c}}','Signe du centre',"Vérifie le signe : le centre est dans l'intervalle, à égale distance des deux bornes.",'1'),('{{eval:(a)+(r)}}',ce[1],ce[2],'3')]),('{{r}}',{},[('{{eval:2*(r)}}',dl[1],dl[2],'8')])],['-1','4'],["$a$ est le centre de l'intervalle, le milieu des bornes : $a={{a}}$.","$r$ est la distance du centre à une borne : $r={{r}}$."],h23)])
IQ="L'intervalle $%s$ est l'ensemble des solutions d'une inéquation de la forme $"+av('x-a')+"\\leqslant r$. Écris cette inéquation.\n\n$?$"
def ie(I,vars,ex,L,Lc,errs,steps,extra=(),cond=()): return V(IQ%I,vars,ex,[(L,{},errs)],[Lc],steps,h23,cond,extra)
modele(D,'O23c-ecrire-l-inequation',"Écrire un intervalle à l'aide d'une valeur absolue : cas 2",'Écrire l\'inéquation entière ; centre négatif ou décimal.',EQ,'2-246',[
 ie('[{{eval:-(c)-(r)}}\\,;\\,{{eval:(r)-(c)}}]',{'c':'1..6','r':'2..7'},{'c':1,'r':4},av('x+{{c}}')+'\\leqslant {{r}}',av('x+1')+'\\leqslant 4',[(av('x-{{c}}')+'\\leqslant {{r}}','Signe du centre',"Le centre est négatif : soustraire un nombre négatif revient à ajouter son opposé.",av('x-1')+'\\leqslant 4'),(av('x+{{c}}')+'\\leqslant {{eval:2*(r)}}','Longueur au lieu du rayon',dl[2],av('x+1')+'\\leqslant 8')],
   ["Centre : $-{{c}}$ ; rayon : ${{r}}$.","$"+av('x-(-{{c}})')+"\\leqslant {{r}}$, c'est-à-dire $"+av('x+{{c}}')+"\\leqslant {{r}}$."],[('forme x − (−1)',[av('x-(-1)')+'\\leqslant 4'],'correct'),('ordre inversé',[av('-1-x')+'\\leqslant 4'],'correct'),('inégalité stricte',[av('x+1')+'<4'],'incorrect')]),
 ie('[{{lo}}\\,;\\,{{hi}}]',{'lo':'-7..-3','l':'3|5|7','hi':'eval:(lo)+(l)','c':'eval:-(2*(lo)+(l))/2;d','r':'eval:(l)/2;d'},{'lo':-5,'l':7,'hi':2,'c':1.5,'r':3.5},av('x+{{c}}')+'\\leqslant {{r}}',av('x+1.5')+'\\leqslant 3.5',[(av('x-{{c}}')+'\\leqslant {{r}}','Signe du centre',"Le centre est négatif : soustraire un nombre négatif revient à ajouter son opposé.",av('x-1.5')+'\\leqslant 3.5'),(av('x+{{c}}')+'\\leqslant {{l}}','Longueur au lieu du rayon',dl[2],av('x+1.5')+'\\leqslant 7')],
   ["Centre : $\\dfrac{ {{lo}}+{{if:hi<0|({{hi}})|{{hi}}}} }{2}=-{{c}}$ ; rayon : $\\dfrac{ {{l}} }{2}={{r}}$.","$"+av('x-(-{{c}})')+"\\leqslant {{r}}$, c'est-à-dire $"+av('x+{{c}}')+"\\leqslant {{r}}$."],[('virgule',[av('x+1{,}5')+'\\leqslant 3{,}5'],'correct'),('fractions',[av('x+\\frac{3}{2}')+'\\leqslant\\frac{7}{2}'],'correct')],['c > 0']),
],options={'constraints':{'form':'off','signs':'off','brackets':'off'}},shared=SD)
