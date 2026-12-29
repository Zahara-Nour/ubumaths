"""Croissance et décroissance exponentielles : 15 modèles (objectifs 19 à 25)."""
from lib import *
D='1spe-objectifs-exponentielle-croissance'
CR='Fonction exponentielle > croissance et décroissance exponentielles'; P93='1SPE-293'; P97='1SPE-297'
def ar(n): return {'precision':{'type':'decimal','digits':n}}
def BA(n,x,*errs): return B('{{eval:%s;a%d}}'%(x,n),*[('{{eval:%s;a%d}}'%(v,n),l,m) for v,l,m in errs],**ar(n))
def A(x,n): return '{{eval:%s;a%d}}'%(x,n)
# O19
T19="Reconnaître une suite géométrique écrite avec une exponentielle : cas %d"
H19="Le premier terme est la valeur pour $n=0$. La raison est le nombre par lequel on multiplie pour passer d'un terme au suivant."
def SG(f,u0,q,e0,eq_,vs,st,d,cond=()): return V("Pour tout entier naturel $n$, $u_n="+f+"$.\n\nLa suite $(u_n)$ est géométrique, de premier terme $u_0=?$ et de raison $?$ (valeurs exactes).",vs,[B(u0,*e0),B(q,*eq_)],st,H19,d,cond)
RE_="La raison est $"+e+"$ élevé au nombre devant $n$ : $"+e+"^{kn}=\\left("+e+"^{k}\\right)^{n}$."
M(D,'O19a-suite-geometrique-c-exp-kn',T19%1,"Terme général C e^(kn).",CR,P93,1,60,[
 SG('{{c}}'+ex('{{k}}n'),'{{c}}',ex('{{k}}'),[('{{c}}'+ex('{{k}}'),'Terme de rang 1',"C'est $u_1$ : pour $n=0$, $"+e+"^{0}=1$."),('0','Exponentielle prise pour 0',"$"+e+"^{0}=1$, pas $0$.")],[('{{k}}','Exponentielle oubliée',RE_),(ex('{{k}}n'),'n gardé',"La raison ne dépend pas de $n$."),('{{c}}'+ex('{{k}}'),'Terme de rang 1',"C'est $u_1$ : la raison est le nombre par lequel on multiplie $u_0$.")],{'c':'2..9;±','k':'2..5;±'},
  ["$u_0={{c}}"+e+"^{0}={{c}}$.","$"+ex('{{k}}n')+"=\\left("+ex('{{k}}')+"\\right)^{n}$ : la raison est $"+ex('{{k}}')+"$."],{'c':3,'k':-2}),
 SG('{{c}}'+ex('{{eval:p/10;d}}n'),'{{c}}',ex('{{eval:p/10;d}}'),[('0','Exponentielle prise pour 0',"$"+e+"^{0}=1$, pas $0$.")],[('{{eval:p/10;d}}','Exponentielle oubliée',RE_),(ex('{{eval:p/10;d}}n'),'n gardé',"La raison ne dépend pas de $n$.")],{'c':'100|200|500|800','p':'1..9;±'},
  ["$u_0={{c}}"+e+"^{0}={{c}}$.","$"+ex('{{eval:p/10;d}}n')+"=\\left("+ex('{{eval:p/10;d}}')+"\\right)^{n}$ : la raison est $"+ex('{{eval:p/10;d}}')+"$."],{'c':200,'p':3})],LIBRE)
M(D,'O19b-suite-geometrique-forme-moins-directe',T19%2,"Exposant affine, ou exponentielle au dénominateur.",CR,P93,2,75,[
 SG(ex('{{k}}n{{b;+}}'),ex('{{b}}'),ex('{{k}}'),[('1','Exposant mal calculé',"Pour $n=0$, l'exposant est ${{b}}$, pas $0$."),('{{b}}','Exponentielle oubliée',"$u_0="+ex('{{b}}')+"$ : garde l'exponentielle.")],[(ex('{{eval:k+b}}'),'Terme de rang 1',"C'est $u_1$. Sépare : $"+ex('{{k}}n{{b;+}}')+"="+ex('{{b}}')+"\\times\\left("+ex('{{k}}')+"\\right)^{n}$."),('{{k}}','Exponentielle oubliée',RE_)],{'k':'2..5;±','b':'2..5;±'},
  ["$"+ex('{{k}}n{{b;+}}')+"="+ex('{{b}}')+"\\times\\left("+ex('{{k}}')+"\\right)^{n}$.","$u_0="+ex('{{b}}')+"$ et la raison est $"+ex('{{k}}')+"$."],{'k':2,'b':3},['k+b != 0','abs(k+b) != 1']),
 SG(fr('{{c}}',ex('{{k}}n')),'{{c}}',ex('-{{k}}'),[(fr('{{c}}',ex('{{k}}')),'Terme de rang 1',"C'est $u_1$ : pour $n=0$, $"+e+"^{0}=1$.")],[(ex('{{k}}'),'Dénominateur oublié',"L'exponentielle est au dénominateur : $\\dfrac{1}{"+ex('{{k}}n')+"}="+ex('-{{k}}n')+"$."),('-{{k}}','Exponentielle oubliée',RE_)],{'c':'2..9','k':'2..5'},
  ["$"+fr('{{c}}',ex('{{k}}n'))+"={{c}}"+ex('-{{k}}n')+"={{c}}\\times\\left("+ex('-{{k}}')+"\\right)^{n}$.","$u_0={{c}}$ et la raison est $"+ex('-{{k}}')+"$."],{'c':5,'k':3}),
 SG('{{c}}'+ex('{{b}}-n'),'{{c}}'+ex('{{b}}'),ex('-1'),[('{{c}}','Exposant mal calculé',"Pour $n=0$, l'exposant est ${{b}}$, pas $0$.")],[(e,'Signe oublié',"Le nombre devant $n$ est $-1$ : la raison est $"+ex('-1')+"$."),(ex('{{eval:b-1}}'),'Terme de rang 1',"Sépare : $"+ex('{{b}}-n')+"="+ex('{{b}}')+"\\times\\left("+ex('-1')+"\\right)^{n}$.")],{'c':'2..9','b':'3..6'},
  ["${{c}}"+ex('{{b}}-n')+"={{c}}"+ex('{{b}}')+"\\times\\left("+ex('-1')+"\\right)^{n}$.","$u_0={{c}}"+ex('{{b}}')+"$ et la raison est $"+ex('-1')+"$."],{'c':4,'b':3})],LIBRE)
# O20
H20="Compte-t-on à des dates séparées (suite) ou à chaque instant (fonction) ? Ajoute-t-on toujours le même nombre, ou multiplie-t-on ?"
L4=['suite arithmétique','suite géométrique','fonction affine','fonction exponentielle']
def AS(l,vs,d): return V("Associe chaque situation au modèle qui convient.\n\n```associer\ngeste: étiquettes\n"+'\n'.join('- %s -> %s'%(a,b) for a,b in zip(l,L4))+"\n```",vs,[],["On relève la grandeur à des dates séparées : une suite. On la suit à chaque instant : une fonction.","On ajoute toujours le même nombre : suite arithmétique ou fonction affine. Même pourcentage, ou vitesse proportionnelle à la quantité : suite géométrique ou fonction exponentielle."],H20,d,extra=[('suites échangées',(1,0,2,3)),('suite prise pour une fonction',(0,3,2,1))])
M(D,'O20a-associer-situations-et-modeles',"Associer une situation à son modèle d'évolution","Quatre situations, quatre modèles.",CR,P97,2,90,[
 AS(["Un club compte ses membres chaque $1^{\\text{er}}$ janvier : il en gagne ${{m}}$ par an.","Un loyer est révisé chaque $1^{\\text{er}}$ janvier : il augmente de ${{t}}\\,\\%$.","Une cuve se vide à débit constant : on suit le volume d'eau à chaque instant.","Un médicament s'élimine à chaque instant, à une vitesse proportionnelle à la quantité restante."],{'m':'10..40','t':'2..6'},{'m':20,'t':3}),
 AS(["Chaque lundi, on range ${{m}}$ livres de plus dans une bibliothèque.","Chaque année, une voiture perd ${{t}}\\,\\%$ de sa valeur.","Une bougie brûle régulièrement : on suit sa hauteur à chaque instant.","Des bactéries se multiplient à chaque instant, à une vitesse proportionnelle à leur nombre."],{'m':'5..30','t':'8..20'},{'m':12,'t':15}),
 AS(["Chaque mois, on met ${{m}}$ euros de plus dans une tirelire.","Chaque année, un capital placé augmente de ${{t}}\\,\\%$.","Un train roule à vitesse constante : on suit la distance parcourue à chaque instant.","La masse d'un corps radioactif diminue à chaque instant, à une vitesse proportionnelle à cette masse."],{'m':'10..50','t':'2..5'},{'m':20,'t':3})])
# O21
H21="$C$ est la valeur pour $t=0$. Pour trouver $k$, écris la valeur pour $t=1$ : $C"+e+"^{k}$."
KE="Le facteur est $"+e+"^{k}$ : $k$ est l'exposant, pas l'exponentielle."
M(D,'O21a-trouver-c-et-k',"Écrire une fonction exponentielle : trouver C puis k","Le facteur est donné sous la forme d'une exponentielle.",CR,P97,1,60,[
 V("Une culture contient ${{c}}$ bactéries au départ. Leur nombre est multiplié par $"+ex('{{a}}')+"$ chaque heure.\n\nAu bout de $t$ heures, il y a $N(t)=C"+ex('kt')+"$ bactéries, avec $C=?$ et $k=?$.",{'c':'100|200|500|800','a':'2..5'},[B('{{c}}',('{{c}}'+ex('{{a}}'),'Valeur au bout d\'une heure',"$C$ est la valeur au départ, pour $t=0$.")),B('{{a}}',(ex('{{a}}'),'Facteur au lieu de k',KE),('-{{a}}','Signe',"Le nombre de bactéries augmente : $k$ est positif."))],
  ["$N(0)=C={{c}}$.","$N(t+1)=N(t)\\times "+ex('k')+"$, donc $"+ex('k')+"="+ex('{{a}}')+"$ et $k={{a}}$."],H21,{'c':200,'a':3}),
 V("On injecte ${{c}}$ mg d'un médicament. La quantité présente dans le sang est divisée par $"+ex('{{eval:p/10;d}}')+"$ chaque heure.\n\nAu bout de $t$ heures, il reste $Q(t)=C"+ex('kt')+"$ mg, avec $C=?$ et $k=?$.",{'c':'20|50|80|100','p':'1..9'},[B('{{c}}',('{{c}}'+ex('-{{eval:p/10;d}}'),'Valeur au bout d\'une heure',"$C$ est la valeur au départ, pour $t=0$.")),B('-{{eval:p/10;d}}',('{{eval:p/10;d}}','Signe',"Diviser par $"+ex('{{eval:p/10;d}}')+"$, c'est multiplier par $"+ex('-{{eval:p/10;d}}')+"$ : $k$ est négatif."),(ex('-{{eval:p/10;d}}'),'Facteur au lieu de k',KE))],
  ["$Q(0)=C={{c}}$.","Diviser par $"+ex('{{eval:p/10;d}}')+"$, c'est multiplier par $"+ex('-{{eval:p/10;d}}')+"$, donc $k=-{{eval:p/10;d}}$."],H21,{'c':50,'p':2})],LIBRE)
T21="Écrire la fonction exponentielle d'une situation : cas %d"
def FN(txt,rep,errs,vs,st,d,cond=()): return V(txt,vs,[B(rep,*errs)],st,"Cherche la fonction sous la forme $C"+ex('kt')+"$ : $C$ est la valeur de départ.",d,cond)
def f_(k): return '{{c}}'+ex(k+'t')
p10='{{eval:p/10;d}}'
CO_="Il manque la valeur de départ : pour $t=0$, on doit trouver ${{c}}$."
M(D,'O21b-facteur-par-unite',T21%1,"Facteur donné pour chaque unité de temps.",CR,P97,2,60,[
 FN("Une vidéo a ${{c}}$ vues au départ. Leur nombre est multiplié par $"+ex(p10)+"$ chaque jour.\n\nAu bout de $t$ jours, le nombre de vues est $N(t)=?$.",f_(p10),[(f_('-'+p10),'Signe',"Le nombre de vues augmente : l'exposant est positif."),(ex(p10+'t'),'Départ oublié',CO_),('{{c}}'+ex(p10)+'t','t hors de l\'exposant',"On multiplie chaque jour par $"+ex(p10)+"$ : $t$ va dans l'exposant.")],{'c':'100|200|500|800','p':'1..9'},["$N(0)={{c}}$, et en $t$ jours on multiplie par $\\left("+ex(p10)+"\\right)^{t}="+ex(p10+'t')+"$.","$N(t)="+f_(p10)+"$."],{'c':200,'p':3}),
 FN("Un étang contient ${{c}}$ kg d'algues. On le traite : la masse d'algues est divisée par $"+ex(p10)+"$ chaque semaine.\n\nAu bout de $t$ semaines, la masse, en kg, est $m(t)=?$.",f_('-'+p10),[(f_(p10),'Signe',"La masse diminue : diviser par $"+ex(p10)+"$, c'est multiplier par $"+ex('-'+p10)+"$."),(ex('-'+p10+'t'),'Départ oublié',CO_)],{'c':'40|50|60|80','p':'1..9'},["Diviser par $"+ex(p10)+"$, c'est multiplier par $"+ex('-'+p10)+"$.","$m(0)={{c}}$, donc $m(t)="+f_('-'+p10)+"$."],{'c':50,'p':4})],LIBRE)
kd='{{eval:a/d;d}}'
VD={'a':'1..9','d':'2|4|5|8|10','c':'100|200|500|800'}
DV="C'est l'exposant pour ${{d}}$ %s : pour une seule, divise ${{a}}$ par ${{d}}$."
M(D,'O21c-facteur-sur-plusieurs-unites',T21%2,"Facteur donné pour plusieurs unités de temps.",CR,P97,2,75,[
 FN("Une population compte ${{c}}$ insectes. Leur nombre est multiplié par $"+pe('a')+"$ tous les ${{d}}$ jours.\n\nAu bout de $t$ jours, le nombre d'insectes est $N(t)=?$.",f_(kd),[(f_('{{a}}'),'Durée oubliée',DV%'jours'),(f_('{{eval:a*d}}'),'Multiplié au lieu de divisé',"Pour ${{d}}$ jours, l'exposant est ${{d}}k={{a}}$ : divise ${{a}}$ par ${{d}}$."),(f_('-'+kd),'Signe',"Le nombre d'insectes augmente : l'exposant est positif.")],VD,["$N(t)={{c}}"+ex('kt')+"$, et pour ${{d}}$ jours : $"+ex('{{d}}k')+"="+ex('{{a}}')+"$.","${{d}}k={{a}}$, donc $k="+kd+"$ et $N(t)="+f_(kd)+"$."],{'a':3,'d':4,'c':200},['a != d','a != 1','abs(a/d) != 1','gcd(a,d) == 1']),
 FN("Un échantillon contient ${{c}}$ mg d'un corps radioactif. Sa masse est divisée par $"+pe('a')+"$ tous les ${{d}}$ ans.\n\nAu bout de $t$ années, la masse, en mg, est $m(t)=?$.",f_('-'+kd),[(f_('-{{a}}'),'Durée oubliée',DV%'ans'),(f_(kd),'Signe',"La masse diminue : l'exposant est négatif."),(f_('-{{eval:a*d}}'),'Multiplié au lieu de divisé',"Pour ${{d}}$ ans, l'exposant est ${{d}}k=-{{a}}$ : divise par ${{d}}$.")],VD,["$m(t)={{c}}"+ex('kt')+"$, et pour ${{d}}$ ans : $"+ex('{{d}}k')+"="+ex('-{{a}}')+"$.","${{d}}k=-{{a}}$, donc $k=-"+kd+"$ et $m(t)="+f_('-'+kd)+"$."],{'a':3,'d':5,'c':100},['a != 1','gcd(a,d) == 1'])],LIBRE)
# O22
T22="Calculer une valeur dans une évolution exponentielle : cas %d"
H22="Remplace $t$ par sa valeur, dans la bonne unité, puis utilise la touche $"+e+"^{x}$ de ta calculatrice."
r2='{{eval:r/100;d}}'
SO_="Vérifie le signe de l'exposant."; UN="Tu as calculé la valeur pour $t=1$ : remplace $t$ par ${{t}}$."
EO_="L'exposant ne se multiplie pas avec ${{c}}$ : calcule d'abord l'exponentielle."
M(D,'O22a-valeur-au-bout-d-une-duree',T22%1,"Durée donnée dans la bonne unité.",CR,P97,1,60,[
 V("Au bout de $t$ heures, une culture contient $N(t)={{c}}"+ex(r2+'t')+"$ bactéries.\n\nAu bout de ${{t}}$ heures, elle en contient environ $?$ (arrondi à l'unité).",{'c':'200|300|500|800','r':'10|15|20|25|30','t':'3..9'},[BA(0,'c*exp(r*t/100)',('c*exp(-r*t/100)','Signe',SO_),('c*exp(r/100)','Une seule heure',UN),('c*(1+r*t/100)','Exponentielle oubliée',EO_))],
  ["$N({{t}})={{c}}"+ex(r2+'\\times {{t}}')+"={{c}}"+ex('{{eval:r*t/100;d}}')+"$.","$N({{t}})\\approx "+A('c*exp(r*t/100)',0)+"$."],H22,{'c':300,'r':20,'t':6},['r*t != 100']),
 V("Au bout de $t$ jours, il reste $m(t)={{c}}"+ex('-'+r2+'t')+"$ grammes d'un corps radioactif.\n\nAu bout de ${{t}}$ jours, il en reste environ $?$ grammes (arrondi au dixième).",{'c':'50|80|120|200','r':'3|4|6|8|12','t':'5..15'},[BA(1,'c*exp(-r*t/100)',('c*exp(r*t/100)','Signe',"L'exposant est négatif : la masse diminue."),('c*exp(-r/100)','Un seul jour',UN),('c*(1-r*t/100)','Exponentielle oubliée',EO_))],
  ["$m({{t}})={{c}}"+ex('-'+r2+'\\times {{t}}')+"={{c}}"+ex('-{{eval:r*t/100;d}}')+"$.","$m({{t}})\\approx "+A('c*exp(-r*t/100)',1)+"$."],H22,{'c':80,'r':6,'t':10},['r*t != 100'])])
def CV(txt,num,den,hyp,un,vs,st,d,cond=(),s='-',n=1):
    x='c*exp(%sr/100*(%s)/%d)'%(s if s=='-' else '',num,den)
    return V(txt,vs,[BA(n,x,('c*exp(%sr/100*(%s))'%(s if s=='-' else '',num),'Durée non convertie',"$t$ est en %s : convertis d'abord la durée."%un),*hyp)],st+["On trouve environ $"+A(x,n)+"$."],H22,d,cond)
M(D,'O22b-valeur-avec-duree-a-convertir',T22%2,"Durée à convertir dans l'unité de t.",CR,P97,2,90,[
 CV("Au bout de $t$ heures, il reste $Q(t)={{c}}"+ex('-'+r2+'t')+"$ mg d'un médicament dans le sang.\n\nAu bout de ${{u}}$ minutes, il en reste environ $?$ mg (arrondi au dixième).",'u',60,[('c*exp(-r/100*u/100)','Minutes prises pour des centièmes',"Une heure compte $60$ minutes, pas $100$ : divise par $60$.")],'heures',{'c':'40|60|80|100','r':'15|20|25|30|40','u':'30|45|90|150'},["${{u}}$ minutes, c'est ${{eval:u/60;d}}$ h, car ${{u}}\\div60={{eval:u/60;d}}$.","$Q({{eval:u/60;d}})={{c}}"+ex('-'+r2+'\\times{{eval:u/60;d}}')+"$."],{'c':80,'r':20,'u':90}),
 CV("Au bout de $t$ années, un capital vaut $C(t)={{c}}"+ex(r2+'t')+"$ euros.\n\nAu bout de ${{u}}$ mois, il vaut environ $?$ euros (arrondi à l'unité).",'u',12,[('c*exp(r/100*u/10)','Mois pris pour des dixièmes',"Une année compte $12$ mois, pas $10$ : divise par $12$.")],'années',{'c':'2000|3000|5000|8000','r':'3|4|5|6','u':'6|18|30|42'},["${{u}}$ mois, c'est ${{eval:u/12;d}}$ {{if:u>=24|ans|an}}, car ${{u}}\\div12={{eval:u/12;d}}$.","$C({{eval:u/12;d}})={{c}}"+ex(r2+'\\times{{eval:u/12;d}}')+"$."],{'c':3000,'r':4,'u':18},s='+',n=0),
 CV("Au bout de $t$ jours, une colonie compte $N(t)={{c}}"+ex(r2+'t')+"$ fourmis.\n\nAu bout de ${{u}}$ heures, elle en compte environ $?$ (arrondi à l'unité).",'u',24,[('c*exp(r/100*u/10)','Heures prises pour des dixièmes',"Un jour compte $24$ heures, pas $10$ : divise par $24$.")],'jours',{'c':'300|400|600|900','r':'10|15|20|25','u':'12|36|60|84'},["${{u}}$ heures, c'est ${{eval:u/24;d}}$ {{if:u>=48|jours|jour}}, car ${{u}}\\div24={{eval:u/24;d}}$.","$N({{eval:u/24;d}})={{c}}"+ex(r2+'\\times{{eval:u/24;d}}')+"$."],{'c':400,'r':20,'u':36},s='+',n=0)])
# O23
T23="Trouver le pourcentage d'une évolution exponentielle : cas %d"
H23="Trouve par quel nombre la grandeur est multipliée, puis traduis-le en pourcentage : $1.2$ veut dire $+20\\,\\%$, $0.7$ veut dire $-30\\,\\%$."
KK="L'exposant n'est pas le taux : le facteur est l'exponentielle."
def PC(txt,s,n,errs,vs,st,d,cond=()):
    x='100*(exp(r*%s/100)-1)'%n if s>0 else '100*(1-exp(-r*%s/100))'%n
    f='exp(r*%s/100)'%n if s>0 else 'exp(-r*%s/100)'%n
    fin=("$1+\\dfrac{ "+A(x,1)+" }{100}$ : la grandeur augmente d'environ $"+A(x,1)+"\\,\\%$.") if s>0 else ("$1-\\dfrac{ "+A(x,1)+" }{100}$ : la grandeur diminue d'environ $"+A(x,1)+"\\,\\%$.")
    return V(txt,vs,[BA(1,x,('r*%s'%n,'Exposant pris pour le taux',KK),*errs)],st+["Ce facteur vaut environ $"+A(f,4)+"$, soit "+fin],H23,d,cond)
M(D,'O23a-pourcentage-par-unite',T23%1,"Évolution pour chaque unité de temps.",CR,P93,2,75,[
 PC("Au bout de $t$ années, une ville compte $P(t)={{c}}"+ex(r2+'t')+"$ habitants.\n\nChaque année, sa population augmente d'environ $?\\,\\%$ (arrondi au dixième).",1,'1',[('100*exp(r/100)','Facteur en pourcentage',"C'est le facteur écrit en pourcentage : retire $100\\,\\%$ pour avoir l'augmentation.")],{'c':'5000|8000|12000','r':'8|10|12|15|20|25'},["Chaque année, la population est multipliée par $"+ex(r2)+"$."],{'c':8000,'r':15}),
 PC("Au bout de $t$ heures, il reste $Q(t)={{c}}"+ex('-'+r2+'t')+"$ mg d'un médicament dans le sang.\n\nChaque heure, cette quantité diminue d'environ $?\\,\\%$ (arrondi au dixième).",-1,'1',[('100*exp(-r/100)','Pourcentage restant',"C'est ce qui reste : on demande la baisse.")],{'c':'40|60|80|100','r':'10|15|20|25|30|40'},["Chaque heure, la quantité est multipliée par $"+ex('-'+r2)+"$."],{'c':60,'r':20})])
M(D,'O23b-pourcentage-sur-plusieurs-unites',T23%2,"Évolution sur une durée de plusieurs unités.",CR,P93,2,90,[
 PC("Au bout de $t$ années, un capital vaut $C(t)={{c}}"+ex(r2+'t')+"$ euros.\n\nEn ${{n}}$ ans, il augmente d'environ $?\\,\\%$ (arrondi au dixième).",1,'n',[('100*(exp(r/100)-1)','Une seule année',"C'est l'augmentation d'une seule année : on demande ${{n}}$ ans."),('n*100*(exp(r/100)-1)','Taux ajoutés',"Les pourcentages ne s'ajoutent pas : on multiplie ${{n}}$ fois par le facteur annuel.")],{'c':'2000|3000|5000','r':'4|5|6|8','n':'4..10'},["En ${{n}}$ ans, le capital est multiplié par $"+ex(r2+'\\times {{n}}')+"="+ex('{{eval:r*n/100;d}}')+"$."],{'c':3000,'r':5,'n':6}),
 PC("Au bout de $t$ jours, il reste $m(t)={{c}}"+ex('-'+r2+'t')+"$ grammes d'un corps radioactif.\n\nEn ${{n}}$ jours, sa masse diminue d'environ $?\\,\\%$ (arrondi au dixième).",-1,'n',[('100*(1-exp(-r/100))','Un seul jour',"C'est la baisse d'un seul jour : on demande ${{n}}$ jours."),('100*exp(-r*n/100)','Pourcentage restant',"C'est ce qui reste : on demande la baisse.")],{'c':'50|80|120','r':'5|6|8|12','n':'3..10'},["En ${{n}}$ jours, la masse est multipliée par $"+ex('-'+r2+'\\times {{n}}')+"="+ex('-{{eval:r*n/100;d}}')+"$."],{'c':80,'r':8,'n':5})])
# O24
T24="Trouver une durée à la calculatrice : cas %d"
H24="Fais un tableau de valeurs à la calculatrice, et repère où la valeur passe le seuil."
def seuil(txt,haut,un,vs,d,n):
    s='' if haut else '-'; x='ln(s/c)/(r/100)' if haut else 'ln(c/s)/(r/100)'; N='floor(%s)+1'%x; m='floor(%s)'%x; op='>' if haut else '<'; co_='\\leqslant' if haut else '\\geqslant'
    val=lambda k:A('c*exp(%sr*(%s)/100)'%(s,k),1)
    return V(txt,vs,[B('{{eval:%s}}'%N,('{{eval:%s}}'%m,'Une unité trop tôt',"À cet instant, le seuil n'est pas encore passé : regarde la valeur suivante."),('{{eval:%s+1}}'%N,'Une unité trop tard',"Le seuil est déjà passé une unité plus tôt."))],
     ["Pour $t={{eval:%s}}$, on trouve environ $%s$, et $%s%s {{s}}$."%(m,val(m),val(m),co_),"Pour $t={{eval:%s}}$, on trouve environ $%s$, et $%s%s {{s}}$ : le seuil est passé."%(N,val(N),val(N),op)],H24,d,['abs(%s-round(%s)) > 0.03'%(x,x),x+' > 2'])
M(D,'O24a-premiere-duree-entiere',T24%1,"Première durée entière où le seuil est passé.",CR,P97,2,120,[
 seuil("Au bout de $t$ années, une forêt compte $N(t)={{c}}"+ex(r2+'t')+"$ arbres.\n\nLe premier nombre entier d'années pour lequel elle compte plus de ${{s}}$ arbres est $?$.",1,'années',{'c':'400|500|600','r':'4|6|8|10|12','s':'1000|1200|1500'},{'c':500,'r':8,'s':1200},0),
 seuil("Au bout de $t$ jours, il reste $m(t)={{c}}"+ex('-'+r2+'t')+"$ grammes d'un corps radioactif.\n\nLe premier nombre entier de jours pour lequel il en reste moins de ${{s}}$ grammes est $?$.",0,'jours',{'c':'100|120|150','r':'5|7|9|11|13','s':'20|30|40'},{'c':120,'r':9,'s':30},0)])
TOL={'precision':{'type':'tolerance','mode':'absolute','tolerance':0.11}}
def dix(txt,haut,m,vs,d,fin,cond=()):
    s='' if haut else '-'; x='ln(%s)/(r/100)'%m; b='floor(10*%s)/10'%x; h='(floor(10*%s)+1)/10'%x; val=lambda k:A('exp(%sr*(%s)/100)'%(s,k),4)
    return V(txt,vs,[B('{{eval:%s;a1}}'%x,('{{eval:%s;a1}}'%('(%s-1)/(r/100)'%m if haut else '(1-1/%s)/(r/100)'%m),'Évolution constante',"La grandeur n'évolue pas régulièrement : cherche la durée avec l'exponentielle."),('{{eval:10*%s;a1}}'%x,'Virgule',"Vérifie en remplaçant $t$ par ta réponse : la valeur obtenue est trop %s."%('grande' if haut else 'petite')),**TOL)],
     ["On cherche $t$ tel que $"+ex(s+r2+'t')+"="+fin+"$, avec un tableau de valeurs.","Pour $t={{eval:%s;d}}$, l'exponentielle vaut environ $%s$ ; pour $t={{eval:%s;d}}$, environ $%s$."%(b,val(b),h,val(h)),"La durée est d'environ $"+A(x,1)+"$."],"La valeur de départ ne compte pas : cherche quand l'exponentielle vaut $"+fin+"$. Affine ensuite le pas de ton tableau à $0.1$.",d,cond)
M(D,'O24b-duree-au-dixieme',T24%2,"Durée à 0,1 près, comme une demi-vie.",CR,P97,2,150,[
 dix("Au bout de $t$ heures, il reste $Q(t)={{c}}"+ex('-'+r2+'t')+"$ mg d'un médicament dans le sang.\n\nLa quantité est divisée par $2$ au bout d'environ $?$ heures (valeur approchée à $0.1$ près).",0,'2',{'c':'40|60|80|100','r':'8|12|15|18|22|25'},{'c':60,'r':15},'0.5'),
 dix("Au bout de $t$ jours, une culture contient $N(t)={{c}}"+ex(r2+'t')+"$ bactéries.\n\nLeur nombre est multiplié par ${{m}}$ au bout d'environ $?$ jours (valeur approchée à $0.1$ près).",1,'m',{'c':'200|300|500','r':'12|15|18|22|25|35','m':'2..5'},{'c':300,'r':18,'m':2},'{{m}}')])
# O25
kk='{{eval:1/d;d}}'; Et=ex('-'+kk+'t')
CC={'a':'2..12','d':'2|4|5|10'}
M(D,'O25a-etude-guidee-concentration',"Étudier une concentration pas à pas","Dérivée, puis instant et valeur du maximum.",CR,P97,2,180,[
 V("$t$ heures après la prise d'un médicament, sa concentration dans le sang, en mg/L, est $C(t)={{a}}t"+Et+"$.\n\nSa dérivée est $C'(t)=?$.\n\nLa concentration est maximale pour $t=?$ et vaut alors environ $?$ mg/L (arrondi au dixième).",CC,
  [B('{{a}}(1-'+kk+'t)'+Et,('-{{eval:a/d;d}}'+Et,'Produit des dérivées',"C'est un produit : $(uv)'=u'v+uv'$."),('{{a}}(1+'+kk+'t)'+Et,'Signe',"La dérivée de $"+Et+"$ est $-"+kk+Et+"$."),('{{a}}(1-t)'+Et,'Coefficient oublié',"La dérivée de $"+Et+"$ est $-"+kk+Et+"$ : n'oublie pas $"+kk+"$.")),
   B('{{d}}',(kk,'Inverse',"$1-"+kk+"t=0$ donne $t=\\dfrac{1}{ "+kk+" }={{d}}$."),('0','Départ',"Pour $t=0$, la concentration est nulle : c'est sa plus petite valeur.")),
   BA(1,'a*d*exp(-1)',('a*d','Exponentielle oubliée',"N'oublie pas le facteur $"+ex('-1')+"$."),('a*d*exp(1)','Signe',"Pour $t={{d}}$, l'exposant vaut $-1$, pas $1$."))],
  ["$C'(t)={{a}}"+Et+"+{{a}}t\\times\\left(-"+kk+"\\right)"+Et+"$.","$C'(t)={{a}}\\left(1-"+kk+"t\\right)"+Et+"$.","$C'(t)$ a le signe de $1-"+kk+"t$ : positif avant ${{d}}$, négatif après. Le maximum est atteint pour $t={{d}}$.","$C({{d}})={{a}}\\times {{d}}"+ex('-1')+"\\approx "+A('a*d*exp(-1)',1)+"$."],
  "Dérive le produit et factorise par l'exponentielle, qui est toujours positive : le signe de $C'(t)$ est celui de l'autre facteur.",{'a':6,'d':4})],LIBRE)
T25="Résoudre un problème avec une exponentielle : cas %d"
H25="Dérive la fonction, cherche où la dérivée change de signe, puis calcule l'image."
def mx(txt,vs,d,b=False):
    f='{{a}}t'+ (ex('1-'+kk+'t') if b else Et); v='a*d' if b else 'a*d*exp(-1)'
    return V(txt%f,vs,[B('{{d}}',(kk,'Inverse',"$1-"+kk+"t=0$ donne $t=\\dfrac{1}{ "+kk+" }={{d}}$."),('1','Coefficient oublié',"La dérivée de l'exponentielle contient aussi le facteur $-"+kk+"$.")),
      (B('{{eval:a*d}}',('{{eval:a*d*exp(1);a1}}','Exposant mal calculé',"Pour $t={{d}}$, l'exposant vaut $0$ : l'exponentielle vaut $1$.")) if b else BA(1,v,('a*d','Exponentielle oubliée',"Pour $t={{d}}$, l'exposant vaut $-1$ : garde le facteur $"+ex('-1')+"$.")))],
     ["La dérivée est ${{a}}\\left(1-"+kk+"t\\right)"+(ex('1-'+kk+'t') if b else Et)+"$, du signe de $1-"+kk+"t$ : positive avant ${{d}}$, négative après.","Pour $t={{d}}$, la valeur est ${{a}}\\times {{d}}"+("\\times "+e+"^{0}={{eval:a*d}}$." if b else ex('-1')+"\\approx "+A(v,1)+"$.")],H25,d)
M(D,'O25b-maximum-d-une-concentration',T25%1,"Instant et valeur du maximum.",CR,P97,3,180,[
 mx("$t$ heures après la prise d'un médicament, sa concentration dans le sang, en mg/L, est $C(t)=%s$.\n\nLa concentration est maximale pour $t=?$ et vaut alors environ $?$ mg/L (arrondi au dixième).",CC,{'a':5,'d':4}),
 mx("$t$ jours après le début d'une épidémie, le nombre de malades, en centaines, est $M(t)=%s$.\n\nLe nombre de malades est maximal pour $t=?$ et vaut alors environ $?$ centaines (arrondi au dixième).",{'a':'2..9','d':'4|5|8|10|20'},{'a':3,'d':10}),
 mx("$t$ minutes après le départ d'un feu, la température d'une pièce a augmenté, en degrés, de $f(t)=%s$.\n\nCette augmentation est maximale pour $t=?$ et vaut alors $?$ degrés.",{'a':'10..30','d':'4|5|8|10'},{'a':20,'d':5},True)])
VI="C'est la dérivée qui donne la vitesse : calcule $T'(0)$."
def tp(txt,s,vs,d):
    S_='+' if s>0 else '-'; T0='A%sb'%S_; Tt='A%sb*exp(-r*t/100)'%S_; w='{{eval:-b*r/100;d}}' if s>0 else '{{eval:b*r/100;d}}'; wf='{{eval:b*r/100;d}}' if s>0 else '{{eval:-b*r/100;d}}'
    return V(txt%('{{A}}'+S_+'{{b}}'+ex('-'+r2+'t')),vs,[B('{{eval:%s}}'%T0,('{{A}}','Exponentielle prise pour 0',"$"+e+"^{0}=1$ : il reste ${{b}}$ à "+('ajouter' if s>0 else 'soustraire')+"."),('{{b}}','Terme oublié',"N'oublie pas ${{A}}$, qui ne dépend pas de $t$.")),
      BA(1,Tt,('(%s)*exp(-r*t/100)'%T0,'Parenthèses ajoutées',"L'exponentielle ne multiplie que ${{b}}$, pas ${{A}}$."),('A%sb*exp(-r/100)'%S_,'Une seule minute',UN)),
      B(w,(wf,'Signe',"La dérivée de $"+ex('-'+r2+'t')+"$ est $-"+r2+ex('-'+r2+'t')+"$ : attention au signe."),('{{eval:%s}}'%T0,'Température au lieu de vitesse',VI))],
     ["$T(0)={{A}}"+S_+"{{b}}={{eval:%s}}$, car $"%T0+e+"^{0}=1$.","$T({{t}})={{A}}"+S_+"{{b}}"+ex('-{{eval:r*t/100;d}}')+"\\approx "+A(Tt,1)+"$.","$T'(t)="+('-' if s>0 else '')+"{{b}}\\times "+r2+ex('-'+r2+'t')+"$, donc $T'(0)="+w+"$."],
     "Remplace $t$ par sa valeur pour une température. Pour la vitesse, dérive $T$.",d)
QT="\n\nPour $t=0$, la température est $?$ °C. Pour $t={{t}}$, elle est d'environ $?$ °C (arrondi au dixième). À l'instant $0$, la vitesse d'évolution $T'(0)$ est $?$ °C par minute."
M(D,'O25c-refroidissement',T25%2,"Température de départ, température à un instant, vitesse au départ.",CR,P97,3,180,[
 tp("Un plat sort du four. Au bout de $t$ minutes, sa température, en °C, est $T(t)=%s$."+QT,1,{'A':'18..22','b':'50|60|80|100|120','r':'2|4|5|6|8','t':'5..15'},{'A':20,'b':80,'r':5,'t':10}),
 tp("Une boisson sort du réfrigérateur. Au bout de $t$ minutes, sa température, en °C, est $T(t)=%s$."+QT,-1,{'A':'20..26','b':'14|15|16|18','r':'2|4|5|6|8','t':'5..15'},{'A':24,'b':18,'r':4,'t':10})])
