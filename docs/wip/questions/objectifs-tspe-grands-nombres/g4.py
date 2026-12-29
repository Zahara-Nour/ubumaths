# Groupe 4 « Somme et moyenne d'un échantillon » : O16 à O19. S : somme, M : moyenne
from lib import *
G='echantillon'
IN=r"$(X_1, \ldots, X_{ {{n}} })$ est un échantillon de taille ${{n}}$ d'une loi "
SS=r" On pose $S=X_1+\cdots+X_{ {{n}} }$."
MM=r" On note $M="+fr(r'X_1+\cdots+X_{ {{n}} }','{{n}}')+"$ sa moyenne."
CE="Arrondis au centième."
UV=lambda q:('Une seule variable',"C'est %s d'une seule variable."%q)
# O16
DN=('Divisée par n',"$E(S)$ vaut déjà ${{n}}$ fois l'espérance de la loi : en divisant par ${{n}}$, on la retrouve.")
SM=('Somme au lieu de la moyenne',"C'est l'espérance de la somme, pas celle de la moyenne.")
M(G,'O16a-moyenne-entrainement',"Calculer l'espérance d'une moyenne d'échantillon : entrainement","E(M), loi donnée par son espérance ou à étudier.",ECH,'TSPE-524',1,60,[
 V(P(IN+r"d'espérance $\mu="+d('m/10')+"$."+MM,"$E(M)=?$"),{'n':'10|20|25|40|50','m':'11..89'},D_('m/10',('m/(10*n)',*DN),('n*m/10',*SM)),[r"$E(M)="+fr('E(S)','{{n}}')+"="+fr('{{n}}\\times'+d('m/10'),'{{n}}')+"="+d('m/10')+"$.","La moyenne d'un échantillon a la même espérance que la loi."],"Calcule d'abord l'espérance de la somme, puis divise par ${{n}}$."),
 V(P("On lance ${{n}}$ fois un dé équilibré à six faces. $M$ est la moyenne des numéros obtenus.","$E(M)=?$"),{'n':'10|20|50|100'},D_('7/2',('7/(2*n)',*DN),('7*n/2',*SM),('3','Espérance fausse',"L'espérance d'un dé est la moyenne de ses six faces, et ce n'est pas $3$.")),["L'espérance d'un lancer est $"+fr('1+2+3+4+5+6','6')+"=3{,}5$.","La moyenne d'un échantillon a la même espérance que la loi : $E(M)=3{,}5$."],"Quelle est l'espérance d'un seul lancer ?")])
def sm(st,vs,u,et,nom1='S',nom2='M'):
    return V(P(st,"$E(S)=?$ et $E(M)=?$"),vs,[D_('n*(%s)'%u,(u,*UV("l'espérance")),('n+(%s)'%u,'Taille ajoutée',"On multiplie l'espérance par ${{n}}$, on ne l'ajoute pas.")),D_(u,('(%s)/n'%u,*DN),('n*(%s)'%u,*SM))],et+["$E(S)={{n}}\\times"+d(u)+"="+d('n*(%s)'%u)+"$.","$E(M)="+fr('E(S)','{{n}}')+"="+d(u)+"$ : la moyenne a la même espérance que la loi."],"Commence par la somme. Que devient l'espérance quand on divise par ${{n}}$ ?")
M(G,'O16b-somme-et-moyenne',"Calculer l'espérance d'une somme et d'une moyenne d'échantillon","Situation concrète, E(S) et E(M) demandées.",ECH,'TSPE-524',2,75,[
 sm("La masse d'un œuf, en grammes, est une variable aléatoire d'espérance $"+d('m/10')+"$. On choisit ${{n}}$ œufs, de façon indépendante. $S$ est leur masse totale et $M$ la moyenne de leurs masses, en grammes.",{'n':'6|10|12|20|30','m':'551..649'},'m/10',[]),
 sm("À une loterie, un billet rapporte ${{a}}$ € avec la probabilité $"+d('t/100')+"$, et rien sinon. On achète ${{n}}$ billets, dont les gains sont indépendants. $S$ est le gain total et $M$ le gain moyen par billet, en euros.",{'n':'10|20|40|50','a':'5|10|20|30','t':'2|3|4|5|6|8'},'a*t/100',["Pour un billet, l'espérance du gain est ${{a}}\\times"+d('t/100')+"="+d('a*t/100')+"$."])])
# O17
T17="Calculer la dispersion d'une somme d'échantillon : cas %d"
N2=('n au carré',"Les ${{n}}$ variables sont indépendantes : les variances s'ajoutent, on multiplie par ${{n}}$ et pas par ${{n}}^2$.")
IDV=r"Les variables sont indépendantes, les variances s'ajoutent : "
SQ=[(4,2),(9,3),(16,4),(25,5),(36,6),(49,7),(64,8),(100,10)]
H17="Les variances s'ajoutent : commence par $V(S)$."
def vs_(st,vs,v,errs,et): return V(P(st,"$V(S)=?$"),vs,D_('n*(%s)'%v,*errs),et+[IDV+"$V(S)={{n}}\\times"+d(v)+"="+d('n*(%s)'%v)+"$."],H17)
def ss_(st,q=r"$\sigma(S)=?$"): return V(P(st,q),{**cas('c',SQ,'n r'),'s':'2..12'},B(e('r*s'),(e('n*s'),'Multiplié par n',r"Ce ne sont pas les écarts types qui s'ajoutent : $\sigma(S)=\sqrt{ {{n}} }\times{{s}}$."),(e('n*s^2'),'Racine oubliée',"C'est la variance de $S$ : l'écart type est sa racine carrée."),(e('s'),*UV("l'écart type"))),[IDV+"$V(S)={{n}}\\times{{s}}^2={{eval:n*s^2}}$.",r"$\sigma(S)=\sqrt{ {{n}} }\times{{s}}={{r}}\times{{s}}={{eval:r*s}}$."],H17)
def sv_(st,vs,q=r"$\sigma(S)=?$"): return V(P(st,CE,q),vs,A('sqrt(n*v)',2,('n*v','Racine oubliée',"C'est la variance de $S$ : l'écart type est sa racine carrée."),('n*sqrt(v)','Écarts types ajoutés',"Ce sont les variances qui s'ajoutent, pas les écarts types."),('sqrt(v)',*UV("l'écart type"))),[IDV+"$V(S)={{n}}\\times{{v}}={{eval:n*v}}$.",r"$\sigma(S)=\sqrt{ {{eval:n*v}} }\approx"+e('sqrt(n*v)','a2')+"$."],H17,[NX('sqrt(n*v)')])
VV=("la variance",)
M(G,'O17a-somme-entrainement',"Calculer la dispersion d'une somme d'échantillon : entrainement","Variance, puis écart type.",ECH,'TSPE-622',2,75,[
 vs_(IN+"de variance ${{v}}$."+SS,{'n':'10..40','v':'2..9'},'v',[('v',*UV('la variance')),('n^2*v',*N2)],[]),
 ss_(IN+r"d'écart type ${{s}}$."+SS),
 sv_(IN+"de variance ${{v}}$."+SS,{'n':'10|12|15|20|30|50','v':'2|3|5|6|7|8'})])
M(G,'O17b-variance',T17%1,"Variance de la somme.",ECH,'TSPE-622',1,60,[
 vs_("On mesure ${{n}}$ fois la durée d'une réaction, de façon indépendante. La variance d'une mesure est $"+d('v/10')+"$. $S$ est la somme des mesures.",{'n':'10|20|25|30|40|50','v':'12..48'},'v/10',[('v/10',*UV('la variance')),('n^2*v/10',*N2),('v/(10*n)','Divisée par n',"Diviser par ${{n}}$ sert pour la moyenne ; pour la somme, on multiplie.")],[]),
 vs_(IN+"d'écart type $"+d('s/10')+"$."+SS,{'n':'10|20|30|40|50|100','s':'11..29'},'s^2/100',[('n*s/10','Écart type au lieu de la variance',"$"+d('s/10')+"$ est un écart type : mets-le au carré."),('n^2*s^2/100',*N2),('s^2/100',*UV('la variance'))],["La loi a pour variance $"+d('s/10')+"^2="+d('s^2/100')+"$."])])
M(G,'O17c-ecart-type',T17%2,"Écart type de la somme.",ECH,'TSPE-622',2,75,[
 ss_("Une caissière sert ${{n}}$ clients. Les durées de passage, en secondes, sont indépendantes et ont toutes pour écart type ${{s}}$. $S$ est la durée totale."),
 sv_("Un artisan pose ${{n}}$ carreaux. Les longueurs des carreaux, en millimètres, sont indépendantes et ont toutes pour variance ${{v}}$. $S$ est la longueur totale.",{'n':'10|12|15|20|30|50','v':'2|3|5|6|7|8'})])
# O18
T18="Calculer la dispersion d'une moyenne d'échantillon : cas %d"
H18=r"$M="+fr('S','{{n}}')+"$ : par quoi la variance est-elle divisée ?"
NN=('n au carré',"$V(S)$ vaut déjà ${{n}}$ fois la variance de la loi : en divisant par ${{n}}^2$, il reste une division par ${{n}}$.")
VM="$V(M)="+fr('V(S)','{{n}}^2')+"="
def vm(st,vs,v,errs,et): return V(P(st,"$V(M)=?$"),vs,D_('(%s)/n'%v,*errs),et+[VM+fr('{{n}}\\times'+d(v),'{{n}}^2')+"="+fr(d(v),'{{n}}')+"="+d('(%s)/n'%v)+"$."],H18)
def se(st): return V(P(st,r"$\sigma(M)=?$"),{**cas('c',[x for x in SQ if x[0] in (4,16,25,64,100)],'n r'),'s':'2..12'},D_('s/r',('s/n','Divisé par n',r"La variance est divisée par ${{n}}$, donc l'écart type par $\sqrt{ {{n}} }$."),('s*r','Écart type de la somme',"C'est l'écart type de la somme, pas celui de la moyenne."),('s^2/n','Racine oubliée',"C'est la variance de $M$ : l'écart type est sa racine carrée.")),["$V(M)="+fr('{{s}}^2','{{n}}')+"$.",r"$\sigma(M)="+fr('{{s}}',r'\sqrt{ {{n}} }')+"="+fr('{{s}}','{{r}}')+"="+d('s/r')+"$."],H18,['s != r'])
def sr(st,vs): return V(P(st,CE,r"$\sigma(M)=?$"),vs,A('sqrt(v/n)',2,('v/n','Racine oubliée',"C'est la variance de $M$ : l'écart type est sa racine carrée."),('sqrt(v)/n','Divisé par n',r"La variance est divisée par ${{n}}$, donc l'écart type par $\sqrt{ {{n}} }$."),('sqrt(n*v)','Écart type de la somme',"C'est l'écart type de la somme, pas celui de la moyenne.")),["$V(M)="+fr('{{v}}','{{n}}')+"="+d('v/n')+"$.",r"$\sigma(M)=\sqrt{ "+d('v/n')+r" }\approx"+e('sqrt(v/n)','a2')+"$."],H18,[NX('sqrt(v/n)')])
nv={'n':'10|20|40|50','v':'2|3|5|6|7|12|15'}
M(G,'O18a-moyenne-entrainement',"Calculer la dispersion d'une moyenne d'échantillon : entrainement","Variance, puis écart type.",ECH,'TSPE-622',2,75,[
 vm(IN+"de variance ${{v}}$."+MM,{'n':'10|20|25|40|50|100','v':'2..12'},'v',[('v',*UV('la variance')),('n*v','Variance de la somme',"C'est la variance de la somme, pas celle de la moyenne."),('v/n^2',*NN)],[]),
 se(IN+"d'écart type ${{s}}$."+MM), sr(IN+"de variance ${{v}}$."+MM,nv)])
M(G,'O18b-variance',T18%1,"Variance de la moyenne.",ECH,'TSPE-622',2,60,[
 vm("On pèse ${{n}}$ fois le même objet, de façon indépendante. La variance d'une pesée est $"+d('v/10')+"$. $M$ est la moyenne des pesées.",{'n':'10|20|25|40|50','v':'12..60'},'v/10',[('v/10',*UV('la variance')),('n*v/10','Variance de la somme',"C'est la variance de la somme, pas celle de la moyenne."),('v/(10*n^2)',*NN)],[]),
 vm(IN+"d'écart type ${{s}}$."+MM,{'n':'10|20|25|40|50|100','s':'2..9'},'s^2',[('s/n','Écart type au lieu de la variance',"${{s}}$ est un écart type : mets-le au carré."),('s^2/n^2',*NN),('n*s^2','Variance de la somme',"C'est la variance de la somme, pas celle de la moyenne.")],["La loi a pour variance ${{s}}^2={{eval:s^2}}$."])])
M(G,'O18c-ecart-type',T18%2,"Écart type de la moyenne.",ECH,'TSPE-622',2,75,[
 se("Une machine remplit des bouteilles. Le volume d'une bouteille, en millilitres, a pour écart type ${{s}}$. On prélève ${{n}}$ bouteilles, de façon indépendante. $M$ est la moyenne de leurs volumes."),
 sr("La durée d'un trajet, en minutes, a pour variance ${{v}}$. On note les durées de ${{n}}$ trajets indépendants. $M$ est la moyenne de ces durées.",nv)])
# O19
T19="Trouver une taille d'échantillon à partir de l'écart type : cas %d"
CEIL=lambda x:'-floor(-(%s))'%x
def pn(st,q,h=r"Écris $\sigma(M)$ avec $n$, puis passe au carré."):
    x='100*s^2/l^2'
    return V(P(st,q),{'s':'2..9','l':'3|6|7|9'},B(e(CEIL(x)),(e(CEIL('10*s/l')),'Carré oublié',r"L'écart type est divisé par $\sqrt{n}$, pas par $n$ : il reste à élever au carré."),(e('floor(%s)'%x),'Arrondi par défaut',"Cette valeur est trop petite : arrondis à l'entier supérieur."),(e(CEIL('10*s^2/l')),'Seul un des deux est au carré',"Mets aussi $"+d('l/10')+"$ au carré.")),
      [r"On veut $"+fr('{{s}}',r'\sqrt{n}')+r"\leqslant"+d('l/10')+"$.",r"Cela revient à $\sqrt{n}\geqslant"+fr('{{s}}',d('l/10'))+"$.",r"Donc $n\geqslant\left("+fr('{{s}}',d('l/10'))+r"\right)^2$, avec $\left("+fr('{{s}}',d('l/10'))+r"\right)^2{{if:floor("+x+")=="+x+r"|=|\approx}}{{eval:round(10*"+x+")/10;d}}$.","Le plus petit entier qui convient est ${{eval:"+CEIL(x)+"}}$."],h,['floor(%s) != %s'%(x,x)])
def mu(st,q,h=r"$\sigma(M)="+fr(r'\sigma',r'\sqrt{n}')+"$ : comment $n$ doit-il changer ?"): return V(P(st,q),{'k':'3..10'},B(e('k^2'),('{{k}}','Même nombre',r"L'écart type est divisé par $\sqrt{n}$ : multiplier $n$ par ${{k}}$ ne le divise que par $\sqrt{ {{k}} }$."),(e('2*k'),'Double au lieu du carré',"Il faut le carré de ${{k}}$, pas son double.")),[r"$\sigma(M)="+fr(r'\sigma',r'\sqrt{n}')+r"$ : pour diviser $\sigma(M)$ par ${{k}}$, on multiplie $\sqrt{n}$ par ${{k}}$.","On multiplie donc $n$ par ${{k}}^2={{eval:k^2}}$."],h)
M(G,'O19a-entrainement',"Trouver une taille d'échantillon à partir de l'écart type : entrainement","Plus petite taille, puis effet d'une taille plus grande.",ECH,'TSPE-622',2,120,[
 pn(r"$M$ est la moyenne d'un échantillon de taille $n$ d'une loi d'écart type ${{s}}$.",r"Le plus petit entier $n$ tel que $\sigma(M)\leqslant"+d('l/10')+"$ est $?$."),
 mu(r"$M$ est la moyenne d'un échantillon de taille $n$ d'une loi d'écart type $\sigma$.",r"Pour diviser $\sigma(M)$ par ${{k}}$, il faut multiplier $n$ par $?$.")])
M(G,'O19b-plus-petite-taille',T19%1,"Plus petite taille qui donne un écart type assez petit.",ECH,'TSPE-622',3,120,[
 pn("La mesure d'une longueur, en millimètres, a pour écart type ${{s}}$. On fait $n$ mesures indépendantes et on prend leur moyenne.","Le plus petit nombre de mesures pour que l'écart type de cette moyenne soit inférieur ou égal à $"+d('l/10')+"$ est $?$."),
 pn("La note donnée par un juge a pour écart type ${{s}}$. On demande à $n$ juges de noter, de façon indépendante, et on prend la moyenne de leurs notes.","Le plus petit nombre de juges pour que l'écart type de cette moyenne soit inférieur ou égal à $"+d('l/10')+"$ est $?$.")])
M(G,'O19c-diviser-l-ecart-type',T19%2,"Par combien multiplier la taille.",ECH,'TSPE-622',2,60,[
 mu("Un laboratoire fait plusieurs mesures indépendantes et prend leur moyenne.","Pour diviser par ${{k}}$ l'écart type de cette moyenne, il faut multiplier le nombre de mesures par $?$."),
 V(P(r"La moyenne d'un échantillon de taille ${{n}}$ a pour écart type $"+d('k*s/10')+"$.","Pour que la moyenne d'un échantillon de la même loi ait pour écart type $"+d('s/10')+"$, il faut une taille égale à $?$."),{'n':'10|20|30|50','k':'2..5','s':'2..9'},B(e('n*k^2'),(e('n*k'),'Pas de carré',r"L'écart type est divisé par $\sqrt{n}$ : il faut multiplier la taille par ${{k}}^2$."),(e('n/k'),'Taille divisée',"Un échantillon plus petit donne un écart type plus grand."),(e('k^2'),'Facteur seul',"C'est le nombre par lequel multiplier la taille ${{n}}$.")),["L'écart type doit être divisé par $"+fr(d('k*s/10'),d('s/10'))+"={{k}}$.",r"Il est divisé par $\sqrt{n}$ : on multiplie la taille par ${{k}}^2={{eval:k^2}}$, soit ${{n}}\times{{eval:k^2}}={{eval:n*k^2}}$."],"Par combien faut-il diviser l'écart type ? Et donc multiplier la taille ?")])
