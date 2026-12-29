# Groupe 2 « Décomposer une variable aléatoire en somme » : O7 à O10
from lib import *
G='decomposer'
T7="Écrire une variable comme somme : cas %d"
QU="Quelle écriture est juste ?"
H7="Que vaut chaque terme pour une seule épreuve ? Comment les rassembler ?"
SEU=('Une seule épreuve',"Cette écriture ne regarde que la première épreuve : les autres peuvent donner un autre résultat.")
PRO=('Produit',"Ce produit vaut $1$ seulement si toutes les épreuves réussissent, et $0$ sinon.")
MOY=('Moyenne',"C'est une moyenne : on a divisé par le nombre d'épreuves.")
def succes(sit,nom,det,q):
    s=r"%s_1+%s_2+\cdots+%s_{ {{n}} }"%(q,q,q)
    return V(P(sit+" Pour chaque $k$, $%s_k$ vaut $1$ %s, et $0$ sinon."%(q,det),QU,choix("$%s=%s$"%(nom,s),"$%s={{n}}%s_1$"%(nom,q),r"$%s=%s_1\times %s_2\times\cdots\times %s_{ {{n}} }$"%(nom,q,q,q),"$%s=%s$"%(nom,fr(s,'{{n}}')))),{'n':'6..20'},Q(0,SEU,PRO,MOY),
      ["Chaque succès compte pour $1$, chaque échec pour $0$ : ajouter les $%s_k$ compte les succès."%q,"$%s=%s$."%(nom,s)],H7)
M(G,'O7a-entrainement',"Écrire une variable comme somme : entrainement","Nombre de succès, total de plusieurs parties, total avec un coefficient.",SOM,'TSPE-525',2,60,[
 succes("On tire ${{n}}$ fois une carte dans un jeu, avec remise. $X$ est le nombre d'as obtenus.",'X',"si la $k$-ième carte est un as",'B'),
 V(P("Zoé joue ${{n}}$ parties d'un même jeu. $G_k$ est son gain à la $k$-ième partie et $T$ son gain total.",QU,choix(r"$T=G_1+G_2+\cdots+G_{ {{n}} }$","$T={{n}}G_1$",r"$T="+fr(r'G_1+G_2+\cdots+G_{ {{n}} }','{{n}}')+"$",r"$T=G_1\times G_2\times\cdots\times G_{ {{n}} }$")),{'n':'5..20'},Q(0,SEU,MOY,('Produit',"Pour un total, on ajoute les gains, on ne les multiplie pas.")),
   ["Le gain total est la somme des gains de chaque partie.",r"$T=G_1+G_2+\cdots+G_{ {{n}} }$. Ce n'est pas ${{n}}G_1$ : les parties n'ont pas toutes le même résultat."],H7),
 V(P("On lance un dé rouge, de numéro $R$, et un dé bleu, de numéro $B$. Le score $S$ est ${{a}}$ fois le numéro du dé rouge, plus le numéro du dé bleu.",QU,choix("$S={{a}}R+B$","$S={{a}}(R+B)$","$S=R+{{a}}B$","$S={{a}}RB$")),{'a':'2..5'},Q(0,('Coefficient sur les deux dés',"Seul le numéro du dé rouge est multiplié par ${{a}}$."),('Dés échangés',"C'est le dé rouge qui compte ${{a}}$ fois, pas le dé bleu."),('Produit',"Les deux parties du score s'ajoutent.")),
   ["Le dé rouge apporte ${{a}}R$ points, le dé bleu apporte $B$ points.","$S={{a}}R+B$."],"Combien de points apporte chaque dé ?")])
M(G,'O7b-nombre-de-succes',T7%1,"Un nombre de succès, somme de variables de Bernoulli.",SOM,'TSPE-525',1,45,[
 succes("Un QCM compte ${{n}}$ questions. Noé répond au hasard. $X$ est son nombre de bonnes réponses.",'X',"si la $k$-ième réponse est juste",'X'),
 succes("Une basketteuse tire ${{n}}$ lancers francs. $N$ est le nombre de lancers réussis.",'N',"si le $k$-ième lancer est réussi",'Y')])
M(G,'O7c-total-avec-coefficient',T7%2,"Un total dont une partie a un coefficient ou une part fixe.",SOM,'TSPE-525',2,60,[
 V(P("On lance un dé, de numéro $D$, puis une pièce. $P$ vaut $1$ si la pièce tombe sur « pile », et $0$ sinon. Le score $S$ est le numéro du dé, plus ${{a}}$ points si la pièce tombe sur « pile ».",QU,choix("$S=D+{{a}}P$","$S=D+P$","$S={{a}}(D+P)$","$S={{a}}DP$")),{'a':'2..6'},Q(0,('Coefficient oublié',"$P$ vaut $1$ sur « pile », mais « pile » rapporte ${{a}}$ points."),('Coefficient sur les deux',"Les ${{a}}$ points ne concernent que la pièce."),('Produit',"Avec ce produit, « face » donnerait un score nul.")),
   ["La pièce apporte ${{a}}$ points quand $P=1$ et $0$ point quand $P=0$ : c'est ${{a}}P$.","$S=D+{{a}}P$."],H7),
 V(P("Pour jouer, on paie ${{m}}$ € une seule fois, puis on lance un dé trois fois. $X_k$ vaut $1$ si le $k$-ième lancer donne « $6$ », et $0$ sinon. Chaque « $6$ » rapporte ${{a}}$ €. $G$ est le gain, mise déduite.",QU,choix("$G={{a}}(X_1+X_2+X_3)-{{m}}$","$G={{a}}(X_1+X_2+X_3-{{m}})$","${{if:1==1|G}}={{a}}(X_1+X_2+X_3)-{{eval:3*m}}$".replace('{{if:1==1|G}}','G'),"$G=X_1+X_2+X_3-{{m}}$")),{'m':'2..5','a':'6..10'},Q(0,('Mise multipliée',"La mise n'est pas multipliée par ${{a}}$."),('Mise comptée trois fois',"La mise se paie une seule fois, pas à chaque lancer."),('Coefficient oublié',"Chaque « $6$ » rapporte ${{a}}$ €, pas $1$ €.")),
   ["$X_1+X_2+X_3$ est le nombre de « $6$ » : il rapporte ${{a}}(X_1+X_2+X_3)$ euros.","On retire la mise une fois : $G={{a}}(X_1+X_2+X_3)-{{m}}$."],H7)])
# O8, O9
T8="Calculer l'espérance d'un total : cas %d"
T9="Calculer la variance d'un total : cas %d"
UNE=lambda q:('Une seule épreuve',"C'est l'%s pour une seule épreuve."%q if q=='espérance' else "C'est la %s pour une seule épreuve."%q)
NB=('Probabilités oubliées',"Chaque lancer compte pour sa probabilité de succès, pas pour $1$.")
def deux(sit,n1,n2,p1,p2,quoi,err,nom,l1,l2):
    "succès de deux sortes ; p = (num, den)"
    a,b=p1; c,dd=p2
    if quoi=='E': ex='%s*%d/%d+%s*%d/%d'%(n1,a,b,n2,c,dd)
    else: ex='%s*%d/%d+%s*%d/%d'%(n1,a*(b-a),b*b,n2,c*(dd-c),dd*dd)
    return ex
def E2(st,vs,n1,n2,p1,p2,l1,l2,h):
    x=deux('',n1,n2,p1,p2,'E',0,0,0,0)
    f=lambda p:fr(str(p[0]),str(p[1]))
    return V(P(st,"$E(N)=?$"),vs,B(e(x),(e('%s*%d/%d+%s*%d/%d'%(n1,p2[0],p2[1],n2,p1[0],p1[1])),'Probabilités échangées',"Tu as échangé les deux probabilités de succès."),(e('%s*%d/%d'%(n1,p1[0],p1[1])),'Une seule sorte',"Il manque les succès de la seconde sorte."),(e('%s+%s'%(n1,n2)),*NB)),
      ["%s : en moyenne ${{%s}}\\times%s$. %s : en moyenne ${{%s}}\\times%s$."%(l1,n1,f(p1),l2,n2,f(p2)),"Par linéarité, $E(N)={{%s}}\\times%s+{{%s}}\\times%s={{eval:%s}}$."%(n1,f(p1),n2,f(p2),x)],h,['%s != %s'%(n1,n2)])
def V2(st,vs,n1,n2,p1,p2,l1,l2,h):
    x=deux('',n1,n2,p1,p2,'V',0,0,0,0); ee=deux('',n1,n2,p1,p2,'E',0,0,0,0)
    f=lambda p:fr(str(p[0]),str(p[1])); g=lambda p:fr(str(p[1]-p[0]),str(p[1]))
    return V(P(st,"$V(N)=?$"),vs,B(e(x),(e(ee),"Espérance","C'est l'espérance de $N$ : la variance d'une épreuve est $p(1-p)$."),(e('%s*%d/%d+%s*%d/%d'%(n1,p1[0]**2,p1[1]**2,n2,p2[0]**2,p2[1]**2)),'p au carré',"La variance d'une épreuve est $p(1-p)$, pas $p^2$."),(e('%s*%d/%d'%(n1,p1[0]*(p1[1]-p1[0]),p1[1]**2)),'Une seule sorte',"Il manque la seconde sorte d'épreuves.")),
      ["%s : la variance est ${{%s}}\\times%s\\times%s$. %s : ${{%s}}\\times%s\\times%s$."%(l1,n1,f(p1),g(p1),l2,n2,f(p2),g(p2)),"Toutes les épreuves sont indépendantes, les variances s'ajoutent : $V(N)={{eval:%s*%d/%d}}+{{eval:%s*%d/%d}}={{eval:%s}}$."%(n1,p1[0]*(p1[1]-p1[0]),p1[1]**2,n2,p2[0]*(p2[1]-p2[0]),p2[1]**2,x)],h)
H8="Écris le total comme une somme, puis calcule l'espérance d'un seul terme."
H9="Écris le total comme une somme de variables indépendantes, puis calcule la variance d'un seul terme."
PD="On lance ${{p}}$ fois une pièce équilibrée, puis ${{q}}$ fois un dé équilibré à six faces. $N$ est le nombre total de succès : « pile » pour la pièce, « $6$ » pour le dé. Tous les lancers sont indépendants."
QC="Un test compte ${{p}}$ questions à quatre réponses, puis ${{q}}$ questions « vrai ou faux ». Chaque question a une seule bonne réponse. Lou répond au hasard, indépendamment d'une question à l'autre. $N$ est son nombre de bonnes réponses."
CAR="Une urne A contient $1$ boule rouge sur $5$, une urne B $1$ boule rouge sur $2$. On tire ${{p}}$ fois une boule dans l'urne A, puis ${{q}}$ fois une boule dans l'urne B, avec remise. $N$ est le nombre de boules rouges tirées."
pq={'p':'4..20','q':'4..20'}
UE=UNE('espérance'); UV=UNE('variance'); NC=('n au carré',"Les variances s'ajoutent : on multiplie par ${{n}}$, pas par ${{n}}^2$.")
M(G,'O8a-esperance-entrainement',"Calculer l'espérance d'un total : entrainement","Variables de même loi, puis succès de deux sortes.",SOM,'TSPE-526',2,90,[
 V(P("Un sac contient cinq jetons numérotés de $1$ à $5$. On tire ${{n}}$ fois un jeton, avec remise. $S$ est la somme des numéros tirés.","$E(S)=?$"),{'n':'4..20'},B(e('3*n'),(e('3'),*UE),(e('15*n'),'Moyenne oubliée',"Divise la somme des numéros par $5$ : tu cherches une moyenne."),(e('5*n'),'Plus grand numéro',"C'est la plus grande somme possible, pas la moyenne.")),
   ["Pour un seul tirage, l'espérance est $"+fr('1+2+3+4+5','5')+"=3$.",r"$S$ est la somme de ${{n}}$ variables d'espérance $3$ : $E(S)={{n}}\times3={{eval:3*n}}$."],H8),
 E2(CAR,pq,'p','q',(1,5),(1,2),'Urne A','Urne B',"Sépare les boules tirées dans l'urne A et celles tirées dans l'urne B.")])
M(G,'O8b-meme-loi',T8%1,"Variables de même loi : calculer d'abord l'espérance d'une seule.",SOM,'TSPE-526',2,75,[
 V(P("On lance ${{n}}$ dés équilibrés à six faces. $S$ est la somme des numéros obtenus.","$E(S)=?$"),{'n':'3..15'},D_('7*n/2',('7/2',*UE),('21*n','Moyenne oubliée',"Divise la somme des faces par $6$ : tu cherches une moyenne."),('3*n','Espérance fausse',"L'espérance d'un dé est la moyenne de ses six faces, et ce n'est pas $3$.")),
   ["Pour un seul dé, l'espérance est $"+fr('1+2+3+4+5+6','6')+"=3{,}5$.",r"$S$ est la somme de ${{n}}$ variables d'espérance $3{,}5$ : $E(S)={{n}}\times3{,}5="+d('7*n/2')+"$."],H8),
 V(P("À un jeu, une partie rapporte $5$ points avec la probabilité $"+d('b/10')+"$, $2$ points avec la probabilité $"+d('a/10')+"$, et rien sinon. Tom joue ${{n}}$ parties. $T$ est son nombre total de points.","$E(T)=?$"),{'a':'2..5','b':'1..4','n':'5..20'},D_('n*(2*a+5*b)/10',('(2*a+5*b)/10',*UE),('7*n/3','Valeurs équiprobables',"Les trois résultats n'ont pas la même probabilité : pondère chaque valeur."),('7*n','Probabilités oubliées',"Pondère chaque nombre de points par sa probabilité.")),
   [r"Pour une partie, l'espérance est $5\times"+d('b/10')+r"+2\times"+d('a/10')+"="+d('(2*a+5*b)/10')+"$.",r"$T$ est la somme des points de ${{n}}$ parties : $E(T)={{n}}\times"+d('(2*a+5*b)/10')+"="+d('n*(2*a+5*b)/10')+"$."],H8)])
M(G,'O8c-deux-sortes',T8%2,"Succès de deux sortes, avec deux probabilités.",SOM,'TSPE-526',2,75,[
 E2(PD,{'p':'2..12','q':'3..24'},'p','q',(1,2),(1,6),'Pièce','Dé',"Sépare les succès de la pièce et ceux du dé."),
 E2(QC,pq,'p','q',(1,4),(1,2),'Quatre réponses','Vrai ou faux',"Sépare les deux sortes de questions.")])
M(G,'O9a-variance-entrainement',"Calculer la variance d'un total : entrainement","Variables de même loi, puis succès de deux sortes.",SOM,'TSPE-527',2,90,[
 V(P("Un sac contient cinq jetons numérotés de $1$ à $5$. On tire ${{n}}$ fois un jeton, avec remise. La variance du numéro d'un jeton est $2$. $S$ est la somme des numéros tirés.","$V(S)=?$"),{'n':'4..20'},B(e('2*n'),(e('2'),*UV),(e('2*n^2'),*NC),(e('3*n'),'Espérance',"C'est l'espérance de $S$, pas sa variance.")),
   ["Les tirages se font avec remise : ils sont indépendants, donc les variances s'ajoutent.",r"$V(S)={{n}}\times2={{eval:2*n}}$."],H9),
 V2(CAR,pq,'p','q',(1,5),(1,2),'Urne A','Urne B',"Une épreuve de probabilité $p$ a pour variance $p(1-p)$. Sépare les deux urnes.")])
M(G,'O9b-meme-loi',T9%1,"Variables indépendantes de même loi.",SOM,'TSPE-527',2,75,[
 V(P("À chaque partie d'un jeu, on gagne ${{a}}$ € ou on perd ${{a}}$ €, avec la même probabilité. Les parties sont indépendantes. $T$ est le gain total après ${{n}}$ parties.","$V(T)=?$"),{'a':'2..6','n':'5..20'},B(e('n*a^2'),(e('a^2'),*UV),(e('n^2*a^2'),*NC),(e('n*a'),'Carré oublié',"La variance est la moyenne des **carrés** des écarts à l'espérance.")),
   [r"Pour une partie, l'espérance est $0$ et la variance est "+"$"+fr('{{a}}^2+(-{{a}})^2','2')+"={{eval:a^2}}$.",r"Les parties sont indépendantes, les variances s'ajoutent : $V(T)={{n}}\times{{eval:a^2}}={{eval:n*a^2}}$."],H9),
 V(P("Une standardiste prend ${{n}}$ appels. Leurs durées, en minutes, sont indépendantes et ont toutes pour écart type $"+d('s/10')+"$. $T$ est la durée totale.","$V(T)=?$"),{'s':'5|8|12|15|20|25','n':'10|20|30|40|50'},D_('n*s^2/100',('n^2*s^2/100',*NC),('n*s/10','Écart type au lieu de la variance',"$"+d('s/10')+"$ est un écart type : mets-le au carré."),('s^2/100',*UV)),
   ["Un appel a pour variance $"+d('s/10')+"^2="+d('s^2/100')+"$.",r"Les durées sont indépendantes, les variances s'ajoutent : $V(T)={{n}}\times"+d('s^2/100')+"="+d('n*s^2/100')+"$."],H9)])
M(G,'O9c-deux-sortes',T9%2,"Succès de deux sortes, avec deux probabilités.",SOM,'TSPE-527',2,90,[
 V2(PD,{'p':'2..12','q':'3..24'},'p','q',(1,2),(1,6),'Pièce','Dé',"Une épreuve de probabilité $p$ a pour variance $p(1-p)$. Sépare la pièce et le dé."),
 V2(QC,pq,'p','q',(1,4),(1,2),'Quatre réponses','Vrai ou faux',"Une épreuve de probabilité $p$ a pour variance $p(1-p)$. Sépare les deux sortes de questions.")])
# O10
T10="Résoudre un problème sur un total : cas %d"
AR="Arrondis l'écart type au centième."
EA=('Écarts types ajoutés',"Ce sont les variances qui s'ajoutent, pas les écarts types.")
RO=('Racine oubliée',"C'est la variance du total : l'écart type est sa racine carrée.")
H10="Espérance : linéarité. Écart type : ajoute d'abord les variances."
def pb(st,vs,nom,E_,eE,V_,eA,et,h=H10,conds=()):
    return V(P(st,AR,"$E(%s)=?$ et $\\sigma(%s)=?$"%(nom,nom)),vs,[D_(E_,*eE),A('sqrt(%s)'%V_,2,(eA,*EA),(V_,*RO))],et,h,list(conds)+[NX('sqrt(%s)'%V_)])
def jeu(l,E1,V1):
    "l : (valeur, probabilité en dixièmes)"
    t="| $g$ | "+' | '.join('$%d$'%g for g,_ in l)+" |\n|"+'---|'*(len(l)+1)+"\n| $P(G=g)$ | "+' | '.join('$0{,}%d$'%p for _,p in l)+' |'
    num,vn=E1,V1
    s=lambda x:dec(F(x,100))
    calc='+'.join((('(%d)'%g) if g<0 else str(g))+r'\times0{,}%d'%p for g,p in l)
    seq=sum(g for g,_ in l)
    return pb(P("Le gain $G$ d'une partie, en euros, suit cette loi :",t,"On admet que $V(G)=%s$. Max joue ${{n}}$ parties indépendantes. $T$ est son gain total."%s(vn)),{'n':'10|15|20|30|40|50'},'T','n*%d/100'%num,[('%d/100'%num,*UE),('n*%d/%d'%(seq,len(l)),'Valeurs équiprobables',"Les gains n'ont pas la même probabilité : pondère chaque valeur.")],'n*%d/100'%vn,'n*sqrt(%d/100)'%vn,
      ["Pour une partie, l'espérance du gain est $%s=%s$, donc $E(T)={{n}}\\times%s=%s$."%(calc,s(num),s(num),d('n*%d/100'%num)),r"Les parties sont indépendantes : $V(T)={{n}}\times%s=%s$."%(s(vn),d('n*%d/100'%vn)),r"$\sigma(T)=\sqrt{ %s }\approx%s$."%(d('n*%d/100'%vn),e('sqrt(n*%d/100)'%vn,'a2'))])
M(G,'O10a-gain-de-plusieurs-parties',T10%1,"Gain total de plusieurs parties identiques.",SOM,'TSPE-527',3,180,[jeu([(-1,6),(2,3),(5,1)],50,405),jeu([(-2,5),(1,3),(10,2)],130,2061)])
M(G,'O10b-deux-hasards',T10%2,"Score formé de deux hasards différents.",SOM,'TSPE-527',3,180,[
 pb("On lance un dé équilibré à six faces et une pièce équilibrée. Le score $S$ est le numéro du dé, plus ${{a}}$ points si la pièce tombe sur « pile ». On admet que la variance du numéro du dé est $"+fr('35','12')+"$.",{'a':'2|4|6|8|10'},'S','7/2+a/2',[('7/2+a','Probabilité oubliée',"« Pile » ne sort qu'une fois sur deux."),('7/2','Pièce oubliée',"Le score compte aussi la pièce.")],'35/12+a^2/4','sqrt(35/12)+a/2',
   [r"Dé : espérance $3{,}5$. Pièce : ${{a}}$ ou $0$ point, espérance ${{eval:a/2}}$. Donc $E(S)=3{,}5+{{eval:a/2}}="+d('7/2+a/2')+"$.",r"La variance des points de la pièce est ${{eval:a/2}}^2={{eval:a^2/4}}$ : chaque valeur est à ${{eval:a/2}}$ de l'espérance.",r"Les deux lancers sont indépendants : $\sigma(S)=\sqrt{ "+fr('35','12')+r"+{{eval:a^2/4}} }\approx"+e('sqrt(35/12+a^2/4)','a2')+"$."],"Quelle est la loi des points apportés par la pièce ? Calcule son espérance et sa variance."),
 pb("Une roue donne $1$, $2$, $3$ ou $4$ points, avec la même probabilité : la variance de ce nombre est $1{,}25$. Une seconde roue donne ${{a}}$ points avec la probabilité $0{,}2$, et rien sinon. Les deux roues sont indépendantes. $S$ est le total des points.",{'a':'5|10|15|20'},'S','5/2+a/5',[('5/2+a','Probabilité oubliée',"La seconde roue ne donne ${{a}}$ points qu'une fois sur cinq."),('a/5','Première roue oubliée',"Le total compte aussi la première roue.")],'5/4+4*a^2/25','sqrt(5/4)+2*a/5',
   [r"Première roue : espérance $2{,}5$. Seconde roue : ${{a}}\times0{,}2={{eval:a/5}}$. Donc $E(S)=2{,}5+{{eval:a/5}}="+d('5/2+a/5')+"$.",r"La seconde roue donne ${{a}}$ fois une variable de Bernoulli : sa variance est ${{a}}^2\times0{,}2\times0{,}8={{eval:4*a^2/25}}$.",r"Les roues sont indépendantes : $\sigma(S)=\sqrt{1{,}25+{{eval:4*a^2/25}}}\approx"+e('sqrt(5/4+4*a^2/25)','a2')+"$."],"Les points de la seconde roue sont ${{a}}$ fois une variable de Bernoulli.")])
def duree(st,n,vs,nom,u1,nn):
    return pb(st,vs,nom,'n*(u+w)',[('u+w',u1[0],u1[1]),('n*u+w','Seconde durée comptée une fois',"La seconde durée revient aussi ${{n}}$ fois.")],'n*(s^2+t^2)','n*(s+t)',
      [r"Le total réunit ${{n}}$ fois chaque durée : $E(%s)={{n}}\times({{u}}+{{w}})={{eval:n*(u+w)}}$."%nom,r"Toutes les durées sont indépendantes : $V(%s)={{n}}\times({{s}}^2+{{t}}^2)={{eval:n*(s^2+t^2)}}$."%nom,r"$\sigma(%s)=\sqrt{ {{eval:n*(s^2+t^2)}} }\approx%s$."%(nom,e('sqrt(n*(s^2+t^2))','a2'))])
M(G,'O10c-durees',T10%3,"Durée totale de plusieurs allers et retours, ou de plusieurs fabrications.",SOM,'TSPE-527',3,180,[
 duree("Chaque jour, Inès fait un aller et un retour. La durée d'un aller, en minutes, a pour espérance ${{u}}$ et pour écart type ${{s}}$. Celle d'un retour a pour espérance ${{w}}$ et pour écart type ${{t}}$. Toutes les durées sont indépendantes. $W$ est la durée totale sur ${{n}}$ jours.",'n',{'n':'4..12','u':'15..25','w':'26..40','s':'2..4','t':'3..6'},'W',('Un seul jour',"C'est la durée moyenne pour un seul jour."),0),
 duree("Un menuisier fabrique ${{n}}$ chaises. Pour une chaise, la découpe dure en moyenne ${{u}}$ minutes, avec un écart type de ${{s}}$ ; le montage dure en moyenne ${{w}}$ minutes, avec un écart type de ${{t}}$. Toutes les durées sont indépendantes. $D$ est la durée totale, en minutes.",'n',{'n':'4..12','u':'30..45','w':'50..70','s':'2..5','t':'4..8'},'D',('Une seule chaise',"C'est la durée moyenne pour une seule chaise."),0)])
