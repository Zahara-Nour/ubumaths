# Groupe 1 « Somme de deux variables aléatoires » : O1 à O6
from lib import *
G='sommes'
# O1
def ens(*l): return r'\{ '+' ; '.join(e(x) for x in l)+r' \}'
def val(st,vs,juste,err,steps,h,conds=()):
    return V(P(st,"Écris un ensemble entre accolades.","L'ensemble des valeurs possibles de $X+Y$ est $?$."),vs,B(juste,*err,answerKind='intervalles'),steps,h,conds)
H1="Fais un tableau : les valeurs de $X$ en ligne, celles de $Y$ en colonne."
TT=('Termes ajoutés rang par rang',"Chaque valeur de $X$ peut tomber avec chaque valeur de $Y$ : il manque des sommes.")
UN=('Valeurs des deux variables réunies',"Ce sont les valeurs de $X$ et celles de $Y$ : il faut les ajouter.")
M(G,'O1-valeurs-d-une-somme',"Trouver les valeurs possibles d'une somme","Deux couples donnent parfois la même somme.",SOM,'TSPE-518',1,75,[
 val(r"$X$ et $Y$ sont deux variables aléatoires indépendantes. $X$ prend les valeurs ${{a}}$ et ${{eval:a+r}}$ ; $Y$ prend les valeurs ${{b}}$ et ${{eval:b+s}}$. Aucune de ces valeurs n'a une probabilité nulle.",
  {'a':'0..4','b':'1..5','r':'1..4','s':'2..7'},ens('a+b','a+b+r','a+b+s','a+b+r+s'),[(ens('a+b','a+b+r+s'),*TT),(ens('a','a+r','b','b+s'),*UN)],
  [r"On ajoute chaque valeur de $X$ à chaque valeur de $Y$ : ${{a}}+{{b}}={{eval:a+b}}$, ${{eval:a+r}}+{{b}}={{eval:a+r+b}}$, ${{a}}+{{eval:b+s}}={{eval:a+b+s}}$ et ${{eval:a+r}}+{{eval:b+s}}={{eval:a+b+r+s}}$.",
   "L'ensemble des valeurs de $X+Y$ est $"+ens('a+b','a+b+r','a+b+s','a+b+r+s')+"$."],H1,['r < s']),
 val(r"On joue à deux jeux indépendants. Le premier rapporte $X={{a}}$ ou $X={{eval:a+r}}$ points ; le second rapporte $Y={{b}}$ ou $Y={{eval:b+r}}$ points. Aucun de ces résultats n'est impossible.",
  {'a':'0..5','b':'1..9','r':'2..6'},ens('a+b','a+b+r','a+b+2*r'),[(ens('a+b','a+b+2*r'),*TT),(ens('a','a+r','b','b+r'),*UN)],
  [r"On ajoute chaque valeur de $X$ à chaque valeur de $Y$ : ${{a}}+{{b}}={{eval:a+b}}$, ${{eval:a+r}}+{{b}}={{eval:a+r+b}}$, ${{a}}+{{eval:b+r}}={{eval:a+b+r}}$ et ${{eval:a+r}}+{{eval:b+r}}={{eval:a+b+2*r}}$.",
   "Deux couples donnent la même somme, ${{eval:a+b+r}}$ : on ne l'écrit qu'une fois. L'ensemble des valeurs de $X+Y$ est $"+ens('a+b','a+b+r','a+b+2*r')+"$."],H1,['a != b'])])
# O2
def tab(n,l): return '| $%s$ | '%n.lower()+' | '.join('$%s$'%a for a,_ in l)+' |\n|'+'---|'*(len(l)+1)+'\n| $P(%s=%s)$ | '%(n,n.lower())+' | '.join('$%s$'%b for _,b in l)+' |'
T2="Calculer la probabilité d'une valeur de la somme : cas %d"
H2="Quels couples de valeurs de $X$ et de $Y$ donnent cette somme ?"
UNS="Un autre couple de valeurs donne la même somme : ajoute sa probabilité."
AD=('Probabilités additionnées',"Les variables sont indépendantes : la probabilité d'un couple est un produit, pas une somme.")
px=lambda *v:[(i+v[0],x) for i,x in enumerate(v[1:])]
LOI={'a':'1..7','b':'1..7','c':'1..7','g':'1..7'}
ind="Deux variables aléatoires **indépendantes** $X$ et $Y$ suivent les lois données par ces tableaux."
M(G,'O2a-deux-lois-donnees',T2%1,"Les deux lois sont données par des tableaux.",SOM,'TSPE-518',2,120,[
 V(P(ind,tab('X',px(0,d('a/10'),d('b/10'),d('(10-a-b)/10'))),tab('Y',px(0,d('c/10'),d('g/10'),d('(10-c-g)/10'))),"$P(X+Y=2)=?$"),LOI,
  D_('(a*(10-c-g)+b*g+(10-a-b)*c)/100',('b*g/100','Un seul couple',UNS),('(a*(10-c-g)+b*g)/100','Un couple oublié',UNS),('2',*AD)),
  ["Trois couples de valeurs donnent $2$ : $(0\\,;2)$, $(1\\,;1)$ et $(2\\,;0)$.",r"Les variables sont indépendantes : la probabilité est $"+d('a/10')+r"\times"+d('(10-c-g)/10')+"+"+d('b/10')+r"\times"+d('g/10')+"+"+d('(10-a-b)/10')+r"\times"+d('c/10')+"="+d('(a*(10-c-g)+b*g+(10-a-b)*c)/100')+"$."],H2,['a+b <= 9','c+g <= 9']),
 V(P(ind,tab('X',px(1,d('a/10'),d('b/10'),d('(10-a-b)/10'))),tab('Y',px(0,d('c/10'),d('g/10'),d('(10-c-g)/10'))),"$P(X+Y=2)=?$"),LOI,
  D_('(a*g+b*c)/100',('a*g/100','Un couple oublié',UNS),('b*c/100','Un couple oublié',UNS),('(a+g+b+c)/10',*AD)),
  ["Deux couples de valeurs donnent $2$ : $(1\\,;1)$ et $(2\\,;0)$.",r"Les variables sont indépendantes : la probabilité est $"+d('a/10')+r"\times"+d('g/10')+"+"+d('b/10')+r"\times"+d('c/10')+"="+d('(a*g+b*c)/100')+"$."],H2,['a+b <= 9','c+g <= 9'])])
N='min(min(s-1,4),min(8,13-s))'
M(G,'O2b-lois-a-trouver',T2%2,"Situation concrète, les deux lois sont à trouver.",SOM,'TSPE-518',2,120,[
 V(P(r"On lance un dé équilibré à quatre faces, numérotées de $1$ à $4$, et un dé équilibré à huit faces, numérotées de $1$ à $8$.",r"La probabilité que la somme des deux numéros soit égale à ${{s}}$ est $?$."),{'s':'3..11'},
  B('{{eval:'+N+'/32}}',('{{eval:1/32}}','Un seul couple',"Plusieurs couples de numéros donnent cette somme : compte-les tous."),('{{eval:1/11}}','Sommes équiprobables',"Les onze sommes possibles n'ont pas toutes la même probabilité : compte les couples de numéros."),('{{eval:'+N+'/12}}','Faces ajoutées',"Il y a $4\\times8$ couples de numéros, pas $4+8$.")),
  [r"Il y a $4\times8=32$ couples de numéros, tous de même probabilité.",r"La somme vaut ${{s}}$ quand le premier dé donne un numéro de ${{eval:max(1,s-8)}}$ à ${{eval:min(4,s-1)}}$ et le second le complément : ${{eval:"+N+"}}$ couples.",r"La probabilité est $"+fr(e(N),'32')+r"{{if:gcd("+N+",32) > 1|={{eval:"+N+"/32}}|}}$."],"Combien y a-t-il de couples de numéros en tout ? Lesquels donnent ${{s}}$ ?"),
 V(P(r"Une urne A contient $10$ boules : ${{a}}$ portent le numéro $0$, les autres le numéro $1$. Une urne B contient $10$ boules : ${{b}}$ portent le numéro $1$, les autres le numéro $2$. On tire au hasard une boule dans chaque urne.","La probabilité que la somme des deux numéros soit égale à $2$ est $?$."),{'a':'2..8','b':'2..8'},
  D_('(a*(10-b)+(10-a)*b)/100',('a*(10-b)/100','Un couple oublié',UNS.replace('de valeurs','de numéros')),('(10-a)*b/100','Un couple oublié',UNS.replace('de valeurs','de numéros')),('{{eval:1/3}}','Sommes équiprobables',"Les sommes $1$, $2$ et $3$ n'ont pas la même probabilité : passe par les couples de numéros.")),
  ["Deux couples de numéros donnent $2$ : $0$ puis $2$, et $1$ puis $1$.",r"Les tirages sont indépendants : la probabilité est $"+d('a/10')+r"\times"+d('1-b/10')+"+"+d('1-a/10')+r"\times"+d('b/10')+"="+d('(a*(10-b)+(10-a)*b)/100')+"$."],"Écris d'abord la loi du numéro tiré dans chaque urne.")])
# O3
T3="Calculer l'espérance d'une somme : cas %d"
CO=('Coefficients oubliés',"Chaque coefficient multiplie l'espérance de sa variable.")
M(G,'O3a-esperances-donnees',T3%1,"E(X) et E(Y) sont données, un coefficient est parfois négatif.",SOM,'TSPE-519',1,60,[
 V(P(r"Deux variables aléatoires $X$ et $Y$ vérifient $E(X)={{u}}$ et $E(Y)={{w}}$.",r"$E({{a}}X{{b;+}}Y)=?$"),{'u':'1..9;±','w':'1..9;±','a':'2..6','b':'2..6;±'},
  B(e('a*u+b*w'),(e('u+w'),*CO),(e('a*u-b*w'),'Erreur de signe',"Vérifie le signe du second terme."),(e('a^2*u+b^2*w'),'Coefficients au carré',"Les coefficients se mettent au carré pour une variance, pas pour une espérance.")),
  [r"Par linéarité, $E({{a}}X{{b;+}}Y)={{a}}E(X){{b;+}}E(Y)$.",r"L'espérance cherchée est ${{a}}\times{{u;()}}{{b;+}}\times{{w;()}}={{eval:a*u+b*w}}$."],"L'espérance est linéaire : que devient-elle pour une somme, et quand on multiplie par un nombre ?"),
 V(P(r"Deux variables aléatoires $X$ et $Y$ vérifient $E(X)="+d('u/10')+"$ et $E(Y)="+d('w/10')+"$. On pose $Z={{a}}X-{{b}}Y+{{c}}$.","$E(Z)=?$"),{'u':'11..79','w':'11..79','a':'2..5','b':'2..5','c':'1..9'},
  D_('(a*u-b*w)/10+c',('(a*u-b*w)/10','Constante oubliée',"L'espérance de la constante est cette constante : ne l'oublie pas."),('(a*u+b*w)/10+c','Erreur de signe',"Le coefficient de $Y$ est négatif."),('(u-w)/10+c',*CO)),
  ["Par linéarité, $E(Z)={{a}}E(X)-{{b}}E(Y)+{{c}}$.",r"$E(Z)={{a}}\times"+d('u/10')+r"-{{b}}\times"+d('w/10')+"+{{c}}="+d('(a*u-b*w)/10+c')+"$."],"L'espérance est linéaire. Que vaut l'espérance d'une constante ?",['u != w'])])
M(G,'O3b-situation-concrete',T3%2,"Situation concrète, la somme est à écrire, variables non indépendantes.",SOM,'TSPE-526',2,90,[
 V(P(r"Dans une boulangerie, une baguette coûte ${{p}}$ € et un gâteau ${{q}}$ €. Un client achète en moyenne $"+d('u/10')+"$ baguette et $"+d('w/10')+"$ gâteau. Ces deux nombres ne sont pas indépendants.",r"En moyenne, un client dépense $?$ €."),{'p':'1|2','q':'3..6','u':'11..19','w':'3..9'},
  D_('(p*u+q*w)/10',('(u+w)/10','Prix oubliés',"C'est le nombre moyen d'articles achetés : chacun a son prix."),('(p+q)*(u+w)/10','Prix ajoutés',"Chaque prix ne multiplie que le nombre moyen de ses articles."),('(q*u+p*w)/10','Prix échangés',"Tu as échangé les deux prix.")),
  [r"On note $X$ le nombre de baguettes et $Y$ le nombre de gâteaux : la dépense est ${{p}}X+{{q}}Y$.".replace('${{p}}X','${{if:p==1||{{p}}}}X'),r"La linéarité de l'espérance vaut même si $X$ et $Y$ ne sont pas indépendantes : ${{p}}\times"+d('u/10')+r"+{{q}}\times"+d('w/10')+"="+d('(p*u+q*w)/10')+"$."],"Écris la dépense avec le nombre $X$ de baguettes et le nombre $Y$ de gâteaux."),
 V(P(r"Une livreuse gagne ${{f}}$ € par jour, plus ${{a}}$ € par colis livré. Elle livre en moyenne $"+d('u/10')+"$ colis le matin et $"+d('w/10')+"$ colis l'après-midi. Plus elle en livre le matin, moins elle en livre l'après-midi.",r"En moyenne, elle gagne $?$ € par jour."),{'f':'20..40','a':'2..4','u':'125..189','w':'65..119'},
  D_('f+a*(u+w)/10',('a*(u+w)/10','Part fixe oubliée',"Elle gagne aussi une somme fixe chaque jour."),('f+(u+w)/10','Prix du colis oublié',"Chaque colis rapporte ${{a}}$ €."),('f+(a*u+w)/10',"Après-midi mal compté","Les colis de l'après-midi rapportent aussi ${{a}}$ € chacun.")),
  ["On note $X$ et $Y$ les nombres de colis du matin et de l'après-midi : le gain est ${{a}}(X+Y)+{{f}}$.",r"La linéarité de l'espérance vaut même si $X$ et $Y$ ne sont pas indépendantes : ${{a}}\times("+d('u/10')+"+"+d('w/10')+")+{{f}}="+d('f+a*(u+w)/10')+"$."],"Écris le gain avec le nombre $X$ de colis du matin et le nombre $Y$ de colis de l'après-midi.")])
# O4
T4="Calculer la dispersion de aX + b : cas %d"
CA=('Coefficient non mis au carré',"Pour une variance, le coefficient se met au carré.")
M(G,'O4a-variance',T4%1,"Variance de aX + b.",SOM,'TSPE-521',1,60,[
 V(P(r"Une variable aléatoire $X$ a pour variance $"+d('v/10')+"$. On pose $Y={{a}}X{{b;+}}$.","$V(Y)=?$"),{'a':'2..6;±','b':'2..9;±','v':'11..39'},
  D_('a^2*v/10',('a*v/10',*CA),('a^2*v/10+b','Constante ajoutée',"Ajouter une constante décale les valeurs sans changer leur dispersion."),('a*v/10+b',"Calcul d'une espérance","C'est la règle de l'espérance, pas celle de la variance.")),
  ["$V(aX+b)=a^2V(X)$.",r"$V(Y)={{a;()}}^2\times"+d('v/10')+"="+d('a^2*v/10')+"$."],"Ajouter une constante change-t-il la dispersion ? Et multiplier par un nombre ?"),
 V(P(r"À un jeu, le nombre $X$ de cibles touchées a pour variance $"+d('v/10')+"$. On paie ${{b}}$ € pour jouer et chaque cible touchée rapporte ${{a}}$ €. On note $G$ le gain, mise déduite.","$V(G)=?$"),{'a':'2..6','b':'2..9','v':'6..29'},
  D_('a^2*v/10',('a*v/10',*CA),('a^2*v/10-b','Mise retranchée',"La mise décale tous les gains : elle ne change pas la dispersion."),('a*v/10-b',"Calcul d'une espérance","C'est la règle de l'espérance, pas celle de la variance.")),
  ["$G={{a}}X-{{b}}$ et $V(aX+b)=a^2V(X)$.",r"$V(G)={{a}}^2\times"+d('v/10')+"="+d('a^2*v/10')+"$."],"Écris d'abord $G$ en fonction de $X$.")])
M(G,'O4b-ecart-type',T4%2,"Écart type de aX + b, avec a négatif.",SOM,'TSPE-521',2,75,[
 V(P(r"Une variable aléatoire $X$ a pour écart type ${{s}}$. On pose $Y=-{{a}}X+{{b}}$.",r"$\sigma(Y)=?$"),{'a':'2..6','b':'2..20','s':'2..9'},
  B(e('a*s'),(e('-a*s'),'Écart type négatif',"Un écart type n'est jamais négatif."),(e('a^2*s'),'Coefficient au carré',"C'est la variance qui est multipliée par le carré du coefficient."),(e('b-a*s'),"Calcul d'une espérance","C'est la règle de l'espérance, pas celle de l'écart type.")),
  [r"$V(Y)=(-{{a}})^2V(X)$, donc $\sigma(Y)={{a}}\,\sigma(X)$.",r"$\sigma(Y)={{a}}\times{{s}}={{eval:a*s}}$."],"Passe par la variance de $Y$, puis prends la racine carrée."),
 V(P(r"Un élève commence un jeu avec ${{b}}$ points et perd ${{a}}$ points par erreur. Son nombre d'erreurs $X$ a pour variance ${{eval:s^2}}$. On note $N$ son nombre de points à la fin.",r"$\sigma(N)=?$"),{'a':'2..5','b':'50|60|80|100','s':'2..6'},
  B(e('a*s'),(e('-a*s'),'Écart type négatif',"Un écart type n'est jamais négatif."),(e('a^2*s^2'),'Racine oubliée',"C'est la variance de $N$ : l'écart type est sa racine carrée."),(e('a*s^2'),'Variance prise pour un écart type',"${{eval:s^2}}$ est la variance de $X$, pas son écart type.")),
  ["$N={{b}}-{{a}}X$, donc $V(N)=(-{{a}})^2V(X)={{eval:a^2}}\\times{{eval:s^2}}={{eval:a^2*s^2}}$.",r"$\sigma(N)=\sqrt{ {{eval:a^2*s^2}} }={{eval:a*s}}$."],"Écris $N$ en fonction de $X$, puis calcule d'abord $V(N)$.")])
# O5
T5="Calculer la dispersion d'une somme : cas %d"
i2="Deux variables aléatoires **indépendantes** $X$ et $Y$ "
SO=('Variances soustraites',"Même pour une différence, les variances s'ajoutent.")
M(G,'O5a-difference',T5%1,"Variance de X − Y.",SOM,'TSPE-527',2,60,[
 V(P(i2+r"vérifient $V(X)={{u}}$ et $V(Y)={{w}}$.","$V(X-Y)=?$"),{'u':'8..30','w':'2..7'},
  B(e('u+w'),(e('u-w'),*SO),(e('u*w'),'Variances multipliées',"Les variances s'ajoutent, elles ne se multiplient pas."),(e('u^2+w^2'),'Variances au carré',"${{u}}$ et ${{w}}$ sont déjà des variances : ne les mets pas au carré.")),
  ["$X$ et $Y$ sont indépendantes : $V(X-Y)=V(X)+(-1)^2V(Y)$.","$V(X-Y)={{u}}+{{w}}={{eval:u+w}}$."],"Écris $X-Y$ comme $X+(-1)\\times Y$."),
 V(P(r"Deux amies courent un $100$ m, indépendamment l'une de l'autre. Les écarts types de leurs temps $X$ et $Y$, en secondes, sont $"+d('s/10')+"$ et $"+d('t/10')+"$. On note $D=X-Y$ l'écart entre leurs temps.","$V(D)=?$"),{'s':'5..9','t':'2..4'},
  D_('(s^2+t^2)/100',('(s^2-t^2)/100',*SO),('(s+t)/10','Écarts types ajoutés',"Ce sont les variances qui s'ajoutent : mets les écarts types au carré."),('(s-t)/10','Écarts types soustraits',"Passe par les variances, qui s'ajoutent.")),
  ["Les temps sont indépendants : $V(D)=V(X)+(-1)^2V(Y)$, c'est-à-dire $V(X)+V(Y)$.",r"$V(D)="+d('s/10')+"^2+"+d('t/10')+"^2="+d('(s^2+t^2)/100')+"$."],"Calcule d'abord les deux variances. Une différence est aussi une somme : $X+(-1)\\times Y$.")])
M(G,'O5b-combinaison',T5%2,"Variance de aX + bY.",SOM,'TSPE-527',2,75,[
 V(P(i2+r"vérifient $V(X)={{u}}$ et $V(Y)={{w}}$.","$V({{a}}X+{{b}}Y)=?$"),{'u':'2..9','w':'2..9','a':'2..5','b':'2..5'},
  B(e('a^2*u+b^2*w'),(e('a*u+b*w'),'Coefficients non mis au carré',"Pour une variance, chaque coefficient se met au carré."),(e('u+w'),'Coefficients oubliés',"Chaque coefficient compte, et il se met au carré."),(e('(a+b)^2*(u+w)'),'Coefficients ajoutés',"Chaque coefficient ne multiplie que la variance de sa variable.")),
  ["Par indépendance, $V({{a}}X+{{b}}Y)=V({{a}}X)+V({{b}}Y)$.","De plus, $V({{a}}X)={{a}}^2V(X)$ et $V({{b}}Y)={{b}}^2V(Y)$.",r"$V({{a}}X+{{b}}Y)={{eval:a^2}}\times{{u}}+{{eval:b^2}}\times{{w}}={{eval:a^2*u+b^2*w}}$."],"Calcule séparément $V({{a}}X)$ et $V({{b}}Y)$."),
 V(P(i2+r"vérifient $V(X)={{u}}$ et $V(Y)={{w}}$.","$V({{a}}X-{{b}}Y)=?$"),{'u':'4..9','w':'2..6','a':'3..5','b':'2..3'},
  B(e('a^2*u+b^2*w'),(e('a^2*u-b^2*w'),*SO),(e('a*u-b*w'),"Calcul d'une espérance","C'est la règle de l'espérance, pas celle de la variance."),(e('a*u+b*w'),'Coefficients non mis au carré',"Pour une variance, chaque coefficient se met au carré.")),
  ["Par indépendance, $V({{a}}X-{{b}}Y)=V({{a}}X)+V(-{{b}}Y)$.","De plus, $V({{a}}X)={{a}}^2V(X)$ et $V(-{{b}}Y)=(-{{b}})^2V(Y)$.",r"$V({{a}}X-{{b}}Y)={{eval:a^2}}\times{{u}}+{{eval:b^2}}\times{{w}}={{eval:a^2*u+b^2*w}}$."],"Calcule séparément $V({{a}}X)$ et $V(-{{b}}Y)$.")])
M(G,'O5c-ecart-type',T5%3,"Écart type de X + Y.",SOM,'TSPE-527',2,75,[
 V(P(i2+r"ont pour écarts types $\sigma(X)={{s}}$ et $\sigma(Y)={{t}}$.",r"$\sigma(X+Y)=?$"),cas('c',[(3,4,5),(6,8,10),(5,12,13),(8,15,17),(9,12,15),(12,16,20),(7,24,25)],'s t r'),
  B('{{r}}',(e('s+t'),'Écarts types ajoutés',"Ce sont les variances qui s'ajoutent, pas les écarts types."),(e('r^2'),'Racine oubliée',"C'est la variance de $X+Y$ : l'écart type est sa racine carrée.")),
  ["Par indépendance, $V(X+Y)=V(X)+V(Y)$, c'est-à-dire ${{s}}^2+{{t}}^2={{eval:r^2}}$.",r"$\sigma(X+Y)=\sqrt{ {{eval:r^2}} }={{r}}$."],"Passe par les variances."),
 V(P(r"Un trajet se fait en bus, puis en train. La durée du bus a pour variance ${{u}}$, celle du train a pour variance ${{w}}$ (durées en minutes). Ces durées sont indépendantes.",r"L'écart type de la durée totale est $?$ minutes."),cas('c',[(5,11,4),(7,18,5),(12,24,6),(3,6,3),(15,34,7),(20,44,8),(2,7,3)],'u w r'),
  B('{{r}}',(e('r^2'),'Racine oubliée',"C'est la variance de la durée totale : l'écart type est sa racine carrée."),(e('r^2/2'),'Moitié au lieu de la racine',"L'écart type est la racine carrée de la variance, pas sa moitié.")),
  ["Les durées sont indépendantes : la variance du total est ${{u}}+{{w}}={{eval:r^2}}$.",r"L'écart type est $\sqrt{ {{eval:r^2}} }={{r}}$ minutes."],"Calcule d'abord la variance de la durée totale.")])
# O6 : même énoncé, mêmes choix
T6="Choisir la propriété à utiliser : cas %d"
CH=choix(r"$E(aX+bY)$ $=aE(X)+bE(Y)$",r"$V(X+Y)=V(X)+V(Y)$",r"$V(aX+b)=a^2V(X)$","Aucune de ces trois propriétés")
H6="Cherche-t-on une espérance ou une variance ? Les variables sont-elles indépendantes ?"
def ch(fich,n,desc,pt,bonne,sits):
    M(G,fich,T6%n,desc,SOM,pt,2,60,[V(P(s,"Quelle propriété donne $"+q+"$ ?",CH),{},Q(bonne,*[('Mauvais choix',m) for m in ms]),st,H6) for s,q,ms,st in sits])
AUC="Aucune hypothèse n'est nécessaire ici : l'une de ces propriétés suffit."
IND="Les deux variables sont indépendantes : l'une de ces propriétés suffit."
ESP="Cette propriété donne une espérance, et on cherche une variance."
VAR="Cette propriété donne une variance, et on cherche une espérance."
UNE="Cette propriété ne parle que d'une seule variable $X$."
ch('O6a-esperance-d-une-somme',1,"Espérance d'une somme, sans indépendance.",'TSPE-519',0,[
 (r"Un client achète $X$ pains et $Y$ gâteaux ; ces deux nombres ne sont pas indépendants. Un pain coûte $2$ €, un gâteau $4$ €. On connaît $E(X)$ et $E(Y)$. La dépense est $D=2X+4Y$.","E(D)",[VAR,VAR,"L'espérance d'une somme se calcule terme à terme, même sans indépendance."],["On cherche une espérance : par linéarité, $E(D)=2E(X)+4E(Y)$.","Cette propriété est vraie même si $X$ et $Y$ ne sont pas indépendantes."]),
 (r"On tire deux boules numérotées, sans remise. $X$ est le premier numéro, $Y$ le second. On connaît $E(X)$ et $E(Y)$. La somme des numéros est $S=X+Y$.","E(S)",[VAR,VAR,"L'espérance d'une somme se calcule terme à terme, même sans indépendance."],["On cherche une espérance : par linéarité, $E(S)=E(X)+E(Y)$, avec $a=b=1$.","Les tirages sont sans remise, mais cette propriété ne demande pas l'indépendance."])])
ch('O6b-variance-d-une-somme',2,"Variance d'une somme de variables indépendantes.",'TSPE-520',1,[
 (r"On lance un dé rouge et un dé bleu. $X$ est le numéro du dé rouge, $Y$ celui du dé bleu. On connaît $V(X)$ et $V(Y)$. On pose $S=X+Y$.","V(S)",[ESP,UNE,IND],["On cherche la variance d'une somme. Les deux lancers sont indépendants, donc $X$ et $Y$ aussi.","$V(S)=V(X)+V(Y)$."]),
 (r"La durée d'un trajet est $T=X+Y$, où $X$ est la durée en métro et $Y$ la durée à pied. Ces deux durées sont indépendantes. On connaît $V(X)$ et $V(Y)$.","V(T)",[ESP,UNE,IND],["On cherche la variance d'une somme de deux variables indépendantes.","$V(T)=V(X)+V(Y)$."])])
ch('O6c-variance-de-ax-plus-b',3,"Variance de aX + b.",'TSPE-521',2,[
 (r"Un taxi demande $4$ € de prise en charge et $2$ € par kilomètre. La longueur d'une course, en kilomètres, est une variable aléatoire $X$. On connaît $V(X)$. Le prix d'une course est $C=2X+4$.","V(C)",[ESP,"Il n'y a qu'une seule variable aléatoire, $X$ : $4$ est une constante.","Une seule variable et une constante : l'une de ces propriétés suffit."],["On cherche la variance de $C=2X+4$ : c'est la forme $aX+b$.","$V(C)=2^2V(X)=4V(X)$."]),
 (r"Un élève commence avec $20$ points et perd $3$ points par erreur. Son nombre d'erreurs est une variable aléatoire $X$. On connaît $V(X)$. Sa note est $N=20-3X$.","V(N)",[ESP,"Il n'y a qu'une seule variable aléatoire, $X$ : $20$ est une constante.","Une seule variable et une constante : l'une de ces propriétés suffit."],["On cherche la variance de $N=-3X+20$ : c'est la forme $aX+b$.","$V(N)=(-3)^2V(X)=9V(X)$."])])
DEP="Cette propriété demande que $X$ et $Y$ soient indépendantes, et elles ne le sont pas."
ch('O6d-variables-non-independantes',4,"Variance d'une somme, variables non indépendantes.",'TSPE-520',3,[
 (r"On lance $10$ fois une pièce. $X$ est le nombre de « pile », $Y$ le nombre de « face ». On connaît $V(X)$ et $V(Y)$. On pose $S=X+Y$.","V(S)",[ESP,DEP,UNE],["$Y=10-X$ : les variables ne sont pas indépendantes, on ne peut pas ajouter les variances.","D'ailleurs $S=10$ à chaque fois, donc $V(S)=0$."]),
 (r"Un client achète $X$ pains et $Y$ gâteaux ; plus il achète de pains, plus il achète de gâteaux. On connaît $V(X)$ et $V(Y)$. Le nombre d'articles est $N=X+Y$.","V(N)",[ESP,DEP,UNE],["On cherche la variance d'une somme, mais $X$ et $Y$ ne sont pas indépendantes.","On ne peut pas ajouter les variances : il faudrait connaitre la loi de $N$."])])
