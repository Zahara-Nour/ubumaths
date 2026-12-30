# Groupes 5 et 6, dossier « decisions » : O24, O31
from lib import *
G='decisions'
ESP='Probabilités > Variables aléatoires > espérance'; PC='Probabilités > Probabilités conditionnelles'
H1="Combien de succès en moyenne ? Combien rapportent-ils ? Que faut-il retirer ?"
def gain(st,q,vs,p,quoi,cout,conds=()):
    "n épreuves de probabilité p (expression), g € par succès, m € à payer"
    x='n*(%s)*g-m'%p
    return V(P(st,q),vs,B(e(x),(e('n*(%s)*g'%p),'%s oubliée'%cout,"Il reste à retirer les ${{m}}$ € payés au départ."),(e('n*(%s)'%p),'Nombre de succès',"C'est le nombre moyen de succès : chacun rapporte ${{g}}$ €."),(e('(%s)*g-m'%p),'Une seule épreuve',"Tu as compté une seule épreuve : il y en a ${{n}}$.")),
      ["Le nombre $X$ %s suit une loi binomiale de paramètres $n={{n}}$ et $p=%s$"%(quoi[0],quoi[1]),r"$E(X)={{n}}\times %s={{eval:n*(%s);d}}$"%(quoi[1],p),r"En moyenne : ${{eval:n*(%s);d}}\times{{g}}-{{m}}={{eval:%s;d}}$ euros."%(p,x)],H1,conds)
def equ(st,q,vs):
    return V(P(st,q),vs,B(e('(n+1)/2'),(e('n/2'),'Moitié de n',"La moyenne des entiers de $1$ à ${{n}}$ n'est pas la moitié de ${{n}}$ : elle est au milieu de $1$ et ${{n}}$."),('{{n}}','Plus grand gain',"C'est le plus grand gain possible, pas le gain moyen."),(e('n*(n+1)/2'),'Somme sans diviser',"C'est la somme des gains possibles : divise par leur nombre.")),
      [r"Le gain $X$ suit la loi uniforme sur $\{1\,;2\,;\ldots\,;{{n}}\}$, donc $E(X)="+fr('{{n}}+1','2')+"={{eval:(n+1)/2;d}}$","Le jeu est équitable si l'on paie le gain moyen, soit ${{eval:(n+1)/2;d}}$ €."],"Le jeu est équitable quand le prix est égal au gain moyen.")
def bil(st,q,vs):
    return V(P(st,q),vs,B('{{k}}',(e('d*k'),'Gain du gagnant',"C'est ce que touche un gagnant, pas le gain moyen."),(e('d*k/2'),'Une chance sur deux',"Tu as pris la moitié du lot, comme si on gagnait une fois sur deux."),('{{d}}','Une chance sur …',"C'est l'inverse de la probabilité de gagner, pas un prix.")),
      ["La probabilité de gagner est $"+fr('1','{{d}}')+"$, et le gain est alors de ${{eval:d*k}}$ €.","Gain moyen : $"+fr('1','{{d}}')+r"\times{{eval:d*k}}={{k}}$ euros.","Le jeu est équitable si l'on paie le gain moyen, soit ${{k}}$ €."],"Le jeu est équitable quand le prix est égal au gain moyen.",['d != k','d != 2'])
D1="à $1$ chance sur ${{d}}$ d'être gagnant"
M(G,'O24a-entrainement',"Utiliser une espérance : entrainement","Gain moyen avec une mise, prix équitable (loi uniforme, loi de Bernoulli).",ESP,'TCOMP-300',2,90,[
 gain("Pour jouer, on paie ${{m}}$ €, puis on lance ${{n}}$ fléchettes. Chaque fléchette touche la cible avec la probabilité ${{eval:a/10;d}}$, indépendamment des autres, et rapporte alors ${{g}}$ €.","En moyenne, le gain du joueur, mise déduite, est $?$ €.",{'n':'10|20','a':'1..5','g':'2..5','m':'5..30'},'a/10',("de fléchettes dans la cible",'{{eval:a/10;d}}'),'Mise',['n*a*g/10 != m']),
 equ("On lance un dé équilibré à ${{n}}$ faces, numérotées de $1$ à ${{n}}$. On gagne, en euros, le numéro obtenu.","Le jeu est équitable si l'on paie $?$ € pour jouer.",{'n':'4|6|8|10|12|20'}),
 bil("Dans une tombola, chaque billet a $1$ chance sur ${{d}}$ d'être gagnant. Un billet gagnant rapporte ${{eval:d*k}}$ €.","Le jeu est équitable si le billet coûte $?$ €.",{'d':'4|5|10|20','k':'1..3'})])
T24="Utiliser une espérance : cas %d"
M(G,'O24b-gain-moyen',T24%1,"Gain moyen, mise ou frais déduits ; la loi n'est pas donnée.",ESP,'TCOMP-300',2,90,[
 gain("Pour jouer, on paie ${{m}}$ €, puis on lance ${{n}}$ fois un dé équilibré à six faces. Chaque « $6$ » rapporte ${{g}}$ €.","En moyenne, le gain du joueur, mise déduite, est $?$ €.",{'n':'6|12|18','g':'3..9','m':'4..20'},'1/6',("de « $6$ »",fr('1','6')),'Mise',['n*g/6 != m']),
 gain("Un artisan paie ${{m}}$ € pour un emplacement sur un marché. ${{n}}$ personnes s'arrêtent devant ses objets. Chacune achète un objet à ${{g}}$ € avec la probabilité ${{eval:a/10;d}}$, indépendamment des autres.","En moyenne, il gagne $?$ €, une fois l'emplacement payé.",{'n':'20|30|40|50','a':'1..4','g':'5..15','m':'20|25|30|35|40'},'a/10',("d'objets vendus",'{{eval:a/10;d}}'),'Dépense',['n*a*g/10 > m'])])
M(G,'O24c-prix-equitable',T24%2,"Le prix qui rend un jeu équitable ; la loi n'est pas donnée.",ESP,'TCOMP-300',2,60,[
 equ("Une roue a ${{n}}$ secteurs de même taille, numérotés de $1$ à ${{n}}$. On la fait tourner, et on gagne en euros le numéro obtenu.","Le jeu est équitable si l'on paie $?$ € pour jouer.",{'n':'5..24'}),
 bil("On tire une carte au hasard parmi ${{d}}$ cartes, dont une seule est gagnante. Elle rapporte ${{eval:d*k}}$ €.","Le jeu est équitable si l'on paie $?$ € pour jouer.",{'d':'5..12','k':'2..4'})])
H3="Calcule le gain moyen avec chaque offre, puis compare."
ZE=('Égalité à tort',"Calcule les deux gains moyens : ils ne sont pas égaux.")
def offre(a,b,ea,eb,vs,sa,sb,m2,conds):
    c='(%s) > (%s)'%(ea,eb)
    return V(P(a,b,"Quelle offre rapporte le plus en moyenne ?",choix("L'offre {{if:%s|A|B}}."%c,"L'offre {{if:%s|B|A}}."%c,"Les deux offres rapportent autant.")),vs,
      Q(0,('Mauvaise offre',m2),ZE),[sa,sb,"L'offre {{if:%s|A|B}} rapporte le plus en moyenne."%c],H3,['(%s) != (%s)'%(ea,eb)]+conds)
M(G,'O24d-choisir-une-offre',T24%3,"Comparer deux espérances pour choisir ; la loi n'est pas donnée.",ESP,'TCOMP-300',3,90,[
 offre("**Offre A.** On fait tourner une roue à ${{n}}$ secteurs de même taille, numérotés de $1$ à ${{n}}$, et on gagne en euros le numéro obtenu.","**Offre B.** On gagne ${{s}}$ € à coup sûr.",'(n+1)/2','s',{'n':'8..20','s':'4..11'},
   "Offre A : le gain suit une loi uniforme, de moyenne $"+fr('{{n}}+1','2')+"={{eval:(n+1)/2;d}}$ euros.","Offre B : ${{s}}$ euros, toujours.","Cette offre rapporte moins en moyenne : la moyenne de la roue est au milieu de $1$ et ${{n}}$.",['abs((n+1)/2-s) <= 2']),
 offre("**Offre A.** On lance ${{n}}$ fois une pièce équilibrée, et chaque « pile » rapporte ${{g}}$ €.","**Offre B.** On lance un dé équilibré à six faces : on gagne ${{l}}$ € si l'on obtient « $6$ », et rien sinon.",'n*g/2','l/6',{'n':'4|6|8|10','g':'2..5','l':'30|42|48|60|72|90|120'},
   r"Offre A : en moyenne ${{eval:n/2}}$ « pile », donc ${{eval:n/2}}\times{{g}}={{eval:n*g/2}}$ euros.",r"Offre B : $"+fr('1','6')+r"\times{{l}}={{eval:l/6}}$ euros en moyenne.","Cette offre rapporte moins en moyenne : multiplie chaque gain par sa probabilité.",['abs(n*g/2-l/6) <= 6']),
 V(P("**Offre A.** On tire une carte parmi ${{d}}$, dont une seule est gagnante : elle rapporte ${{eval:d*s}}$ €.","**Offre B.** On gagne ${{s}}$ € à coup sûr.","Quelle offre rapporte le plus en moyenne ?",choix("L'offre A.","L'offre B.","Les deux offres rapportent autant.")),{'d':'5..12','s':'3..9'},
   Q(2,('Gros lot',"Le lot est plus gros, mais on ne le gagne qu'une fois sur ${{d}}$."),('Gain sûr',"Un gain sûr n'est pas forcément plus grand en moyenne : calcule le gain moyen de l'offre A.")),
   ["Offre A : $"+fr('1','{{d}}')+r"\times{{eval:d*s}}={{s}}$ euros en moyenne.","Offre B : ${{s}}$ euros, toujours.","Les deux offres rapportent autant en moyenne ; seule l'offre A est risquée."],H3)])

def ptm(p): return '%s*s/(%s*s+(100-%s)*(100-t))'%(p,p,p)
def deux(intro,n1,n2,qui,c,vs,bon,m1,m2,hint):
    def case(p): return A(ptm(p),2,('s/100','Condition inversée',"C'est la probabilité donnée dans l'énoncé, avec la condition dans l'autre sens."),('(%s*s+(100-%s)*(100-t))/10000'%(p,p),'Probabilité totale',"C'est la probabilité que la condition soit réalisée : il reste une division à faire."),('%s*s/(%s*s+(100-%s)*t)'%(p,p,p),'Donnée sur le contraire',"L'énoncé donne un pourcentage pour le résultat contraire : prends ce qui reste jusqu'à $100$ %."))
    def etape(nom,p): return nom+r" : $\dfrac{ {{eval:%s/100;d}}\times{{eval:s/100;d}} }{ {{eval:%s/100;d}}\times{{eval:s/100;d}}+{{eval:1-%s/100;d}}\times{{eval:1-t/100;d}} }\approx{{eval:%s;a2}}$"%(p,p,p,ptm(p))
    net=lambda p:'abs(100*(%s)-round(100*(%s))) < 0.45'%(ptm(p),ptm(p))
    return V(P(intro,"Arrondis au centième.","- %s : la probabilité %s est $?$\n- %s : la probabilité %s est $?$"%(n1,qui,n2,qui),"Que peut-on en conclure ?",choix(bon,m1[0],m2[0])),vs,
      [case('p'),case('r'),Q(0,m1[1:],m2[1:])],[c,etape(n1,'p'),etape(n2,'r'),bon],hint,[net('p'),net('r')])
M(G,'O31-meme-test-deux-populations',"Comparer un même test dans deux populations","Calculer la probabilité d'être malade sachant le test positif dans deux populations, puis conclure.",PC,'TCOMP-302',3,240,[
 deux("Un test est positif chez ${{s}}$ % des malades et **négatif** chez ${{t}}$ % des personnes saines. La maladie touche ${{p}}$ % de la population $1$ et ${{r}}$ % de la population $2$. On choisit une personne au hasard : son test est positif.","Population $1$","Population $2$","qu'elle soit malade","On divise la probabilité d'être malade avec un test positif par la probabilité d'avoir un test positif.",{'p':'1..3','r':'20|25|30|40','s':'90..98','t':'91..98'},
   "Un test positif est plus fiable là où la maladie est fréquente.",("Un test positif est plus fiable là où la maladie est rare.",'Sens inversé',"Compare tes deux résultats : lequel est le plus grand ?"),("Un test positif est aussi fiable dans les deux populations.",'Même test, même fiabilité',"Le test est le même, mais tes deux résultats sont différents."),"Fais un arbre pondéré pour chaque population, puis divise par la probabilité que le test soit positif."),
 deux("Une caméra signale ${{s}}$ % des pièces défectueuses et **ne signale pas** ${{t}}$ % des bonnes pièces. ${{p}}$ % des pièces de l'usine $1$ et ${{r}}$ % des pièces de l'usine $2$ sont défectueuses. On prend une pièce au hasard : la caméra la signale.","Usine $1$","Usine $2$","qu'elle soit défectueuse","On divise la probabilité d'une pièce défectueuse et signalée par la probabilité d'une pièce signalée.",{'p':'1..4','r':'15|20|25|30','s':'90..98','t':'92..98'},
   "Un signalement est plus fiable là où les défauts sont fréquents.",("Un signalement est plus fiable là où les défauts sont rares.",'Sens inversé',"Compare tes deux résultats : lequel est le plus grand ?"),("Un signalement est aussi fiable dans les deux usines.",'Même caméra, même fiabilité',"La caméra est la même, mais tes deux résultats sont différents."),"Fais un arbre pondéré pour chaque usine, puis divise par la probabilité que la pièce soit signalée.")])
