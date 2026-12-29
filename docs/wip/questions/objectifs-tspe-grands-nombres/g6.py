# Groupe 6 « Moyenne d'un échantillon et loi des grands nombres » : O24 à O28. M : moyenne
from lib import *
G='moyenne'
IC="D'après l'inégalité de concentration :"
CEIL=lambda x:'-floor(-(%s))'%x
MU=r"P\left(\left|M-%s\right|\geqslant%s\right)"
INEQ=r"$"+MU%(r'\mu',r'\delta')+r"\leqslant"+fr('V',r'n\delta^2')+"$"
D2=('Écart non mis au carré',"On divise par le **carré** de $\\delta$.")
MIN=('Probabilité du contraire',"Ce nombre concerne la probabilité d'être proche de l'espérance.")
NO=('n oublié',"C'est le majorant pour une seule variable : la moyenne en réunit $n$.")
PP=('p au lieu de p(1 − p)',"La variance d'une épreuve de Bernoulli est $p(1-p)$, pas $p$.")
# O24
T24="Majorer la probabilité qu'une moyenne s'écarte de l'espérance : cas %d"
H24="Quelle est la variance d'une seule variable ? Par quoi faut-il la diviser ?"
def m24(st,vs,ev,v,dl,conds,et=()):
    x='(%s)/(n*(%s)^2)'%(v,dl)
    return V(P(st,IC,"$"+ev+r"\leqslant?$"),vs,D_(x,('(%s)/(%s)^2'%(v,dl),*NO),('(%s)/(n*(%s))'%(v,dl),*D2),('1-'+x,*MIN)),list(et)+["Ici $n={{n}}$ et $\\delta="+d(dl)+"$. Le majorant est $"+fr('V',r'n\delta^2')+"="+fr(d(v),r'{{n}}\times'+d(dl)+'^2')+"="+d(x)+"$."],H24,conds)
M(G,'O24a-variance-donnee',T24%1,"La variance est donnée.",CON,'TSPE-531',2,90,[
 m24("$M$ est la moyenne d'un échantillon de taille ${{n}}$ d'une loi d'espérance ${{m}}$ et de variance ${{v}}$.",{'n':'100|200|400|500','m':'5..30','v':'1..9','k':'5|10|20'},MU%('{{m}}',d('k/10')),'v','k/10',['100*v < n*k^2']),
 m24("Une machine remplit des sachets. La masse d'un sachet, en grammes, a pour espérance ${{m}}$ et pour variance ${{v}}$. On prélève ${{n}}$ sachets, de façon indépendante. $M$ est la moyenne de leurs masses.",{'n':'20|40|50|100','m':'150|200|250|500','v':'4..20','k':'1|2|4|5'},MU%('{{m}}','{{k}}'),'v','k',['v < n*k^2'])])
PQ='t*(10-t)/100'
def f24(st,q):
    x=PQ+'/(n*(k/100)^2)'
    return V(P(st,IC,q),{'n':'500|1000|2000|4000|5000','t':'1..9','k':'5|10'},D_(x,('(t/10)/(n*(k/100)^2)',*PP),(PQ+'/(n*k/100)',*D2),(PQ+'/(k/100)^2',*NO)),["Chaque épreuve a pour variance $p(1-p)="+d('t/10')+r"\times"+d('1-t/10')+"="+d(PQ)+"$.","Le majorant est $"+fr(d(PQ),r'{{n}}\times'+d('k/100')+'^2')+"="+d(x)+"$."],"La fréquence est la moyenne de variables de Bernoulli. Quelle est leur variance ?",[PQ+' < n*(k/100)^2'])
M(G,'O24b-frequence-de-succes',T24%2,"Fréquence de succès, variance à calculer.",CON,'TSPE-531',3,120,[
 f24("On lance ${{n}}$ fois une punaise, qui tombe sur la pointe avec la probabilité $"+d('t/10')+"$. $F$ est la fréquence des lancers où elle tombe sur la pointe.",r"$P\left(\left|F-"+d('t/10')+r"\right|\geqslant"+d('k/100')+r"\right)\leqslant?$"),
 f24("Une urne contient une proportion $"+d('t/10')+"$ de boules rouges. On tire ${{n}}$ fois une boule, avec remise. $F$ est la fréquence des boules rouges obtenues.",r"La probabilité que $F$ s'écarte de $"+d('t/10')+"$ d'au moins $"+d('k/100')+"$ est inférieure ou égale à $?$.")])
# O25
T25="Choisir la démarche pour un écart à l'espérance : cas %d"
CH=choix("Appliquer l'inégalité de Bienaymé-Tchebychev à une seule variable","Appliquer l'inégalité de concentration, avec la valeur de $n$ donnée","Écrire l'inégalité de concentration, puis résoudre une inéquation d'inconnue $n$")
H25="S'agit-il d'une seule variable ou d'une moyenne ? La taille de l'échantillon est-elle connue ?"
U1="Il n'y a pas de moyenne ici : on n'étudie qu'une seule variable."; U2="Il s'agit d'une moyenne, pas d'une seule variable."
C1="La taille de l'échantillon est donnée : on n'a pas à la chercher."; C2="La taille de l'échantillon n'est pas connue : c'est elle qu'on cherche."
def ch(fich,n,desc,pt,bonne,ms,sits):
    M(G,fich,T25%n,desc,BT if pt=='TSPE-530' else CON,pt,2,60,[V(P(s,"Quelle démarche choisis-tu ?",CH),{},Q(bonne,*[('Mauvais choix',m) for m in ms]),et,H25) for s,et in sits])
ch('O25a-une-seule-variable',1,"Une seule variable.",'TSPE-530',0,[U1,U1],[
 ("La masse d'un pain, en grammes, a pour espérance $250$ et pour variance $16$. On achète un pain. On veut majorer la probabilité que sa masse s'écarte de $250$ d'au moins $10$ grammes.",["On étudie la masse d'un seul pain : c'est une seule variable, dont on connaît l'espérance et la variance.","L'inégalité de Bienaymé-Tchebychev suffit."]),
 ("On lance $100$ fois une pièce équilibrée. Le nombre $X$ de « pile » suit une loi binomiale. On veut majorer la probabilité que $X$ s'écarte de $50$ d'au moins $20$.",["On étudie le nombre $X$ de « pile », pas une moyenne. On sait calculer $E(X)$ et $V(X)$.","L'inégalité de Bienaymé-Tchebychev, appliquée à $X$, suffit."])])
ch('O25b-moyenne-d-un-echantillon',2,"Moyenne d'un échantillon de taille connue.",'TSPE-531',1,[U2,C1],[
 ("La masse d'un pain, en grammes, a pour espérance $250$ et pour variance $16$. On pèse $40$ pains, de façon indépendante. On veut majorer la probabilité que la moyenne de leurs masses s'écarte de $250$ d'au moins $2$ grammes.",["On étudie la moyenne de $40$ masses indépendantes : la taille de l'échantillon est connue.","On remplace dans l'inégalité de concentration."]),
 ("Une piscine mesure la durée de visite de $200$ personnes, de façon indépendante. L'espérance et la variance d'une durée sont connues. On veut majorer la probabilité que la durée moyenne mesurée s'écarte de l'espérance d'au moins $5$ minutes.",["On étudie la moyenne de $200$ durées indépendantes : la taille de l'échantillon est connue.","On remplace dans l'inégalité de concentration."])])
ch('O25c-taille-a-trouver',3,"Taille d'échantillon à trouver.",'TSPE-533',2,[U2,C2],[
 ("La masse d'un pain, en grammes, a pour espérance $250$ et pour variance $16$. On veut savoir combien de pains peser pour que la moyenne de leurs masses s'écarte de $250$ d'au moins $2$ grammes avec une probabilité inférieure à $0{,}05$.",["On étudie une moyenne, et on cherche la taille $n$ de l'échantillon.","On écrit que le majorant de l'inégalité de concentration est inférieur ou égal à $0{,}05$, puis on résout."]),
 ("On lance une punaise plusieurs fois pour estimer la probabilité $p$ qu'elle tombe sur la pointe. On veut que la fréquence observée soit à moins de $0{,}1$ de $p$ avec une probabilité d'au moins $0{,}9$. Combien de lancers faut-il faire ?",["La fréquence est une moyenne de variables de Bernoulli, et on cherche le nombre $n$ de lancers.","On écrit une condition sur le majorant de l'inégalité de concentration, puis on résout."])])
# O26 : risque a %, V et delta donnés
T26="Trouver une taille d'échantillon pour une précision et un risque donnés : cas %d"
H26="Écris que le majorant de l'inégalité de concentration est inférieur ou égal au risque, puis résous."
AD=('Arrondi par défaut',"Cette valeur est trop petite : arrondis à l'entier supérieur.")
def taille(st,vs,v,dl,errs,et=(),conds=(),r='a/100'):
    x='(%s)/((%s)*(%s)^2)'%(v,r,dl)
    return V(P(st),vs,B(e(CEIL(x)),(e('floor(%s)'%x),*AD),*[(e(CEIL(a)),l,m) for a,l,m in errs]),list(et)+["On veut $"+fr(d(v),r'n\times'+d(dl)+'^2')+r"\leqslant"+d(r)+"$.",r"Cela revient à $n\geqslant"+fr(d(v),d(r)+r'\times'+d(dl)+'^2')+r"\approx"+d('round(10*(%s))/10'%x)+"$.","Le plus petit entier qui convient est ${{eval:"+CEIL(x)+"}}$."],H26,['floor(%s) != %s'%(x,x)]+list(conds))
def dd(v,dl,r='a/100'): return ('(%s)/((%s)*(%s))'%(v,r,dl),*D2)
FIN="L'inégalité de concentration le garantit à partir de $n=?$."
M(G,'O26a-variance-donnee',T26%1,"La variance est donnée.",CON,'TSPE-533',3,150,[
 taille(P("$M$ est la moyenne d'un échantillon de taille $n$ d'une loi d'espérance ${{m}}$ et de variance ${{v}}$. On veut que $"+MU%('{{m}}',d('k/10'))+r"\leqslant"+d('a/100')+"$.",FIN),{'m':'5..30','v':'2|4|5|8','k':'3|6|7','a':'5|10'},'v','k/10',[dd('v','k/10'),('v/(k/10)^2','Risque oublié',"Divise aussi par le risque $"+d('a/100')+"$.")]),
 taille(P("La durée d'attente à un guichet, en minutes, a pour variance ${{v}}$. On mesure $n$ attentes indépendantes et on calcule leur moyenne. On veut que cette moyenne s'écarte de l'espérance d'au moins ${{k}}$ minutes avec une probabilité inférieure ou égale à $"+d('a/100')+"$.",FIN),{'v':'10|14|20|25|40','k':'3|6|7','a':'2|5|10'},'v','k',[dd('v','k'),('v/k^2','Risque oublié',"Divise aussi par le risque $"+d('a/100')+"$.")],conds=['v/((a/100)*k^2) > 5'])])
vp=["Chaque épreuve a pour variance $p(1-p)="+d('t/10')+r"\times"+d('1-t/10')+"="+d(PQ)+"$."]
prop={'t':'2|3|4|6|7|8','k':'3|6|7','a':'5|10'}
pe=[dd(PQ,'k/100'),('(t/10)/((a/100)*(k/100)^2)',*PP)]
M(G,'O26b-proportion',T26%2,"Proportion, variance à calculer.",CON,'TSPE-533',3,180,[
 taille(P("Une roue s'arrête sur la case gagnante avec la probabilité $"+d('t/10')+"$. On la lance $n$ fois ; $F$ est la fréquence des lancers gagnants. On veut que $P\\left(\\left|F-"+d('t/10')+r"\right|\geqslant"+d('k/100')+r"\right)\leqslant"+d('a/100')+"$.",FIN),prop,PQ,'k/100',pe,vp),
 taille(P(r"Dans une population, ${{eval:10*t}}~\%$ des personnes ont un vélo. On interroge $n$ personnes au hasard ; on assimile ce choix à des tirages avec remise. On veut que la fréquence des personnes ayant un vélo s'écarte de $"+d('t/10')+"$ d'au moins $"+d('k/100')+"$ avec une probabilité inférieure ou égale à $"+d('a/100')+"$.",FIN),prop,PQ,'k/100',pe,vp)])
R1='1-c/100'
def proche(st,vs,v,dl,et,conds=()):
    return taille(P(st,FIN),vs,v,dl,[('(%s)/((c/100)*(%s)^2)'%(v,dl),'Probabilité prise pour le risque',"$"+d('c/100')+"$ est la probabilité d'être **proche** : le risque est $1-"+d('c/100')+"$."),dd(v,dl,R1)],["Être proche avec une probabilité d'au moins $"+d('c/100')+"$, c'est s'écarter avec une probabilité d'au plus $1-"+d('c/100')+"="+d(R1)+"$."]+list(et),conds,R1)
M(G,'O26c-probabilite-d-etre-proche',T26%3,"La probabilité donnée est celle d'être proche.",CON,'TSPE-533',3,180,[
 proche("$M$ est la moyenne d'un échantillon de taille $n$ d'une loi d'espérance ${{m}}$ et de variance ${{v}}$. On veut que $P\\left(\\left|M-{{m}}\\right|<"+d('k/10')+r"\right)\geqslant"+d('c/100')+"$.",{'m':'5..30','v':'2|4|5|8','k':'3|6|7','c':'90|95'},'v','k/10',[]),
 proche("Une archère touche la cible avec la probabilité $"+d('t/10')+"$. Elle tire $n$ flèches, de façon indépendante. On veut que la fréquence des flèches qui touchent la cible soit à moins de $"+d('k/100')+"$ de $"+d('t/10')+"$ avec une probabilité d'au moins $"+d('c/100')+"$.",{'t':'6|7|8','k':'3|6|7','c':'90|95'},PQ,'k/100',vp)])
# O27
T27="Trouver la précision garantie par une taille d'échantillon"
RA=('Racine oubliée',r"C'est $\delta^2$ : prends la racine carrée.")
H27="Écris que le majorant de l'inégalité de concentration est égal au risque, puis isole $\\delta^2$."
def prec(st,q):
    v='n*a*k^2/10000'
    return V(P(st,IC,q),{**cas('c',[(100,10),(400,20),(900,30),(1600,40),(2500,50)],'n r'),'a':'1|5|10','k':'1..9'},D_('k/10',('k^2/100',*RA),('r*k/10','n oublié',"Divise aussi la variance par ${{n}}$.")),
      ["On veut $"+fr(d(v),r'{{n}}\times\delta^2')+r"\leqslant"+d('a/100')+"$.",r"Cela revient à $\delta^2\geqslant"+fr(d(v),r'{{n}}\times'+d('a/100'))+"="+d('k^2/100')+"$.",r"Donc $\delta\geqslant\sqrt{ "+d('k^2/100')+" }="+d('k/10')+"$."],H27,[v+' >= 0.2',v+' <= 40'])
v27='n*a*k^2/10000'
g27=lambda x:prec("$M$ est la moyenne d'un échantillon de taille ${{n}}$ d'une loi d'espérance $\\mu$ et de variance $"+d(v27)+"$.",r"$"+MU%(r'\mu',r'\delta')+r"\leqslant"+d('a/100')+r"$ dès que $\delta\geqslant?$.")
CF=cas('c',[(2,1600,1,10),(2,400,4,10),(5,2500,1,10),(5,1000,10,5),(5,500,5,10),(5,2000,5,5),(2,1280,5,5),(8,1600,1,10),(1,900,1,10),(9,900,1,10),(1,3600,1,5),(8,6400,1,5),(9,360,10,5),(1,180,5,10)],'t n a k')
def pf(st):
    return V(P(st,IC,r"$P\left(\left|F-"+d('t/10')+r"\right|\geqslant\delta\right)\leqslant"+d('a/100')+r"$ dès que $\delta\geqslant?$."),CF,D_('k/100',('k^2/10000',*RA),(PQ+'/(n*k/100)','Risque oublié',"Le risque $"+d('a/100')+"$ doit intervenir dans le calcul.")),
      vp+["On veut $"+fr(d(PQ),r'{{n}}\times\delta^2')+r"\leqslant"+d('a/100')+"$.",r"Cela revient à $\delta^2\geqslant"+fr(d(PQ),r'{{n}}\times'+d('a/100'))+"="+d('k^2/10000')+"$.",r"Donc $\delta\geqslant\sqrt{ "+d('k^2/10000')+" }="+d('k/100')+"$."],H27)
M(G,'O27a-entrainement',T27+" : entrainement","Variance donnée, puis fréquence de succès.",CON,'TSPE-533',3,150,[g27(0),pf("On lance ${{n}}$ fois une punaise, qui tombe sur la pointe avec la probabilité $"+d('t/10')+"$. $F$ est la fréquence des lancers où elle tombe sur la pointe.")])
M(G,'O27b-precision',T27,"Précision garantie, la taille et le risque sont donnés.",CON,'TSPE-533',3,150,[
 prec("La longueur d'une vis, en millimètres, a pour variance $"+d(v27)+"$. On mesure ${{n}}$ vis, de façon indépendante. $M$ est la moyenne des longueurs, $\\mu$ l'espérance.",r"La probabilité que $M$ s'écarte de $\mu$ d'au moins $\delta$ est inférieure ou égale à $"+d('a/100')+r"$ dès que $\delta\geqslant?$."),
 pf("Une urne contient une proportion $"+d('t/10')+"$ de boules rouges. On tire ${{n}}$ fois une boule, avec remise. $F$ est la fréquence des boules rouges obtenues.")])
# O28 : mêmes choix
T28="Juger une affirmation sur un grand nombre d'épreuves"
C28=choix("Elle est juste.","Elle est fausse : les résultats passés ne changent pas les suivants.","Elle est fausse : c'est la fréquence qui se rapproche de sa valeur théorique, pas le nombre de succès.","Elle est fausse : la fréquence se rapproche de la probabilité, mais rien ne dit qu'elle lui sera égale.")
H28="Que dit la loi des grands nombres : sur la fréquence ou sur le nombre de succès ? Avec certitude ou avec une grande probabilité ?"
NR="Cette affirmation ne s'appuie pas sur les résultats passés."; NN="L'affirmation ne porte pas sur le nombre de succès."; NE="L'affirmation ne dit pas que la fréquence sera égale à la probabilité."
def af(sit,b,ms,et): return V(P(sit,"Que penses-tu de cette affirmation ?",C28),{},Q(b,*[('Mauvais jugement',m) for m in ms]),et,H28)
s1=lambda sit:af(sit,1,["La pièce, le dé ou la roue n'a pas de mémoire : relis l'affirmation.",NN,NE],["Les épreuves sont indépendantes : la probabilité d'un succès reste la même à chaque fois.","La loi des grands nombres parle d'un très grand nombre d'épreuves ; elle n'annonce aucun rattrapage."])
s2=lambda sit,x:af(sit,2,["L'écart entre le nombre de succès et sa valeur moyenne ne tend pas vers $0$.",NR,NE],["Quand le nombre d'épreuves augmente, c'est la **fréquence** des succès qui se rapproche de la probabilité.",x])
s3=lambda sit,x:af(sit,3,["Une fréquence proche de la probabilité ne lui est pas forcément égale.",NR,NN],["La loi des grands nombres dit que la fréquence est proche de la probabilité, avec une très grande probabilité.",x])
s0=lambda sit:af(sit,0,[NR,NN,NE],["Quand le nombre d'épreuves devient très grand, la probabilité que la fréquence s'écarte de la probabilité théorique tend vers $0$.","L'affirmation parle bien de la fréquence, d'une valeur proche et d'une grande probabilité : elle est juste."])
M(G,'O28a-entrainement',T28+" : entrainement","Affirmations justes et fausses, en situation.",LGN,'TSPE-532',2,75,[
 s1("À la roulette, le rouge n'est pas sorti depuis $12$ tours. Un joueur affirme : « D'après la loi des grands nombres, le rouge a plus de chances de sortir au prochain tour. »"),
 s2("On lance une pièce équilibrée. Lina affirme : « Plus on fait de lancers, plus le nombre de “pile” se rapproche de la moitié du nombre de lancers. »","Après $10\\,000$ lancers, avoir $5\\,040$ « pile » donne une fréquence de $0{,}504$, très proche de $0{,}5$ ; pourtant l'écart est de $40$ lancers."),
 s3("On lance un dé équilibré. Hugo affirme : « Si on le lance assez longtemps, la fréquence des “6” finira par être exactement $\\dfrac{1}{6}$ et n'en bougera plus. »","Après chaque nouveau lancer, la fréquence change encore un peu."),
 s0("On lance un dé équilibré un très grand nombre de fois. Mila affirme : « La fréquence des “6” sera très probablement proche de $\\dfrac{1}{6}$. »")])
M(G,'O28b-apres-une-longue-serie',T28+" : cas 1","Après une longue série de résultats semblables.",LGN,'TSPE-532',2,60,[
 s1("Une pièce équilibrée vient de tomber huit fois de suite sur « face ». Adam affirme : « “Pile” doit rattraper son retard : il a plus d'une chance sur deux de sortir au prochain lancer. »"),
 s1("À une tombola où l'on gagne une fois sur dix, avec des tirages indépendants, Jade vient de perdre $20$ fois. Elle affirme : « J'ai tellement perdu que ma chance de gagner au prochain tirage a augmenté. »")])
M(G,'O28c-nombre-de-succes',T28+" : cas 2","Nombre de succès après un grand nombre d'épreuves.",LGN,'TSPE-532',2,60,[
 s2("Une urne contient $30~\\%$ de boules rouges. On tire des boules avec remise. Tom affirme : « Plus je fais de tirages, plus l'écart entre le nombre de boules rouges et $30~\\%$ du nombre de tirages devient petit. »","Le nombre de boules rouges, lui, s'écarte en général de plus en plus de $30~\\%$ du nombre de tirages."),
 s2("Un dé équilibré est lancé un très grand nombre de fois. Rose affirme : « Sur $6\\,000\\,000$ de lancers, il y aura très probablement entre $999\\,990$ et $1\\,000\\,010$ “6”. »","Un écart de quelques centaines de « 6 » n'a rien d'étonnant ici : rapporté à $6\\,000\\,000$ de lancers, il est minuscule.")])
M(G,'O28d-egalite',T28+" : cas 3","Fréquence observée et probabilité.",LGN,'TSPE-532',2,60,[
 s3("Un jeu en ligne annonce une partie gagnante sur quatre. Sami affirme : « Si je joue $100\\,000$ parties, la fréquence de mes parties gagnées sera exactement $0{,}25$. »","Sur $100\\,000$ parties, une fréquence de $0{,}2513$ n'aurait rien d'étonnant."),
 s3("On lance une pièce et on observe $5\\,012$ « pile » sur $10\\,000$ lancers. Nour affirme : « La fréquence n'est pas égale à $0{,}5$, donc la pièce est truquée. Avec une pièce équilibrée, la fréquence serait de $0{,}5$. »","Une fréquence de $0{,}5012$ est très proche de $0{,}5$ : elle ne prouve pas que la pièce est truquée.")])
