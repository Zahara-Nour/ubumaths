from lib import *
D='1spe-objectifs-trigonometrie-problemes'
AR="longueur de l'arc $=R\\times\\theta$, avec $\\theta$ en radians"
RD=lambda v:(v,'Un tour = πR',"La longueur d'un tour est $2\\pi R$, pas $\\pi R$.")
# O15 — distance parcourue
def tours(st,vs,R,n,dec,uni,dr,st2,h,cond=()):
    return V(st,vs,[B(E('2*\\pi*%s*%s'%(R,n),'a%d'%dec),RD(E('\\pi*%s*%s'%(R,n),'a%d'%dec)),(E('%s*%s'%(R,n),'a%d'%dec),'Rayon à la place du tour',"En un tour, le point parcourt toute la longueur du cercle, $2\\pi R$, pas le rayon."),(E('\\pi*(%s)^2*%s'%(R,n),'a%d'%dec),'Aire du disque',"$\\pi R^2$ est l'aire du disque : ici, il faut la longueur du cercle, $2\\pi R$."),**DEC(dec))],st2,h,dr,cond)
HT="Quelle distance le point parcourt-il en un tour ?"
M(D,'O15a-distance-nombre-de-tours',"Calculer la distance parcourue par un point qui tourne : cas 1","Nombre de tours ou fraction de tour donnés.",'C',408,2,75,[
 tours("Sur un manège, un cheval de bois tourne à ${{R}}$ m de l'axe. En ${{n}}$ tours, il parcourt environ $?~\\unit{m}$ (arrondis au mètre).",{'R':'3..8','n':'5|6|8|10|12|15'},'R','n',0,'m',{'R':4,'n':10},
  ["En un tour, il parcourt la longueur du cercle : $2\\pi\\times{{R}}="+E('2*R')+"\\pi$ m.","En ${{n}}$ tours : ${{n}}\\times"+E('2*R')+"\\pi="+E('2*R*n')+"\\pi\\approx"+coul(E('2*\\pi*R*n','a0'))+"$ m."],HT),
 tours("La pale d'une éolienne mesure ${{R}}$ m. Quand l'éolienne fait {{if:n==1|un quart de tour|{{if:n==2|un demi-tour|trois quarts de tour}}}}, le bout de la pale parcourt environ $?~\\unit{m}$ (arrondis au mètre).",{'R':'30|35|40|45|50|55|60','n':'1|2|3'},'R','(n/4)',0,'m',{'R':40,'n':3},
  ["En un tour, il parcourt $2\\pi\\times{{R}}="+E('2*R')+"\\pi$ m.","Ici : $"+E('n/4')+"\\times"+E('2*R')+"\\pi="+pi('R*n',2)+"\\approx"+coul(E('\\pi*R*n/2','a0'))+"$ m."],HT),
 tours("Un disque de rayon ${{R}}$ cm fait ${{n}}$ tours par minute. En une minute, un point du bord parcourt environ $?~\\unit{cm}$ (arrondis au centimètre).",{'R':'9|12|15','n':'33|45|78'},'R','n',0,'cm',{'R':15,'n':33},
  ["En un tour, le point parcourt $2\\pi\\times{{R}}="+E('2*R')+"\\pi$ cm.","En ${{n}}$ tours : ${{n}}\\times"+E('2*R')+"\\pi="+E('2*R*n')+"\\pi\\approx"+coul(E('2*\\pi*R*n','a0'))+"$ cm."],HT)])
DGR=lambda v:(v,'Angle laissé en degrés',"La formule $R\\times\\theta$ demande un angle en radians : convertis d'abord les degrés.")
HA="Convertis l'angle en radians, puis multiplie par le rayon."
def deg(st,vs,R,dr,dec=0,u='cm'): return V(st,vs,[B(E('%s*d*\\pi/180'%R,'a%d'%dec),DGR(E(R+'*d')),(E('%s*d/180'%R,'a%d'%dec),'π oublié',"N'oublie pas $\\pi$ : $180^\\circ$ correspondent à $\\pi$ radians."),(E('%s*d*\\pi/90'%R,'a%d'%dec),'Diamètre au lieu du rayon',"On multiplie l'angle par le rayon, pas par le diamètre."),**DEC(dec))],
  ["En radians, l'angle mesure $"+pi('d',180)+"$ rad.","La longueur de l'arc est $R\\times\\theta={{R}}\\times"+pi('d',180)+"\\approx"+coul(E('%s*d*\\pi/180'%R,'a%d'%dec))+"$ "+u+"."],HA,dr)
M(D,'O15b-distance-angle-donne',"Calculer la distance parcourue par un point qui tourne : cas 2","Angle donné, en degrés ou en radians.",'C',408,2,75,[
 deg("Un portail de ${{R}}$ cm de large s'ouvre en tournant de ${{d}}^\\circ$ autour de ses gonds. Son bout parcourt environ $?~\\unit{cm}$ (arrondis au centimètre).",{'R':'100|120|150|180|200','d':'70|80|90|100|110|120'},'R',{'R':150,'d':80}),
 deg("Un essuie-glace mesure ${{R}}$ cm et balaie un angle de ${{d}}^\\circ$. À chaque passage, son extrémité parcourt environ $?~\\unit{cm}$ (arrondis au centimètre).",{'R':'40|45|50|55|60','d':'95|100|105|110|115|120|130'},'R',{'R':50,'d':110}),
 V("Le fil d'un pendule mesure ${{R}}$ cm. D'un côté à l'autre, le pendule tourne de $"+E('t/10','d')+"$ rad. À chaque passage, la boule parcourt un arc de $?~\\unit{cm}$.",{'R':'50|60|80|90|100|120','t':'2|3|4|5|6|7|8'},
  [B(E('R*t/10','d'),(E('10*R/t'),'Division',"On multiplie le rayon par l'angle en radians."),(pi('R*t',10),'π en trop',"L'angle est déjà en radians : il n'y a pas de $\\pi$ à ajouter."),(E('R*t/5','d'),'Diamètre au lieu du rayon',"On multiplie l'angle par le rayon, pas par le diamètre."))],
  ["La longueur de l'arc est $R\\times\\theta$, et l'angle est déjà en radians.","${{R}}\\times"+E('t/10','d')+"="+coul(E('R*t/10','d'))+"$ cm."],"L'angle est déjà en radians. Quelle longueur d'arc intercepte-t-il ?",{'R':80,'t':6})])

# O16 — angle ou nombre de tours
M(D,'O16a-angle-a-partir-de-la-distance',"Trouver de combien un objet a tourné : cas 1","Trouver l'angle.",'C',409,2,75,[
 V("Une nacelle est à ${{R}}$ m de l'axe d'une grande roue. Quand elle a parcouru ${{l}}$ m, la roue a tourné de $?$ rad.",{'R':'20|25|40|50','t':'2|4|6|8|12|14|16|18|22|24','l':'eval:R*t/10'},
  [B(E('t/10','d'),(E('R*l'),'Multiplication',"La distance est $R\\times\\theta$ : pour trouver l'angle, on divise la distance par le rayon."),(E('R/l'),"Division à l'envers","Divise la distance par le rayon, et non le rayon par la distance."),(E('t/20'),'Diamètre au lieu du rayon',"On divise par le rayon, pas par le diamètre."))],
  ["La distance est $R\\times\\theta$, avec $\\theta$ en radians : ${{R}}\\times\\theta={{l}}$.","$\\theta=\\dfrac{ {{l}} }{ {{R}} }="+coul(E('t/10','d'))+"$ rad."],"La distance parcourue est la longueur d'un arc de cercle : $R\\times\\theta$.",{'R':20,'t':6}),
 V("Un portail de ${{R}}$ cm de large s'ouvre ; son bout parcourt ${{l}}$ cm. Le portail a tourné d'environ $?\\,^\\circ$ (arrondis au dixième).",{'R':'100|120|150|180|200','l':'150|180|200|220|240|250'},
  [B(E('l*180/(R*\\pi)','a1'),(E('l/R','a1'),'Angle en radians',"C'est l'angle en radians : convertis-le en degrés."),(E('l*180/R','a1'),'π oublié',"Pour passer des radians aux degrés, on multiplie par $\\dfrac{180}{\\pi}$ : n'oublie pas de diviser par $\\pi$."),(E('l*90/(R*\\pi)','a1'),'Diamètre au lieu du rayon',"On divise par le rayon, pas par le diamètre."),**DEC(1))],
  ["En radians : $\\theta=\\dfrac{ {{l}} }{ {{R}} }="+E('l/R')+"$ rad.","En degrés : $"+E('l/R')+"\\times\\dfrac{180}{\\pi}\\approx"+coul(E('l*180/(R*\\pi)','a1'))+"$ degrés."],"Trouve d'abord l'angle en radians, puis convertis-le en degrés.",{'R':150,'l':200},['l<2*R'])])
def nb(st,vs,u,conv,R,L,dr,cond=()):
    q='%s/(2*\\pi*%s)'%(L,R)
    return V(st,vs,[B(E('floor(%s)'%q),(E('floor(%s/(\\pi*%s))'%(L,R)),'Un tour = πR',"La longueur d'un tour est $2\\pi R$, pas $\\pi R$."),(E('floor(%s)+1'%q),'Arrondi au-dessus',"Le dernier tour n'est pas terminé : on ne compte que les tours complets."),(E('floor(%s/%s)'%(L,R)),'Division par le rayon',"Tu as divisé par le rayon : divise par la longueur d'un tour, $2\\pi R$."))],
     [conv+"Un tour fait $2\\pi\\times{{R}}\\approx"+E('2*\\pi*%s'%R,'a1')+"$ cm.","$\\dfrac{ "+E(L)+" }{ 2\\pi\\times{{R}} }\\approx"+E(q,'a2')+"$ : il y a $"+coul(E('floor(%s)'%q))+"$ tours complets."],"Calcule la longueur d'un tour. Combien de fois tient-elle dans la distance ?",dr,[*cond,'%s-floor(%s)>0.05'%(q,q),'%s-floor(%s)<0.95'%(q,q)])
M(D,'O16b-nombre-de-tours-complets',"Trouver de combien un objet a tourné : cas 2","Trouver le nombre de tours complets.",'C',408,2,75,[
 nb("Une roue de brouette a un rayon de ${{R}}$ cm. Quand on pousse la brouette sur ${{m}}$ m, la roue fait $?$ tours complets.",{'R':'15..20','m':'10|20|30|50|80'},'m',"${{m}}$ m, c'est $"+E('100*m')+"$ cm. ",'R','(100*m)',{'R':18,'m':30}),
 nb("On enroule une corde de ${{m}}$ m autour d'un tambour de rayon ${{R}}$ cm. La corde fait $?$ tours complets autour du tambour.",{'R':'8..14','m':'6|8|10|12|15'},'m',"${{m}}$ m, c'est $"+E('100*m')+"$ cm. ",'R','(100*m)',{'R':10,'m':8})])

# O17 — hauteur, position
GR="Le bas d'une grande roue est à ${{b}}$ m du sol ; son rayon est de ${{R}}$ m, donc son axe est à ${{H}}$ m du sol."
VR={'R':'20|30|40|50','b':'2|3|4|5','H':'eval:R+b'}
hs=lambda s,f:'H%sR*%s'%(s,f)
def oh(vals,vs,x,st,st2,dr,h,dem=None):
    "x : réel en douzièmes de pi (expression)"
    si='sin(%s*\\pi/12)'%x
    def ht(s,t): return E('H+(%sR)*%s(%s*\\pi/12)'%(s,t,x))
    er=[(ht('-','sin'),'Signe',"Vérifie si la nacelle est au-dessus ou en dessous de l'axe."),(ht('','cos'),'Cosinus',"La hauteur dépend de l'ordonnée du point : c'est le sinus, pas le cosinus."),(E('R*'+si),'Axe oublié',"C'est la hauteur par rapport à l'axe : l'axe est lui-même à ${{H}}$ m du sol.")]
    if dem: er=[dem(ht),er[0],er[2]]
    return V(st,{**VR,**vs},[B(ht('','sin'),*er,acceptDecimal=True)],st2+["Par rapport à l'axe : ${{R}}\\times\\sin\\left("+pi(x,12)+"\\right)="+E('R*'+si)+"$ m.","L'axe est à ${{H}}$ m du sol. La hauteur de la nacelle est donc $"+coul(ht('','sin'))+"$ m."],h,dr)
RE=" On repère les nacelles comme les points d'un cercle trigonométrique : le réel $0$ correspond à la nacelle de droite, à hauteur de l'axe, et la roue tourne dans le sens direct."
QH="est à une hauteur de $?~\\unit{m}$ (valeur exacte)."
H17="La hauteur par rapport à l'axe est ${{R}}\\times\\sin x$. Où est l'axe ?"
T17="Trouver la hauteur ou la position d'un point qui tourne : cas %d"
def o17a(v,n): return oh(0,{'n':v},'n',GR+RE+"\n\nLa nacelle associée au réel $"+pi('n',12)+"$ "+QH,["L'ordonnée du point du cercle trigonométrique associé à $"+pi('n',12)+"$ est $"+E('sin(n*\\pi/12)')+"$."],{'R':30,'b':3,'n':n},H17)
M(D,'O17a-hauteur-reel-donne',T17%1,"Hauteur, réel donné.",'S',305,3,90,[o17a('2|10|-2|-10|14|22',10),o17a('3|4|8|9|-3|-4|-8|-9',-4)])
cx=E('R*cos(n*\\pi/12)'); sx=E('R*sin(n*\\pi/12)')
def o17b(st,v,dr,rs,ech=True):
 g=lambda *e:[x for x in e if ech or 'échangées' not in x[1]]
 return V(st,{'R':rs,'n':v},[B(cx,*g((E('cos(n*\\pi/12)'),'Rayon oublié',"C'est le point du cercle de rayon $1$ : multiplie par le rayon."),(sx,'Abscisse et ordonnée échangées',"L'abscisse se calcule avec le cosinus."),(E('-R*cos(n*\\pi/12)'),'Signe',"Vérifie le signe : le point est-il à droite ou à gauche de l'axe des ordonnées ?")),acceptDecimal=True),
  B(sx,*g((E('sin(n*\\pi/12)'),'Rayon oublié',"C'est le point du cercle de rayon $1$ : multiplie par le rayon."),(cx,'Abscisse et ordonnée échangées',"L'ordonnée se calcule avec le sinus."),(E('-R*sin(n*\\pi/12)'),'Signe',"Vérifie le signe : le point est-il au-dessus ou en dessous de l'axe des abscisses ?")),acceptDecimal=True)],
  ["Sur le cercle de rayon $1$, le point aurait pour coordonnées $\\left("+E('cos(n*\\pi/12)')+"\\,;"+E('sin(n*\\pi/12)')+"\\right)$.","Le rayon est ${{R}}$ : on multiplie par ${{R}}$.","$x_M={{R}}\\times\\cos\\left("+pi('n',12)+"\\right)="+coul(cx)+"$.","$y_M={{R}}\\times\\sin\\left("+pi('n',12)+"\\right)="+coul(sx)+"$."],
  "Commence par le cercle de rayon $1$, puis agrandis.",dr)
QM="\n\nLes coordonnées de $M$ sont $x_M=?$ et $y_M=?$ (valeurs exactes)."
M(D,'O17b-coordonnees-du-point',T17%2,"Coordonnées sur un cercle de rayon R.",'S',305,2,90,[
 o17b("Un robot tourne sur un cercle de centre $O$, l'origine du repère, et de rayon ${{R}}$ m. Il part du point $A({{R}}\\,;0)$ et tourne dans le sens direct d'un angle de $"+pi('n',12)+"$ rad. Il arrive en $M$."+QM,'2|4|8|10|14|16|20|22',{'R':6,'n':8},'2|4|6|8|10|12'),
 o17b("Dans un repère d'origine $O$, un point $M$ est sur le cercle de centre $O$ et de rayon ${{R}}$. Il part du point $A({{R}}\\,;0)$ et tourne d'un angle de $"+pi('abs(n)',12)+"$ rad dans le sens {{if:n>0|direct|indirect}}."+QM,'3|9|15|-3|-9',{'R':4,'n':-9},'2|4|6|8|10',False)])
VT={'T':'12|24'}
def dem0(ht): return (E('H-R*cos(m*\\pi/12)'),'Départ en bas',"Cette nacelle part de la droite, à hauteur de l'axe, pas du bas.")
def demb(ht): return (E('H+R*sin(m*\\pi/12)'),'Départ oublié',"La nacelle part du bas, associé à $-\\dfrac{\\pi}{2}$, et non du point associé à $0$.")
SD=["En ${{t}}$ min, la roue fait $\\dfrac{ {{t}} }{ {{T}} }$ de tour.","Elle tourne donc de $\\dfrac{ {{t}} }{ {{T}} }\\times2\\pi="+pi('m',12)+"$ rad."]
HD="De quel angle la roue a-t-elle tourné ? À quel réel est alors associée la nacelle ?"
RT_=" Elle fait un tour en ${{T}}$ min, dans le sens direct."
M(D,'O17c-hauteur-apres-une-duree',T17%3,"Hauteur après une durée.",'S',305,3,120,[
 oh(0,{'T':'12|24','m':'2|4|8|10|14|16|20|22','t':'eval:m*T/24'},'m',GR+RT_+"\n\nUne nacelle part de la droite de la roue, à hauteur de l'axe. Après ${{t}}$ min, elle "+QH,SD+["Partie du réel $0$, la nacelle est associée au réel $"+pi('m',12)+"$, d'ordonnée $"+E('sin(m*\\pi/12)')+"$."],{'R':20,'b':4,'T':12,'m':4},HD),
 oh(0,{'T':'12|24','m':'2|4|8|10|14|16|20|22','t':'eval:m*T/24','n':'eval:m-6'},'n',GR+RT_+"\n\nUne nacelle part du bas de la roue. Après ${{t}}$ min, elle "+QH,SD+["La nacelle part du bas, associé au réel $-\\dfrac{\\pi}{2}$.","Elle arrive au réel $-\\dfrac{\\pi}{2}+"+pi('m',12)+"="+pi('n',12)+"$, d'ordonnée $"+E('sin(n*\\pi/12)')+"$."],{'R':40,'b':2,'T':24,'m':8},HD,demb)])

# O18 — triangle rectangle
ANG=lambda v='q':sel(v,{3:'π/3',4:'π/4',6:'π/6'})
def tri(la,lo,lh):
    f=lambda x:x
    return "```figure\nfenetre: -1 ; 6.4 ; -1 ; {{if:q==3|6.2|{{if:q==4|5.2|4}}}}\ntaille: moyenne\ndescription: Triangle ABC rectangle en B ; l'angle en A est donné en radians.\n---\nA = point(0, 0, etiquette=\"bas-gauche\")\nB = point({{if:q==3|3|{{if:q==4|4|5}}}}, 0, etiquette=\"bas-droite\")\nC = point({{if:q==3|3|{{if:q==4|4|5}}}}, {{if:q==3|5.196|{{if:q==4|4|2.887}}}}, etiquette=\"haut\")\npolygone(A, B, C)\nangle(C, B, A, marque=\"carre\")\nangle(B, A, C)\ntexte(1.45*cos(90/{{q}}), 1.35*sin(90/{{q}}), \""+ANG()+"\")\n"+"\n".join("texte(%s, \"%s\")"%(p,t) for p,t in [("{{if:q==3|1.5|{{if:q==4|2|2.5}}}}, -0.45",la),("{{if:q==3|3.7|{{if:q==4|4.7|5.7}}}}, {{if:q==3|2.6|{{if:q==4|2|1.45}}}}",lo),("{{if:q==3|0.8|{{if:q==4|1.5|2.2}}}}, {{if:q==3|3|{{if:q==4|2.5|1.9}}}}",lh)] if t)+"\n```"
AG="\\dfrac{\\pi}{ {{q}} }"
def o18(st,la,lo,lh,ans,er,steps,h,dr): return V("Le triangle $ABC$ est rectangle en $B$ et l'angle $\\widehat{BAC}$ mesure $"+AG+"$ rad.\n\n"+tri(la,lo,lh)+"\n\n"+st,{'q':'3|4|6','L':'2|4|6|8|10|12'},[B(ans,*er,acceptDecimal=True)],steps,h,dr)
th='(\\pi/q)'
def cote(nom,f,g,role,autre,la,lo):
    return o18("$AC={{L}}$ cm, donc $%s=?~\\unit{cm}$ (valeur exacte)."%nom,la,lo,'{{L}} cm',E('L*%s%s'%(f,th)),
     [(E('L*%s%s'%(g,th)),'Mauvais rapport',"$%s$ est le côté %s à l'angle $\\widehat{BAC}$ : utilise le %s."%(nom,role,{'cos':'cosinus','sin':'sinus'}[f])),(E('L/%s%s'%(f,th)),'Division au lieu de multiplication',"$[AC]$ est l'hypoténuse, le plus grand côté : on doit trouver une longueur plus petite que ${{L}}$ cm.")],
     ["$[AC]$ est l'hypoténuse et $[%s]$ le côté %s à l'angle : $\\%s\\left(%s\\right)=\\dfrac{%s}{AC}$."%(nom,role,f,AG,nom),"$%s={{L}}\\times\\%s\\left(%s\\right)={{L}}\\times%s=%s$ cm."%(nom,f,AG,E(f+th),coul(E('L*%s%s'%(f,th))))],
     "Repère l'hypoténuse, puis le côté cherché : adjacent ou opposé à l'angle ? Ensuite, prends la valeur exacte du cosinus ou du sinus.",{'q':3 if f=='cos' else 6,'L':8})
def hyp(nom,f,g,role,la,lo):
    return o18("$%s={{L}}$ cm, donc $AC=?~\\unit{cm}$ (valeur exacte)."%nom,la,lo,'?',E('L/%s%s'%(f,th)),
     [(E('L*%s%s'%(f,th)),'Multiplication au lieu de division',"$[AC]$ est l'hypoténuse, le plus grand côté : on doit trouver une longueur plus grande que ${{L}}$ cm."),(E('L/%s%s'%(g,th)),'Mauvais rapport',"$%s$ est le côté %s à l'angle $\\widehat{BAC}$ : utilise le %s."%(nom,role,{'cos':'cosinus','sin':'sinus'}[f]))],
     ["$[AC]$ est l'hypoténuse et $[%s]$ le côté %s à l'angle : $\\%s\\left(%s\\right)=\\dfrac{%s}{AC}$."%(nom,role,f,AG,nom),"$AC={{L}}\\div\\%s\\left(%s\\right)={{L}}\\div%s=%s$ cm."%(f,AG,E(f+th),coul(E('L/%s%s'%(f,th))))],
     "Le côté connu est-il adjacent ou opposé à l'angle ? Écris le rapport, puis isole $AC$.",{'q':6 if f=='cos' else 3,'L':6})
T18="Calculer une longueur exacte avec un angle en radians : cas %d"
M(D,'O18a-hypotenuse-connue',T18%1,"Hypoténuse connue.",'S',305,2,75,[cote('AB','cos','sin','adjacent','opposé','?',''),cote('BC','sin','cos','opposé','adjacent','','?')])
M(D,'O18b-hypotenuse-cherchee',T18%2,"Hypoténuse cherchée.",'S',305,3,90,[hyp('AB','cos','sin','adjacent','{{L}} cm',''),hyp('BC','sin','cos','opposé','','{{L}} cm')])
