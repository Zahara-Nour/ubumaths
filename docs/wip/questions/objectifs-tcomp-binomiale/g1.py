# Groupe 1 « Épreuves répétées et loi uniforme » : O1, O3, O4, O5
from lib import *
G='uniforme'
CART='Ensembles > Cardinal et produit cartésien > produit cartésien'; UNI='Probabilités > Autres lois > loi uniforme discrète'
FORME="Réponds par une fraction irréductible ou par un nombre décimal exact."
SOM=('Somme',"Tu as additionné : chaque élément du premier ensemble va avec chaque élément des autres, on multiplie.")
M(G,'O01-compter-couples-triplets',"Compter des couples ou des triplets","Deux ensembles, trois ensembles, ou deux fois le même ensemble.",CART,'TCOMP-330',2,60,[
 V(P(r"On considère les ensembles $A=\{1\,;2\,;\ldots\,;{{m}}\}$ et $B=\{1\,;2\,;\ldots\,;{{p}}\}$.",r"Le nombre de couples de $A\times B$ est $?$."),{'m':'5..12','p':'3..9'},
   B(e('m*p'),(e('m+p'),*SOM),(e('2*m*p'),'Deux ordres',"Tu as compté chaque couple dans les deux ordres : le premier terme vient toujours de $A$."),(e('m*(p-1)'),'Répétition interdite',"Les deux termes peuvent être égaux : l'un vient de $A$, l'autre de $B$.")),
   ["Il y a ${{m}}$ choix pour le premier terme, puis ${{p}}$ choix pour le second.",r"${{m}}\times{{p}}={{eval:m*p}}$ couples."],"Combien de choix pour le premier terme ? Et pour le second ?",['m != p']),
 V(P(r"L'ensemble $A$ a ${{a}}$ éléments, l'ensemble $B$ en a ${{b}}$ et l'ensemble $C$ en a ${{c}}$. On forme les triplets $(x\,;y\,;z)$ avec $x\in A$, $y\in B$ et $z\in C$.","Le nombre de triplets est $?$."),{'a':'3..8','b':'3..8','c':'2..6'},
   B(e('a*b*c'),(e('a+b+c'),*SOM),(e('a*b'),'Ensemble oublié',"Il manque le troisième terme du triplet, pris dans $C$."),(e('a*b+c'),'Dernier ensemble ajouté',"Le troisième terme se choisit pour chaque couple : multiplie aussi par le nombre d'éléments de $C$.")),
   [r"Pour $x$ et $y$, il y a ${{a}}\times{{b}}={{eval:a*b}}$ couples.",r"Pour chaque couple, il y a ${{c}}$ choix pour $z$ : ${{eval:a*b}}\times{{c}}={{eval:a*b*c}}$ triplets."],"Combien de choix pour chaque terme du triplet ?"),
 V(P(r"On considère l'ensemble $A=\{1\,;2\,;\ldots\,;{{m}}\}$.",r"Le nombre de couples de $A^2$ est $?$."),{'m':'5..12'},
   B(e('m^2'),(e('2*m'),'Double',"Tu as multiplié par $2$ : il y a autant de choix pour le second terme que pour le premier."),(e('m*(m-1)'),'Répétition interdite',r"Un couple peut contenir deux fois le même élément, comme $(1\,;1)$."),(e('m*(m+1)/2'),'Ordre oublié',r"L'ordre compte : $(1\,;2)$ et $(2\,;1)$ sont deux couples différents.")),
   ["Il y a ${{m}}$ choix pour le premier terme et ${{m}}$ choix pour le second : le même élément peut servir deux fois.",r"${{m}}\times{{m}}={{eval:m^2}}$ couples."],"Le même élément peut-il servir deux fois ?")])

T3="Loi uniforme ou non : cas %d"
H3="Quelles sont les valeurs de $X$ ? Ont-elles toutes la même probabilité ?"
QU=r"La variable $X$ suit-elle une loi uniforme sur un ensemble $\{1\,;2\,;\ldots\,;n\}$ ?"
CH=choix("Oui.","Non : les valeurs n'ont pas toutes la même probabilité.",r"Non : les valeurs ne sont pas $1$, $2$, …, $n$.",fixe=True)
def U(sit,vs,bonne,steps,m1,m2): return V(P(sit,QU,CH),vs,Q(bonne,m1,m2),steps,H3)
EG=('Inégalité inexistante',"Rien ne favorise une valeur : elles ont toutes la même probabilité.")
VA=lambda n:('Valeurs mal lues',"Les valeurs possibles sont bien les entiers de $1$ à $%s$."%n)
DE="Loi uniforme, probabilités inégales, ou valeurs qui ne sont pas 1, 2, …, n : même question."
oui=lambda n:["Les valeurs de $X$ sont les entiers de $1$ à $%s$, tous avec la probabilité $%s$."%(n,fr('1',n)),r"$X$ suit la loi uniforme sur $\{1\,;2\,;\ldots\,;%s\}$."%n]
M(G,'O03a-uniforme-ou-non-1',T3%1,DE,UNI,'TCOMP-285',1,45,[
 U("Une roue a ${{n}}$ secteurs de même taille, numérotés de $1$ à ${{n}}$. On la fait tourner, et $X$ est le numéro obtenu.",{'n':'5..16'},0,oui('{{n}}'),EG,VA('{{n}}')),
 U("Dans une classe de ${{n}}$ élèves, chacun a un numéro, de $1$ à ${{n}}$. On tire un élève au sort, et $X$ est son numéro.",{'n':'24..35'},0,oui('{{n}}'),EG,VA('{{n}}')),
 U("On mélange ${{n}}$ cartes, dont une seule est gagnante, puis on les retourne une par une. $X$ est le rang de la carte gagnante : $1$ si c'est la première retournée, $2$ si c'est la deuxième, et ainsi de suite.",{'n':'5..12'},0,oui('{{n}}'),EG,VA('{{n}}'))])
AC=('Loi acceptée à tort',"Compare les probabilités de deux valeurs de $X$ : elles ne sont pas égales.")
M(G,'O03b-uniforme-ou-non-2',T3%2,DE,UNI,'TCOMP-285',2,45,[
 U("Un sac contient ${{a}}$ jetons « $1$ », ${{b}}$ jetons « $2$ » et ${{c}}$ jetons « $3$ ». On tire un jeton au hasard, et $X$ est le nombre écrit dessus.",{'a':'2..4','b':'5..7','c':'8..9'},1,["$X$ prend les valeurs $1$, $2$ et $3$, mais il n'y a pas autant de jetons de chaque sorte.","$P(X=1)={{eval:a/(a+b+c)}}$ et $P(X=3)={{eval:c/(a+b+c)}}$ : les probabilités ne sont pas égales."],AC,VA('3')),
 U("On lance deux dés équilibrés à six faces, et $X$ est le **plus grand** des deux numéros obtenus (ou le numéro commun).",{},1,["$X=1$ dans un seul cas sur $36$ : les deux dés donnent $1$.","$X=6$ dans $11$ cas sur $36$ : au moins un dé donne $6$. Les probabilités ne sont pas égales."],AC,VA('6')),
 U("Une roue a quatre secteurs, numérotés de $1$ à $4$. Le secteur ${{s}}$ occupe la moitié de la roue. On la fait tourner, et $X$ est le numéro obtenu.",{'s':'1..4'},1,["$P(X={{s}})="+fr('1','2')+"$ : les trois autres valeurs se partagent l'autre moitié.","Les probabilités ne sont pas égales."],AC,VA('4'))])
OK=('Loi acceptée à tort',"Écris toutes les valeurs de $X$ : commencent-elles à $1$, et vont-elles de $1$ en $1$ ?")
PR=('Inégalité inexistante',"Ici, toutes les valeurs ont la même probabilité : regarde plutôt quelles sont ces valeurs.")
M(G,'O03c-uniforme-ou-non-3',T3%3,DE,UNI,'TCOMP-285',2,45,[
 U("On lance un dé équilibré à ${{n}}$ faces, numérotées de $1$ à ${{n}}$. $X$ est le **double** du numéro obtenu.",{'n':'4|6|8|10|12'},2,["$X$ prend les valeurs $2$, $4$, …, ${{eval:2*n}}$, toutes avec la même probabilité.","Ces valeurs ne sont pas $1$, $2$, …, $n$."],OK,PR),
 U("Une urne contient ${{n}}$ boules, numérotées de $0$ à ${{eval:n-1}}$. On tire une boule au hasard, et $X$ est son numéro.",{'n':'6..15'},2,["$X$ prend les valeurs $0$, $1$, …, ${{eval:n-1}}$, toutes avec la même probabilité.","La première valeur est $0$ au lieu de $1$ : ce n'est pas la loi cherchée."],OK,PR),
 U("On lance une pièce équilibrée. $X$ est le gain, en euros : ${{g}}$ si l'on obtient pile, et $0$ si l'on obtient face.",{'g':'2..10'},2,["$X$ prend les valeurs $0$ et ${{g}}$, avec la même probabilité.","Ces valeurs ne sont pas $1$ et $2$."],OK,PR)])

T4="Calculer une probabilité avec une loi uniforme : cas %d"
H4="Combien de numéros conviennent ? Combien y en a-t-il en tout ?"
UNE=(e('1/n'),'Une seule valeur',"C'est la probabilité d'un seul numéro : compte tous ceux qui conviennent.")
M(G,'O04a-probabilite-uniforme-1',T4%1,"« Au moins k » ou « strictement supérieur à k », dans une situation concrète.",UNI,'TCOMP-285',2,60,[
 V(P("Un ordinateur choisit au hasard un nombre entier de $1$ à ${{n}}$. "+FORME,"La probabilité que ce nombre soit **supérieur ou égal** à ${{k}}$ est $?$."),{'n':'12..30','k':'4..9'},
   B(e('(n-k+1)/n'),(e('(n-k)/n'),'Borne oubliée',"« Supérieur ou égal » compte aussi le nombre ${{k}}$ lui-même."),(e('k/n'),'Mauvais côté',"Tu as compté les nombres de $1$ à ${{k}}$ : on veut ceux à partir de ${{k}}$."),UNE),
   [r"De ${{k}}$ à ${{n}}$, il y a ${{n}}-{{k}}+1={{eval:n-k+1}}$ nombres, sur ${{n}}$ en tout.","La probabilité est $"+fr('{{eval:n-k+1}}','{{n}}')+"{{if:gcd(n-k+1,n)>1|={{eval:(n-k+1)/n}}|}}$."],H4,['n >= k+5']),
 V(P("Une tombola compte ${{n}}$ tickets, numérotés de $1$ à ${{n}}$. On en tire un au hasard. "+FORME,"La probabilité que son numéro soit **strictement supérieur** à ${{k}}$ est $?$."),{'n':'20..50','k':'6..15'},
   B(e('(n-k)/n'),(e('(n-k+1)/n'),'Borne comptée',"« Strictement supérieur » ne compte pas le numéro ${{k}}$."),(e('k/n'),'Mauvais côté',"Tu as compté les numéros de $1$ à ${{k}}$ : on veut ceux qui sont après."),UNE),
   [r"Après ${{k}}$, il reste ${{n}}-{{k}}={{eval:n-k}}$ numéros, sur ${{n}}$ en tout.","La probabilité est $"+fr('{{eval:n-k}}','{{n}}')+"{{if:gcd(n-k,n)>1|={{eval:(n-k)/n}}|}}$."],H4)])
def entre(sit,q,vs,conds,mot):
    return V(P(sit+" "+FORME,q),vs,B(e('(b-a+1)/n'),(e('(b-a)/n'),'Différence des bornes',"De ${{a}}$ à ${{b}}$, les deux bornes comptent : il manque %s."%mot),(e('(b-a-1)/n'),'Bornes exclues',"Les deux bornes sont comprises : compte-les aussi."),(e('b/n'),'Depuis 1',"Tu as compté à partir de $1$ : on commence à ${{a}}$.")),
      [r"De ${{a}}$ à ${{b}}$, bornes comprises, il y a ${{b}}-{{a}}+1={{eval:b-a+1}}$ possibilités, sur ${{n}}$ en tout.","La probabilité est $"+fr('{{eval:b-a+1}}','{{n}}')+"{{if:gcd(b-a+1,n)>1|={{eval:(b-a+1)/n}}|}}$."],"Compte les possibilités qui conviennent, sans oublier les bornes.",conds)
M(G,'O04b-probabilite-uniforme-2',T4%2,"Entre deux bornes comprises, dans une situation concrète.",UNI,'TCOMP-285',2,60,[
 entre("On tire au hasard un coureur parmi ${{n}}$, qui portent les dossards de $1$ à ${{n}}$.","La probabilité que son dossard soit compris entre ${{a}}$ et ${{b}}$, **bornes comprises**, est $?$.",{'n':'20..60','a':'4..9','b':'12..19'},[],'un dossard'),
 entre("On choisit au hasard un jour dans un mois de ${{n}}$ jours.","La probabilité que ce jour soit du ${{a}}$ au ${{b}}$, **ces deux jours compris**, est $?$.",{'n':'30|31','a':'3..10','b':'14..26'},[],'un jour')])

GR=('n','Plus grande valeur')
def esp(sit,q,vs,s1):
    return V(P(sit,q),vs,B(e('(n+1)/2'),(e('n/2'),'Moitié de n',"Tu as pris la moitié de ${{n}}$ : la moyenne est au milieu de $1$ et ${{n}}$."),('{{n}}','Plus grande valeur',"C'est la plus grande valeur, pas la moyenne."),(e('n*(n+1)/2'),'Somme sans diviser',"C'est la somme des valeurs : divise par leur nombre.")),
      [s1,r"$E(X)="+fr('{{n}}+1','2')+"={{eval:(n+1)/2;d}}$."],"Toutes les valeurs ont la même probabilité. Où est leur milieu ?")
M(G,'O05-esperance-uniforme',"Calculer l'espérance d'une loi uniforme","La loi n'est pas donnée : numéro d'une roue, dossard, rang d'une carte.",UNI,'TCOMP-357',2,60,[
 esp("Une roue a ${{n}}$ secteurs de même taille, numérotés de $1$ à ${{n}}$. On la fait tourner un très grand nombre de fois.","La moyenne des numéros obtenus est proche de $?$.",{'n':'5..24'},r"Le numéro $X$ suit la loi uniforme sur $\{1\,;2\,;\ldots\,;{{n}}\}$."),
 esp("Dans une course, ${{n}}$ coureurs portent les dossards de $1$ à ${{n}}$. On tire un coureur au hasard, et $X$ est le numéro de son dossard.","$E(X)=?$",{'n':'20..80'},r"$X$ suit la loi uniforme sur $\{1\,;2\,;\ldots\,;{{n}}\}$."),
 esp("On mélange ${{n}}$ cartes, dont une seule est gagnante, puis on les retourne une par une, jusqu'à la carte gagnante.","En moyenne, le nombre de cartes retournées est $?$.",{'n':'5..15'},"La carte gagnante a autant de chances d'être à chaque rang : le nombre $X$ de cartes retournées suit la loi uniforme de $1$ à ${{n}}$.")])
