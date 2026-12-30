# Groupe 4 « Absence de mémoire et problèmes » : O15 à O18
from commun import *
G='memoire'
T15="Calculer une probabilité après des échecs : cas %d"
H15="Les échecs passés changent-ils les chances pour la suite ?"
MEMO="Ce qui est déjà passé ne compte plus : la loi géométrique est sans mémoire."
def encore(sit,ph,vs,x,tq,suite,conds=()):
    ans='(1-(%s))^j'%x
    return V(P(sit+' '+ARR,ph),vs,A(ans,3,('(1-(%s))^(m+j)'%x,'Depuis le départ',"Tu as recompté ce qui est déjà passé : la loi est sans mémoire, on repart comme au début."),('1-'+ans,'Contraire',"C'est la probabilité de l'évènement contraire."),('(1-(%s))^m'%x,'Échecs passés',"C'est la probabilité de ce qui est déjà passé : cela ne compte plus.")),
      [MEMO,"On cherche donc la probabilité de ${{j}}$ %s, comme au départ."%suite,r"$%s^{ {{j}} }\approx{{eval:%s;a3}}$"%(tq,ans)],H15,list(conds)+['m != j'])
def reussir(sit,ph,vs,x,tq,suite,conds=()):
    ans='1-(1-(%s))^j'%x
    return V(P(sit+' '+ARR,ph),vs,A(ans,3,('1-(1-(%s))^(m+j)'%x,'Depuis le départ',"Tu as recompté ce qui est déjà passé : la loi est sans mémoire, on repart comme au début."),('(1-(%s))^j'%x,'Contraire',"C'est la probabilité de l'évènement contraire."),('(1-(%s))^(j-1)*(%s)'%(x,x),'Exactement au dernier',"C'est la probabilité que cela arrive exactement la dernière fois : cela peut arriver plus tôt.")),
      [MEMO,"Le contraire de l'évènement cherché est : ${{j}}$ %s."%suite,r"$1-%s^{ {{j}} }\approx{{eval:%s;a3}}$"%(tq,ans)],H15,list(conds)+['m != j'])
ARC="Un archer atteint le centre avec la probabilité ${{eval:a/10;d}}$ à chaque tir, indépendamment des autres. Il vient de rater ses ${{m}}$ premiers tirs."
PAN="Chaque jour, une machine tombe en panne avec la probabilité ${{eval:a/100;d}}$, quel que soit son âge. Elle fonctionne déjà depuis ${{m}}$ jours."
q10,q100='{{eval:1-a/10;d}}','{{eval:1-a/100;d}}'
M(G,'O15a-encore-plus-de-n',T15%1,"Encore plus de n essais, après m échecs ; la probabilité conditionnelle n'est pas écrite.",MEM,'TCOMP-301',3,90,[
 encore(ARC,"La probabilité qu'il lui faille **encore plus de** ${{j}}$ tirs pour atteindre le centre est environ $?$.",{'a':'1|2|3','m':'2..8','j':'4..7'},'a/10',q10,'tirs ratés de suite'),
 encore(PAN,"La probabilité qu'elle fonctionne **encore** ${{j}}$ jours sans panne est environ $?$.",{'a':'1..4','m':'20|30|40|50','j':'10..18'},'a/100',q100,'jours de suite sans panne')])
M(G,'O15b-reussir-dans-les-n',T15%2,"Réussir pendant les n prochains essais, après m échecs.",MEM,'TCOMP-301',3,90,[
 reussir(ARC,"La probabilité qu'il atteigne le centre **au moins une fois** pendant ses ${{j}}$ prochains tirs est environ $?$.",{'a':'1|2|3','m':'2..8','j':'4..7'},'a/10',q10,'tirs ratés de suite'),
 reussir(PAN,"La probabilité qu'elle tombe en panne **pendant les** ${{j}}$ **prochains jours** est environ $?$.",{'a':'1..4','m':'20|30|40|50','j':'10..18'},'a/100',q100,'jours de suite sans panne')])

T16="Des échecs changent-ils les chances ? Cas %d"; D16="Essais indépendants ou tirages sans remise : même question, mêmes choix."
H16="Après ces échecs, la situation est-elle exactement la même qu'au départ ?"
def L16(sit,q,vs,bonne,steps,*m): return V(P(sit,q,choix("Elles ont augmenté.","Elles ont diminué.","Elles n'ont pas changé.",fixe=True)),vs,Q(bonne,*m),steps,H16)
RET=('Succès en retard',"Un succès n'est jamais « en retard » : chaque essai se fait dans les mêmes conditions que le premier.")
MAL=('Mauvaise série',"Une mauvaise série ne diminue pas les chances : chaque essai se fait dans les mêmes conditions que le premier.")
FIN="Les échecs passés ne changent rien : la loi géométrique est sans mémoire."
M(G,'O16a-echecs-et-chances-1',T16%1,D16,MEM,'TCOMP-294',2,45,[
 L16("À la roulette, on mise à chaque tour sur le $7$, qui sort avec la probabilité $"+fr('1','37')+"$. Le $7$ n'est pas sorti depuis ${{m}}$ tours.","Que dire des chances d'obtenir le $7$ au prochain tour, par rapport au premier tour ?",{'m':'30..80'},2,["Les tours sont indépendants : la probabilité est toujours $"+fr('1','37')+"$",FIN],RET,MAL),
 L16("On lance un dé équilibré à six faces. Les ${{m}}$ premiers lancers n'ont pas donné de $6$.","Que dire des chances d'obtenir un $6$ au prochain lancer, par rapport au premier lancer ?",{'m':'8..25'},2,["Les lancers sont indépendants : la probabilité est toujours $"+fr('1','6')+"$",FIN],RET,MAL),
 L16("Une urne contient ${{r}}$ boules rouges et ${{b}}$ boules blanches. On tire une boule, puis on la **remet**. Les ${{m}}$ premiers tirages ont donné des boules blanches.","Que dire des chances de tirer une boule rouge au prochain tirage, par rapport au premier tirage ?",{'r':'2..4','b':'6..9','m':'3..5'},2,["On remet la boule à chaque fois : la probabilité est toujours $"+fr('{{r}}','{{eval:r+b}}')+"$",FIN],('Succès en retard',"On remet chaque boule : l'urne est exactement la même qu'au départ."),('Mauvaise série',"On remet chaque boule : l'urne est exactement la même qu'au départ."))])
SM=('Diminution à tort',"Compare les deux probabilités : il reste autant de bons choix, mais moins de choix en tout.")
SI=('Sans mémoire à tort',"Ici, les échecs sont retirés du jeu : la situation n'est plus la même qu'au départ.")
M(G,'O16b-echecs-et-chances-2',T16%2,D16,MEM,'TCOMP-294',2,45,[
 L16("Une urne contient ${{r}}$ boules rouges et ${{b}}$ boules blanches. On tire les boules une par une, **sans les remettre**. Les ${{m}}$ premières sont blanches.","Que dire des chances de tirer une boule rouge au prochain tirage, par rapport au premier tirage ?",{'r':'2..4','b':'6..9','m':'3..5'},0,["Au premier tirage, la probabilité était $"+fr('{{r}}','{{eval:r+b}}')+"$","Il reste ${{r}}$ boules rouges sur ${{eval:r+b-m}}$ : elle est maintenant $"+fr('{{r}}','{{eval:r+b-m}}')+"$","Elle a augmenté : les tirages sans remise ne sont pas indépendants."],SM,SI),
 L16("Une porte s'ouvre avec une seule des ${{n}}$ clés d'un trousseau. On les essaie au hasard, en **mettant de côté** celles qui n'ouvrent pas. Les ${{m}}$ premières n'ont pas ouvert.","Que dire des chances d'ouvrir avec la prochaine clé, par rapport à la première ?",{'n':'9..15','m':'3..6'},0,["Avec la première clé, la probabilité était $"+fr('1','{{n}}')+"$","Il ne reste que ${{eval:n-m}}$ clés : elle est maintenant $"+fr('1','{{eval:n-m}}')+"$","Elle a augmenté : les essais ne sont pas indépendants."],SM,SI)])

T17="Trouver la loi d'une durée de vie sans mémoire"
def L17(age,ps,pj,vs,w,steps1,hint,loi,sp):
    "a % : probabilité de panne chaque année ; w : trois erreurs sur p"
    st=P("Un appareil est **sans mémoire** : chaque année, sa probabilité de tomber en panne est la même, quel que soit son âge. $X$ est l'année de sa panne ($X=1$ s'il tombe en panne la première année). "+ps)
    qs=[]; bl=[]
    if loi: qs+=["Quelle loi suit $X$ ?",choix("Une loi géométrique.","Une loi binomiale.","Une loi uniforme.")]; bl.append(Q(0,('Binomiale',"$X$ ne compte pas des succès parmi un nombre fixé d'épreuves : c'est le rang de la première panne."),('Uniforme',"La panne n'a pas la même probabilité d'arriver chaque année, vu du départ : il faut d'abord avoir fonctionné jusque-là.")))
    qs+=["Le paramètre de cette loi, en écriture décimale, est $?$."if loi else "$X$ suit une loi géométrique. Son paramètre, en écriture décimale, est $?$.",ARR+" "+sp]
    x='a/100'; q='(1-a/100)'
    bl.append(D_(x,*w)); bl.append(A(q+'^k',3,('1-%s^k'%q,'Contraire',"C'est la probabilité qu'il tombe en panne pendant ces ${{k}}$ années."),(q+'^(k-1)','Borne',"Il doit passer les ${{k}}$ années sans panne, pas seulement ${{eval:k-1}}$."),(q+'^k*'+x,'Panne ajoutée',"C'est la probabilité que la panne arrive exactement l'année ${{eval:k+1}}$ : elle peut arriver plus tard.")))
    return V(P(st,*qs),vs,bl,(["$X$ est le rang de la première panne, sans mémoire : $X$ suit une loi géométrique."] if loi else ["Sans mémoire, $X$ suit une loi géométrique : son paramètre est la probabilité de panne chaque année."])+steps1+[r"Encore en marche après ${{k}}$ ans : ${{eval:1-a/100;d}}^{ {{k}} }\approx{{eval:(1-a/100)^k;a3}}$"],hint,[NX3(q+'^k')])
SP="La probabilité qu'il fonctionne encore après ${{k}}$ ans est environ $?$."
UN=("La probabilité qu'il passe la première année sans panne est ${{eval:1-a/100;d}}$.",[('1-a/100','Probabilité de survie',"C'est la probabilité de **ne pas** tomber en panne pendant l'année."),('100*(a/100)','Pourcentage',"Écris un nombre compris entre $0$ et $1$."),('(1-a/100)*a/100','Deuxième année',"C'est la probabilité de tomber en panne exactement la deuxième année.")],["$p=P(X=1)=1-{{eval:1-a/100;d}}={{eval:a/100;d}}$"])
DEUX=("La probabilité qu'il fonctionne encore après $2$ ans est ${{eval:(1-a/100)^2;d}}$.",[('1-(1-a/100)^2','Deux années',"C'est la probabilité d'une panne pendant les $2$ premières années, pas chaque année."),('1-a/100','Probabilité de survie',"C'est la probabilité de **ne pas** tomber en panne pendant une année."),('(1-(1-a/100)^2)/2','Moitié',"On ne partage pas en deux : passer $2$ ans sans panne, c'est réussir deux fois de suite, on multiplie.")],["Après $2$ ans : $(1-p)^2={{eval:(1-a/100)^2;d}}$, donc $1-p={{eval:1-a/100;d}}$","$p={{eval:a/100;d}}$"])
M(G,'O17a-entrainement',T17+" : entrainement","Trouver p d'après la première année, puis calculer une probabilité.",MEM,'TCOMP-301',2,120,[
 L17(0,UN[0],0,{'a':'4|5|6|8|12|15|20|25','k':'3..6'},UN[1],UN[2],"Le paramètre est la probabilité de tomber en panne la première année.",False,SP)])
M(G,'O17b-duree-de-vie',T17,"Reconnaitre la loi, trouver p, puis calculer une probabilité.",MEM,'TCOMP-301',3,150,[
 L17(0,UN[0],0,{'a':'4|5|6|8|12|15|20|25','k':'3..6'},UN[1],UN[2],"Quelle est la probabilité d'une panne chaque année ?",True,SP),
 L17(0,DEUX[0],0,{'a':'10|20|30|40','k':'4..6'},DEUX[1],DEUX[2],"Passer $2$ ans sans panne, c'est passer une année sans panne, deux fois de suite.",True,SP)])

T18="Problème de temps d'attente : cas %d"
def L18a(sit,ex,an,vs,verdict,m1,m2,u):
    q='(1-1/m)^k'
    return V(P(sit,ex,ARR+" "+an,*verdict),vs,[B('{{m}}',(e('1/m'),'p',"C'est la probabilité que cela arrive chaque %s : le nombre moyen est son inverse."%u),(e('m-1'),"Un de moins","Il faut compter aussi le dernier rang, celui où l'évènement arrive."),(e('m/2'),'Moitié',"Le nombre moyen est l'inverse de la probabilité.")),
       A(q,3,('1-'+q,'Contraire',"C'est la probabilité que cela arrive au moins une fois."),('(1-1/m)^(k-1)','Borne',"Il faut ${{k}}$ échecs de suite, pas ${{eval:k-1}}$."),('1-k/m','Soustraction répétée',"On n'enlève pas ${{k}}$ fois la probabilité : on multiplie ${{k}}$ probabilités.")),
       Q(0,m1,m2)],["$X$ suit une loi géométrique de paramètre $p={{eval:1/m;d}}$, donc $E(X)="+fr('1','p')+"={{m}}$",r"Rien pendant ${{k}}$ %ss : ${{eval:1-1/m;d}}^{ {{k}} }\approx{{eval:%s;a3}}$"%(u,q) if u!='mois' else '',"${{m}}$ est une **moyenne** : l'évènement peut arriver dès le premier rang."],"Trouve la loi de $X$ et son paramètre, puis traduis chaque question.",[])
M(G,'O18a-duree-moyenne-et-idee-fausse',T18%1,"Durée moyenne, probabilité, puis affirmation à critiquer.",GEO,'TCOMP-368',3,180,[
 L18a("Chaque année, une rivière déborde avec la probabilité ${{eval:1/m;d}}$, indépendamment des autres années. $X$ est le rang de l'année de la prochaine crue (l'année qui vient a le rang $1$).","En moyenne, la prochaine crue arrive à l'année de rang $?$.","La probabilité qu'il n'y ait aucune crue pendant les ${{k}}$ prochaines années est environ $?$.",{'m':'20|25|40|50|100','k':'10..19'},
   ["Une crue vient d'avoir lieu. Un habitant dit : « On est tranquille pendant ${{m}}$ ans. »",choix("Faux : une crue peut revenir dès l'année prochaine.","Vrai : il y a une crue tous les ${{m}}$ ans.","Vrai : juste après une crue, elle est moins probable.")],('Moyenne prise pour une certitude',"${{m}}$ ans est une durée moyenne, pas une durée garantie."),('Mémoire à tort',"Les années sont indépendantes : la crue passée ne change rien pour la suite."),'année'),
 L18a("Chaque jour, une ampoule grille avec la probabilité ${{eval:1/m;d}}$, quel que soit son âge. $X$ est le rang du jour où elle grille.","En moyenne, elle grille au jour de rang $?$.","La probabilité qu'elle fonctionne encore après ${{k}}$ jours est environ $?$.",{'m':'50|100|125|200|250','k':'20..45'},
   ["L'ampoule fonctionne depuis ${{m}}$ jours. Un voisin dit : « Elle va griller demain. »",choix("Faux : elle a autant de chances de griller demain qu'au premier jour.","Vrai : elle a atteint sa durée de vie moyenne.","Vrai : plus elle est vieille, plus elle risque de griller.")],('Moyenne prise pour une certitude',"${{m}}$ jours est une durée moyenne, pas une durée garantie."),('Usure à tort',"La probabilité de griller est la même chaque jour, quel que soit son âge."),'jour')])
R18=[]
for a in (10,15,20,30):
    for t in (80,90,95):
        r=1-t/100; x=math.log(r)/math.log(1-a/100); n=math.ceil(x); l=max(1,math.ceil(math.log(r)/math.log(a/100))); v=math.ceil(math.log(t/100)/math.log(1-a/100))
        if .08<x%1<.92 and len({n,n-1,l,v})==4: R18.append((a,t,n,l,v))
def L18b(sit,q1,q2,j):
    q='(1-a/100)^j'
    vs=cas('c',R18,'a t N l v'); vs.update({'m':'3..6','j':j})
    return V(P(sit,q1,q2.replace(". La prob",". "+ARR+" La prob")),vs,[B('{{N}}',(e('N-1'),'Entier précédent',"Ce nombre ne suffit pas tout à fait : prends l'entier **suivant**."),('{{l}}','ln p',"C'est le logarithme de la probabilité d'un échec, $1-{{eval:a/100;d}}$, qui doit apparaitre."),('{{v}}',"Seuil à l'envers","C'est la probabilité de n'avoir **aucun** succès qui doit être petite.")),
       A('1-'+q,3,('1-(1-a/100)^(m+j)','Depuis le départ',"Les ${{m}}$ échecs sont acquis : la loi est sans mémoire, on repart comme au début."),(q,'Contraire',"C'est la probabilité de n'avoir encore que des échecs."),('(1-a/100)^(j-1)*a/100','Exactement au dernier',"Le succès peut arriver avant le dernier de ces essais."))],
      [r"Au moins un succès en $n$ essais : $1-{{eval:1-a/100;d}}^n\geqslant{{eval:t/100;d}}$",r"Donc $n\geqslant\dfrac{\ln({{eval:1-t/100;d}})}{\ln({{eval:1-a/100;d}})}$, et le plus petit entier qui convient est ${{N}}$.","Après ${{m}}$ échecs, tout se passe comme au départ : la loi géométrique est sans mémoire.",r"$1-{{eval:1-a/100;d}}^{ {{j}} }\approx{{eval:1-%s;a3}}$"%q],"Quelle est la probabilité de n'avoir que des échecs ? Les échecs passés comptent-ils pour la suite ?",['m != j',NX3(q)])
M(G,'O18b-prevoir-puis-echecs',T18%2,"Nombre d'essais à prévoir, puis probabilité après des échecs.",GEO,'TCOMP-368',3,180,[
 L18b("À un jeu, on gagne chaque partie avec la probabilité ${{eval:a/100;d}}$, indépendamment des autres.","Pour avoir au moins ${{t}}$ % de chances de gagner au moins une fois, il faut prévoir au minimum $?$ parties.","Lina a déjà perdu ${{m}}$ parties. La probabilité qu'elle gagne au moins une de ses ${{j}}$ prochaines parties est environ $?$.",'2..5'),
 L18b("Un chercheur envoie un signal vers une sonde. Chaque envoi reçoit une réponse avec la probabilité ${{eval:a/100;d}}$, indépendamment des autres.","Pour avoir au moins ${{t}}$ % de chances de recevoir une réponse, il doit prévoir au minimum $?$ envois.","Ses ${{m}}$ premiers envois sont restés sans réponse. La probabilité d'en recevoir une pendant les ${{j}}$ prochains envois est environ $?$.",'2..5')])
