# Groupe 1 « Reconnaître et représenter » : O1 à O5
from commun import *
G='reconnaitre'
T1="Loi géométrique ou non : cas %d"; D1="Dire si X suit une loi géométrique et donner son paramètre : même question, mêmes choix."
QU="$X$ suit-elle une loi géométrique ?"
H1="Répète-t-on la même épreuve, avec la même probabilité ? $X$ est-il le rang du premier succès ?"
IND="Non : les épreuves ne sont pas identiques et indépendantes."; RG="Non : $X$ n'est pas le rang du premier succès."
def L1(sit,vs,p,q,bonne,steps,*m,conds=()): return V(P(sit,QU,choix("Oui, de paramètre $%s$."%p,"Oui, de paramètre $%s$."%q,IND,RG)),vs,Q(bonne,*m),steps,H1,conds)
INV=('Paramètre 1 − p',"C'est la probabilité d'un échec : le paramètre est celle du succès, l'issue qui arrête l'expérience.")
ID=('Indépendance refusée',"La probabilité du succès est la même à chaque fois, quoi qu'il se soit passé avant.")
RA=('Rang refusé',"On s'arrête au premier succès, et $X$ compte toutes les épreuves : c'est bien le rang du premier succès.")
M(G,'O01a-geometrique-ou-non-1',T1%1,D1,GEO,'TCOMP-368',1,60,[
 L1("On lance un dé équilibré à ${{n}}$ faces, numérotées de $1$ à ${{n}}$, jusqu'à obtenir le ${{n}}$. $X$ est le nombre de lancers.",{'n':'4|6|8|10|12|20'},'{{eval:1/n}}','{{eval:1-1/n}}',0,["Les lancers sont identiques et indépendants, et $X$ est le rang du premier ${{n}}$ obtenu.","À chaque lancer, la probabilité d'obtenir ${{n}}$ est $"+fr('1','{{n}}')+"$ : c'est le paramètre."],INV,ID,RA),
 L1("Une machine fabrique des pièces. Chaque pièce est **sans défaut** avec la probabilité ${{eval:1-t/100;d}}$, indépendamment des autres. On contrôle les pièces une par une, jusqu'à la première pièce défectueuse. $X$ est le nombre de pièces contrôlées.",{'t':'2..15'},'{{eval:t/100;d}}','{{eval:1-t/100;d}}',0,["On répète la même épreuve de façon indépendante, et $X$ est le rang de la première pièce défectueuse.","Le succès est « la pièce est défectueuse », de probabilité $1-{{eval:1-t/100;d}}={{eval:t/100;d}}$ : c'est le paramètre."],INV,ID,RA),
 L1("Une urne contient ${{r}}$ boules rouges et ${{b}}$ boules blanches. On tire une boule, on **la remet**, et on recommence jusqu'à tirer une boule rouge. $X$ est le nombre de tirages.",{'r':'2..4','b':'5..9'},'{{eval:r/(r+b)}}','{{eval:b/(r+b)}}',0,["On remet la boule : les tirages sont identiques et indépendants, et $X$ est le rang de la première boule rouge.","À chaque tirage, la probabilité de tirer une boule rouge est $"+fr('{{r}}','{{eval:r+b}}')+"$ : c'est le paramètre."],INV,ID,RA)])
OUI=('Loi acceptée à tort',"La probabilité du succès change d'une épreuve à l'autre : elle ne peut pas être le paramètre d'une loi géométrique.")
OUI2=('Loi acceptée à tort (échec)',"La probabilité change d'une épreuve à l'autre, et de plus tu as pris celle de l'échec.")
RB=('Mauvaise raison',"$X$ est bien le rang du premier succès : le problème vient des épreuves elles-mêmes.")
M(G,'O01b-geometrique-ou-non-2',T1%2,D1,GEO,'TCOMP-368',2,60,[
 L1("Une urne contient ${{r}}$ boules rouges et ${{b}}$ boules blanches. On tire les boules une par une, **sans les remettre**, jusqu'à tirer une boule rouge. $X$ est le nombre de tirages.",{'r':'2..4','b':'5..9'},'{{eval:r/(r+b)}}','{{eval:b/(r+b)}}',2,["Au premier tirage, la probabilité de tirer une boule rouge est $"+fr('{{r}}','{{eval:r+b}}')+"$","Après une boule blanche, il reste une boule de moins : elle devient $"+fr('{{r}}','{{eval:r+b-1}}')+"$","La probabilité change : les tirages ne sont pas identiques et indépendants."],OUI,OUI2,RB),
 L1("Un gardien a ${{n}}$ clés, dont une seule ouvre la porte. Il les essaie au hasard, en **mettant de côté** celles qui n'ouvrent pas. $X$ est le nombre de clés essayées.",{'n':'5..12'},'{{eval:1/n}}','{{eval:1-1/n}}',2,["À la première clé, la probabilité d'ouvrir est $"+fr('1','{{n}}')+"$","Après une mauvaise clé, il n'en reste que ${{eval:n-1}}$ : la probabilité devient $"+fr('1','{{eval:n-1}}')+"$","La probabilité change : les essais ne sont pas identiques et indépendants."],OUI,OUI2,RB),
 L1("Un sauteur réussit son premier essai avec la probabilité ${{eval:a/10;d}}$. Il progresse : après chaque essai raté, sa probabilité de réussir augmente de $0{,}1$. Il s'arrête au premier essai réussi. $X$ est le nombre d'essais.",{'a':'2..4'},'{{eval:a/10;d}}','{{eval:1-a/10;d}}',2,["La probabilité de réussir est ${{eval:a/10;d}}$ au premier essai, puis ${{eval:(a+1)/10;d}}$ au deuxième s'il a raté le premier.","La probabilité change : les essais ne sont pas identiques et indépendants."],OUI,OUI2,RB)])
OUR=('Loi acceptée à tort',"Relis ce que compte $X$ : ce n'est pas le nombre d'épreuves jusqu'au premier succès.")
OUR2=('Loi acceptée à tort (échec)',"Relis ce que compte $X$ ; de plus, tu as pris la probabilité d'un échec.")
IB=('Mauvaise raison',"Les épreuves sont bien identiques et indépendantes : le problème vient de ce que compte $X$.")
M(G,'O01c-geometrique-ou-non-3',T1%3,D1,GEO,'TCOMP-368',2,60,[
 L1("On lance un dé équilibré à ${{n}}$ faces, numérotées de $1$ à ${{n}}$, jusqu'à obtenir le ${{n}}$. $X$ est le nombre de lancers **ratés** avant d'obtenir ce ${{n}}$.",{'n':'4|6|8|10|12|20'},'{{eval:1/n}}','{{eval:1-1/n}}',3,["$X$ ne compte que les échecs : il peut valoir $0$, si le ${{n}}$ sort au premier lancer.","Une loi géométrique commence à $1$ : le dernier lancer, réussi, devrait être compté aussi."],OUR,OUR2,IB),
 L1("Un archer tire ${{n}}$ flèches. Chacune atteint le centre avec la probabilité ${{eval:a/10;d}}$, indépendamment des autres. $X$ est le nombre de flèches au centre.",{'n':'8..15','a':'1|2|3|4'},'{{eval:a/10;d}}','{{eval:1-a/10;d}}',3,["Le nombre de tirs est fixé d'avance, et $X$ compte des succès, pas un rang.","$X$ suit une loi binomiale, pas une loi géométrique."],OUR,OUR2,IB),
 L1("On lance un dé équilibré à ${{n}}$ faces, numérotées de $1$ à ${{n}}$, jusqu'à obtenir le ${{n}}$ **pour la deuxième fois**. $X$ est le nombre de lancers.",{'n':'4|6|8|10|12|20'},'{{eval:1/n}}','{{eval:1-1/n}}',3,["$X$ est le rang du **deuxième** succès : il vaut au moins $2$.","Une loi géométrique donne le rang du premier succès."],OUR,OUR2,IB)])

T2="Binomiale, géométrique ou aucune des deux : cas %d"; D2="Même question et mêmes choix dans les trois modèles."
H2="Les épreuves sont-elles identiques et indépendantes ? Leur nombre est-il fixé d'avance ?"
def L2(sit,vs,bonne,steps,*m): return V(P(sit,"Quelle loi suit $X$ ?",choix("Une loi binomiale.","Une loi géométrique.","Ni l'une ni l'autre.",fixe=True)),vs,Q(bonne,*m),steps,H2)
NG=('Géométrique',"Le nombre d'épreuves est fixé d'avance et $X$ compte les succès : ce n'est pas un rang.")
NN=('Aucune',"Les épreuves sont identiques et indépendantes : regarde ce que compte $X$.")
M(G,'O02a-quelle-loi-1',T2%1,D2,GEO,'TCOMP-368',1,45,[
 L2("Un vendeur appelle ${{n}}$ clients. Chacun accepte son offre avec la probabilité ${{eval:a/10;d}}$, indépendamment des autres. $X$ est le nombre de clients qui acceptent.",{'n':'8..20','a':'1..4'},0,["Les ${{n}}$ appels sont identiques et indépendants, et leur nombre est fixé.","$X$ compte les succès : il suit une loi binomiale."],NG,NN),
 L2("Une urne contient ${{r}}$ boules rouges et ${{b}}$ boules blanches. On tire ${{n}}$ fois une boule, en la remettant à chaque fois. $X$ est le nombre de boules rouges tirées.",{'r':'2..5','b':'3..8','n':'4..10'},0,["On remet la boule : les ${{n}}$ tirages sont identiques et indépendants.","$X$ compte les succès : il suit une loi binomiale."],NG,NN),
 L2("Chaque jour, il pleut avec la probabilité ${{eval:a/10;d}}$, indépendamment des autres jours. $X$ est le nombre de jours de pluie pendant les ${{n}}$ prochains jours.",{'n':'7|10|14|30','a':'2..6'},0,["On répète ${{n}}$ fois la même épreuve, de façon indépendante.","$X$ compte les jours de pluie : il suit une loi binomiale."],NG,NN)])
NB=('Binomiale',"Le nombre d'épreuves n'est pas fixé d'avance : on s'arrête au premier succès.")
M(G,'O02b-quelle-loi-2',T2%2,D2,GEO,'TCOMP-368',1,45,[
 L2("Un vendeur appelle des clients un par un, jusqu'à ce que l'un d'eux accepte son offre. Chacun accepte avec la probabilité ${{eval:a/10;d}}$, indépendamment des autres. $X$ est le nombre d'appels.",{'a':'1..4'},1,["Les appels sont identiques et indépendants, et l'on s'arrête au premier succès.","$X$ est le rang du premier succès : il suit une loi géométrique."],NB,NN),
 L2("Une urne contient ${{r}}$ boules rouges et ${{b}}$ boules blanches. On tire une boule, on la remet, et on recommence jusqu'à tirer une boule rouge. $X$ est le nombre de tirages.",{'r':'2..5','b':'3..8'},1,["On remet la boule : les tirages sont identiques et indépendants.","$X$ est le rang du premier succès : il suit une loi géométrique."],NB,NN),
 L2("Chaque jour, il pleut avec la probabilité ${{eval:a/10;d}}$, indépendamment des autres jours. $X=1$ s'il pleut demain, $X=2$ si la prochaine pluie tombe après-demain, et ainsi de suite.",{'a':'2..6'},1,["On répète la même épreuve, de façon indépendante, jusqu'au premier jour de pluie.","$X$ est le rang du premier jour de pluie : il suit une loi géométrique."],NB,NN)])
SB=('Binomiale',"Vérifie d'abord que les épreuves sont identiques et indépendantes.")
SG=('Géométrique',"Vérifie d'abord que les épreuves sont identiques et indépendantes, et que $X$ est un rang.")
M(G,'O02c-quelle-loi-3',T2%3,D2,GEO,'TCOMP-368',2,45,[
 L2("Une urne contient ${{r}}$ boules rouges et ${{b}}$ boules blanches. On tire ${{n}}$ boules une par une, **sans les remettre**. $X$ est le nombre de boules rouges tirées.",{'r':'3..5','b':'4..8','n':'3..4'},2,["On ne remet pas les boules : la composition de l'urne change après chaque tirage.","Les tirages ne sont pas indépendants : ni loi binomiale, ni loi géométrique."],SB,SG),
 L2("Dans un tiroir, ${{n}}$ piles sont mélangées, dont ${{u}}$ usées. On teste les piles une par une, en **mettant de côté** celles qu'on a testées, jusqu'à trouver une pile usée. $X$ est le nombre de piles testées.",{'n':'8..15','u':'2..3'},2,["On met de côté les piles testées : la probabilité de trouver une pile usée change à chaque fois.","Les tests ne sont pas indépendants : ni loi binomiale, ni loi géométrique."],SB,SG),
 L2("On lance ${{n}}$ dés équilibrés à six faces. $X$ est la **somme** des numéros obtenus.",{'n':'2..4'},2,["Les lancers sont indépendants, mais $X$ ne compte pas des succès, et n'est pas un rang.","Une somme de numéros ne suit ni une loi binomiale, ni une loi géométrique."],('Binomiale',"$X$ ajoute des numéros : il ne compte pas des succès."),('Géométrique',"$X$ ajoute des numéros : ce n'est pas le rang d'un premier succès."))])

SG_={'>':'P(X> {{k}})','>=':r'P(X\geqslant {{k}})','<=':r'P(X\leqslant {{k}})','<':'P(X< {{k}})'}; OR=['>','>=','<=','<']
H3="L'évènement est-il réalisé quand $X$ vaut exactement ${{k}}$ ?"
def N3(sit,ph,bon,pourquoi,vs=None):
    eg={'>':"Pour $X={{k}}$, l'évènement n'est pas réalisé : l'inégalité est stricte.",'<':"Pour $X={{k}}$, l'évènement n'est pas réalisé : l'inégalité est stricte.",'>=':"Pour $X={{k}}$, l'évènement est réalisé : l'inégalité est large.",'<=':"Pour $X={{k}}$, l'évènement est réalisé : l'inégalité est large."}[bon]
    borne=("La valeur ${{k}}$ ne convient pas : l'inégalité doit être stricte." if bon in '<>' else "La valeur ${{k}}$ convient aussi : l'inégalité doit être large.")
    j=OR.index(bon); voisin={'>':'>=','>=':'>','<=':'<','<':'<='}[bon]
    ms=[('Borne',borne) if o==voisin else ('Mauvais sens' if o[0]!=bon[0] and len(o)==len(bon) else 'Mauvais sens et borne',"C'est dans l'autre sens : "+("il faut beaucoup d'essais, donc un grand $X$." if bon[0]=='>' else "il faut peu d'essais, donc un petit $X$.")) for o in OR if o!=bon]
    return V(P(sit,ph,choix(*['$%s$'%SG_[o] for o in OR])),vs or {'k':'3..9'},Q(j,*ms),[pourquoi,eg+" On écrit $%s$"%SG_[bon]],H3)
LAN="On lance un dé jusqu'à obtenir un $6$, et $X$ est le nombre de lancers."; TI="Un archer tire jusqu'à atteindre le centre, et $X$ est le nombre de tirs."; AP="On appelle un standard jusqu'à obtenir une réponse, et $X$ est le nombre d'appels."
M(G,'O03a-entrainement',"De la phrase à la notation, pour un temps d'attente : entrainement","« Plus de », « au moins », « au plus », « moins de » avec le rang du premier succès.",GEO,'TCOMP-298',1,45,[
 N3(LAN,"La probabilité qu'il faille **plus de** ${{k}}$ lancers s'écrit :",'>',"Plus de ${{k}}$ lancers : ${{eval:k+1}}$, ${{eval:k+2}}$, et ainsi de suite."),
 N3(TI,"La probabilité qu'il faille **au moins** ${{k}}$ tirs s'écrit :",'>=',"Au moins ${{k}}$ tirs : ${{k}}$, ${{eval:k+1}}$, et ainsi de suite."),
 N3(AP,"La probabilité qu'il faille **au plus** ${{k}}$ appels s'écrit :",'<=',"Au plus ${{k}}$ appels : $1$, $2$, …, jusqu'à ${{k}}$ compris."),
 N3(LAN,"La probabilité qu'il faille **moins de** ${{k}}$ lancers s'écrit :",'<',"Moins de ${{k}}$ lancers : $1$, $2$, …, jusqu'à ${{eval:k-1}}$ compris.")])
T3="De la phrase à la notation, pour un temps d'attente : cas %d"
M(G,'O03b-phrase-notation-1',T3%1,"« Plus de », « au moins », « les k premiers essais échouent ».",GEO,'TCOMP-298',2,45,[
 N3(AP,"La probabilité qu'il faille **plus de** ${{k}}$ appels s'écrit :",'>',"Plus de ${{k}}$ appels : ${{eval:k+1}}$, ${{eval:k+2}}$, et ainsi de suite."),
 N3(LAN,"La probabilité qu'il faille **au moins** ${{k}}$ lancers s'écrit :",'>=',"Au moins ${{k}}$ lancers : ${{k}}$, ${{eval:k+1}}$, et ainsi de suite."),
 N3(TI,"La probabilité que ses ${{k}}$ premiers tirs **manquent** le centre s'écrit :",'>',"Si les ${{k}}$ premiers tirs sont manqués, le premier tir au centre vient après : au plus tôt au tir ${{eval:k+1}}$.")])
M(G,'O03c-phrase-notation-2',T3%2,"« Au plus », « moins de », « réussir pendant les k premiers essais ».",GEO,'TCOMP-298',2,45,[
 N3(LAN,"La probabilité qu'il faille **au plus** ${{k}}$ lancers s'écrit :",'<=',"Au plus ${{k}}$ lancers : $1$, $2$, …, jusqu'à ${{k}}$ compris."),
 N3(TI,"La probabilité qu'il faille **moins de** ${{k}}$ tirs s'écrit :",'<',"Moins de ${{k}}$ tirs : $1$, $2$, …, jusqu'à ${{eval:k-1}}$ compris."),
 N3(AP,"La probabilité d'obtenir une réponse **pendant les** ${{k}}$ premiers appels s'écrit :",'<=',"La première réponse arrive au plus tard à l'appel ${{k}}$.")])

def barres(titre,vals): return '```barres\ntitre: %s\naxes: k ; P(X = k) en %%\n'%titre+'\n'.join('%d = %s %%'%(j+1,v) for j,v in enumerate(vals))+'\nvaleurs: oui\ntaille: petite\n```'
GEOS=[(.5,[50,25,12.5,6.3,3.1]),(.4,[40,24,14.4,8.6,5.2]),(.3,[30,21,14.7,10.3,7.2]),(.2,[20,16,12.8,10.2,8.2])]
LIN=[([36,28,20,12,4],8),([38,29,20,11,2],9),([30,25,20,15,10],5),([32,26,20,14,8],6)]; CLO=[[6,25,38,25,6],[10,24,32,24,10],[12,23,30,23,12],[8,24,36,24,8]]
def dia(pos):
    noms='p h '+' '.join('%s%d'%(l,j) for l in 'ulz' for j in range(1,6))
    rows=[(p,1-p if p!=.3 else .7,*g,*l[0],*z) for (p,g),l,z in zip(GEOS,LIN,CLO)]; rows=[tuple(round(x,2) if isinstance(x,float) else x for x in r) for r in rows]
    fam=lambda l:['{{eval:%s%d;d}}'%(l,j) for j in range(1,6)]
    ordre={0:'ulz',1:'lzu',2:'zul'}[pos]; ordre={0:'ulz',1:'luz',2:'zlu'}[pos]
    num={l:ordre.index(l)+1 for l in ordre}
    msg={'l':('Écart constant',"Ces bâtons diminuent, mais toujours du même nombre : pour une loi géométrique, on **multiplie** toujours par le même nombre."),'z':('Cloche',"Le bâton le plus haut est au milieu : pour une loi géométrique, c'est toujours le premier.")}
    return V(P("L'un de ces trois diagrammes est celui d'une loi géométrique. Seuls les bâtons de $1$ à $5$ sont dessinés.",*[barres('Diagramme %d'%(j+1),fam(l)) for j,l in enumerate(ordre)],"Lequel ?",choix("Le diagramme $1$.","Le diagramme $2$.","Le diagramme $3$.",fixe=True)),cas('c',rows,noms),
      Q(pos,*[msg[l] for l in ordre if l!='u']),
      ["Diagramme $%d$ : le plus haut bâton est au milieu, ce n'est pas une loi géométrique."%num['z'],"Diagramme $%d$ : les bâtons diminuent toujours du même nombre. Le quotient n'est pas constant."%num['l'],"Diagramme $%d$ : chaque bâton est le précédent multiplié par ${{eval:h;d}}$ (aux arrondis près). C'est celui de la loi géométrique."%num['u']],"Quel bâton est le plus haut ? Par combien multiplie-t-on un bâton pour obtenir le suivant ?")
M(G,'O04-reconnaitre-diagramme',"Reconnaître le diagramme d'une loi géométrique","Trois diagrammes : loi géométrique, écart constant, forme en cloche.",GEO,'TCOMP-366',2,90,[dia(0),dia(1),dia(2)])
T5="Lire le diagramme d'une loi géométrique : cas %d"
def gb(p,n=6): return ['{{eval:round(1000*(1-(%s))^%d*(%s))/10;d}}'%(p,j,p) for j in range(n)]
DX="Voici le diagramme en bâtons d'une variable $X$ qui suit une loi géométrique. Les bâtons après $6$ ne sont pas dessinés."
PC_=lambda x:('100*(%s)'%x,'Pourcentage',"Tu as donné le pourcentage : écris un nombre compris entre $0$ et $1$.")
M(G,'O05a-lire-p',T5%1,"Trouver p, ou la probabilité d'un échec, sur le diagramme.",GEO,'TCOMP-366',1,45,[
 V(P(DX,barres('Loi de X',gb('a/20')),"Le paramètre de cette loi, en écriture décimale, est $?$."),{'a':'3..9'},D_('a/20',PC_('a/20'),('1-a/20','1 − p',"Le premier bâton donne directement $p$, pas $1-p$."),('(1-a/20)*a/20','Deuxième bâton',"C'est la hauteur du deuxième bâton : $p$ se lit sur le premier.")),
   ["$P(X=1)=p$ : le paramètre est la hauteur du premier bâton.",r"${{eval:5*a}}\,\%={{eval:a/20;d}}$ : c'est le paramètre cherché."],"Que vaut $P(X=1)$ pour une loi géométrique ?"),
 V(P("$X$ est le rang du premier succès quand on répète une épreuve, de façon identique et indépendante. Voici son diagramme en bâtons, jusqu'à $6$.",barres('Loi de X',gb('a/20')),"À chaque épreuve, la probabilité d'un **échec**, en écriture décimale, est $?$."),{'a':'3..9'},D_('1-a/20',PC_('1-a/20'),('a/20','p',"C'est la probabilité d'un succès : on demande celle d'un échec."),('(1-a/20)*a/20','Deuxième bâton',"C'est la probabilité d'un échec **suivi d'un succès**.")),
   ["Le premier bâton donne la probabilité d'un succès : $p={{eval:a/20;d}}$","La probabilité d'un échec est $1-{{eval:a/20;d}}={{eval:1-a/20;d}}$"],"Que vaut $P(X=1)$ pour une loi géométrique ?")])
b1,b2,b3='10*a','a*(10-a)','a*(10-a)^2/10'
vis='(100*(1-a/10)^2-100*(1-a/10)^6)'
def l5(q,vs,ans,errs,steps,h): return V(P(DX,barres('Loi de X',gb('a/10')),q),vs,D_(ans,*errs),steps,h)
M(G,'O05b-ajouter-des-batons',T5%2,"Calculer une probabilité en ajoutant des hauteurs, ou par l'évènement contraire.",GEO,'TCOMP-366',2,60,[
 l5(r"En pourcentage, $P(X\leqslant 2)$ vaut $?$.",{'a':'2|3|4|6'},b1+'+'+b2,[(b2,'Un seul bâton',"C'est la hauteur du bâton de $2$ seulement : ajoute celui de $1$."),(b1,'Borne oubliée',"« Inférieur ou égal à $2$ » compte aussi le bâton de $2$."),('100-(%s+%s)'%(b1,b2),'Contraire',"C'est la probabilité que $X$ soit plus grand que $2$.")],
   [r"$X\leqslant 2$ : on ajoute les hauteurs des deux premiers bâtons.","${{eval:10*a}}+{{eval:a*(10-a)}}={{eval:10*a+a*(10-a)}}$ %"],"Quels bâtons conviennent ?"),
 l5("En pourcentage, $P(X> 2)$ vaut $?$.",{'a':'2|3|4|6'},'100-%s-%s'%(b1,b2),[('%s+%s'%(b1,b2),'Contraire',"C'est la probabilité que $X$ soit inférieur ou égal à $2$ : passe à l'évènement contraire."),('100-%s'%b1,'Borne comptée',"« Strictement supérieur à $2$ » ne compte pas le bâton de $2$."),(b3,'Un seul bâton',"C'est la hauteur du bâton de $3$ seulement : il y en a une infinité après $2$.")],
   ["Il y a une infinité de bâtons après $2$ : on passe par l'évènement contraire.",r"$P(X\leqslant 2)$ : ${{eval:10*a}}+{{eval:a*(10-a)}}={{eval:10*a+a*(10-a)}}$ %","$P(X> 2)$ : $100-{{eval:10*a+a*(10-a)}}={{eval:100-10*a-a*(10-a)}}$ %"],"Tous les bâtons ne sont pas dessinés. Quel est l'évènement contraire ?"),
 l5(r"En pourcentage, $P(2\leqslant X\leqslant 3)$ vaut $?$.",{'a':'2|3|4|6'},b2+'+'+b3,[(b2,'Borne oubliée',"Les deux bornes comptent : il manque le bâton de $3$."),('%s+%s+%s'%(b1,b2,b3),'Depuis 1',"Tu as compté le bâton de $1$ : on commence à $2$."),(b3,'Première borne oubliée',"Les deux bornes comptent : il manque le bâton de $2$.")],
   [r"$2\leqslant X\leqslant 3$ : on ajoute les hauteurs des bâtons $2$ et $3$, bornes comprises.","${{eval:a*(10-a)}}+{{eval:a*(10-a)^2/10;d}}={{eval:a*(10-a)+a*(10-a)^2/10;d}}$ %"],"Quels bâtons conviennent, bornes comprises ?")])
