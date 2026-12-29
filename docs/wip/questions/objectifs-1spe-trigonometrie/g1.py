from lib import *
D='1spe-objectifs-trigonometrie-cercle'
# O1 — degrés et radians
RAP='$180^\\circ$ correspondent à $\\pi$ radians'
def o1a(vals,dr): return V("En radians, un angle de ${{d}}^\\circ$ mesure $?$ rad (valeur exacte).",{'d':vals},
  [B(pi('d',180),(E('d/180'),'π oublié',"N'oublie pas $\\pi$ : $180^\\circ$ correspondent à $\\pi$ radians."),(E('180*\\pi/d'),"Rapport à l'envers","Le rapport est à l'envers : on multiplie les degrés par $\\dfrac{\\pi}{180}$."),(pi('d',360),'π lu 360°',"$\\pi$ radians correspondent à $180^\\circ$, pas à $360^\\circ$."))],
  [RAP+' : on multiplie par $\\dfrac{\\pi}{180}$.',"${{d}}\\times\\dfrac{\\pi}{180}="+coul(pi('d',180))+"$."],"Quelle fraction de $180^\\circ$ représente cet angle ? Prends la même fraction de $\\pi$.",{'d':dr})
M(D,'O1a-degres-vers-radians',"Convertir entre degrés et radians : cas 1","Des degrés vers les radians.",'C',409,1,45,[
 o1a('30|45|60|90|120|135|150|210|225|240|270|300|315|330',150),o1a('10|20|36|40|72|75|100|105|108|140|144|160|200|250|320',72)])
def o1b(q,n,cond,dr): return V("En degrés, un angle de $"+pi('n','q')+"$ rad mesure $?\\,^\\circ$.",{'q':q,'n':n},
  [B(E('180*n/q'),(E('180/q'),'Numérateur oublié',"Tu as divisé $180$ par le dénominateur : multiplie aussi par le numérateur."),(E('360*n/q'),'π lu 360°',"$\\pi$ radians correspondent à $180^\\circ$, pas à $360^\\circ$."),(E('n*\\pi^2/(180*q)','a5') if 0 else E('90*n/q'),'π lu 90°',"$\\pi$ radians correspondent à $180^\\circ$ : c'est un demi-tour, pas un quart de tour."))],
  [RAP.replace('$180^\\circ$ correspondent à $\\pi$ radians','$\\pi$ radians correspondent à $180^\\circ$')+' : on remplace $\\pi$ par $180^\\circ$.',"$"+pi('n','q')+"$ rad correspondent à $\\dfrac{ {{n}}\\times180 }{ {{q}} }="+coul(E('180*n/q'))+"$ degrés."],"$\\pi$ rad, c'est un demi-tour : remplace $\\pi$ par $180^\\circ$, puis calcule.",dr,[*cond,'gcd(n,q)=1'])
M(D,'O1b-radians-vers-degres',"Convertir entre degrés et radians : cas 2","Des radians vers les degrés.",'C',409,1,45,[
 o1b('2|3|4|6','1..11',['n<2*q'],{'q':6,'n':5}),o1b('5|9|10|12|15|18|20','2..19',['n<2*q'],{'q':9,'n':4})])

# O2 — longueur d'un arc
def secteur(deg,l1,l2,desc="Cercle de centre O ; l'arc AB est tracé en couleur, l'angle AOB et le rayon sont indiqués."):
    a='(%s)'%deg
    return "```figure\nfenetre: -3.9 ; 3.9 ; -3.6 ; 3.6\ntaille: moyenne\ndescription: "+desc+"\n---\nO = point(0, 0, etiquette=\"bas-gauche\")\nA = point(3, 0, etiquette=\"droite\")\nB = point(3*cos("+a+"), 3*sin("+a+"), visible=faux)\ncercle(O, rayon=3, couleur=\"gris\")\nsegment(O, A)\nsegment(O, B)\narc(O, rayon=3, debut=0, fin="+deg+", couleur=\"rouge\", epaisseur=4)\ntexte(3.5*cos("+a+"), 3.4*sin("+a+"), \"B\")\nangle(A, O, B)\ntexte(1.15*cos("+a+"/2), 1.05*sin("+a+"/2), \""+l1+"\")\ntexte(1.6, -0.4, \""+l2+"\")\n```"
AR="Sur un cercle de rayon $R$, un angle de $\\theta$ radians intercepte un arc de longueur $R\\times\\theta$."
CP=lambda q,n:sel(n,{k:sel(q,{2:'π/2',3:'π/3',4:'π/4',6:'π/6'}) if k==1 else ('%dπ/'%k)+'{{%s}}'%q for k in (1,2,3,5)})
DB=('Diamètre au lieu du rayon',"On multiplie l'angle par le rayon, pas par le diamètre : la longueur de l'arc est $R\\times\\theta$.")
DI=('Division',"Tu as divisé par le rayon : plus le cercle est grand, plus l'arc est long. On multiplie.")
M(D,'O2a-longueur-d-un-arc-angle-en-radians',"Calculer la longueur d'un arc de cercle : cas 1","Angle en radians, rayon quelconque.",'C',408,2,60,[
 V(secteur('180*{{n}}/{{q}}',CP('q','n'),'{{R}} cm')+"\n\nL'angle $\\widehat{AOB}$ mesure $"+pi('n','q')+"$ rad et le rayon du cercle est ${{R}}$ cm. L'arc rouge a pour longueur $?~\\unit{cm}$ (valeur exacte).",{'R':'2..12','q':'2|3|4|6','n':'1|2|3|5'},
  [B(pi('R*n','q'),(pi('2*R*n','q'),*DB),(E('n*\\pi/(q*R)'),*DI),(E('R*n/q'),'π oublié',"N'oublie pas $\\pi$ dans la mesure de l'angle."))],
  [AR,"Ici : ${{R}}\\times"+pi('n','q')+"="+coul(pi('R*n','q'))+"$ cm."],"Pour un tour complet ($2\\pi$ rad), la longueur est $2\\pi R$. Et pour $\\theta$ radians ?",{'R':4,'q':6,'n':5},['n<q','gcd(n,q)=1']),
 V("Sur un cercle de rayon ${{R}}$ cm, un angle au centre de $"+E('t/10','d')+"$ rad intercepte un arc de longueur $?~\\unit{cm}$ (valeur exacte).",{'R':'2..15','t':'4|6|8|12|14|15|16|18|22|24|25|28'},
  [B(E('R*t/10','d'),(E('2*R*t/10','d'),*DB),(E('t/(10*R)'),*DI),(pi('R*t',10),'π en trop',"L'angle est déjà en radians : il n'y a pas de $\\pi$ à ajouter."))],
  [AR,"Ici : ${{R}}\\times"+E('t/10','d')+"="+coul(E('R*t/10','d'))+"$ cm."],"Un angle de $1$ rad intercepte un arc aussi long que le rayon.",{'R':5,'t':12})])
CV=lambda x:"On convertit d'abord l'angle en radians : ${{d}}^\\circ="+pi('d',180)+"$ rad."
DG=('Angle laissé en degrés',"La formule $R\\times\\theta$ demande un angle en radians : convertis d'abord les degrés.")
PO=('π oublié',"N'oublie pas $\\pi$ : $180^\\circ$ correspondent à $\\pi$ radians.")
M(D,'O2b-longueur-d-un-arc-angle-en-degres',"Calculer la longueur d'un arc de cercle : cas 2","Angle en degrés, à convertir d'abord.",'C',408,2,75,[
 V(secteur('{{d}}','{{d}}°','{{R}} cm')+"\n\nL'angle $\\widehat{AOB}$ mesure ${{d}}^\\circ$ et le rayon du cercle est ${{R}}$ cm. L'arc rouge a pour longueur $?~\\unit{cm}$ (valeur exacte).",{'R':'2..12','d':'30|36|45|60|72|90|108|120|135|144|150'},
  [B(pi('R*d',180),(E('R*d'),*DG),(E('R*d/180'),*PO),(pi('R*d',90),*DB))],[CV(0),"${{R}}\\times"+pi('d',180)+"="+coul(pi('R*d',180))+"$ cm."],"Convertis d'abord l'angle en radians.",{'R':5,'d':72}),
 V("Sur un cercle de rayon ${{R}}$ cm, un angle au centre de ${{d}}^\\circ$ intercepte un arc de longueur $?~\\unit{cm}$ (arrondie au dixième).",{'R':'5..20','d':'25|35|40|50|55|70|80|100|110|130|160|200|220'},
  [B(E('R*d*\\pi/180','a1'),(E('R*d'),*DG),(E('R*d/180','a1'),*PO),(E('2*R*d*\\pi/180','a1'),*DB),**DEC(1))],[CV(0),"${{R}}\\times"+pi('d',180)+"\\approx"+coul(E('R*d*\\pi/180','a1'))+"$ cm."],"Convertis d'abord l'angle en radians.",{'R':8,'d':50})])
def o2c(vs,ans,suppl,dr,cond,er3):
    return V("Les points $A$ et $B$ du cercle trigonométrique sont associés aux réels $"+pi('a',12)+"$ et $"+pi('b',12)+"$.\n\n"+trig('preset: custom','points: A = {{a}}*pi/12, B = {{b}}*pi/12')+"\n\nL'arc parcouru de $A$ à $B$ dans le sens direct a pour longueur $?$ (valeur exacte).",vs,
      [B(pi('('+ans+')',12),(pi('(24-('+ans+'))',12),'Autre sens',"C'est la longueur de l'arc parcouru dans l'autre sens. Le sens direct est le sens inverse des aiguilles d'une montre."),er3)],suppl,"Le cercle a pour rayon $1$ : la longueur d'un arc est la mesure de son angle en radians. Suis l'arc du doigt, de $A$ à $B$, dans le sens inverse des aiguilles d'une montre.",dr,cond)
SO=lambda x:(pi('(a+b)',12),'Somme des réels',"On ne somme pas les deux réels : cherche de combien on tourne pour aller de $A$ à $B$.")
FIN=lambda x:"La longueur de l'arc est $"+x+"$."
V24='2|3|4|6|8|9|10'
M(D,'O2c-arc-entre-deux-points-du-cercle',"Calculer la longueur d'un arc de cercle : cas 3","Arc du cercle trigonométrique entre deux points.",'C',408,2,75,[
 o2c({'a':V24,'b':'8|9|10|14|15|16|18|20|21|22'},'b-a',["De $A$ à $B$ dans le sens direct, on ne passe pas par $I$ : on soustrait les deux réels.",FIN(pi('b',12)+'-'+pi('a',12)+'='+coul(pi('(b-a)',12)))],{'a':4,'b':15},['b>a','b-a!=12'],SO(0)),
 o2c({'a':'14|15|16|18|20|21|22','b':V24},'b-a+24',["De $A$ à $B$ dans le sens direct, on passe par $I$ : on complète le tour, puis on va de $I$ à $B$.","De $A$ à $I$ : $2\\pi-"+pi('a',12)+"="+pi('(24-a)',12)+"$. De $I$ à $B$ : $"+pi('b',12)+"$.",FIN(pi('(24-a)',12)+'+'+pi('b',12)+'='+coul(pi('(b-a+24)',12)))],{'a':20,'b':3},['a-b!=12'],(pi('(b-a)',12),'Soustraction seule',"Une longueur est positive. Ici l'arc passe par $I$ : ajoute un tour, $2\\pi$.")),
 o2c({'a':'-2|-3|-4|-6|-8|-9|-10','b':V24},'b-a',["De $A$ à $B$ dans le sens direct, on passe par $I$.","De $A$ à $I$ : $"+pi('(-a)',12)+"$. De $I$ à $B$ : $"+pi('b',12)+"$.",FIN(pi('(-a)',12)+'+'+pi('b',12)+'='+coul(pi('(b-a)',12)))],{'a':-4,'b':3},['b-a!=12','a+b!=0'],SO(0))])

# O3 — angle ou rayon à partir de la longueur
MU=('Multiplication',"La longueur de l'arc est $R\\times\\theta$ : pour trouver un facteur, on divise.")
INV=lambda t:("Division à l'envers",t)
HA="La longueur de l'arc est $R\\times\\theta$, avec $\\theta$ en radians. Ici, quel facteur cherches-tu ?"
M(D,'O3a-trouver-l-angle',"Trouver l'angle ou le rayon à partir de la longueur d'un arc : cas 1","Trouver l'angle.",'C',409,2,60,[
 V("Sur un cercle de rayon ${{R}}$ cm, un arc de longueur $"+E('R*t/10','d')+"$ cm est intercepté par un angle au centre de $?$ rad.",{'R':'2..15','t':'4|5|6|8|12|15|16|18|22|24|25'},
  [B(E('t/10','d'),(E('R*R*t/10','d'),*MU),(E('10/t'),*INV("Tu as divisé le rayon par la longueur : c'est la longueur que l'on divise par le rayon.")),(E('t/20'),*DB))],
  ["${{R}}\\times\\theta="+E('R*t/10','d')+"$, donc $\\theta=\\dfrac{ "+E('R*t/10','d')+" }{ {{R}} }="+coul(E('t/10','d'))+"$ rad."],HA,{'R':6,'t':15}),
 V("Sur un cercle de rayon ${{R}}$ cm, un arc de longueur $"+pi('R*n','q')+"$ cm est intercepté par un angle au centre de $?$ rad (valeur exacte).",{'R':'2..12','q':'2|3|4|5|6|8','n':'1|2|3|5|7'},
  [B(pi('n','q'),(pi('R*R*n','q'),*MU),(E('n/q'),'π oublié',"$\\pi$ reste dans le résultat quand tu divises par le rayon."),(pi('n','(2*q)'),*DB))],
  ["${{R}}\\times\\theta="+pi('R*n','q')+"$, donc $\\theta="+pi('R*n','q')+"\\div{{R}}="+coul(pi('n','q'))+"$ rad."],HA,{'R':4,'q':3,'n':2},['n<2*q','gcd(n,q)=1'])])
M(D,'O3b-trouver-le-rayon',"Trouver l'angle ou le rayon à partir de la longueur d'un arc : cas 2","Trouver le rayon, angle en radians ou en degrés.",'C',408,2,75,[
 V("Un angle au centre de $"+E('t/10','d')+"$ rad intercepte un arc de longueur $"+E('R*t/10','d')+"$ cm. Le rayon du cercle est $?~\\unit{cm}$.",{'R':'3..15','t':'4|6|8|12|15|16|18|22|24|25'},
  [B('{{R}}',(E('R*t*t/100','d'),*MU),(E('1/R'),*INV("Tu as divisé l'angle par la longueur : c'est la longueur que l'on divise par l'angle.")),(E('2*R'),'Diamètre',"C'est le diamètre : on demande le rayon."))],
  ["$R\\times"+E('t/10','d')+"="+E('R*t/10','d')+"$, donc $R=\\dfrac{ "+E('R*t/10','d')+" }{ "+E('t/10','d')+" }="+coul('{{R}}')+"$ cm."],HA,{'R':7,'t':12}),
 V("Un angle au centre de $"+pi('n','q')+"$ rad intercepte un arc de longueur $"+pi('R*n','q')+"$ cm. Le rayon du cercle est $?~\\unit{cm}$.",{'R':'3..15','q':'2|3|4|5|6','n':'1|2|3|5|7'},
  [B('{{R}}',(E('1/R'),*INV("Tu as divisé l'angle par la longueur : c'est la longueur que l'on divise par l'angle.")),(E('2*R'),'Diamètre',"C'est le diamètre : on demande le rayon."),(E('R*n/q'),"Division par π seulement","Divise la longueur par l'angle entier, pas seulement par $\\pi$."))],
  ["$R\\times"+pi('n','q')+"="+pi('R*n','q')+"$, donc $R="+pi('R*n','q')+"\\div"+pi('n','q')+"="+coul('{{R}}')+"$ cm."],HA,{'R':6,'q':4,'n':3},['n<2*q','gcd(n,q)=1']),
 V("Un angle au centre de ${{d}}^\\circ$ intercepte un arc de longueur $"+pi('R*d',180)+"$ cm. Le rayon du cercle est $?~\\unit{cm}$.",{'R':'3..15','d':'20|30|36|40|45|60|72|90|120|135|150'},
  [B('{{R}}',(pi('R',180),*DG),(E('2*R'),'Diamètre',"C'est le diamètre : on demande le rayon."),(E('R*d/180'),"Division par π seulement","Divise la longueur par l'angle entier, pas seulement par $\\pi$."))],
  [CV(0),"$R\\times"+pi('d',180)+"="+pi('R*d',180)+"$, donc $R="+pi('R*d',180)+"\\div"+pi('d',180)+"="+coul('{{R}}')+"$ cm."],"Convertis d'abord l'angle en radians, puis utilise : longueur $=R\\times\\theta$.",{'R':9,'d':40})])

# O4 — placer un point
def o4(vs,x,p,steps,hint,dr,cond=()):
    d=dict(dr)
    for k,e in vs.items():
        if e.startswith('eval:'): d[k]=ev(e[5:],d)
    c=int(ev(p,d))%24
    return V("Place sur le cercle trigonométrique le point $M$ associé au réel $"+x+"$.\n\n"+trig('preset: quarters','points: I = 0','placer: M = '+E(p)+'*pi/12'),vs,[],steps+[trig('preset: quarters','points: I = 0, M = '+E(p)+'*pi/12')],hint,dr,cond,[str(c)],
      [('Mauvais sens',[str(-c%24)]),('Point diamétralement opposé',[str((c+12)%24)])])
HP="Le demi-cercle a pour longueur $\\pi$. Partage-le en autant de parts que le dénominateur."
S4=["On part de $I$, dans le sens {{if:p>0|direct|indirect}}. Le demi-cercle, de longueur $\\pi$, est partagé en ${{q}}$ parts égales : on en parcourt $"+E('abs(p)')+"$."]
def o4a(q,p,dr,cond): return o4({'q':q,'p':p},pi('p','q'),'12*p/q',S4,HP,dr,cond)
M(D,'O4a-placer-un-reel-proche',"Placer sur le cercle le point associé à un réel : cas 1","Réel compris entre −π et π.",'C',306,1,45,[
 o4a('3|6','1|2|5|-1|-2|-5',{'q':6,'p':-5},['abs(p)<q','gcd(abs(p),q)=1']),o4a('4','1|3|-1|-3',{'q':4,'p':3},[])])
def o4b(q,p,k,dr,cond): return o4({'q':q,'p':p,'k':k,'n':'eval:p+2*q*k'},pi('n','q'),'12*p/q',
  ["On {{if:k>0|retire|ajoute}} des tours complets ($2\\pi$), qui ramènent au même point : $"+pi('n','q')+"="+pi('p','q')+"{{eval:2*k;+}}\\pi$.","$M$ est donc le point associé à $"+pi('p','q')+"$."],"Retire ou ajoute des tours complets, $2\\pi$, jusqu'à un réel compris entre $-\\pi$ et $\\pi$.",dr,cond)
M(D,'O4b-placer-un-reel-de-plus-d-un-demi-tour',"Placer sur le cercle le point associé à un réel : cas 2","Réel plus grand que π ou plus petit que −π.",'C',306,2,60,[
 o4b('3|6','1|2|5|-1|-2|-5','1|2',{'q':6,'p':5,'k':1},['abs(p)<q','gcd(abs(p),q)=1']),o4b('3|6','1|2|5|-1|-2|-5','-1|-2',{'q':3,'p':2,'k':-1},['abs(p)<q','gcd(abs(p),q)=1']),
 o4b('4','1|3|-1|-3','1|2|-1|-2',{'q':4,'p':-3,'k':2},[])])

# O5 — lire le réel
CE=lambda p,q:trig('preset: all','labels: false','points: M = {{%s}}*pi/{{%s}}'%(p,q))
SY=lambda q:(pi('(-p)' if q=='P' else '(2*q-p)','q'),"Symétrique (axe des abscisses)","C'est le réel du point symétrique par rapport à l'axe des abscisses : vérifie le sens de rotation.")
OP=(E('({{if:p>0|p-q|p+q}})*\\pi/q'),'Point opposé',"C'est le réel du point diamétralement opposé : pars bien de $I$, à droite du cercle.")
H5="Pars de $I$, à droite du cercle. Le sens direct est le sens inverse des aiguilles d'une montre."
def o5a(q,p,dr,cond=(),ax=False):
    er=([] if ax else [SY('P')])+[OP,(E('({{if:p>0|p-2*q|p+2*q}})*\\pi/q'),'Autre intervalle',"Ce réel est bien associé à $M$, mais il n'est pas dans $"+PRINC+"$.")]
    return V("Le réel de $"+PRINC+"$ associé au point $M$ du cercle trigonométrique est $?$.\n\n"+CE('p','q'),{'q':q,'p':p},[B(pi('p','q'),*er)],
     ["De $I$ à $M$, le plus court est de tourner dans le sens {{if:p>0|direct|indirect}} : le réel est {{if:p>0|positif|négatif}}.",trig('preset: custom','angles: {{p}}*pi/{{q}}','mesures: principales'),"$M$ est associé à $"+coul(pi('p','q'))+"$."],H5,dr,cond)
M(D,'O5a-lire-un-reel-entre-moins-pi-et-pi',"Lire le réel associé à un point du cercle : cas 1","Réponse dans ]−π ; π].",'C',306,2,45,[
 o5a('3|6','1|2|5|-1|-2|-5',{'q':6,'p':-5},['abs(p)<q','gcd(abs(p),q)=1']),o5a('4','1|3|-1|-3',{'q':4,'p':3}),o5a('2','1|-1',{'q':2,'p':-1},ax=True)])
def o5b(q,p,dr,cond):
    return V("Le réel de $"+TOUR+"$ associé au point $M$ du cercle trigonométrique est $?$.\n\n"+CE('p','q'),{'q':q,'p':p},
     [B(pi('p','q'),(pi('(p-2*q)','q'),'Autre intervalle',"Ce réel est bien associé à $M$, mais il n'est pas dans $"+TOUR+"$ : il est négatif."),SY('T'),(pi('(p-q)','q'),'Point opposé',"C'est le réel du point diamétralement opposé : pars bien de $I$, à droite du cercle."))],
     ["On part de $I$ et on tourne dans le sens direct, sans dépasser un tour.",trig('preset: custom','angles: {{p}}*pi/{{q}}','mesures: 0-2pi'),"$M$ est associé à $"+coul(pi('p','q'))+"$."],H5,dr,cond)
M(D,'O5b-lire-un-reel-entre-0-et-2-pi',"Lire le réel associé à un point du cercle : cas 2","Réponse dans [0 ; 2π[.",'C',306,2,45,[
 o5b('3|6','4|5|7|11',{'q':6,'p':11},['p>q','p<2*q','gcd(p,q)=1']),o5b('4','5|7',{'q':4,'p':5},[]),o5b('3|4|6','1|2|3|5',{'q':4,'p':3},['p<q','gcd(p,q)=1'])])

# O6 — même point ?
TROIS=choix(['le même point','deux points diamétralement opposés','deux points ni confondus, ni opposés'],fixe=True)
H6="Calcule la différence des deux réels et compare-la à $2\\pi$ (un tour) et à $\\pi$ (un demi-tour)."
def o6a(b,r,fin,dr,vs,cond=()):
    er=[('0','Même point',"Leur différence n'est pas un nombre entier de tours, c'est-à-dire un multiple de $2\\pi$."),('1','Points opposés',"Leur différence n'est pas un nombre impair de demi-tours."),('2','Autres points',"Calcule la différence des deux réels : c'est un multiple de $\\pi$.")]; del er[r]
    return V("Les réels $"+pi('p','q')+"$ et $"+pi('(%s)'%b,'q')+"$ sont associés, sur le cercle trigonométrique, à :\n\n"+TROIS,{'q':'3|4|5|6|8','p':'1..7;±',**vs},[B(str(r),*er)],
     ["Leur différence est $"+pi('(%s)'%b,'q')+"-{{if:p<0|\\left("+pi('p','q')+"\\right)|"+pi('p','q')+"}}="+coul(pi('(%s-p)'%b,'q'))+"$.",fin],H6,dr,['abs(p)<q','gcd(abs(p),q)=1',*cond])
M(D,'O6a-comparer-deux-reels',"Dire si deux réels sont associés au même point : cas 1","Deux réels donnés, trois réponses possibles.",'C',304,2,60,[
 o6a('p+2*q*k',0,"C'est un nombre entier de tours ($2\\pi$) : les deux réels sont associés au même point.",{'q':6,'p':-5,'k':1},{'k':'1|2|3|-1|-2|-3'}),
 o6a('p+q*k',1,"C'est un nombre impair de demi-tours ($\\pi$) : les deux points sont diamétralement opposés.",{'q':4,'p':3,'k':3},{'k':'1|3|5|-1|-3|-5'}),
 o6a('2*q*k-p',2,"Ce n'est pas un multiple de $\\pi$ : les deux points ne sont ni confondus, ni diamétralement opposés.",{'q':6,'p':1,'k':1},{'k':'1|2|-1|-2'})])
def o6b(ok,ko,dr):
    it=['$'+pi('(%s)'%x,'q')+'$' for x in ok+[k for k,_,_ in ko]]
    return V("Coche tous les réels associés au même point du cercle trigonométrique que $"+pi('p','q')+"$.\n\n"+choix(it,plus=True),{'q':'3|4|5|6|8','p':'1..7;±'},
      [B(';'.join(str(i) for i in range(len(ok))),*[(str(len(ok)+i),l,m) for i,(_,l,m) in enumerate(ko)])],
      ["Deux réels sont associés au même point si leur différence est un nombre entier de tours, donc un multiple de $2\\pi$.","Ici, $2\\pi=\\dfrac{ "+E('2*q')+"\\pi }{ {{q}} }$. "+("Conviennent" if len(ok)>1 else "Un seul convient")+" : "+' et '.join(['$'+coul(pi('(%s)'%x,'q'))+'$' for x in ok]).replace(' et ',', ',len(ok)-2)+"."],"Écris $2\\pi$ avec le dénominateur ${{q}}$, puis regarde les différences des numérateurs.",dr,['abs(p)<q','gcd(abs(p),q)=1'])
OPP=("Demi-tour","Ajouter ou retirer un nombre impair de fois $\\pi$ mène au point diamétralement opposé, pas au même point.")
SYM=("Signe","Changer de signe donne le point symétrique par rapport à l'axe des abscisses, pas le même point.")
M(D,'O6b-trouver-les-reels-du-meme-point',"Dire si deux réels sont associés au même point : cas 2","Un réel donné, cocher ceux qui ont le même point.",'C',304,2,75,[
 o6b(['p+2*q','p-4*q'],[('p+q',*OPP),('-p',*SYM)],{'q':6,'p':5}),
 o6b(['p-2*q','p+4*q','p+6*q'],[('p+3*q',*OPP),('2*q-p',*SYM)],{'q':4,'p':-3}),
 o6b(['p-2*q'],[('p-q',*OPP),('p+5*q',*OPP),('-p',*SYM)],{'q':3,'p':1})])

# O7 — ramener dans un intervalle
H7="Retire ou ajoute des tours complets : $2\\pi=\\dfrac{ "+E('2*q')+"\\pi }{ {{q}} }$."
S7="$$"+pi('n','q')+"="+pi('p','q')+"{{eval:2*k;+}}\\pi$$"
def o7(inter,q,p,k,er,dr,cond,quo=('gcd(abs(p),q)=1',)):
    return V("Le réel de $"+inter+"$ associé au même point du cercle trigonométrique que $"+pi('n','q')+"$ est $?$.",{'q':q,'p':p,'k':k,'n':'eval:p+2*q*k'},[B(pi('p','q'),*er)],
     ["On {{if:k>0|retire|ajoute}} des tours complets, avec $2\\pi=\\dfrac{ "+E('2*q')+"\\pi }{ {{q}} }$ :",S7,"$"+pi('p','q')+"$ est bien dans $"+inter+"$ : c'est $"+coul(pi('p','q'))+"$."],H7,dr,[*cond,*quo])
def e7(inter): return [(E('({{if:k>0|p+2*q|p-2*q}})*\\pi/q'),'Encore un tour',"Ce réel n'est pas encore dans $"+inter+"$ : continue d'un tour."),(E('({{if:k>0|p-2*q|p+2*q}})*\\pi/q'),'Un tour de trop',"Ce réel n'est plus dans $"+inter+"$ : tu as fait un tour de trop."),
  (E('({{if:p<=q|p+q|p-q}})*\\pi/q') if inter==TOUR else OP[0],'Demi-tour',"C'est le point diamétralement opposé : on ajoute ou on retire des multiples de $2\\pi$, pas de $\\pi$.")]
CA=['abs(p)<q']; CT=['p<2*q']
M(D,'O7a-ramener-entre-moins-pi-et-pi',"Ramener un réel dans un intervalle : cas 1","Dans ]−π ; π].",'C',304,2,60,[
 o7(PRINC,'3|4|6','1|2|3|5|-1|-2|-3|-5','1|2|3',e7(PRINC),{'q':6,'p':-5,'k':2},CA),o7(PRINC,'3|4|6','1|2|3|5|-1|-2|-3|-5','-1|-2|-3',e7(PRINC),{'q':4,'p':3,'k':-1},CA),
 o7(PRINC,'5|7|8|9','1..8;±','1|2|-1|-2',e7(PRINC),{'q':5,'p':-2,'k':1},CA)])
M(D,'O7b-ramener-entre-0-et-2-pi',"Ramener un réel dans un intervalle : cas 2","Dans [0 ; 2π[.",'C',304,2,60,[
 o7(TOUR,'3|4|6','1|2|3|4|5|7|11','1|2|3',e7(TOUR),{'q':6,'p':11,'k':1},CT),o7(TOUR,'3|4|6','1|2|3|4|5|7|11','-1|-2|-3',e7(TOUR),{'q':4,'p':5,'k':-2},CT),
 o7(TOUR,'5|7|8|9','1..17','1|2|-1|-2',e7(TOUR),{'q':5,'p':7,'k':1},CT)])
