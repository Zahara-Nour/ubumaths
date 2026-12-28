from lib import *
import lib
# Groupe 3 : encadrer une solution et s'en servir (objectifs 10 à 13, 11 modèles)
# α n'est pas lu comme borne d'une réponse « intervalles » : choix d'intervalles à la place ; il l'est dans un tableau.
lib.SHARED={'cleanCoefficients':True,'blankDefaults':{'acceptDecimal':True}}
D='tspe-objectifs-continuite-encadrer'
N=" > encadrement d'une solution"
P='TSPE-431'
def table(xs,ys): return "| $x$ | $f(x)$ |\n|---|---|\n"+'\n'.join('| $%s$ | $%s$ |'%z for z in zip(xs,ys))
dec=lambda e:'{{eval:%s;d}}'%e
def rnd(e,n): return dec('round((%s)*%d)/%d'%(e,n,n))
ALPHA="$?<\\alpha<?$"
IMG="C'est une valeur de $f(x)$ : $\\alpha$ est une valeur de $x$."
H10="Cherche dans la colonne $f(x)$ entre quelles valeurs passe le nombre cherché, puis lis les valeurs de $x$ sur les mêmes lignes."
# O10 : x en dixièmes, première ligne n/10, solution entre les lignes j et j+1
def o10(expr,sens,F_,vs,draw,phrase='continue et strictement %s'):
    X=lambda i:'(n+%s)/10'%i
    f=lambda i:F_.replace('X',X(i))
    return V("La fonction $f$ définie sur $%s$ par $f(x)=%s$ est continue et strictement %s. Voici quelques valeurs, arrondies au centième.\n\n"%(vs.pop('dom'),expr,sens)+table([dec(X(i)) for i in range(6)],[rnd(f(i),100) for i in range(6)])
      +"\n\nL'équation $f(x)={{eval:K/10;d}}$ a une unique solution $\\alpha$. L'encadrement de $\\alpha$ le plus précis donné par ce tableau est :\n\n"+ALPHA,
      {**vs,'j':'1..3','K':'eval:round(5*((%s)+(%s)))'%(f('j'),f('j+1'))},
      [B(dec(X('j')),(dec(X('j+1')),'Encadrement décalé',"C'est la borne de droite : l'encadrement commence une ligne plus haut."),(rnd(f('j'),100),'Image',IMG)),
       B(dec(X('j+1')),(dec(X('j')),'Encadrement décalé',"C'est la borne de gauche : l'encadrement finit une ligne plus bas."),(rnd(f('j+1'),100),'Image',IMG))],
      ["Le nombre ${{eval:K/10;d}}$ est compris entre $f("+dec(X('j'))+")\\approx "+rnd(f('j'),100)+"$ et $f("+dec(X('j+1'))+")\\approx "+rnd(f('j+1'),100)+"$.",
       "$f$ est continue et strictement %s, donc $"%sens+dec(X('j'))+"<\\alpha<"+dec(X('j+1'))+"$."],H10,draw)
Q10="Encadrer une solution avec un tableau de valeurs : cas "
RR='\\mathbb{R}'
M(D,'O10a-fonction-croissante',Q10+'1',"Fonction croissante, f(x) = k avec k non nul.",N,P,1,75,[
 o10('x^3+{{p}}x','croissante','(X)^3+p*X',{'dom':RR,'n':'10..18','p':'1..3'},{'n':12,'p':2,'j':2}),
 o10('\\mathrm{e}^x+{{p}}x','croissante','exp(X)+p*X',{'dom':RR,'n':'2..15','p':'2..4'},{'n':8,'p':2,'j':2})])
M(D,'O10b-fonction-decroissante',Q10+'2',"Fonction décroissante.",N,P,1,75,[
 o10('{{c}}-x^3','décroissante','c-(X)^3',{'dom':RR,'n':'10..16','c':'5..12'},{'n':12,'c':9,'j':2}),
 o10('\\dfrac{ {{c}} }{x}-x','décroissante','c/(X)-X',{'dom':'\\left]0\\,;+\\infty\\right[','n':'10..18','c':'3..8'},{'n':12,'c':5,'j':2})])
# f(x) = p x²(6 − x) + q : 0, 5, 16, 27, 32, 25, 0 (à p près), maximum en 4
G=[0,5,16,27,32,25,0]
def o10c(gauche):
    seuil=lambda b:'(1+sign(g-%d))/2'%b
    j='eval:'+('+'.join(seuil(b) for b in (5,16,27)) if gauche else '4+(1+sign(25-g))/2')
    autre='(4+(1+sign(25-g))/2)' if gauche else '('+'+'.join(seuil(b) for b in (5,16,27))+')'
    I='\\left[0\\,;4\\right]' if gauche else '\\left[4\\,;6\\right]'
    ot="C'est l'autre solution de l'équation : ici, $\\alpha$ est dans $"+I+"$."
    return V("La fonction $f$ est continue sur $\\left[0\\,;6\\right]$, strictement croissante sur $\\left[0\\,;4\\right]$ et strictement décroissante sur $\\left[4\\,;6\\right]$. Voici quelques valeurs.\n\n"+table(range(7),['{{eval:%d*p+q}}'%v for v in G])
      +"\n\nL'équation $f(x)={{k}}$ a une unique solution $\\alpha$ dans $"+I+"$. L'encadrement de $\\alpha$ le plus précis donné par ce tableau est :\n\n"+ALPHA,
      {'p':'1..2','q':'-9..9','g':'2|3|8|10|12|19|22|24|28|30','k':'eval:p*g+q','j':j},
      [B('{{j}}',('{{eval:%s}}'%autre,'Autre solution',ot),('{{eval:j+1}}','Encadrement décalé',"C'est la borne de droite : l'encadrement commence une ligne plus haut.")),
       B('{{eval:j+1}}',('{{eval:%s+1}}'%autre,'Autre solution',ot),('{{j}}','Encadrement décalé',"C'est la borne de gauche : l'encadrement finit une ligne plus bas."))],
      ["Dans $"+I+"$, on ne regarde que les lignes de $x="+('0$ à $x=4$' if gauche else '4$ à $x=6$')+".","${{k}}$ y est compris entre deux valeurs qui se suivent, pour $x={{j}}$ et $x={{eval:j+1}}$ : ${{j}}<\\alpha<{{eval:j+1}}$."],
      "Deux solutions en tout : ne garde que les lignes du tableau qui correspondent à l'intervalle donné.",{'p':1,'q':3,'g':12})
M(D,'O10c-monte-puis-descend',Q10+'3',"Fonction qui monte puis descend, solution d'un intervalle donné.",N,P,2,75,[o10c(True),o10c(False)])
# O11
Q11="Trouver l'arrondi d'une solution : cas "
H11="Arrondir au dixième, c'est choisir le dixième le plus proche : de quel côté du milieu se trouve $\\alpha$ ?"
def o11a(expr,sens,F_,vs,draw):
    X=lambda i:'(10*t+2+%s)/100'%i
    f=lambda i:F_.replace('X',X(i))
    r='(t+(1+sign(2*j-5))/2)/10'; a='(t+(1-sign(2*j-5))/2)/10'
    return V("La fonction $f$ définie sur $%s$ par $f(x)=%s$ est continue et strictement %s. Voici quelques valeurs, arrondies au millième.\n\n"%(vs.pop('dom'),expr,sens)+table([dec(X(i)) for i in range(7)],[rnd(f(i),1000) for i in range(7)])
      +"\n\nL'équation $f(x)={{eval:K/100;d}}$ a une unique solution $\\alpha$. L'arrondi de $\\alpha$ au dixième est $?$.",
      {**vs,'j':'0..5','K':'eval:round(50*((%s)+(%s)))'%(f('j'),f('j+1'))},
      [B(dec(r),(dec(a),'Mauvais dixième',"Compare $\\alpha$ au milieu des deux dixièmes qui l'entourent."),(dec(X('j')),'Borne au lieu de l\'arrondi',"C'est une borne de l'encadrement au centième : il reste à arrondir au dixième."))],
      ["Dans le tableau, ${{eval:K/100;d}}$ est compris entre $f("+dec(X('j'))+")$ et $f("+dec(X('j+1'))+")$ : $"+dec(X('j'))+"<\\alpha<"+dec(X('j+1'))+"$.","$\\alpha$ est {{if:j<3|plus petit|plus grand}} que {{if:j==2|ou égal à }}le milieu $"+dec('(2*t+1)/20')+"$ : son arrondi au dixième est $"+dec(r)+"$."],H11,draw)
M(D,'O11a-tableau-plus-fin',Q11+'1',"À partir d'un tableau de valeurs plus fin.",N,P,2,90,[
 o11a('x^3+{{p}}x','croissante','(X)^3+p*X',{'dom':RR,'t':'10..18','p':'1..3'},{'t':13,'p':2,'j':4}),
 o11a('{{c}}-x^3','décroissante','c-(X)^3',{'dom':RR,'t':'11..18','c':'5..12'},{'t':13,'c':9,'j':1})])
def o11b(u,mot):
    m='(2*t+1)/%d'%(2*u)
    r='(t+(1-w*s)/2)/%d'%u; a='(t+(1+w*s)/2)/%d'%u
    return V("Une fonction $f$ est continue et strictement {{if:w>0|croissante|décroissante}} sur $\\mathbb{R}$. L'équation $f(x)={{k}}$ a une unique solution $\\alpha$, et $"+dec('t/%d'%u)+"<\\alpha<"+dec('(t+1)/%d'%u)+"$.\n\nOn calcule $f("+dec(m)+")\\approx "+dec('(100*k+s*h)/100')+"$.\n\nL'arrondi de $\\alpha$ au "+mot+" est $?$.",
      {'t':'11..38' if u==10 else '111..389','w':'1|-1','s':'1|-1','k':'1..9;±','h':'4..30'},
      [B(dec(r),(dec(a),'Mauvaise moitié',"Compare $f$ au milieu et ${{k}}$, sans oublier que $f$ est {{if:w>0|croissante|décroissante}}."),(dec(m),'Milieu',"C'est le milieu de l'encadrement, pas un arrondi au "+mot+"."))],
      ["$f("+dec(m)+")$ est {{if:s>0|plus grand|plus petit}} que ${{k}}=f(\\alpha)$, et $f$ est {{if:w>0|croissante|décroissante}} : $\\alpha$ est {{if:w*s>0|plus petit|plus grand}} que $"+dec(m)+"$.","L'arrondi au "+mot+" est donc $"+dec(r)+"$."],
      "Compare $f(\\alpha)={{k}}$ à la valeur calculée au milieu, puis sers-toi du sens de variation.",{'t':13 if u==10 else 134,'w':-1,'s':1,'k':2,'h':12},["mod(t,10) != 9","mod(t,10) != 0"])
M(D,'O11b-signe-au-milieu',Q11+'2',"À partir de la valeur au milieu de l'encadrement.",N,P,2,60,[o11b(10,'dixième'),o11b(100,'centième')])
# O12
HA='$\\left]-\\infty\\,;\\alpha\\right[$'; HB='$\\left]\\alpha\\,;+\\infty\\right[$'
SGN="```variation\nvariable: x\ndomain: -inf, \\alpha, +inf\n\nsign: f(x)\n  -inf,\\alpha: ?%s\n  \\alpha: ?z\n  \\alpha,+inf: ?%s\n```"
def o12a(txt,g,d,steps,hint):
    v=V(txt+"\n\nComplète le tableau de signes de $f(x)$.\n\n"+SGN%(g,d),{},[B(''),B(''),B('')],steps,hint,{},justes=[g,'z',d],extra=[("Signes échangés",[d,'z',g]),("Même signe des deux côtés",[g,'z',g])])
    return v
UA="L'équation $f(x)=0$ a une unique solution $\\alpha$ dans $\\mathbb{R}$."
M(D,'O12a-tableau-de-signes',"Compléter le tableau de signes d'une fonction qui s'annule en α","À partir des variations et de la solution de f(x) = 0.",N,P,1,60,[
 o12a("La fonction $f$ est continue et strictement croissante sur $\\mathbb{R}$. "+UA,'-','+',["$f$ est croissante : pour $x<\\alpha$, $f(x)<f(\\alpha)$, donc $f(x)<0$.","Pour $x>\\alpha$, $f(x)>f(\\alpha)$, donc $f(x)>0$."],"$f(\\alpha)=0$ : que peut-on dire de $f(x)$ quand $x$ est plus petit que $\\alpha$ ?"),
 o12a("La fonction $f$ est continue et strictement décroissante sur $\\mathbb{R}$. "+UA,'+','-',["$f$ est décroissante : pour $x<\\alpha$, $f(x)>f(\\alpha)$, donc $f(x)>0$.","Pour $x>\\alpha$, $f(x)<f(\\alpha)$, donc $f(x)<0$."],"$f(\\alpha)=0$ : que peut-on dire de $f(x)$ quand $x$ est plus petit que $\\alpha$ ?"),
 o12a("Voici le tableau de variations d'une fonction $f$ continue sur $\\mathbb{R}$.\n\n```variation\nvariable: x\ndomain: -inf, 1, +inf\n\nvariation: f(x)\n  -inf: -1, top\n  1: -4, bottom\n  +inf: +inf, top\n```\n\n"+UA,'-','+',["Sur $\\left]-\\infty\\,;1\\right]$, $f(x)$ reste plus petit que $-1$ : $f(x)<0$, et $\\alpha>1$.","Après $1$, $f$ est croissante et s'annule en $\\alpha$ : $f(x)<0$ avant $\\alpha$, $f(x)>0$ après."],"Sur la première flèche, $f(x)$ peut-il être positif ?")])
Q12="Trouver le signe d'une fonction à partir de la solution de f(x) = 0 : cas "
def sg(o): return "\n\nOn a $f(x){{if:g==1|>|<}}0$ pour $x$ dans :\n\n"+choix(o)
H12="$f(\\alpha)=0$. De quel côté de $\\alpha$ les valeurs de $f$ sont-elles plus grandes que $0$ ?"
def o12b(e,vs,sens,der):
    c=sens=='croissante'; ok='{{g}}' if c else '{{eval:1-g}}'; no='{{eval:1-g}}' if c else '{{g}}'
    return V("Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)="+e+"$. On admet que l'équation $f(x)=0$ a une unique solution $\\alpha$."+sg([HA,HB,'$\\left]0\\,;+\\infty\\right[$','$\\mathbb{R}\\setminus\\left\\{\\alpha\\right\\}$']),
      {**vs,'g':'0|1'},[B(ok,(no,'Sens de variation',"Étudie le sens de variation de $f$ : de ce côté de $\\alpha$, le signe est l'autre."),('2','0 à la place de α',"$f$ s'annule en $\\alpha$, pas en $0$ : le signe change en $\\alpha$."),('3','Même signe partout',"$f$ est strictement monotone : son signe change en $\\alpha$."))],
      ["$f'(x)="+der+"$ : $f$ est strictement "+sens+".","$f(\\alpha)=0$, donc $f(x)<0$ "+("avant $\\alpha$ et $f(x)>0$ après." if c else "après $\\alpha$ et $f(x)>0$ avant.")],"Trouve d'abord le sens de variation de $f$.",{})
M(D,'O12b-fonction-monotone',Q12+'1',"Fonction strictement monotone.",N,P,2,75,[
 o12b('x^3+{{p}}x-{{q}}',{'p':'1..6','q':'1..9'},'croissante','3x^2+{{p}}>0'),
 o12b('{{q}}-{{p}}x-x^3',{'p':'2..6','q':'1..9'},'décroissante','-{{p}}-3x^2<0'),
 o12b('\\mathrm{e}^x+{{p}}x-{{q}}',{'p':'2..6','q':'2..9'},'croissante','\\mathrm{e}^x+{{p}}>0')])
hi='{{if:w>0|top|bottom}}'; lo='{{if:w>0|bottom|top}}'; pinf='{{if:w>0|+inf|-inf}}'
def o12c(droite):
    a=[('{{l}}',hi),('{{m}}',lo),(pinf,hi)]
    if not droite: a=a[::-1]
    t="```variation\nvariable: x\ndomain: -inf, {{c}}, +inf\n\nvariation: f(x)\n"+'\n'.join('  %s: %s, %s'%(x,v,p) for x,(v,p) in zip(['-inf','{{c}}','+inf'],a))+"\n```"
    s='+' if droite else '-'; o='-' if droite else '+'
    VA="Tu as regardé le sens des flèches. Le signe de $f(x)$ se lit en comparant ses valeurs à $0$."
    return V("Voici le tableau de variations d'une fonction $f$ continue sur $\\mathbb{R}$. L'équation $f(x)=0$ a une unique solution $\\alpha$.\n\n"+t+sg([HA,HB,'$\\left]{{c}}\\,;+\\infty\\right[$','$\\left]-\\infty\\,;{{c}}\\right[$']),
      {'c':'-5..5','w':'1|-1','g':'0|1','p':'1..3','q':'1..5','l':'eval:-w*p','m':'eval:-w*(p+q)'},
      [B('{{eval:(1%sw*(2*g-1))/2}}'%s,('{{eval:(1%sw*(2*g-1))/2}}'%o,'Côtés échangés',"De ce côté de $\\alpha$, les valeurs de $f$ sont de l'autre signe."),('2','Variations et signe confondus',VA),('3','Variations et signe confondus',VA))],
      ["La flèche entre ${{l}}$ et ${{m}}$ ne contient que des valeurs {{if:w>0|négatives|positives}} : $f$ ne s'y annule pas.","$\\alpha$ est donc "+('après' if droite else 'avant')+" ${{c}}$. $f(x)$ est {{if:w>0|négatif|positif}} "+('avant' if droite else 'après')+" $\\alpha$ et {{if:w>0|positif|négatif}} "+('après' if droite else 'avant')+"."],
      "Sur quelle flèche se trouve $\\alpha$ ? Quel est le signe des valeurs sur l'autre flèche ?",{})
M(D,'O12c-fonction-non-monotone',Q12+'2',"Fonction non monotone qui s'annule une seule fois.",N,P,2,75,[o12c(True),o12c(False)])
def o12d(der,s,I,A,B_,pos):
    CH=choix(["décroissante sur "+A+" et croissante sur "+B_,"croissante sur "+A+" et décroissante sur "+B_,"croissante sur "+I,"décroissante sur "+I])
    T="$g$ s'annule en $\\alpha$ en changeant de signe : $f'(x)$ aussi, donc $f$ change de sens de variation."
    return V("Une fonction $g$ est continue et strictement {{if:w>0|croissante|décroissante}} sur "+I+", et $g(\\alpha)=0$. Une fonction $f$ est dérivable sur "+I+", avec $f'(x)="+der+"$.\n\nAlors $f$ est :\n\n"+CH,
      {'w':'1|-1'},[B('{{eval:(1-(%d)*w)/2}}'%s,('{{eval:(1+(%d)*w)/2}}'%s,'Signe de la dérivée',"Trouve le signe de $g(x)$ avant $\\alpha$, puis celui de $f'(x)$."),('2','Variations de g',T),('3','Un seul sens',T))],
      ["$g(\\alpha)=0$ et $g$ est {{if:w>0|croissante|décroissante}} : $g(x)$ est {{if:w>0|négatif|positif}} avant $\\alpha$ et {{if:w>0|positif|négatif}} après.",pos,"$f$ est donc {{if:%d*w>0|décroissante puis croissante|croissante puis décroissante}}."%s],
      "Cherche le signe de $g(x)$ de chaque côté de $\\alpha$, puis celui de $f'(x)$.",{})
RI='$\\mathbb{R}$'; RA='$\\left]-\\infty\\,;\\alpha\\right]$'; RB='$\\left[\\alpha\\,;+\\infty\\right[$'; R0_='$\\left]0\\,;+\\infty\\right[$'; ZA='$\\left]0\\,;\\alpha\\right]$'
M(D,'O12d-variations-avec-fonction-auxiliaire',Q12+'3',"La dérivée de f a le signe de g : en déduire les variations de f.",N,P,3,90,[
 o12d('\\mathrm{e}^x\\,g(x)',1,RI,RA,RB,"$\\mathrm{e}^x>0$, donc $f'(x)$ a le même signe que $g(x)$."),
 o12d('\\dfrac{g(x)}{x^2}',1,R0_,ZA,RB,"$x^2>0$, donc $f'(x)$ a le même signe que $g(x)$."),
 o12d('-\\dfrac{g(x)}{x^2}',-1,R0_,ZA,RB,"$x^2>0$, donc $f'(x)$ est du signe contraire de $g(x)$.")])
# O13
Q13="Trouver à quel moment un seuil est atteint : cas "
H13="Avec le tableau de valeurs de ta calculatrice, au pas de $1$, compare chaque valeur au seuil."
M(D,'O13a-grandeur-monotone',Q13+'1',"Grandeur qui ne fait que monter ou descendre.",N,P,2,150,[
 V("On sort un café du percolateur. Sa température, en degrés Celsius, au bout de $t$ minutes est $T(t)=20+60\\,\\mathrm{e}^{-0{,}0{{r}}t}$. On admet que $T$ est continue et strictement décroissante sur $\\left[0\\,;+\\infty\\right[$.\n\nAvec la calculatrice : si on relève la température toutes les minutes, elle est inférieure à ${{k}}$ °C pour la première fois au bout de $?$ minutes.",
  {'r':'3..9','n':'4..14','k':'eval:round(20+60*exp(-r*(2*n-1)/200))'},
  [B('{{n}}',('{{eval:n-1}}','Une minute trop tôt',"Au bout de ce temps, la température est encore au-dessus du seuil."),('{{eval:n+1}}','Une minute trop tard',"Une minute plus tôt, la température est déjà sous le seuil."))],
  ["$T({{eval:n-1}})\\approx "+rnd('20+60*exp(-r*(n-1)/100)',10)+"$ et $T({{n}})\\approx "+rnd('20+60*exp(-r*n/100)',10)+"$ : le seuil ${{k}}$ est franchi entre ces deux instants.","$T$ est strictement décroissante : la première minute où la température est inférieure à ${{k}}$ °C est la ${{n}}$e."],H13,{'r':5,'n':8},
  ["20+60*exp(-r*(n-1)/100)-k > 0","k-20-60*exp(-r*n/100) > 0"]),
 V("Dans un laboratoire, le nombre de bactéries d'une culture au bout de $t$ heures est $N(t)={{z}}\\,\\mathrm{e}^{0{,}{{r}}t}$. On admet que $N$ est continue et strictement croissante sur $\\left[0\\,;+\\infty\\right[$.\n\nAvec la calculatrice : si on compte les bactéries toutes les heures, leur nombre dépasse ${{k}}$ pour la première fois au bout de $?$ heures.",
  {'z':'100|200|300|500','r':'2..5','n':'4..9','k':'eval:10*round(z*exp(r*(2*n-1)/20)/10)'},
  [B('{{n}}',('{{eval:n-1}}','Une heure trop tôt',"Au bout de ce temps, le nombre de bactéries est encore sous le seuil."),('{{eval:n+1}}','Une heure trop tard',"Une heure plus tôt, le seuil est déjà dépassé."))],
  ["$N({{eval:n-1}})\\approx {{eval:round(z*exp(r*(n-1)/10))}}$ et $N({{n}})\\approx {{eval:round(z*exp(r*n/10))}}$ : le seuil ${{k}}$ est franchi entre ces deux instants.","$N$ est strictement croissante : le seuil est dépassé pour la première fois au bout de ${{n}}$ heures."],H13,{'z':200,'r':3,'n':6},
  ["k-z*exp(r*(n-1)/10) > 0","z*exp(r*n/10)-k > 0"])])
def racine(f,k,a,b):
    s=f(a)<k
    for _ in range(80):
        m=(a+b)/2
        if (f(m)<k)==s: a=m
        else: b=m
    return a
def o13b(txt,f,k,mx,fin,unite,mot):
    a,b=racine(f,k,0,mx),racine(f,k,mx,fin)
    A,Z,L=round(10*a),round(10*b),round(10*(b-a)); assert L==Z-A and all(abs(10*x%1-.5)>.05 for x in (a,b)),(a,b)
    d=lambda n:dec('%d/10'%n); t=lambda x:('%.2f'%x).replace('.','{,}')
    return V(txt+"\n\nAvec la calculatrice, donne les arrondis au dixième.\n\nPremier instant où "+mot+" : $t\\approx ?$\n\nDeuxième instant : $t\\approx ?$\n\nDurée pendant laquelle le seuil est dépassé : environ $?$ "+unite+".",{},
      [B(d(A),(d(Z),'Deuxième instant',"C'est le deuxième instant : cherche d'abord avant le maximum.")),B(d(Z),(d(A),'Premier instant',"C'est le premier instant : cherche maintenant après le maximum.")),
       B(d(L),(d(Z),'Durée depuis le départ',"La durée se compte à partir du premier instant, pas à partir de $0$."),(d(A+Z),'Somme',"La durée est l'écart entre les deux instants : soustrais."))],
      ["Avant le maximum, la grandeur est continue et strictement croissante : elle atteint le seuil une seule fois, pour $t\\approx %s$."%t(a),"Après le maximum, elle est strictement décroissante : elle le retrouve une seule fois, pour $t\\approx %s$."%t(b),"Entre ces deux instants, le seuil est dépassé : la durée est d'environ $%s-%s\\approx "%(t(b),t(a))+d(L)+"$ "+unite+"."],
      "Avant le maximum, puis après : une solution de chaque côté. Resserre ton tableau de valeurs autour de chacune.",{})
ex=math.exp
M(D,'O13b-grandeur-qui-monte-puis-descend',Q13+'2',"Grandeur qui monte puis descend : deux instants et une durée.",N,P,3,240,[
 o13b("Après la prise d'un médicament, sa concentration dans le sang, en mg/L, au bout de $t$ heures est $C(t)=12t\\,\\mathrm{e}^{-0{,}5t}$, pour $t\\in\\left[0\\,;12\\right]$. Elle augmente jusqu'à $t=2$, puis diminue. Le médicament est efficace quand la concentration dépasse $4$ mg/L.",lambda t:12*t*ex(-t/2),4,2,12,"heures","la concentration est égale à $4$ mg/L"),
 o13b("Pendant une crue, la hauteur d'eau d'une rivière, en mètres, au bout de $t$ jours est $H(t)=1+t^2\\,\\mathrm{e}^{-0{,}5t}$, pour $t\\in\\left[0\\,;15\\right]$. Elle augmente jusqu'à $t=4$, puis diminue. L'alerte est donnée quand la hauteur dépasse $2$ mètres.",lambda t:1+t*t*ex(-t/2),2,4,15,"jours","la hauteur est égale à $2$ mètres"),
 o13b("Un drone vole pendant $6$ minutes. Son altitude, en mètres, au bout de $t$ minutes est $h(t)=6t^2-t^3$, pour $t\\in\\left[0\\,;6\\right]$. Elle augmente jusqu'à $t=4$, puis diminue. On s'intéresse au moment où il vole à plus de $25$ mètres.",lambda t:6*t*t-t**3,25,4,6,"minutes","l'altitude est égale à $25$ mètres")])
