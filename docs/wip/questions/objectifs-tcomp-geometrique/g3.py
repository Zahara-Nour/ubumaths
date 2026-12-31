# Groupe 3 « Espérance et seuils » : O12 à O14 (O11 : rien à créer)
from commun import *
G='esperance'
H12="Pour une loi géométrique, le nombre moyen d'essais est $"+fr('1','p')+"$."
def L12(sit,q,vs,m): return V(P(sit,q),vs,B(e('1/m'),('{{m}}','Nombre moyen',"C'est le nombre moyen d'essais, pas une probabilité : prends son inverse."),(e('1-1/m'),"Probabilité d'un échec","C'est la probabilité de l'issue contraire."),(e('1/(m+1)'),'Un essai de trop',"Le nombre moyen compte déjà le dernier essai, celui qui réussit.")),
   ["Le rang $X$ du premier succès suit une loi géométrique de paramètre $p$, et $E(X)="+fr('1','p')+"$",m,"$p="+fr('1','{{m}}')+"$"],H12)
M(G,'O12-retrouver-p',"Retrouver p à partir du nombre moyen d'essais","Situation concrète, loi non nommée.",GEO,'TCOMP-365',2,60,[
 L12("Une joueuse lance des anneaux jusqu'à en réussir un. Ses lancers sont indépendants, avec toujours la même probabilité de réussir. Il lui faut en moyenne ${{m}}$ lancers.","La probabilité qu'elle réussisse un lancer est $?$.",{'m':'3..12'},"Il faut en moyenne ${{m}}$ lancers : $"+fr('1','p')+"={{m}}$"),
 L12("On contrôle des ampoules une par une, jusqu'à la première défectueuse. Les ampoules sont indépendantes, avec toutes la même probabilité d'être défectueuses. On en contrôle en moyenne ${{m}}$.","La probabilité qu'une ampoule soit défectueuse est $?$.",{'m':'20|25|40|50|80|100'},"On contrôle en moyenne ${{m}}$ ampoules : $"+fr('1','p')+"={{m}}$"),
 V(P("On contrôle des pièces une par une, jusqu'à la première défectueuse. Les pièces sont indépendantes, avec toutes la même probabilité d'être défectueuses. On en contrôle en moyenne ${{m}}$.","La probabilité qu'une pièce soit **sans défaut** est $?$."),{'m':'10|20|25|40|50'},
   B(e('1-1/m'),(e('1/m'),'Défectueuse',"C'est la probabilité qu'une pièce soit défectueuse : on demande le contraire."),('{{m}}','Nombre moyen',"C'est le nombre moyen de pièces, pas une probabilité."),(e('1-1/(m+1)'),'Un essai de trop',"Le nombre moyen compte déjà la pièce défectueuse.")),
   ["Le succès est « la pièce est défectueuse », et $"+fr('1','p')+"={{m}}$","$p="+fr('1','{{m}}')+"$","La probabilité qu'une pièce soit sans défaut est $1-"+fr('1','{{m}}')+"={{eval:1-1/m}}$"],H12)])

H13="Combien d'essais en moyenne ? Combien coute chacun ?"
def cout(sit,q,vs,p,tp,unite,conds=()):
    "c par essai, f au départ"
    x='f+c/(%s)'%p
    return V(P(sit,q),vs,B(e(x),(e('c/(%s)'%p),'Part fixe oubliée',"Il manque les ${{f}}$ %s du départ."%unite),(e('f+c'),'Un seul essai',"Tu as compté un seul essai : il en faut plusieurs en moyenne."),(e('(f+c)/(%s)'%p),'Part fixe répétée',"Les ${{f}}$ %s du départ ne comptent qu'une fois."%unite)),
      ["Le nombre $X$ d'essais suit une loi géométrique de paramètre $%s$"%tp,"En moyenne, il faut $"+fr('1',tp)+"={{eval:1/(%s)}}$ essais."%p,r"En tout : ${{f}}+{{eval:1/(%s)}}\times{{c}}={{eval:%s}}$ %s."%(p,x,unite)],H13,conds)
ZE=('Égalité à tort',"Calcule les deux couts moyens : ils ne sont pas égaux.")
def meth(qA,qB,ca,cb,vs,conds,quest,nom,unite,bad):
    "deux façons de faire : une chance sur m (resp. n) de réussir, chaque essai coute x (resp. y)"
    c='m*x < n*y'; F_='La' if nom=='machine' or nom=='méthode' else 'Le'
    return V(P(qA,qB,quest,choix("La %s {{if:%s|A|B}}."%(nom,c),"La %s {{if:%s|B|A}}."%(nom,c),"Les deux se valent.")),vs,
      Q(0,('Mauvais choix',bad),ZE),[r"A : ${{m}}$ essais en moyenne, donc ${{m}}\times{{x}}={{eval:m*x}}$ %s."%unite,r"B : ${{n}}$ essais en moyenne, donc ${{n}}\times{{y}}={{eval:n*y}}$ %s."%unite,"La %s {{if:%s|A|B}} coute le moins en moyenne."%(nom,c)],"Pour chacune, multiplie le nombre moyen d'essais par le cout d'un essai.",conds)
CC=['m*x != n*y','abs(m*x-n*y) <= 12']
M(G,'O13a-entrainement',"Utiliser l'espérance d'une loi géométrique : entrainement","Cout moyen jusqu'au premier succès, choix entre deux méthodes.",ESP,'TCOMP-300',2,90,[
 V(P("Un laboratoire répète une réaction chimique jusqu'à ce qu'elle réussisse. Chaque essai réussit avec la probabilité $"+fr('1','{{m}}')+"$, indépendamment des autres, et coute ${{c}}$ €.","En moyenne, il dépense $?$ € jusqu'à la première réussite."),{'m':'4|5|8|10','c':'11..30'},
   B(e('m*c'),('{{m}}',"Nombre d'essais","C'est le nombre moyen d'essais : chacun coute ${{c}}$ €."),('{{c}}','Un seul essai',"C'est le cout d'un seul essai : il en faut ${{m}}$ en moyenne."),(e('c/m'),'Cout divisé',"On multiplie le cout d'un essai par le nombre moyen d'essais.")),
   ["Le nombre $X$ d'essais suit une loi géométrique de paramètre $"+fr('1','{{m}}')+"$, donc $E(X)={{m}}$",r"En moyenne : ${{m}}\times{{c}}={{eval:m*c}}$ euros."],H13),
 meth("**Méthode A.** Chaque essai coute ${{x}}$ € et réussit avec la probabilité $"+fr('1','{{m}}')+"$.","**Méthode B.** Chaque essai coute ${{y}}$ € et réussit avec la probabilité $"+fr('1','{{n}}')+"$.",'x','y',{'m':'2..4','n':'5..9','x':'10..20','y':'3..8'},CC,"On recommence, de façon indépendante, jusqu'au premier essai réussi. Quelle méthode coute le moins en moyenne ?",'méthode','euros',"Cette méthode coute plus : multiplie le cout d'un essai par le nombre moyen d'essais.")])
T13="Utiliser l'espérance d'une loi géométrique : cas %d"
M(G,'O13b-cout-moyen',T13%1,"Prévoir une dépense ou une durée moyenne, avec une part fixe.",ESP,'TCOMP-300',3,90,[
 cout("Pour tourner une scène, un cinéaste loue une salle à ${{f}}$ €. Chaque prise coute ensuite ${{c}}$ € et est réussie avec la probabilité ${{eval:a/100;d}}$, indépendamment des autres. Il s'arrête à la première prise réussie.","En moyenne, il dépense $?$ € en tout.",{'a':'10|20|25|50','c':'15..40','f':'100|150|200|250|300'},'a/100','{{eval:a/100;d}}','euros'),
 cout("Un biologiste prépare son matériel pendant ${{f}}$ minutes. Il répète ensuite une expérience de ${{c}}$ minutes jusqu'à la première réussite. Chaque expérience réussit avec la probabilité ${{eval:a/100;d}}$, indépendamment des autres.","En moyenne, il travaille $?$ minutes en tout.",{'a':'5|10|20|25|50','c':'3..9','f':'20|25|30|35|40|45'},'a/100','{{eval:a/100;d}}','minutes')])
def egal(): return V(P("**Machine A.** Chaque essai coute ${{eval:n*s}}$ € et réussit avec la probabilité $"+fr('1','{{m}}')+"$.","**Machine B.** Chaque essai coute ${{eval:m*s}}$ € et réussit avec la probabilité $"+fr('1','{{n}}')+"$.","On recommence, de façon indépendante, jusqu'au premier essai réussi. Quelle machine coute le moins en moyenne ?",choix("La machine A.","La machine B.","Les deux se valent.")),{'m':'2..4','n':'5..8','s':'2..5'},
   Q(2,('Moins d’essais'.replace('’',"'"),"Il lui faut moins d'essais, mais chacun coute plus cher : calcule les deux couts moyens."),('Essai moins cher',"Chaque essai coute moins cher, mais il en faut plus : calcule les deux couts moyens.")),
   [r"A : ${{m}}$ essais en moyenne, donc ${{m}}\times{{eval:n*s}}={{eval:m*n*s}}$ euros.",r"B : ${{n}}$ essais en moyenne, donc ${{n}}\times{{eval:m*s}}={{eval:m*n*s}}$ euros.","Les deux machines coutent autant en moyenne."],"Pour chacune, multiplie le nombre moyen d'essais par le cout d'un essai.")
M(G,'O13c-choisir',T13%2,"Comparer deux couts moyens pour choisir.",ESP,'TCOMP-300',3,90,[
 meth("**Machine A.** Chaque essai coute ${{x}}$ € et réussit avec la probabilité $"+fr('1','{{m}}')+"$.","**Machine B.** Chaque essai coute ${{y}}$ € et réussit avec la probabilité $"+fr('1','{{n}}')+"$.",'x','y',{'m':'2..4','n':'5..9','x':'10..25','y':'4..9'},CC,"On recommence, de façon indépendante, jusqu'au premier essai réussi. Quelle machine coute le moins en moyenne ?",'machine','euros',"Cette machine coute plus : multiplie le cout d'un essai par le nombre moyen d'essais."),
 egal()])

def seuils(ps,ss,haut):
    "lignes (p, s, risque, réponse, réponse − 1, avec ln p, seuil à l'envers) ; toutes les erreurs distinctes"
    L=[]
    for p in ps:
        for s in ss:
            r=1-s; x=math.log(r)/math.log(1-p); n=math.ceil(x); l=max(1,math.ceil(math.log(r)/math.log(p))); v=math.ceil(math.log(s)/math.log(1-p))
            if .08<x%1<.92 and len({n,n-1,l,v})==4 and n<=haut: L.append((round(100*p),round(100*s),n,l,v))
    return L
def L14(sit,ph,rows,risque):
    "a % de chances de succès ; t % demandés ; N réponse ; l avec ln p ; v seuil inversé"
    ineg=r"(1-{{eval:a/100;d}})^n<{{eval:1-t/100;d}}" if risque else r"1-(1-{{eval:a/100;d}})^n\geqslant{{eval:t/100;d}}"
    but=[] if risque else [r"Cela revient à ${{eval:1-a/100;d}}^n\leqslant{{eval:1-t/100;d}}$"]
    return V(P(sit,ph),cas('c',rows,'a t N l v'),B('{{N}}',(e('N-1'),'Entier précédent',"Ce nombre ne suffit pas tout à fait : prends l'entier **suivant**."),('{{l}}','ln p',"La probabilité d'un échec est $1-{{eval:a/100;d}}$ : c'est son logarithme qui doit apparaitre."),('{{v}}',"Seuil à l'envers","Relis la condition : c'est la probabilité de n'avoir **aucun** succès qui doit être petite.")),
      ["Aucun succès en $n$ essais : probabilité $(1-{{eval:a/100;d}})^n$","On veut $%s$"%ineg]+but+[r"$\ln({{eval:1-a/100;d}})<0$, donc $n%s\dfrac{\ln({{eval:1-t/100;d}})}{\ln({{eval:1-a/100;d}})}$"%('>' if risque else r'\geqslant '),"Le plus petit entier qui convient est ${{N}}$ (quotient proche de ${{eval:round(10*ln(1-t/100)/ln(1-a/100))/10;d}}$)."],"Quelle est la probabilité de n'avoir aucun succès en $n$ essais ?")
R1=seuils([.05,.1,.15,.2,.3,.4],[.9,.95,.99],70)
T14="Combien d'essais pour une probabilité donnée : cas %d"
M(G,'O14a-chances-de-reussir',T14%1,"« Au moins 95 % de chances d'avoir un succès ».",GEO,'TCOMP-298',3,120,[
 L14("Chaque ticket à gratter est gagnant avec la probabilité ${{eval:a/100;d}}$, indépendamment des autres.","Pour avoir **au moins** ${{t}}$ % de chances d'obtenir un ticket gagnant, il faut acheter au minimum $?$ tickets.",R1[:len(R1)//2],False),
 L14("Un archer atteint le centre avec la probabilité ${{eval:a/100;d}}$ à chaque tir, indépendamment des autres tirs.","Pour avoir **au moins** ${{t}}$ % de chances d'atteindre le centre, il doit tirer au minimum $?$ fois.",R1[len(R1)//2:],False)])
M(G,'O14b-risque-aucun-succes',T14%2,"« Moins de 1 % de risque de n'avoir aucun succès ».",GEO,'TCOMP-298',3,120,[
 L14("Une fusée d'essai s'allume avec la probabilité ${{eval:a/100;d}}$ à chaque tentative, indépendamment des autres.","Pour que le risque de n'avoir **aucun** allumage soit inférieur à ${{eval:100-t}}$ %, il faut prévoir au minimum $?$ tentatives.",seuils([.15,.2,.3,.4,.6,.7],[.9,.95,.99],70),True),
 L14("Un capteur détecte le passage d'un animal avec la probabilité ${{eval:a/100;d}}$. Les capteurs fonctionnent indépendamment les uns des autres.","Pour que le risque qu'**aucun** capteur ne détecte l'animal soit inférieur à ${{eval:100-t}}$ %, il faut installer au minimum $?$ capteurs.",seuils([.25,.35,.4,.6,.7],[.95,.98,.99],70),True)])
