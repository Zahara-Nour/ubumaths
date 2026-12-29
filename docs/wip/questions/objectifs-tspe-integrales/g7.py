# Groupe 7 « Valeur moyenne et problèmes » : O28 à O32. Relancer : python3 g7.py
from lib import *
D='tspe-objectifs-integrales-moyenne'
A_,B_='{{a}}','{{b}}'
ND="C'est l'intégrale : il reste à diviser par la largeur de l'intervalle."
DB="On divise par la largeur de l'intervalle, $b-a$, pas par $b$."
ME="La valeur moyenne n'est pas la moyenne des valeurs aux deux bornes : toutes les valeurs prises entre elles comptent."
# O28
T28="Calculer la valeur moyenne d'une fonction : cas 1"
def moy(f,a,b,ans,er,vs,st,dr,cond=()): return V("Soit $f$ la fonction définie par $f(x)="+f+"$.\n\nLa valeur moyenne de $f$ sur $\\left["+a+"\\,;"+b+"\\right]$ est $?$"+VX+".",vs,[B(ans,*er)],st,"Calcule d'abord l'intégrale de $f$ entre les deux bornes. Par quoi faut-il ensuite la diviser ?",dr,cond)
M(D,'O28a-borne-non-nulle',T28,"Borne du bas non nulle.",NVM,'TSPE-483',2,105,[
 moy('{{eval:3*k}}x^2{{c;+}}',A_,B_,ev('k*(a^2+a*b+b^2)+c'),[(ev('(b-a)*(k*(a^2+a*b+b^2)+c)'),'Intégrale',ND),(ev('(b-a)*(k*(a^2+a*b+b^2)+c)/b'),'Divisé par b',DB),(ev('3*k*(a^2+b^2)/2+c'),'Moyenne des bornes',ME)],{'k':'1|2','c':'1..9;±','a':'-2..3','b':'1..5'},
  ["$"+it(A_,B_)+"=\\left["+co('k')+"x^3"+si('c','+','-')+"{{if:abs(c)==1||{{eval:abs(c)}}}}x\\right]_{ {{a}} }^{ {{b}} }={{eval:(b-a)*(k*(a^2+a*b+b^2)+c)}}$.","On divise par ${{b}}-{{a;()}}={{eval:b-a}}$ : la valeur moyenne est ${{eval:k*(a^2+a*b+b^2)+c}}$."],{'k':1,'c':2,'a':1,'b':3},['a != 0','b-a >= 2','k*(a^2+a*b+b^2)+c != 0']),
 moy(fr('{{k}}','x'),'1','{{n}}',fr('{{k}}\\ln({{n}})','{{eval:n-1}}'),[('{{k}}\\ln({{n}})','Intégrale',ND),(fr('{{k}}\\ln({{n}})','{{n}}'),'Divisé par b',DB),(ev('(k+k/n)/2'),'Moyenne des bornes',ME)],{'k':'2..9','n':'3..7'},
  ["$"+it('1','{{n}}')+"=\\left[{{k}}\\ln x\\right]_{ 1 }^{ {{n}} }={{k}}\\ln({{n}})$.","On divise par ${{n}}-1={{eval:n-1}}$ : la valeur moyenne est $"+fr('{{k}}\\ln({{n}})','{{eval:n-1}}')+"$."],{'k':2,'n':4},['gcd(k,n-1) == 1']),
 moy(ex('x'),'1','{{n}}',fr(ex('{{n}}')+'-'+e,'{{eval:n-1}}'),[(ex('{{n}}')+'-'+e,'Intégrale',ND),(fr(ex('{{n}}')+'-'+e,'{{n}}'),'Divisé par b',DB),(fr(ex('{{n}}')+'+'+e,'2'),'Moyenne des bornes',ME)],{'n':'3..7'},
  ["$"+it('1','{{n}}')+"=\\left["+ex('x')+"\\right]_{ 1 }^{ {{n}} }="+ex('{{n}}')+"-"+e+"$.","On divise par ${{n}}-1={{eval:n-1}}$ : la valeur moyenne est $"+fr(ex('{{n}}')+'-'+e,'{{eval:n-1}}')+"$."],{'n':4})])
# O29
T29="Estimer graphiquement une valeur moyenne : cas 1"
k3=lambda a,b,c:'{{if:k==0|%s|{{if:k==1|%s|%s}}}}'%(a,b,c)
Xs=si('s','x','(4-x)')
OPT=[k3(4,'1{,}5','2{,}5'),k3(16,6,10),k3(3,3,'3{,}5'),k3(6,'4{,}5',6)]
M(D,'O29a-courbe',T29,"Courbe et quadrillage, quatre valeurs proposées.",NVM,'TSPE-486',2,75,[
 V("Voici la courbe d'une fonction $f$ continue et positive sur $\\left[0\\,;4\\right]$ ; le domaine sous la courbe est colorié.\n\n"+cou('-0.5 ; 4.5','-0.5 ; 6.5',['f(x) = '+k3('3*sqrt('+Xs+')','6*exp(-'+Xs+')','1+5*exp(-2*(x-2)^2)')+' sur [0 ; 4]   bleu   nom=C_f'],k3("Courbe {{if:s>0|croissante|décroissante}} entre les hauteurs 0 et 6, domaine colorié","Courbe {{if:s>0|décroissante|croissante}} entre les hauteurs 0 et 6, très aplatie sur la moitié de l'intervalle, domaine colorié","Courbe en forme de cloche étroite, de hauteur 1 aux bords et 6 au milieu, domaine colorié")+", quadrillage d'un carreau par unité.",['f ; 0 ; 4'])+"\n\nLaquelle de ces valeurs est la meilleure estimation de la valeur moyenne de $f$ sur $\\left[0\\,;4\\right]$ ?\n\n"+choix(['$'+o+'$' for o in OPT]),{'k':'0..2','s':'1|-1'},
  [B('0',('1','Intégrale',"C'est l'aire du domaine, donc l'intégrale : il reste à diviser par la largeur de l'intervalle."),('2','Milieu du minimum et du maximum',"C'est à peu près le milieu entre la plus petite et la plus grande valeur. La courbe ne reste pas aussi longtemps en bas qu'en haut."),('3','Trop grand',"Un rectangle de cette hauteur aurait une aire bien plus grande que celle du domaine colorié."))],
  ["On compte environ $"+OPT[1]+"$ carreaux sous la courbe : l'intégrale vaut environ $"+OPT[1]+"$.","On divise par la largeur, $4$ : la valeur moyenne est proche de $"+OPT[0]+"$."],"Imagine le rectangle de même largeur et de même aire que le domaine colorié : quelle est sa hauteur ?",{'k':0,'s':1})])
# O30
T30="Encadrer une valeur moyenne : cas %d"
SW="C'est l'autre côté : la plus petite valeur se met à gauche, la plus grande à droite."
LA="Tu as encadré l'intégrale. La valeur moyenne, elle, est comprise entre les valeurs extrêmes de $f$."
def enm(txt,m,Mx,em,eM,vs,st,h,dr,cond=()): return V(txt+("" if txt.endswith("\n\n") else " ")+"On note $\\mu$ la valeur moyenne de $f$ sur cet intervalle.\n\nEn encadrant $f$ par ses valeurs extrêmes, on obtient :\n\n$?\\leqslant\\mu\\leqslant ?$",vs,[B(m,*em),B(Mx,*eM)],st,h,dr,cond)
MO="La fonction $f$ définie par $f(x)=%s$ est monotone sur $\\left[%s\\,;%s\\right]$."
H30="La valeur moyenne est comprise entre la plus petite et la plus grande valeur de $f$ sur l'intervalle. Où sont-elles atteintes ?"
FM=lambda s,m,M_:["$f$ est "+s+" : ses valeurs extrêmes sont atteintes aux bornes de l'intervalle.","Donc $"+m+"\\leqslant\\mu\\leqslant "+M_+"$."]
def mon(f,a,b,sens,m,M_,Lm,LM,vs,dr,cond=()): return enm(MO%(f,a,b),m,M_,[(M_,'Côtés échangés',SW),(Lm,'Intégrale encadrée',LA)],[(m,'Côtés échangés',SW),(LM,'Intégrale encadrée',LA)],vs,FM(sens,m,M_),H30,dr,cond)
M(D,'O30a-monotone',T30%1,"Fonction monotone donnée par son expression.",NVM,'TSPE-609',2,75,[
 mon(fr('{{k}}','x^2+{{c}}'),A_,B_,'décroissante',ev('k/(b^2+c)'),ev('k/(a^2+c)'),ev('k*(b-a)/(b^2+c)'),ev('k*(b-a)/(a^2+c)'),{'k':'1..9','c':'1..5','a':'0..2','b':'2..5'},{'k':6,'c':2,'a':0,'b':2},['b-a >= 2']),
 mon('\\sqrt{x{{c;+}}}','{{eval:p^2-c}}','{{eval:q^2-c}}','croissante','{{p}}','{{q}}',ev('p*(q^2-p^2)'),ev('q*(q^2-p^2)'),{'p':'1..4','q':'2..6','c':'1..9;±'},{'p':1,'q':3,'c':2},['p < q']),
 mon('{{k}}'+ex('-x'),A_,B_,'décroissante','{{k}}'+ex('-{{b}}'),'{{k}}'+ex('-{{a}}'),ev('k*(b-a)')+ex('-{{b}}'),ev('k*(b-a)')+ex('-{{a}}'),{'k':'2..9','a':'1..3','b':'3..6'},{'k':2,'a':1,'b':3},['b-a >= 2'])])
BN="Tu as pris une valeur à une borne. $f$ n'est pas monotone : cherche ses valeurs extrêmes sur tout l'intervalle."
def nmo(txt,vs,dr,cond=()):
    # c : f a un maximum (s=1) ou un minimum (s=-1) en c ; valeurs va, vc, vb
    return enm(txt,'{{eval:min(vc,min(va,vb))}}','{{eval:max(vc,max(va,vb))}}',[(si('s','{{eval:max(va,vb)}}','{{eval:min(va,vb)}}'),'Valeur à une borne',BN)],[(si('s','{{eval:max(va,vb)}}','{{eval:min(va,vb)}}'),'Valeur à une borne',BN)],vs,
     ["Sur cet intervalle, la plus petite valeur de $f$ est ${{eval:min(vc,min(va,vb))}}$ et la plus grande est ${{eval:max(vc,max(va,vb))}}$.","Donc ${{eval:min(vc,min(va,vb))}}\\leqslant\\mu\\leqslant{{eval:max(vc,max(va,vb))}}$."],H30,dr,list(cond)+['va != vb'])
M(D,'O30b-non-monotone',T30%2,"Fonction qui n'est pas monotone, donnée par sa courbe ou ses variations.",NVM,'TSPE-609',2,75,[
 nmo("Voici la courbe d'une fonction $f$ continue sur $\\left[{{eval:h-d}}\\,;{{eval:h+3-d}}\\right]$. Les valeurs à lire sont entières.\n\n"+cou('{{eval:h-d-1}} ; {{eval:h+4-d}}','{{eval:min(vc,min(va,vb))-1}} ; {{eval:max(vc,max(va,vb))+1}}',['f(x) = {{vc}}-({{s}})*(x-({{h}}))^2 sur [{{eval:h-d}} ; {{eval:h+3-d}}]   bleu   nom=C_f'],"Parabole de sommet ({{h}} ; {{vc}}), tournée vers le {{if:s>0|bas|haut}}, tracée du point ({{eval:h-d}} ; {{va}}) au point ({{eval:h+3-d}} ; {{vb}}).")+"\n\n",{'s':'1|-1','h':'-2..2','d':'1|2','vc':'-3..5','va':'eval:vc-s*d^2','vb':'eval:vc-s*(3-d)^2'},{'s':1,'h':0,'d':1,'vc':3}),
 nmo("La fonction $f$, continue sur $\\left[{{a}}\\,;{{b}}\\right]$, est "+si('s','croissante','décroissante')+" sur $\\left[{{a}}\\,;{{c}}\\right]$, puis "+si('s','décroissante','croissante')+" sur $\\left[{{c}}\\,;{{b}}\\right]$. De plus, $f({{a}})={{va}}$, $f({{c}})={{vc}}$ et $f({{b}})={{vb}}$.",{'s':'1|-1','a':'-4..-1','c':'0..3','b':'4..8','vc':'-5..9','m':'1..6','n':'1..6','va':'eval:vc-s*m','vb':'eval:vc-s*n'},{'s':1,'a':-2,'c':1,'b':4,'vc':6,'m':4,'n':1})])
# O31
T31="Calculer une grandeur avec une intégrale : cas %d"
H31="Quelle grandeur obtient-on en ajoutant, instant après instant, de petites quantités « vitesse × durée » ?"
def pb(txt,ans,er,vs,st,h,dr,cond=()): return V(txt,vs,[B(ans,*er)],st,h,dr,cond)
VT="Tu as calculé la variation de la vitesse, ou du débit. Il faut une intégrale entre les deux instants."
CT="Tu as fait comme si la valeur restait constante pendant toute la durée. Elle varie : il faut une intégrale."
IT=lambda a,b,f,F_,r:"$"+it(a,b,f,'t')+"=\\left["+F_+"\\right]_{ "+a+" }^{ "+b+" }="+r+"$"
P_,Q_='{{p}}','{{q}}'
M(D,'O31a-quantite-accumulee',T31%1,"Quantité accumulée entre deux instants.",NIA,'TSPE-492',2,120,[
 pb("Une voiture accélère. À l'instant $t$, en secondes, sa vitesse est $v(t)={{eval:2*k}}t+{{c}}$, en mètres par seconde.\n\nDistance parcourue entre les instants $t={{p}}$ et $t={{q}}$ : $?$ m",ev('k*(q^2-p^2)+c*(q-p)'),[(ev('2*k*(q-p)'),'Variation de la vitesse',VT),(ev('(2*k*q+c)*(q-p)'),'Vitesse constante',CT),(ev('k*q^2+c*q'),'Depuis t = 0',"C'est la distance parcourue depuis $t=0$ : retranche celle d'avant $t={{p}}$.")],{'k':'1|2','c':'3..8','p':'1..4','q':'3..6'},["La distance est l'intégrale de la vitesse entre les deux instants.",IT(P_,Q_,pa('{{eval:2*k}}t+{{c}}'),co('k')+'t^2+{{c}}t',ev('k*(q^2-p^2)+c*(q-p)'))+" : ${{eval:k*(q^2-p^2)+c*(q-p)}}$ m."],H31,{'k':1,'c':5,'p':2,'q':6},['q-p >= 2']),
 pb("On ferme peu à peu un robinet. À l'instant $t$, en minutes, son débit est $d(t)={{c}}-{{eval:2*k}}t$, en litres par minute.\n\nVolume d'eau écoulé entre les instants $t={{p}}$ et $t={{q}}$ : $?$ L",ev('c*(q-p)-k*(q^2-p^2)'),[(ev('-2*k*(q-p)'),'Variation du débit',VT),(ev('(c-2*k*p)*(q-p)'),'Débit constant',CT),(ev('c*q-k*q^2'),'Depuis t = 0',"C'est le volume écoulé depuis $t=0$ : retranche celui d'avant $t={{p}}$.")],{'k':'1|2','c':'24..40','p':'1..2','q':'3..6'},["Le volume est l'intégrale du débit entre les deux instants.",IT(P_,Q_,pa('{{c}}-{{eval:2*k}}t'),'{{c}}t-'+co('k')+'t^2',ev('c*(q-p)-k*(q^2-p^2)'))+" : ${{eval:c*(q-p)-k*(q^2-p^2)}}$ L."],H31,{'k':1,'c':30,'p':1,'q':4}),
 pb("Un cycliste freine. À l'instant $t$, en secondes, sa vitesse est $v(t)={{k}}({{T}}-t)^2$, en décimètres par seconde, jusqu'à l'arrêt à l'instant $t={{T}}$.\n\nDistance parcourue entre $t=0$ et l'arrêt : $?$ dm",ev('k*T^3/3'),[(ev('k*T^3'),'Vitesse constante',CT),(ev('k*T^2'),'Variation de la vitesse',VT)],{'k':'3|6','T':'2..5'},["La distance est l'intégrale de la vitesse entre $0$ et ${{T}}$.",IT('0','{{T}}','{{k}}({{T}}-t)^2','-'+coef('k/3')+'({{T}}-t)^3',ev('k*T^3/3'))+" : ${{eval:k*T^3/3}}$ dm."],H31,{'k':3,'T':4},['T != 3'])])
H31b="L'intégrale de la vitesse de variation donne la **variation** de la quantité. Que faut-il en faire pour trouver la quantité finale ?"
QI="C'est seulement la variation : ajoute la quantité présente au départ."
VI="Tu as pris la vitesse de variation à la fin. Pour trouver la variation, il faut l'intégrer sur toute la durée."
def fin(txt,q,u,n0,F_,I_,vb,vs,dr,prim_,cond=()): return pb(txt,ev(n0+'+'+I_),[(ev(I_),'Quantité initiale oubliée',QI),(ev(n0+'+'+vb),'Vitesse au lieu de la variation',VI),(ev(n0+'-('+I_+')'),'Signe',"Vérifie le signe de la variation : la quantité augmente-t-elle ou diminue-t-elle ?")],vs,["La variation est l'intégrale de la vitesse de variation : "+prim_+".","On ajoute la quantité de départ : ${{"+n0+"}}{{eval:"+I_+";+}}={{eval:"+n0+"+"+I_+"}}$ "+u+"."],H31b,dr,cond)
M(D,'O31b-quantite-finale',T31%2,"Quantité finale à partir d'une quantité initiale.",NIA,'TSPE-492',2,120,[
 fin("Une cuve contient ${{N}}$ litres d'eau à l'instant $t=0$. On la remplit : à l'instant $t$, en minutes, la vitesse de variation du volume est ${{eval:2*k}}t+{{c}}$, en litres par minute.\n\nVolume d'eau à l'instant $t={{T}}$ : $?$ L",'','L','N','','k*T^2+c*T','2*k*T+c',{'N':'20..90','k':'1..3','c':'3..9','T':'2..8'},{'N':50,'k':1,'c':4,'T':5},IT('0','{{T}}',pa('{{eval:2*k}}t+{{c}}'),co('k')+'t^2+{{c}}t',ev('k*T^2+c*T')),['T != 2']),
 fin("Un réservoir contient ${{N}}$ litres à l'instant $t=0$. Il se vide : à l'instant $t$, en minutes, la vitesse de variation du volume est ${{eval:2*k}}t-{{c}}$, en litres par minute.\n\nVolume restant à l'instant $t={{T}}$ : $?$ L",'','L','N','','(k*T^2-c*T)','2*k*T-c',{'N':'150..300','k':'1|2','c':'20..30','T':'2..5'},{'N':200,'k':1,'c':20,'T':4},IT('0','{{T}}',pa('{{eval:2*k}}t-{{c}}'),co('k')+'t^2-{{c}}t',ev('k*T^2-c*T'))),
 fin("Une culture contient ${{N}}$ bactéries à l'instant $t=0$. À l'instant $t$, en heures, la vitesse de variation de leur nombre est ${{eval:3*k}}\\sqrt t$, en bactéries par heure.\n\nNombre de bactéries à l'instant $t={{eval:r^2}}$ : $?$",'','bactéries','N','','2*k*r^3','3*k*r',{'N':'100..900','k':'10..50','r':'2|3'},{'N':300,'k':20,'r':2},IT('0','{{eval:r^2}}','{{eval:3*k}}\\sqrt t','{{eval:2*k}}t\\sqrt t',ev('2*k*r^3')))])
# O32
T32="Calculer une grandeur moyenne : cas 1"
H32="Une moyenne sur une durée se calcule avec une intégrale. Par quelle durée faut-il diviser ?"
def gm(txt,I_,ans,er,vs,st,dr,cond=()): return pb(txt,ev(ans),[(ev(I_),'Intégrale',"C'est l'intégrale : il reste à diviser par la durée."),(ev('('+I_+')/q'),'Divisé par la fin',"La durée est l'écart entre les deux instants, pas le dernier instant."),*er],vs,st,H32,dr,cond)
MB=lambda x:(ev(x),'Moyenne des bornes',"Ce n'est pas la moyenne des valeurs au début et à la fin : toutes les valeurs prises entre-temps comptent.")
DV="On divise par la durée, ${{q}}-{{p}}={{eval:q-p}}$ : "
KQ={'m':'2..9','p':'1..3','q':'3..6','k':'eval:m*p*q'}
M(D,'O32a-entre-deux-instants',T32,"Moyenne entre deux instants, le premier non nul.",NVM,'TSPE-493',2,120,[
 gm("On injecte un médicament. À l'instant $t$, en heures, sa concentration dans le sang est $C(t)=\\dfrac{ {{k}} }{t^2}$, en milligrammes par litre.\n\nConcentration moyenne entre $t={{p}}$ et $t={{q}}$ : $?$ mg/L",'m*(q-p)','m',[MB('(k/p^2+k/q^2)/2')],KQ,[IT(P_,Q_,'\\dfrac{ {{k}} }{t^2}','-\\dfrac{ {{k}} }{t}',ev('m*(q-p)'))+".",DV+"${{m}}$ mg/L."],{'m':2,'p':1,'q':3},['q-p >= 2']),
 gm("Un train démarre. À l'instant $t$, en secondes, sa vitesse est $v(t)={{eval:3*k}}t^2+{{eval:2*c}}t$, en centimètres par seconde.\n\nVitesse moyenne entre $t={{p}}$ et $t={{q}}$ : $?$ cm/s",'(q-p)*(k*(p^2+p*q+q^2)+c*(p+q))','k*(p^2+p*q+q^2)+c*(p+q)',[MB('(3*k*(p^2+q^2)+2*c*(p+q))/2')],{'k':'1|2','c':'2..9','p':'1..3','q':'3..6'},[IT(P_,Q_,pa('{{eval:3*k}}t^2+{{eval:2*c}}t'),co('k')+'t^3+{{c}}t^2',ev('(q-p)*(k*(p^2+p*q+q^2)+c*(p+q))'))+".",DV+"${{eval:k*(p^2+p*q+q^2)+c*(p+q)}}$ cm/s."],{'k':1,'c':3,'p':1,'q':3},['q-p >= 2']),
 gm("On sort un plat du four. À l'instant $t$, en heures, sa température est $\\theta(t)=20+\\dfrac{ {{k}} }{t^2}$, en degrés Celsius, pour $t\\geqslant1$.\n\nTempérature moyenne entre $t={{p}}$ et $t={{q}}$ : $?$ °C",'(q-p)*(20+m)','20+m',[MB('20+(k/p^2+k/q^2)/2')],KQ,[IT(P_,Q_,pa('20+\\dfrac{ {{k}} }{t^2}'),'20t-\\dfrac{ {{k}} }{t}',ev('(q-p)*(20+m)'))+".",DV+"${{eval:20+m}}$ °C."],{'m':6,'p':1,'q':4},['q-p >= 2'])])
