# Groupe 5 « Inégalité de Bienaymé-Tchebychev » : O20 à O23
from lib import *
G='bienayme'
# O20 : même énoncé
T20="Traduire un encadrement par un écart à l'espérance : cas %d"
H20="À quelle distance de ${{m}}$ se trouvent les deux bornes ?"
LA=('Largeur au lieu de la distance',"${{eval:2*h}}$ est la distance entre les deux bornes : prends la distance de ${{m}}$ à une borne.")
RO=('Rôles échangés',"L'écart se mesure à partir de l'espérance ${{m}}$.")
ab=lambda c,s,r:r'\left|X-{{%s}}\right|%s{{eval:%s}}'%(c,s,r)
def tr(ev,k,vs,ent='',avant=''):
    "k : 'in' (strictement entre), 'out', 'int' (entiers, bornes comprises)"
    o={'in':[ab('m','<','h'),ab('m','<','2*h'),ab('m',r'\geqslant ','h'),ab('h','<','m')],'out':[ab('m',r'\geqslant ','h'),ab('m','<','h'),ab('m',r'\geqslant ','2*h'),ab('h',r'\geqslant ','m')],
       'int':[ab('m','<','h'),ab('m','<','h-1'),ab('m','<','2*h-2'),ab('m',r'\geqslant ','h')]}[k]
    ms={'in':[LA,('Contraire',"Cette écriture dit que $X$ est loin de ${{m}}$ : c'est le contraire."),RO],'out':[('Contraire',"Cette écriture dit que $X$ est proche de ${{m}}$ : c'est le contraire."),LA,RO],
       'int':[('Borne exclue',"Avec cette écriture, ${{eval:m+h-1}}$ n'est plus possible : l'écart y vaut exactement ${{eval:h-1}}$."),('Largeur au lieu de la distance',"${{eval:2*h-2}}$ est la distance entre les deux bornes : prends la distance de ${{m}}$ à une borne."),('Contraire',"Cette écriture dit que $X$ est loin de ${{m}}$ : c'est le contraire.")]}[k]
    st={'in':[r"${{eval:m-h}}$ et ${{eval:m+h}}$ sont à la distance ${{h}}$ de ${{m}}$.",r"$X$ est strictement entre les deux : $"+ab('m','<','h')+"$."],'out':[r"${{eval:m-h}}$ et ${{eval:m+h}}$ sont à la distance ${{h}}$ de ${{m}}$.",r"$X$ est à cette distance ou plus loin : $"+ab('m',r'\geqslant ','h')+"$."],
       'int':["$X$ est un entier : ${{eval:m-h+1}}\\leqslant X\\leqslant{{eval:m+h-1}}$ veut dire ${{eval:m-h}}<X<{{eval:m+h}}$.",r"${{eval:m-h}}$ et ${{eval:m+h}}$ sont à la distance ${{h}}$ de ${{m}}$ : $"+ab('m','<','h')+"$."]}[k]
    return V(P((avant or "Une variable aléatoire $X$ a pour espérance ${{m}}$.")+ent,"Quelle probabilité est égale à $"+ev+"$ ?",choix(*['$P\\left('+x+'\\right)$' for x in o])),vs,Q(0,*ms),st,H20+(" $X$ est un entier : écris l'encadrement avec des inégalités strictes." if k=='int' else ''))
mh={'m':'30..80','h':'5..20'}
IN1=r"P({{eval:m-h}}<X<{{eval:m+h}})"; IN2=r"P\left(X\in\left]{{eval:m-h}}\,;{{eval:m+h}}\right[\right)"
OU1=r"P(X\leqslant{{eval:m-h}}\text{ ou }X\geqslant{{eval:m+h}})"; OU2=r"P\left(X\in\left]-\infty\,;{{eval:m-h}}\right]\cup\left[{{eval:m+h}}\,;+\infty\right[\right)"
EN1=r"P({{eval:m-h+1}}\leqslant X\leqslant{{eval:m+h-1}})"
ENT=" $X$ ne prend que des valeurs entières."
M(G,'O20a-entrainement',"Traduire un encadrement par un écart à l'espérance : entrainement","Entre deux valeurs, en dehors, valeurs entières.",BT,'TSPE-530',2,75,[tr(IN1,'in',mh),tr(OU1,'out',mh),tr(EN1,'int',mh,ENT)])
M(G,'O20b-entre-deux-valeurs',T20%1,"X strictement entre deux valeurs.",BT,'TSPE-530',2,60,[tr(IN1,'in',mh,avant="Le nombre $X$ de clients d'un magasin en une heure a pour espérance ${{m}}$."),tr(IN2,'in',mh)])
M(G,'O20c-en-dehors',T20%2,"X en dehors d'un intervalle.",BT,'TSPE-530',2,60,[tr(OU1,'out',mh,avant="La masse $X$ d'un fruit, en grammes, a pour espérance ${{m}}$."),tr(OU2,'out',mh)])
M(G,'O20d-valeurs-entieres',T20%3,"X à valeurs entières, bornes comprises.",BT,'TSPE-530',3,75,[tr(EN1,'int',mh,ENT),tr(EN1,'int',{'m':'50|60|80','h':'5..15'},avant="On lance ${{eval:2*m}}$ fois une pièce équilibrée. Le nombre $X$ de « pile » a pour espérance ${{m}}$.")])
# O21, O22 : v variance, r écart
T21="Majorer la probabilité d'un écart à l'espérance : cas %d"; T22="Minorer la probabilité d'un intervalle centré"
IB="D'après l'inégalité de Bienaymé-Tchebychev :"
H21=r"L'inégalité donne $P\left(\left|X-\mu\right|\geqslant\delta\right)\leqslant"+fr('V(X)',r'\delta^2')+"$."
D1=('Écart non mis au carré',"On divise la variance par le **carré** de l'écart.")
MIN=('Probabilité du contraire',"Ce nombre concerne la probabilité d'être proche de l'espérance.")
SV=('Écart type au lieu de la variance',"${{s}}$ est l'écart type : la variance est son carré.")
CV=cas('c',[(2,5),(3,5),(4,5),(6,5),(7,5),(9,5),(12,5),(16,5),(9,10),(12,10),(15,10),(20,10),(25,10),(30,10),(36,20),(50,20),(60,20)],'v r')
CSI=cas('c',[(2,5),(3,5),(4,5),(3,10),(4,10),(5,10),(6,10),(7,10),(4,20),(6,20),(5,20),(10,25),(8,20),(10,20)],'s r')
CS_=CSI
bt=lambda v:r"$"+fr('V(X)',r'\delta^2')+"="+fr(v,'{{r}}^2')+"="
PA=r"P\left(\left|X-{{m}}\right|\geqslant{{r}}\right)"
mm={'m':'40..90'}
def maj(st,ev,s=False,et=()):
    v='s^2' if s else 'v'
    err=[('s/r^2',*SV)] if s else [('v/r',*D1)]
    err+= [('s^2/r',*D1)] if s else []
    return V(P(st,IB,"$"+ev+r"\leqslant?$"),{**mm,**(CS_ if s else CV)},D_('(%s)/r^2'%v,*err,('1-(%s)/r^2'%v,*MIN)),(["$V(X)={{s}}^2={{eval:s^2}}$."] if s else [])+list(et)+["L'écart à l'espérance est ${{r}}$ : le majorant est "+bt('{{eval:s^2}}' if s else '{{v}}')+d('(%s)/r^2'%v)+"$."],H21)
GV="Une variable aléatoire $X$ a pour espérance ${{m}}$ et pour variance ${{v}}$."
GS="Une variable aléatoire $X$ a pour espérance ${{m}}$ et pour écart type ${{s}}$."
OUT=r"P(X\leqslant{{eval:m-r}}\text{ ou }X\geqslant{{eval:m+r}})"
M(G,'O21a-entrainement',"Majorer la probabilité d'un écart à l'espérance : entrainement","Variance donnée, écart type donné, écart à reconnaitre.",BT,'TSPE-530',2,75,[maj(GV,PA),maj(GS,PA,True),maj(GV,OUT,et=["$X\\leqslant{{eval:m-r}}$ ou $X\\geqslant{{eval:m+r}}$ veut dire que $X$ est à une distance d'au moins ${{r}}$ de ${{m}}$."])])
M(G,'O21b-variance-donnee',T21%1,"La variance est donnée.",BT,'TSPE-530',1,60,[maj(GV,PA),maj("Le nombre $X$ de visiteurs d'un musée en une heure a pour espérance ${{m}}$ et pour variance ${{v}}$.",PA)])
M(G,'O21c-ecart-type-donne',T21%2,"L'écart type est donné.",BT,'TSPE-530',2,60,[maj(GS,PA,True),maj("La durée $X$ d'un spectacle, en minutes, a pour espérance ${{m}}$ et pour écart type ${{s}}$.",PA,True)])
CO=('Contraire oublié',"Ce nombre majore la probabilité d'être loin de l'espérance : passe au contraire.")
def mino(st,s=False):
    v='s^2' if s else 'v'
    return V(P(st,IB,r"$P({{eval:m-r}}<X<{{eval:m+r}})\geqslant?$"),{**mm,**(CS_ if s else CV)},D_('1-(%s)/r^2'%v,('(%s)/r^2'%v,*CO),('1-(%s)/(4*r^2)'%v,'Largeur au lieu de l\'écart',"L'écart est la distance de ${{m}}$ à une borne, pas la largeur de l'intervalle."),*([('1-s/r^2',*SV)] if s else [('1-v/r',*D1)])),
      ["${{eval:m-r}}<X<{{eval:m+r}}$ veut dire $\\left|X-{{m}}\\right|<{{r}}$."+(" De plus, $V(X)={{s}}^2={{eval:s^2}}$." if s else ''),r"C'est le contraire de $\left|X-{{m}}\right|\geqslant{{r}}$, de probabilité au plus $"+fr('{{eval:s^2}}' if s else '{{v}}','{{r}}^2')+"="+d('(%s)/r^2'%v)+"$.","Le minorant est $1-"+d('(%s)/r^2'%v)+"="+d('1-(%s)/r^2'%v)+"$."],"Écris l'encadrement avec une valeur absolue, puis passe au contraire.")
M(G,'O22a-entrainement',T22+" : entrainement","L'intervalle est donné, variance ou écart type.",BT,'TSPE-530',2,90,[mino(GV),mino(GS,True)])
M(G,'O22b-intervalle-donne',T22,"L'intervalle est donné, situation concrète.",BT,'TSPE-530',2,90,[mino("La taille $X$ d'une plante, en centimètres, a pour espérance ${{m}}$ et pour variance ${{v}}$."),mino("Le nombre $X$ d'appels reçus en un jour par un standard a pour espérance ${{m}}$ et pour écart type ${{s}}$.",True)])
# O23
T23="Majorer la probabilité d'un écart après avoir calculé la variance : cas %d"
CB=cas('c',[(100,5,10),(100,2,10),(100,5,20),(100,8,20),(200,5,10),(200,5,20),(400,5,20),(400,2,20),(400,1,20),(400,9,20),(1000,5,50),(1000,2,20),(1000,3,50),(1000,4,20)],'n t r')
VB='n*t*(10-t)/100'
H23="Calcule d'abord l'espérance et la variance de la variable."
def bi(st,ev,nom,x):
    return V(P(st,IB,ev),CB,D_(VB+'/r^2',(VB+'/r',*D1),('n*t/(10*r^2)','Espérance au lieu de la variance',"Tu as pris l'espérance $np$ : la variance est $np(1-p)$."),('1-%s/r^2'%VB,*MIN)),
      ["$%s$ suit la loi $\\mathcal{B}({{n}}\\,;"%nom+d('t/10')+")$ : $E(%s)="%nom+d('n*t/10')+"$ et $V(%s)={{n}}\\times"%nom+d('t/10')+r"\times"+d('1-t/10')+"="+d(VB)+"$.","Le majorant est $"+fr(d(VB),'{{r}}^2')+"="+d(VB+'/r^2')+"$."],H23)
def so(st,ev,vs,sg=False):
    v='s^2' if sg else 'v'
    return V(P(st,IB,ev),vs,D_('n*(%s)/r^2'%v,('(%s)/r^2'%v,'n oublié',"C'est la variance de $S$ qui compte : elle vaut ${{n}}$ fois celle d'une variable."),('n*(%s)/r'%v,*D1),*([('n*s/r^2',*SV)] if sg else [('1-n*v/r^2',*MIN)])),
      [r"$E(S)={{n}}\times{{m}}={{eval:n*m}}$ et, par indépendance, $V(S)={{n}}\times"+('{{s}}^2' if sg else '{{v}}')+"={{eval:n*%s}}$."%v,"Le majorant est $"+fr('{{eval:n*%s}}'%v,'{{r}}^2')+"="+d('n*(%s)/r^2'%v)+"$."],H23,['n*(%s) < r^2'%v])
PS=r"$P\left(\left|S-{{eval:n*m}}\right|\geqslant{{r}}\right)\leqslant?$"
M(G,'O23a-entrainement',"Majorer la probabilité d'un écart après avoir calculé la variance : entrainement","Loi binomiale, puis somme de variables indépendantes.",BT,'TSPE-530',3,120,[
 bi("$X$ suit la loi binomiale $\\mathcal{B}({{n}}\\,;"+d('t/10')+")$.",r"$P\left(\left|X-"+d('n*t/10')+r"\right|\geqslant{{r}}\right)\leqslant?$",'X',0),
 so("Les variables $X_1$, …, $X_{ {{n}} }$ sont indépendantes et suivent toutes la même loi, d'espérance ${{m}}$ et de variance ${{v}}$. On pose $S=X_1+\\cdots+X_{ {{n}} }$.",PS,{'n':'10|20|25|50','m':'2..9','v':'2..6','r':'20|25|50'})])
M(G,'O23b-loi-binomiale',T23%1,"X suit une loi binomiale.",BT,'TSPE-530',3,120,[
 bi("Un joueur gagne une partie avec la probabilité $"+d('t/10')+"$. Il joue ${{n}}$ parties indépendantes. $X$ est le nombre de parties gagnées.",r"La probabilité que $X$ s'écarte de son espérance d'au moins ${{r}}$ est inférieure ou égale à $?$.",'X',0),
 bi("Dans une urne, la proportion de boules rouges est $"+d('t/10')+"$. On tire ${{n}}$ fois une boule, avec remise. $N$ est le nombre de boules rouges tirées.",r"$P(N\leqslant"+d('n*t/10-r')+r"\text{ ou }N\geqslant"+d('n*t/10+r')+r")\leqslant?$",'N',0)])
M(G,'O23c-somme',T23%2,"Somme de variables indépendantes de même loi.",BT,'TSPE-530',3,120,[
 so("La masse d'un œuf, en grammes, a pour espérance ${{m}}$ et pour variance ${{v}}$. Une boite contient ${{n}}$ œufs, dont les masses sont indépendantes. $S$ est la masse totale des œufs.",PS,{'n':'10|20|30','m':'55..65','v':'5..20','r':'20|25|40|50'}),
 so("La durée d'une chanson, en secondes, a pour espérance ${{m}}$ et pour écart type ${{s}}$. Une liste compte ${{n}}$ chansons, dont les durées sont indépendantes. $S$ est la durée totale de la liste.",r"La probabilité que $S$ s'écarte de son espérance d'au moins ${{r}}$ secondes est inférieure ou égale à $?$.",{'n':'10|20|40','m':'180|200|210|240','s':'10|15|20|30','r':'100|200|250'},True)])
