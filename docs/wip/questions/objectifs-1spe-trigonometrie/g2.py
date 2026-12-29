from lib import *
D='1spe-objectifs-trigonometrie-cosinus'
SW1=lambda v:(v,'Sinus à la place',"Tu as donné le sinus : le cosinus est l'abscisse du point.")
SW2=lambda v:(v,'Cosinus à la place',"Tu as donné le cosinus : le sinus est l'ordonnée du point.")
SG1=lambda v:(v,'Signe du cosinus',"Vérifie le signe : le cosinus est positif à droite de l'axe des ordonnées, négatif à gauche.")
SG2=lambda v:(v,'Signe du sinus',"Vérifie le signe : le sinus est positif au-dessus de l'axe des abscisses, négatif en dessous.")
# O8 — lecture graphique, au dixième (tolérance 0,06 : une vraie valeur 0,95 se lit 0,9 ou 1)
TOL={'precision':{'type':'tolerance','tolerance':0.06,'mode':'absolute'}}
def cercle(l,desc,b='1.3',extra=''): return "```figure\nfenetre: -%s ; %s ; -%s ; %s\naxes: oui\ngrille: 0.1\ngraduations: 0.5 ; 0.5\ntaille: grande\ndescription: %s\n---\nO = point(0, 0, visible=faux)\ncercle(O, rayon=1, couleur=\"bleu\", epaisseur=2)\n%s\n```"%(b,b,b,b,desc,'\n'.join(l))
R2=lambda x:E('round(100*(%s))/100'%x,'d')
L8="Un carreau du quadrillage mesure $0{,}1$."
Q8="Par lecture graphique, à un dixième près : $\\cos %s\\approx?$ et $\\sin %s\\approx?$."
H8="Le cosinus se lit sur l'axe des abscisses, le sinus sur l'axe des ordonnées."
def o8a(vc,vs_,c,s,dr,cond=()):
    f=cercle(["M = point(%s, %s, etiquette=\"{{if:v>0|haut|bas}}-{{if:u>0|droite|gauche}}\", couleur=\"rouge\")\nP = point(%s, %s, visible=faux)\nQ = point(%s, %s, visible=faux)\nsegment(P, Q, couleur=\"rouge\", epaisseur=3)"%tuple(E('round(1000*%s*(%s))/1000'%(k,z),'d') for k in (1,.93,1.07) for z in (c,s))],"Cercle trigonométrique sur un quadrillage de pas 0,1, avec un point M marqué.")
    return V("Le point $M$ du cercle trigonométrique est associé au réel $x$. "+L8+"\n\n"+f+"\n\n"+Q8%('x','x'),{**vc,'u':'1|-1','v':'1|-1'},
     [B(R2(c),SG1(R2('-(%s)'%c)),SW1(R2(s)),**TOL),B(R2(s),SG2(R2('-(%s)'%s)),SW2(R2(c)),**TOL)],
     ["$\\cos x$ est l'abscisse de $M$ : $\\cos x\\approx"+coul(R2(c))+"$.","$\\sin x$ est l'ordonnée de $M$ : $\\sin x\\approx"+coul(R2(s))+"$."],H8,dr,cond)
M(D,'O8a-lire-le-point-est-marque',"Lire un cosinus et un sinus sur le cercle : cas 1","Le point est déjà marqué.",'S',305,1,60,[
 o8a({'c':'2|3|4|6|8|9'},0,'u*c/10','v*sqrt(1-(c/10)^2)',{'c':3,'u':-1,'v':1}),o8a({'c':'2|3|4|6|8|9'},0,'u*sqrt(1-(c/10)^2)','v*c/10',{'c':4,'u':1,'v':-1})])
GR=[]
for k in range(13):
    a=k/2; c,s=math.cos(a),math.sin(a)
    GR.append("P%d = point(%.3f, %.3f, visible=faux)\nQ%d = point(%.3f, %.3f, visible=faux)\nsegment(P%d, Q%d, couleur=\"noir\", epaisseur=2)"%(k,.96*c,.96*s,k,1.05*c,1.05*s,k,k))
    if k%2==0: GR.append("texte(%.3f, %.3f, \"%d\", couleur=\"rouge\")"%(1.16*c+(0.02 if k==0 else 0),1.16*s+(0.07 if k==0 else 0),k//2))
def o8b(x,vals,dr):
    f=cercle(GR,"Cercle trigonométrique sur un quadrillage de pas 0,1, gradué en radians tous les 0,5, de 0 à 6.",'1.35'); X_=E(x,'d'); g=lambda t:R2(t%('(%s)'%x))
    return V("Le cercle trigonométrique est gradué en radians, tous les $0{,}5$, à partir du point marqué $0$. "+L8+"\n\n"+f+"\n\n"+Q8%(X_,X_),{'n':vals},
     [B(g('cos%s'),SG1(g('-cos%s')),SW1(g('sin%s')),(R2('cos((%s)*\\pi/180)'%x),'Degrés',"Tu as pris ${{%s}}$ degrés : ici, ${{%s}}$ est un réel, à repérer sur la graduation rouge du cercle."%(('eval:'+x+';d',)*2)),**TOL),
      B(g('sin%s'),SG2(g('-sin%s')),SW2(g('cos%s')),**TOL)],
     ["On repère le point $M$ associé à $"+X_+"$ sur la graduation du cercle.","Son abscisse donne $\\cos "+X_+"\\approx"+coul(g('cos%s'))+"$, son ordonnée donne $\\sin "+X_+"\\approx"+coul(g('sin%s'))+"$."],"Repère d'abord le réel sur la graduation du cercle. "+H8,dr)
M(D,'O8b-lire-un-reel-a-reperer',"Lire un cosinus et un sinus sur le cercle : cas 2","Réel à repérer d'abord sur un cercle gradué en radians.",'S',305,2,75,[
 o8b('n','1|2|3|4|5|6',{'n':2}),o8b('n/2','1|3|5|7|9|11',{'n':9})])

# O9 — signes
SIG=['$\\cos x>0$ et $\\sin x>0$','$\\cos x<0$ et $\\sin x>0$','$\\cos x<0$ et $\\sin x<0$','$\\cos x>0$ et $\\sin x<0$']
QT=["à droite de l'axe des ordonnées et au-dessus de l'axe des abscisses","à gauche de l'axe des ordonnées et au-dessus de l'axe des abscisses","à gauche de l'axe des ordonnées et en dessous de l'axe des abscisses","à droite de l'axe des ordonnées et en dessous de l'axe des abscisses"]
EC="Le signe de $\\cos x$ est faux : regarde si le point est à droite ou à gauche de l'axe des ordonnées."
ES="Le signe de $\\sin x$ est faux : regarde si le point est au-dessus ou en dessous de l'axe des abscisses."
E2_="Le point est dans le quart de cercle opposé : reprends le placement du point."
def o9(x,vs,k,avant,dr,h,cond=()):
    er=[]
    for j in range(4):
        if j==k: continue
        dc=(j in (1,2))!=(k in (1,2)); ds=(j>1)!=(k>1)
        er.append((str(j),*((('Deux signes',E2_)) if dc and ds else ('Signe du cosinus',EC) if dc else ('Signe du sinus',ES))))
    return V("Pour $x="+x+"$ :\n\n"+choix(SIG,fixe=True),vs,[B(str(k),*er)],[avant,"Le point associé à $x$ est "+QT[k]+", donc "+SIG[k]+"."],h,dr,cond)
Q4=['(k>0) && (2*k<q)','(2*k>q) && (k<q)','(k>q) && (2*k<3*q)','(2*k>3*q) && (k<2*q)']
BO=['$0$ et $\\dfrac{\\pi}{2}$','$\\dfrac{\\pi}{2}$ et $\\pi$','$\\pi$ et $\\dfrac{3\\pi}{2}$','$\\dfrac{3\\pi}{2}$ et $2\\pi$']
def o9a(k,dr):
    C=[['k>0','2*k<q'],['2*k>q','k<q'],['k>q','2*k<3*q'],['2*k>3*q','k<2*q']][k]
    return o9(pi('n','q'),{'q':'5|7|8|9','n':'1..17;±','k':'eval:mod(n,2*q)'},k,"{{if:n<0|On ajoute un tour : le réel $"+pi('k','q')+"$ a le même point. Il|Ce réel}} est compris entre "+BO[k]+".",dr,"Compare $x$ à $\\dfrac{\\pi}{2}$, $\\pi$ et $\\dfrac{3\\pi}{2}$ pour savoir dans quel quart de cercle se trouve le point.",['abs(n)<2*q','gcd(abs(n),q)=1',*C])
M(D,'O9a-signes-reel-avec-pi',"Trouver le signe du cosinus et du sinus : cas 1","Réel écrit avec π.",'S',305,2,45,[
 o9a(0,{'q':5,'n':-9}),o9a(1,{'q':7,'n':5}),o9a(2,{'q':9,'n':11}),o9a(3,{'q':8,'n':-3})])
BD=['$0$ et $\\dfrac{\\pi}{2}\\approx1{,}57$','$\\dfrac{\\pi}{2}\\approx1{,}57$ et $\\pi\\approx3{,}14$','$\\pi\\approx3{,}14$ et $\\dfrac{3\\pi}{2}\\approx4{,}71$','$\\dfrac{3\\pi}{2}\\approx4{,}71$ et $2\\pi\\approx6{,}28$']
BN=['$-2\\pi\\approx-6{,}28$ et $-\\dfrac{3\\pi}{2}\\approx-4{,}71$','$-\\dfrac{3\\pi}{2}\\approx-4{,}71$ et $-\\pi\\approx-3{,}14$','$-\\pi\\approx-3{,}14$ et $-\\dfrac{\\pi}{2}\\approx-1{,}57$','$-\\dfrac{\\pi}{2}\\approx-1{,}57$ et $0$']
def o9b(k,vals,dr): return o9(E('n/10','d'),{'n':vals},k,"$x$ est compris entre {{if:n>0|"+BD[k]+"|"+BN[k]+"}}.",{'n':dr},"Compare $x$ à $\\dfrac{\\pi}{2}\\approx1{,}57$, $\\pi\\approx3{,}14$, $\\dfrac{3\\pi}{2}\\approx4{,}71$ et $2\\pi\\approx6{,}28$, ou à leurs opposés.")
M(D,'O9b-signes-reel-sans-pi',"Trouver le signe du cosinus et du sinus : cas 2","Réel écrit sans π.",'S',305,2,45,[
 o9b(0,'5|10|12|-50|-55|-60',10),o9b(1,'20|25|30|-32|-40|-45',-40),o9b(2,'35|40|45|-20|-25|-30',40),o9b(3,'50|55|60|-5|-10|-15',-10)])

# O10, O11 — valeurs exactes
CS=lambda r:"$\\cos\\left("+r+"\\right)=?$ et $\\sin\\left("+r+"\\right)=?$ (valeurs exactes)."
c_=lambda s='':E(s+'cos(n*\\pi/12)'); s_=lambda s='':E(s+'sin(n*\\pi/12)')
CC=lambda:"$\\cos\\left("+pi('n',12)+"\\right)="+coul(c_())+"$ et $\\sin\\left("+pi('n',12)+"\\right)="+coul(s_())+"$."
CE=trig('preset: custom','angles: {{if:mod(n,12)==0|{{eval:n/12}}*pi|{{eval:n/gcd(abs(n),12)}}*pi/{{eval:12/gcd(abs(n),12)}}}}','projections: true')
def ax(vals,dr,cosnul,av):
    b=[B(c_(),SW1(s_())),B(s_(),SG2(s_('-')),SW2(c_()))] if cosnul else [B(c_(),SG1(c_('-')),SW1(s_())),B(s_(),SW2(c_()))]
    return V(CS(pi('n',12)),{'n':vals},b,av+[CE,CC()],"Ce point du cercle est sur un axe : ses coordonnées se lisent sans calcul.",{'n':dr})
T10="Donner la valeur exacte de cos x et sin x : cas %d"
AX=["Le point associé à ce réel est sur l'axe des %s."]
M(D,'O10a-multiples-de-pi-sur-2',T10%1,"Multiple de π/2.",'S',410,1,45,[ax('6|-6|18|-18',18,True,[AX[0]%'ordonnées']),ax('12|-12|24|-24',-12,False,[AX[0]%'abscisses'])])
def sy(vals,m,ax_,dr,al,tour=False):
    "m : expression du réel remarquable (en douzièmes)"
    return V(CS(pi('n',12)),{'n':vals,'m':'eval:'+m},[B(c_(),SG1(c_('-')),SW1(s_())),B(s_(),SG2(s_('-')),SW2(c_()))],
      ["Le point associé à $"+pi('n',12)+"$ est le symétrique de celui de $"+pi('m',12)+"$ par rapport à "+ax_+".",CE,"$\\cos\\left("+pi('m',12)+"\\right)="+E('cos(m*\\pi/12)')+"$ et $\\sin\\left("+pi('m',12)+"\\right)="+E('sin(m*\\pi/12)')+"$ ; "+al+".",CC()],
      "Place le point sur le cercle : de quel point remarquable, associé à $\\dfrac{\\pi}{6}$, $\\dfrac{\\pi}{4}$ ou $\\dfrac{\\pi}{3}$, est-il le symétrique ?",{'n':dr})
A1="l'abscisse change de signe, pas l'ordonnée"; A2="l'ordonnée change de signe, pas l'abscisse"; A3="les deux coordonnées changent de signe"
M(D,'O10b-symetrie-axe-des-ordonnees',T10%2,"Symétrie par rapport à l'axe des ordonnées.",'A',307,2,60,[sy('8|9|10','12-n',"l'axe des ordonnées",10,A1),sy('-14|-15|-16','n+24-2*(n+18)',"l'axe des ordonnées",-16,A1) if 0 else sy('-14|-15|-16','-12-n',"l'axe des ordonnées",-16,A1)])
M(D,'O10c-symetrie-axe-des-abscisses',T10%3,"Symétrie par rapport à l'axe des abscisses.",'A',307,2,60,[sy('-2|-3|-4','-n',"l'axe des abscisses",-2,A2),sy('20|21|22','24-n',"l'axe des abscisses",20,A2)])
M(D,'O10d-symetrie-de-centre-o',T10%4,"Symétrie de centre O.",'A',307,2,60,[sy('14|15|16','n-12',"$O$",14,A3),sy('-8|-9|-10','n+12',"$O$",-8,A3)])
T11="Donner cos x et sin x pour un réel de plus d'un tour : cas %d"
RT="On {{if:k>0|retire|ajoute}} des tours complets : $"+pi('n',12)+"="+pi('m',12)+"{{eval:2*k;+}}\\pi$. Les deux réels ont le même point, donc le même cosinus et le même sinus."
RT0="{{if:n>0|On retire|On ajoute}} un nombre pair de fois $\\pi$, qui ne change pas le point : "
M(D,'O11a-plusieurs-tours-multiples-de-pi-sur-2',T11%1,"Multiple de π/2.",'S',410,2,60,[
 ax('36|48|60|72|84|96|-36|-48|-60|-72|-84',-84,False,["Un nombre pair de fois $\\pi$ fait des tours complets ; un nombre impair ajoute un demi-tour. Le point est donc le même que pour {{if:mod(n,24)==0|$0$|$\\pi$}}."]),
 ax('30|42|54|66|78|90|-30|-42|-54|-66|-78',42,True,["En retirant ou en ajoutant des tours complets ($2\\pi$), on obtient le même point que pour {{if:mod(n,24)==6|$\\dfrac{\\pi}{2}$|$-\\dfrac{\\pi}{2}$}}."])])
def o11b(ks,dr): return V(CS(pi('n',12)),{'m':'2|3|4|8|9|10|-2|-3|-4|-8|-9|-10','k':ks,'n':'eval:m+24*k'},[B(c_(),SG1(c_('-')),SW1(s_())),B(s_(),SG2(s_('-')),SW2(c_()))],[RT,CE,CC()],"Retire ou ajoute d'abord des tours complets ($2\\pi$) pour te ramener entre $-\\pi$ et $\\pi$.",dr)
M(D,'O11b-plusieurs-tours-valeurs-remarquables',T11%2,"Dénominateur 3, 4 ou 6.",'A',307,3,75,[o11b('1|2|3',{'m':10,'k':1}),o11b('-1|-2|-3',{'m':-4,'k':-2})])

# O12 — angles associés, cos x et sin x connus
TR={1:(3,4,5),2:(4,3,5),3:(5,12,13),4:(12,5,13),5:(8,15,17),6:(7,24,25)}
CO='u*({{if:t==1|3/5|{{if:t==2|4/5|{{if:t==3|5/13|{{if:t==4|12/13|{{if:t==5|8/17|7/25}}}}}}}}}})'
SI='v*({{if:t==1|4/5|{{if:t==2|3/5|{{if:t==3|12/13|{{if:t==4|5/13|{{if:t==5|15/17|24/25}}}}}}}}}})'
CD='{{if:t==1|0.6|{{if:t==2|0.8|{{if:t==3|0.28|0.96}}}}}}'; SD='{{if:t==1|0.8|{{if:t==2|0.6|{{if:t==3|0.96|0.28}}}}}}'
def o12(fich,k,y,sc,ss,axe,desc):
    def va(C,S,f,ts,dr):
        ec=E(sc+C,f); es=E(ss+S,f); c0=E(C,f); s0=E(S,f)
        ec_=E(('' if sc else '-')+C,f); es_=E(('' if ss else '-')+S,f)
        no=lambda t,g:"Compare les %s des deux points : %s."%(t,g)
        rc=("elles sont opposées" if sc else "elles sont égales"); rs=("elles sont opposées" if ss else "elles sont égales")
        return V("On sait que $\\cos x="+c0+"$ et $\\sin x="+s0+"$.\n\n$\\cos\\left("+y+"\\right)=?$ et $\\sin\\left("+y+"\\right)=?$",{'t':ts,'u':'1|-1','v':'1|-1'},
          [B(ec,(ec_,'Signe du cosinus',no('abscisses',rc)),(E(sc+S,f),'Sinus à la place',"La symétrie ne change pas les cosinus en sinus : le cosinus reste l'abscisse.")),
           B(es,(es_,'Signe du sinus',no('ordonnées',rs)),(E(ss+C,f),'Cosinus à la place',"La symétrie ne change pas les sinus en cosinus : le sinus reste l'ordonnée."))],
          ["Les points associés à $x$ et à $"+y+"$ sont symétriques par rapport à "+axe+".","$\\cos\\left("+y+"\\right)="+sc+"\\cos x="+coul(ec)+"$.","$\\sin\\left("+y+"\\right)="+ss+"\\sin x="+coul(es)+"$."],
          "Dessine un cercle, place un point $M$ associé à $x$, puis le point associé à $"+y+"$ : quelle symétrie passe de l'un à l'autre ?",dr)
    M(D,fich,"Trouver le cosinus et le sinus d'un réel associé à x : cas %d"%k,desc,'A',307,2,60,[va(CO,SI,'','1..6',{'t':3,'u':-1,'v':1}),va('u*'+CD,'v*'+SD,'d','1..4',{'t':2,'u':1,'v':-1})])
o12('O12a-oppose',1,'-x','','-',"l'axe des abscisses","Réel −x.")
o12('O12b-pi-moins-x',2,'\\pi-x','-','',"l'axe des ordonnées","Réel π − x.")
o12('O12c-pi-plus-x',3,'\\pi+x','-','-',"$O$","Réel π + x.")
def o12d(cible,sc,ss,axe,rel,q,b,dr):
    x='b*\\pi/q'; C=E('cos(%s)'%x,'a2'); S=E('sin(%s)'%x,'a2'); X_=pi('b','q'); Y=pi('('+cible+')','q')
    ec=E(sc+'cos(%s)'%x,'a2'); es=E(ss+'sin(%s)'%x,'a2'); ec_=E(('' if sc else '-')+'cos(%s)'%x,'a2'); es_=E(('' if ss else '-')+'sin(%s)'%x,'a2')
    return V("On donne $\\cos\\left("+X_+"\\right)\\approx"+C+"$ et $\\sin\\left("+X_+"\\right)\\approx"+S+"$.\n\nSans calculatrice : $\\cos\\left("+Y+"\\right)\\approx?$ et $\\sin\\left("+Y+"\\right)\\approx?$",{'q':q,'b':b},
     [B(ec,(ec_,'Signe du cosinus',"Vérifie le signe : place les deux points sur le cercle et compare leurs abscisses."),(E(sc+'sin(%s)'%x,'a2'),'Sinus à la place',"La symétrie ne change pas les cosinus en sinus : le cosinus reste l'abscisse."),**DEC(2)),
      B(es,(es_,'Signe du sinus',"Vérifie le signe : place les deux points sur le cercle et compare leurs ordonnées."),(E(ss+'cos(%s)'%x,'a2'),'Cosinus à la place',"La symétrie ne change pas les sinus en cosinus : le sinus reste l'ordonnée."),**DEC(2))],
     [("Ces deux réels sont opposés" if cible=='-b' else "$"+Y+"="+rel+"$")+" : les deux points sont symétriques par rapport à "+axe+".","$\\cos\\left("+Y+"\\right)="+sc+"\\cos\\left("+X_+"\\right)\\approx"+coul(ec)+"$.","$\\sin\\left("+Y+"\\right)="+ss+"\\sin\\left("+X_+"\\right)\\approx"+coul(es)+"$."],
     "Écris le second réel à l'aide du premier : est-ce $-x$, $\\pi-x$ ou $\\pi+x$ ?",dr,['gcd(b,q)=1'])
M(D,'O12d-symetrie-a-trouver',"Trouver le cosinus et le sinus d'un réel associé à x : cas 4","Symétrie à trouver, valeurs approchées données.",'A',307,3,75,[
 o12d('q-b','-','',"l'axe des ordonnées",'\\pi-'+pi('b','q'),'5|7|8|9','1|2',{'q':5,'b':1}),o12d('q+b','-','-',"$O$",'\\pi+'+pi('b','q'),'5|7|8|9','1|2',{'q':7,'b':2}),
 o12d('-b','','-',"l'axe des abscisses",'-'+pi('b','q'),'5|7|8|9','1|2',{'q':8,'b':1})])

# O13 — cos² + sin² = 1
PY="Pour tout réel $x$, $\\cos^2x+\\sin^2x=1$"
QI=sel('k',{1:'\\left[0\\,;\\dfrac{\\pi}{2}\\right]',2:'\\left[\\dfrac{\\pi}{2}\\,;\\pi\\right]',3:'\\left[\\pi\\,;\\dfrac{3\\pi}{2}\\right]',4:'\\left[-\\dfrac{\\pi}{2}\\,;0\\right]'})
def o13(f,g,vs,cond,dr):
    # f cherché, g donné ; s signe de f, z signe de g, selon le quart k
    c4='1-2*mod(floor(k/2),2)'; s4='1-2*floor((k-1)/2)'
    sf,sg=(c4,s4) if f=='cos' else (s4,c4)
    G=E('z*a/b'); q='sqrt(1-(a/b)^2)'
    return V("On sait que $\\"+g+" x="+G+"$ et que $x\\in"+QI+"$.\n\nLa valeur exacte de $\\"+f+" x$ est $?$.",{'k':'1|2|3|4',**vs,'s':'eval:'+sf,'z':'eval:'+sg},
     [B(E('s*'+q),(E('-s*'+q),'Mauvais signe',"Vérifie le signe : dans quel quart de cercle se trouve le point associé à $x$ ?"),(E('s*(1-(a/b)^2)'),'Racine oubliée',"C'est la valeur de $\\"+f+"^2x$ : il reste à prendre la racine carrée."),(E('s*(b-a)/b'),'Sans les carrés',"Ce sont les carrés qui s'ajoutent : $\\cos^2x+\\sin^2x=1$."),acceptDecimal=True)],
     [PY+", donc $\\"+f+"^2x=1-\\"+g+"^2x$.","$\\"+f+"^2x=1-\\left("+G+"\\right)^2="+E('1-(a/b)^2')+"$.","Donc $\\"+f+" x="+E(q)+"$ ou $\\"+f+" x="+E('-'+q)+"$.","Comme $x\\in"+QI+"$, $\\"+f+" x{{if:s>0|\\geqslant|\\leqslant}}0$ : $\\"+f+" x="+coul(E('s*'+q))+"$."],
     PY+". Le signe se lit sur le quart de cercle où se trouve le point.",dr,cond)
P1=({'b':'5|13|17|25','a':'1..b!cd(b)'},['round(sqrt(b^2-a^2))^2=b^2-a^2']); P2=({'b':'3..9','a':'1..b!cd(b)'},['mod(b^2-a^2,4)!=0','mod(b^2-a^2,9)!=0','mod(b^2-a^2,25)!=0','mod(b^2-a^2,49)!=0'])
for i,(f,g,n) in enumerate([('cos','sin','trouver-cos-x'),('sin','cos','trouver-sin-x')]):
    M(D,'O13%s-%s'%('ab'[i],n),"Calculer cos x ou sin x quand on connaît l'autre : cas %d"%(i+1),"Trouver %s x."%f,'S',305,2,90,[o13(f,g,*P1,{'k':2+i,'b':5,'a':3}),o13(f,g,*P2,{'k':4-i,'b':3,'a':2})])

# O14 — retrouver le réel
def nor(e,princ): return '12-mod(12-(%s),24)'%e if princ else 'mod(%s,24)'%e
def o14(princ,vals,dr,axe=False):
    I_=PRINC if princ else TOUR; p=lambda e:E('(%s)*\\pi/12'%nor(e,princ))
    er=[(p('-n'),'Signe du sinus',"Vérifie le signe du sinus : le point est-il au-dessus ou en dessous de l'axe des abscisses ?"),(p('12-n'),'Signe du cosinus',"Vérifie le signe du cosinus : le point est-il à droite ou à gauche de l'axe des ordonnées ?"),
        (E('({{if:n>0|n-24|n+24}})*\\pi/12'),'Autre intervalle',"Ce réel a bien ce cosinus et ce sinus, mais il n'est pas dans $"+I_+"$."),(p('6-n'),'Cosinus et sinus échangés',"Le cosinus est l'abscisse du point, le sinus est son ordonnée : tu les as échangés.")]
    if axe: er=[er[2],(p('n+12'),'Point opposé',"Vérifie le signe : ce réel est celui du point diamétralement opposé."),er[3]]
    return V("Le réel $x$ de $"+I_+"$ tel que $\\cos x="+c_()+"$ et $\\sin x="+s_()+"$ est $?$.",{'n':vals},[B(pi('n',12),*er)],
     ["On place le point de coordonnées $\\left("+c_()+"\\,;"+s_()+"\\right)$ sur le cercle.",trig('preset: custom','angles: {{if:mod(n,12)==0|{{eval:n/12}}*pi|{{eval:n/gcd(abs(n),12)}}*pi/{{eval:12/gcd(abs(n),12)}}}}','mesures: '+('principales' if princ else '0-2pi'),'projections: true'),"Dans $"+I_+"$, il est associé au réel $"+coul(pi('n',12))+"$."],
     "Place le point dont l'abscisse est $\\cos x$ et l'ordonnée $\\sin x$. Les signes disent dans quel quart de cercle il se trouve.",{'n':dr})
T14="Trouver un réel dont on connaît le cosinus et le sinus : cas %d"
M(D,'O14a-reponse-entre-moins-pi-et-pi',T14%1,"Réponse dans ]−π ; π].",'S',410,2,60,[o14(True,'2|4|8|10|-2|-4|-8|-10',-10),o14(True,'3|9|-3|-9',-9) if 0 else o14(True,'3|9|-3|-9',9),o14(True,'6|-6|12',-6,True)])
M(D,'O14b-reponse-entre-0-et-2-pi',T14%2,"Réponse dans [0 ; 2π[.",'S',410,2,60,[o14(False,'2|4|8|10|14|16|20|22',20),o14(False,'3|9|15|21',9),o14(False,'6|12|18',18,True)])
