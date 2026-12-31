# Groupe 5 « Durées de vie et absence de mémoire » : O23 à O27
from commun import *
G='durees'
ex=lambda t:r'\mathrm{e}^{%s}'%(' '+t if t.startswith('{{') else t)
AR="Arrondis au millième."
SITA="La durée de vie $X$ d'un appareil, en années, suit une loi exponentielle."
SITB="La durée $X$ d'un appel, en minutes, suit une loi exponentielle."
# --- O23 : λ à partir d'une probabilité
H23="Écris la probabilité donnée en fonction de $\\lambda$, puis résous l'équation à l'aide du logarithme."
def L23(sit,ph,vs,surv):
    "surv : la probabilité donnée est P(X > t) ; sinon P(X ≤ t)"
    r='p/100' if surv else '1-p/100'; a='-ln(%s)/t'%r
    er=[('ln(%s)/t'%r,'Signe',"Le paramètre est positif : le logarithme d'un nombre plus petit que $1$ est négatif, ne perds pas le signe moins."),('-ln(1-(%s))/t'%r,'Contraire',"Relis la phrase : la probabilité donnée est celle de $X%s {{t}}$."%('>' if surv else '\\leqslant')),('-ln(%s)*t'%r,'Multiplié par t',"On divise par ${{t}}$, on ne multiplie pas.")]
    st=(["$P(X>{{t}})="+ex('-{{t}}\\lambda')+"={{eval:p/100;d}}$"] if surv else ["$P(X\\leqslant {{t}})=1-"+ex('-{{t}}\\lambda')+"={{eval:p/100;d}}$","Donc $"+ex('-{{t}}\\lambda')+"={{eval:1-p/100;d}}$"])
    return V(P(sit+' '+ph,AR+" Le paramètre de cette loi est $\\lambda\\approx ?$."),vs,A(a,3,*er),st+["$-{{t}}\\lambda=\\ln({{eval:%s;d}})$"%r,r"$\lambda=-"+fr('\\ln({{eval:%s;d}})'%r,'{{t}}')+r"\approx{{eval:%s;a3}}$"%a],H23,['p != 50'])
T23="Trouver le paramètre à partir d'une probabilité : cas %d"
M(G,'O23a-parametre-par-probabilite-1',T23%1,"La probabilité de durer plus de t est donnée.",EXP,'TCOMP-312',3,120,[
 L23(SITA,"La probabilité que l'appareil fonctionne **encore** au bout de ${{t}}$ ans est ${{eval:p/100;d}}$.",{'t':'2..6','p':'35..85'},True),
 L23(SITB,"La probabilité qu'un appel dure **plus de** ${{t}}$ minutes est ${{eval:p/100;d}}$.",{'t':'2..6','p':'15..65'},True)])
M(G,'O23b-parametre-par-probabilite-2',T23%2,"La probabilité de durer moins de t est donnée.",EXP,'TCOMP-312',3,120,[
 L23(SITA,"La probabilité que l'appareil tombe en panne **avant** ${{t}}$ ans est ${{eval:p/100;d}}$.",{'t':'2..6','p':'15..65'},False),
 L23(SITB,"La probabilité qu'un appel dure **moins de** ${{t}}$ minutes est ${{eval:p/100;d}}$.",{'t':'2..6','p':'35..85'},False)])
# --- O24 : durée qui correspond à une probabilité
H24="Écris une équation d'inconnue $t$, puis utilise le logarithme."
def L24(sit,ph,vs,r,lam,laff,donnee,n,arr,hint=H24):
    "r : probabilité de survie au temps cherché ; lam : expression de λ"
    a='-ln(%s)/(%s)'%(r,lam)
    return V(P(sit,arr+' '+ph),vs,A(a,n,('-ln(1-(%s))/(%s)'%(r,lam),'Contraire',"Relis la phrase : cherche-t-on $P(X\\leqslant t)$ ou $P(X>t)$ ?"),('ln(%s)/(%s)'%(r,lam),'Signe',"Une durée est positive : ne perds pas le signe moins."),('-ln(%s)*(%s)'%(r,lam),'Multiplié par λ',"À la fin, on divise par $\\lambda$, on ne multiplie pas.")),donnee+["$-%st=\\ln({{eval:%s;d}})$"%(laff,r),r"$t=-"+fr('\\ln({{eval:%s;d}})'%r,laff)+r"\approx{{eval:%s;a%d}}$"%(a,n)],hint)
LK="La durée de vie $X$ d'un appareil, en années, suit la loi exponentielle de paramètre $\\lambda={{eval:k/100;d}}$."
av=["On cherche $t$ tel que $P(X\\leqslant t)={{eval:p/100;d}}$","$1-"+ex('-{{eval:k/100;d}}t')+"={{eval:p/100;d}}$, donc $"+ex('-{{eval:k/100;d}}t')+"={{eval:1-p/100;d}}$"]
ap=["On cherche $t$ tel que $P(X>t)={{eval:p/100;d}}$","$"+ex('-{{eval:k/100;d}}t')+"={{eval:p/100;d}}$"]
AC,AD="Arrondis au centième.","Arrondis au dixième."
M(G,'O24a-entrainement',"Trouver une durée à partir d'une probabilité : entrainement","P(X ≤ t) ou P(X > t) donnée, autre que 1/2.",EXP,'TCOMP-375',3,120,[
 L24("$X$ suit la loi exponentielle de paramètre $\\lambda={{eval:k/100;d}}$.","$P(X\\leqslant t)={{eval:p/100;d}}$ pour $t\\approx ?$.",{'k':'10|20|25|40','p':'10|20|30|40|60'},'1-p/100','k/100','{{eval:k/100;d}}',av[1:],2,AC),
 L24("$X$ suit la loi exponentielle de paramètre $\\lambda={{eval:k/100;d}}$.","$P(X>t)={{eval:p/100;d}}$ pour $t\\approx ?$.",{'k':'10|20|25|40','p':'10|20|30|40|60|80'},'p/100','k/100','{{eval:k/100;d}}',ap[1:],2,AC)])
H24b="« La moitié » : écris que la probabilité vaut $\\dfrac{1}{2}$. Ce n'est pas la durée moyenne."
M(G,'O24b-duree-mediane',"Trouver une durée à partir d'une probabilité : cas 1","Demi-vie et durée médiane ; piège de la moyenne.",EXP,'TCOMP-375',3,120,[
 V(P("La durée de vie d'un atome radioactif, en années, suit la loi exponentielle de paramètre $\\lambda={{eval:k/1000;d}}$.",AD+" La moitié des atomes sont désintégrés au bout d'environ $?$ ans."),{'k':'12|15|24|28|35|45'},A('1000*ln(2)/k',1,('1000/k','Moyenne',"C'est la durée de vie moyenne : la moitié des atomes sont désintégrés plus tôt."),('500/k','Moitié de la moyenne',"La moitié de la durée moyenne ne convient pas : résous $P(X\\leqslant t)=\\dfrac{1}{2}$."),('-1000*ln(2)/k','Signe',"Une durée est positive : ne perds pas le signe moins.")),["On cherche $t$ tel que $"+ex('-{{eval:k/1000;d}}t')+"="+fr('1','2')+"$","$-{{eval:k/1000;d}}t=\\ln\\left("+fr('1','2')+"\\right)=-\\ln(2)$",r"$t="+fr('\\ln(2)','{{eval:k/1000;d}}')+r"\approx{{eval:1000*ln(2)/k;a1}}$"],H24b),
 V(P("La durée de vie d'une ampoule, en heures, suit une loi exponentielle. Une ampoule dure ${{m}}$ heures en moyenne.","Arrondis à l'unité. La moitié des ampoules sont en panne au bout d'environ $?$ heures."),{'m':'800|1200|1500|2000|2500'},A('m*ln(2)',0,('m','Moyenne',"C'est la durée moyenne : la moitié des ampoules sont déjà en panne avant."),('m/2','Moitié de la moyenne',"La moitié de la durée moyenne ne convient pas : résous $P(X\\leqslant t)=\\dfrac{1}{2}$."),('-m*ln(2)','Signe',"Une durée est positive : ne perds pas le signe moins.")),["$\\lambda="+fr('1','{{m}}')+"$, et on cherche $t$ tel que $"+ex('-t/{{m}}')+"="+fr('1','2')+"$",r"$-"+fr('t','{{m}}')+"=-\\ln(2)$",r"$t={{m}}\ln(2)\approx{{eval:m*ln(2);a0}}$"],H24b)])
M(G,'O24c-autre-probabilite',"Trouver une durée à partir d'une probabilité : cas 2","Part d'appareils en panne, ou encore en marche, autre que la moitié.",EXP,'TCOMP-375',3,120,[
 L24(LK,"${{p}}$ % des appareils sont **en panne** au bout d'environ $?$ ans.",{'k':'8|12|15|18|24','p':'5|10|20|30'},'1-p/100','k/100','{{eval:k/100;d}}',av,2,AC),
 L24(LK,"${{p}}$ % des appareils fonctionnent **encore** au bout d'environ $?$ ans.",{'k':'8|12|15|18|24','p':'10|20|30|80|90'},'p/100','k/100','{{eval:k/100;d}}',ap,2,AC)])
# --- O25 : durer encore
MEMO="La loi exponentielle est sans mémoire : la durée déjà écoulée ne compte pas."
H25="L'appareil a-t-il « vieilli » ? Que dit l'absence de mémoire ?"
def L25(sit,ph,vs,encore=True):
    q='exp(-k*t/100)'; a=q if encore else '1-'+q
    dep='exp(-k*(s+t)/100)' if encore else '1-exp(-k*(s+t)/100)'
    return V(P(sit,AR+' '+ph+" est environ $?$."),vs,A(a,3,(dep,'Depuis le départ',"Tu as compté depuis le départ : on sait déjà que les ${{s}}$ premières unités de temps sont passées."),('1-('+a+')','Contraire',"C'est la probabilité de l'évènement contraire."),('exp(-k*s/100)','Durée passée',"C'est la probabilité d'avoir duré jusqu'ici : cela est déjà acquis.")),
     [MEMO,("On cherche la probabilité de durer plus de ${{t}}$, comme au départ." if encore else "On cherche la probabilité de durer moins de ${{t}}$, comme au départ."),"$"+('' if encore else '1-')+ex('-{{eval:k/100;d}}\\times {{t}}')+r"\approx{{eval:%s;a3}}$"%a],H25,['s != t'])
VA={'k':'8|12|15|18|24','s':'2..7','t':'2..6'}
M(G,'O25a-entrainement',"Durer encore, sachant la durée déjà écoulée : entrainement","Absence de mémoire de la loi exponentielle ; notation donnée.",MEM,'TCOMP-313',2,90,[
 V(P("$X$ suit la loi exponentielle de paramètre $\\lambda={{l}}$.",EXA+r" $P_{(X>{{s}})}(X>{{eval:s+t}})=?$"),{'l':'2..4','s':'2..5','t':'1..4'},B(ex('-{{eval:l*t}}'),(ex('-{{eval:l*(s+t)}}'),'Depuis le départ',"C'est $P(X>{{eval:s+t}})$ : on sait déjà que $X$ dépasse ${{s}}$."),('1-'+ex('-{{eval:l*t}}'),'Contraire',"C'est la probabilité de l'évènement contraire."),(ex('-{{eval:l*s}}'),'Durée passée',"C'est $P(X>{{s}})$ : cela est déjà acquis.")),[MEMO,r"De ${{s}}$ à ${{eval:s+t}}$, il reste ${{t}}$ : $P_{(X>{{s}})}(X>{{eval:s+t}})=P(X>{{t}})$","$P(X>{{t}})="+ex('-{{eval:l*t}}')+"$"],H25,['s != t']),
 L25(LK+" Un appareil fonctionne déjà depuis ${{s}}$ ans.","La probabilité qu'il fonctionne **encore** ${{t}}$ ans de plus",dict(VA))])
M(G,'O25b-durer-encore',"Durer encore, sachant la durée déjà écoulée","Situation concrète ; la probabilité conditionnelle n'est pas écrite.",MEM,'TCOMP-313',3,90,[
 L25("La durée de vie d'une ampoule, en années, suit la loi exponentielle de paramètre $\\lambda={{eval:k/100;d}}$. Une ampoule fonctionne depuis ${{s}}$ ans.","La probabilité qu'elle dure **encore plus de** ${{t}}$ ans",dict(VA)),
 L25("La durée de vie d'une batterie, en années, suit la loi exponentielle de paramètre $\\lambda={{eval:k/100;d}}$. Une batterie fonctionne depuis ${{s}}$ ans.","La probabilité qu'elle tombe en panne **au cours des** ${{t}}$ **prochaines** années",dict(VA),False)])
# --- O26 : uniforme, exponentielle ou aucune
C26=choix("Une loi uniforme sur un intervalle.","Une loi exponentielle.","Ni l'une ni l'autre.",fixe=True)
H26="Toutes les valeurs de l'intervalle sont-elles aussi probables ? La durée déjà écoulée change-t-elle la suite ?"
def L26(sit,bonne,steps,*m): return V(P(sit,"Quelle loi modélise $X$ ?",C26),{},Q(bonne,*m),steps,H26)
PASX=('Exponentielle à tort',"Aucune valeur de l'intervalle n'est plus probable qu'une autre, et $X$ a une valeur maximale : la loi n'est pas exponentielle.")
PASN=('Uniforme non vue',"Toutes les valeurs d'un intervalle sont aussi probables : c'est une loi uniforme.")
XPU=('Uniforme à tort',"$X$ n'a pas de valeur maximale : elle ne peut pas suivre une loi uniforme sur un intervalle.")
XPN=('Exponentielle non vue',"La durée déjà écoulée ne change rien à la suite : c'est l'absence de mémoire, donc une loi exponentielle.")
u=lambda s,e:L26(s,0,[e,"$X$ suit une loi uniforme sur cet intervalle."],PASX,PASN)
x=lambda s,e:L26(s,1,[e,"C'est une durée sans mémoire : $X$ suit une loi exponentielle."],XPU,XPN)
a=lambda s,st,m0,m1:L26(s,2,st,('Uniforme à tort',m0),('Exponentielle à tort',m1))
D26="Même question et mêmes choix : uniforme, exponentielle, ni l'une ni l'autre."
M(G,'O26a-entrainement',"Uniforme, exponentielle ou aucune des deux : entrainement",D26,EXP,'TCOMP-312',2,45,[
 u("Un métro passe toutes les $6$ minutes. On arrive sur le quai à un instant pris au hasard. $X$ est le temps d'attente, en minutes.","Toutes les attentes entre $0$ et $6$ minutes sont aussi probables."),
 x("Un composant ne s'use pas : quel que soit son âge, la probabilité qu'il tombe en panne dans l'année qui suit est la même. $X$ est sa durée de vie, en années.","L'âge du composant ne change pas ses chances de durer encore."),
 a("On choisit un adulte au hasard. $X$ est sa taille, en centimètres.",["Les tailles proches de la moyenne sont bien plus fréquentes que les tailles extrêmes : la loi n'est pas uniforme.","Les très petites tailles ne sont pas les plus fréquentes : la loi n'est pas exponentielle non plus."],"Les tailles proches de la moyenne sont bien plus fréquentes que les tailles extrêmes.","Avec une loi exponentielle, les valeurs proches de $0$ seraient les plus fréquentes.")])
T26="Uniforme, exponentielle ou aucune des deux ? Cas %d"
M(G,'O26b-quelle-loi-1',T26%1,D26,UNI,'TCOMP-311',2,45,[
 u("Une amie arrive à un instant pris au hasard entre 8 h et 9 h. $X$ est le nombre de minutes écoulées depuis 8 h à son arrivée.","Tous les instants entre 8 h et 9 h sont aussi probables : $X$ est entre $0$ et $60$."),
 u("On coupe une ficelle de $20$ cm en un point pris au hasard. $X$ est la distance, en centimètres, entre ce point et l'extrémité gauche.","Tous les points de la ficelle sont aussi probables : $X$ est entre $0$ et $20$."),
 u("On fait tourner une roue bien équilibrée. $X$ est l'angle, en degrés, entre sa position d'arrivée et sa position de départ, compté entre $0$ et $360$.","Toutes les positions d'arrivée sont aussi probables : $X$ est entre $0$ et $360$.")])
M(G,'O26c-quelle-loi-2',T26%2,D26,EXP,'TCOMP-312',2,45,[
 x("Un atome radioactif ne vieillit pas : ses chances de se désintégrer dans l'heure qui vient ne dépendent pas de son âge. $X$ est sa durée de vie, en heures.","L'âge de l'atome ne change pas ses chances de durer encore."),
 x("Dans un standard, le temps déjà passé à attendre ne change pas les chances de recevoir un appel dans la minute qui suit. $X$ est la durée, en minutes, entre deux appels.","L'attente déjà écoulée ne change pas les chances pour la suite."),
 x("Un capteur tombe en panne seulement à cause de chocs imprévisibles : un capteur ancien a autant de chances de durer encore un an qu'un neuf. $X$ est sa durée de vie, en années.","Un capteur ancien se comporte comme un neuf.")])
M(G,'O26d-quelle-loi-3',T26%3,D26,EXP,'TCOMP-312',3,60,[
 a("Un pneu s'use : plus il a roulé, plus il risque d'éclater dans les kilomètres qui suivent. $X$ est la distance parcourue avant qu'il éclate.",["Le pneu s'use : la distance déjà parcourue change ses chances de durer. Il n'est pas sans mémoire, la loi n'est pas exponentielle.","Rien ne dit que toutes les distances sont aussi probables : la loi n'est pas uniforme."],"Rien ne dit que toutes les distances sont aussi probables, ni qu'il y en a une maximale.","Le pneu s'use : la distance déjà parcourue change la suite. Il n'est pas sans mémoire."),
 a("On lance un dé jusqu'à obtenir un « 6 ». $X$ est le nombre de lancers effectués.",["$X$ est un nombre entier : sa loi est discrète.","Une loi uniforme sur un intervalle et une loi exponentielle sont des lois à densité : elles ne conviennent pas."],"$X$ est un nombre entier, et tous les nombres de lancers ne sont pas aussi probables.","Les lancers sont bien sans mémoire, mais $X$ est un nombre entier : sa loi est discrète."),
 a("On choisit au hasard une pomme d'un verger. $X$ est sa masse, en grammes. La plupart des pommes pèsent entre $140$ et $160$ grammes.",["Les masses proches de $150$ grammes sont les plus fréquentes : la loi n'est pas uniforme.","Les masses proches de $0$ ne sont pas les plus fréquentes : la loi n'est pas exponentielle."],"Les masses proches de $150$ grammes sont bien plus fréquentes que les autres.","Avec une loi exponentielle, les masses proches de $0$ seraient les plus fréquentes.")])
# --- O27 : problèmes en deux étapes
T27="Problème de durée de vie : cas %d"
H27="Commence par trouver le paramètre de la loi."
def L27a(obj,art,vs,un='ans'):
    q='exp(-g/m)'
    return V(P("La durée de vie %s, en %s, suit une loi exponentielle. Elle est de ${{m}}$ %s en moyenne. La garantie dure ${{g}}$ %s."%(obj,{'ans':'années','mois':'mois'}[un],un,un),AR+" La probabilité de tomber en panne pendant la garantie est environ $?$.","Sur $1\\,000$ %s, on peut donc prévoir environ $?$ pannes pendant la garantie."%art),vs,
      [A('1-'+q,3,(q,'Contraire',"C'est la probabilité de ne pas tomber en panne pendant la garantie."),('1-exp(-g*m)','λ = E(X)',"Le paramètre est l'inverse de la durée moyenne."),('g/m','Proportionnalité',"La durée de vie ne suit pas une loi uniforme : utilise la loi exponentielle.")),
       B('{{eval:round(1000*(1-%s))}}'%q,('{{eval:round(1000*%s)}}'%q,'Contraire',"C'est le nombre d'appareils encore en marche à la fin de la garantie."),('{{eval:round(100*(1-%s))}}'%q,'Pourcentage',"C'est le nombre de pannes pour $100$ appareils."))],
      ["$\\lambda="+fr('1','{{m}}')+"$",r"$P(X\leqslant {{g}})=1-"+ex('-{{g}}/{{m}}')+r"\approx{{eval:1-%s;a3}}$"%q,"Sur $1\\,000$ : environ ${{eval:round(1000*(1-%s))}}$ pannes"%q],H27)
M(G,'O27a-probleme-garantie',T27%1,"La durée moyenne est donnée : probabilité de panne pendant la garantie, puis nombre de pannes à prévoir.",EXP,'TCOMP-315',3,150,[
 L27a("d'un lave-linge","lave-linges vendus",{'m':'8..14','g':'2..3'}),L27a("d'un casque audio","casques vendus",{'m':'30|36|40|48|60','g':'6|12|18'},'mois')])
def L27b(sit,ph1,ph2,vs,surv):
    r='(p/100)'; a='%s^(t/s)'%r if surv else '1-%s^(t/s)'%r
    P1="Au bout de ${{s}}$ ans, ${{p}}$ % "+ph1
    return V(P(sit+' '+P1,AR+' '+ph2+" est environ $?$."),vs,A(a,3,('1-(%s)'%a,'Contraire',"C'est la probabilité de l'évènement contraire."),(('%s*s/t'%r) if surv else '(1-%s)*t/s'%r,'Proportionnalité',"La probabilité n'est pas proportionnelle à la durée : cherche d'abord le paramètre de la loi."),('exp(-(-ln(%s)/s))'%r if surv else '1-exp(-(-ln(%s)/s))'%r,'Une seule année',"C'est la probabilité pour **une** année : multiplie $\\lambda$ par ${{t}}$ dans l'exposant.")),
      ["$"+ex('-{{s}}\\lambda')+"={{eval:p/100;d}}$, donc $\\lambda=-"+fr('\\ln({{eval:p/100;d}})','{{s}}')+"$","$P(X>{{t}})="+ex('-{{t}}\\lambda')+r"\approx{{eval:%s^(t/s);a3}}$"%r]+([] if surv else ["$P(X\\leqslant {{t}})=1-P(X>{{t}})\\approx{{eval:%s;a3}}$"%a]),H27,['s != t'])
M(G,'O27b-probleme-autre-probabilite',T27%2,"Une probabilité est donnée ; en calculer une autre.",EXP,'TCOMP-315',4,150,[
 L27b("La durée de vie d'une ampoule, en années, suit une loi exponentielle.","des ampoules fonctionnent encore.","La probabilité qu'une ampoule fonctionne **encore** au bout de ${{t}}$ ans",{'s':'2..4','p':'60|70|75|80|85','t':'5..9'},True),
 L27b("La durée de vie d'une batterie, en années, suit une loi exponentielle.","des batteries fonctionnent encore.","La probabilité qu'une batterie tombe en panne **avant** ${{t}}$ ans",{'s':'2..4','p':'60|70|75|80|85','t':'5..9'},False)])
