from objectifs_2de_reels_commun import *
import math
D='encadrer-arrondir'
B='Nombres et calculs > Décimaux : numération > '
EN,AR=B+'encadrement',B+'arrondis et ordres de grandeur'
SD={'blankDefaults':{'acceptDecimal':True},'cleanCoefficients':True}
ZO={'constraints':{'zeros':'off'}}
ec=("Bornes échangées","Tu as échangé les bornes : la plus petite va à gauche.")
pre=("Précision","Regarde l'écart demandé entre les deux bornes : compte les chiffres après la virgule.")
h24="L'écart entre les deux bornes est la précision demandée. Garde le bon nombre de chiffres après la virgule, puis cherche le décimal suivant."
A24="On donne $%s=%s\\ldots$ Donne son encadrement décimal à $10^{-{{n}} }$ près.\n\n$?<%s<?$"
def enc(sym,val,aff,vars,ex,v,neg=False,cond=()):
    """val : expression du nombre positif ; v : sa valeur"""
    n=ex['n']; lo=lambda k:'floor((%s)*10^(%s))/10^(%s)'%(val,k,k); hi=lambda k:'(floor((%s)*10^(%s))+1)/10^(%s)'%(val,k,k)
    fl=lambda k:math.floor(v*10**k)/10**k; cl=lambda k:(math.floor(v*10**k)+1)/10**k
    ev=lambda e:'{{eval:%s;d}}'%e
    if not neg: g,d,gc,dc,g1,d1,g1c,d1c=ev(lo('n')),ev(hi('n')),fl(n),cl(n),ev(lo('(n)-1')),ev(hi('(n)-1')),fl(n-1),cl(n-1)
    else: g,d,gc,dc,g1,d1,g1c,d1c=ev('-'+hi('n')),ev('-'+lo('n')),-cl(n),-fl(n),ev('-'+hi('(n)-1')),ev('-'+lo('(n)-1')),-cl(n-1),-fl(n-1)
    s=('-' if neg else '')+sym; r=lambda z:'%g'%z
    mn="Pour un nombre négatif, la borne de gauche est celle qui est la plus loin de zéro." if neg else ec[1]
    return V(A24%(s,('-' if neg else '')+aff,s),vars,ex,[(g,{},[(d,ec[0],mn,r(dc)),(g1,*pre,r(g1c))]),(d,{},[(g,ec[0],mn,r(gc)),(d1,*pre,r(d1c))])],[r(gc),r(dc)],
      ["À $10^{-{{n}} }$ près : les bornes ont ${{n}}$ chiffre{{if:n>1|s}} après la virgule et leur écart est $10^{-{{n}} }$.","$"+g+"<"+s+"<"+d+"$."+(" Plus un nombre négatif est loin de $0$, plus il est petit." if neg else "")],h24,cond)
RA={'N':'2|3|5|6|7|10|11','n':'2|3'}
fr='{{if:t==0|\\dfrac{2}{7}|{{if:t==1|\\dfrac{5}{3}|\\dfrac{9}{7}}}}}'; fv='(9*(t)^2-5*(t)+0)/1'
aff=lambda e:'{{eval:floor((%s)*10^5)/10^5;d}}'%e
sq='sqrt(N)'
def trio(neg):
    return [enc('\\sqrt{ {{N}} }',sq,aff(sq),RA,{'N':3,'n':2},math.sqrt(3),neg),
     enc('\\pi','\\pi',aff('\\pi'),{'n':'2|3|4'},{'n':2},math.pi,neg),
     enc('\\dfrac{ {{p}} }{ {{q}} }','(p)/(q)',aff('(p)/(q)'),{'q':'3|7|9|11','p':'1..20','n':'2|3'},{'q':7,'p':9,'n':2},9/7,neg,['gcd(p,q) == 1','p != q'])]
modele(D,'O24a-nombre-positif','Encadrer un nombre réel par deux décimaux : cas 1','Nombre positif, encadrement décimal à 10⁻ⁿ près.',EN,'2-421',trio(False),shared=SD,options=ZO)
modele(D,'O24b-nombre-negatif','Encadrer un nombre réel par deux décimaux : cas 2','Nombre négatif, encadrement décimal à 10⁻ⁿ près.',EN,'2-421',trio(True),shared=SD,options=ZO)
h24c="Cherche les deux carrés parfaits qui encadrent le nombre écrit sous la racine."
modele(D,'O24c-racine-entre-deux-entiers','Encadrer un nombre réel par deux décimaux : cas 3','Racine carrée entre deux entiers consécutifs.',EN,'2-253',[
 V("Encadre $\\sqrt{ {{N}} }$ par deux entiers consécutifs, sans la calculatrice.\n\n$?<\\sqrt{ {{N}} }<?$",{'k':'2..11','j':'1..22','N':'eval:(k)^2+(j)'},{'k':5,'j':5,'N':30},
  [('{{k}}',{},[('{{eval:(k)+1}}',*ec,'6'),('{{eval:(k)^2}}','Carrés donnés',"Tu as donné les carrés : il reste à prendre leurs racines carrées.",'25')]),('{{eval:(k)+1}}',{},[('{{k}}',*ec,'5'),('{{eval:((k)+1)^2}}','Carrés donnés',"Tu as donné les carrés : il reste à prendre leurs racines carrées.",'36')])],['5','6'],
  ["${{k}}^2={{eval:k^2}}$ et ${{eval:k+1}}^2={{eval:(k+1)^2}}$ : ${{eval:k^2}}<{{N}}<{{eval:(k+1)^2}}$.","La racine carrée garde l'ordre des nombres positifs : ${{k}}<\\sqrt{ {{N}} }<{{eval:k+1}}$."],h24c,['j <= 2*k']),
 V("Encadre $-\\sqrt{ {{N}} }$ par deux entiers consécutifs, sans la calculatrice.\n\n$?<-\\sqrt{ {{N}} }<?$",{'k':'2..11','j':'1..22','N':'eval:(k)^2+(j)'},{'k':5,'j':5,'N':30},
  [('{{eval:-(k)-1}}',{},[('{{eval:-(k)}}',*ec,'-5')]),('{{eval:-(k)}}',{},[('{{eval:-(k)-1}}',*ec,'-6')])],['-6','-5'],
  ["${{eval:k^2}}<{{N}}<{{eval:(k+1)^2}}$, donc ${{k}}<\\sqrt{ {{N}} }<{{eval:k+1}}$.","On prend les opposés, et l'ordre change : $-{{eval:k+1}}<-\\sqrt{ {{N}} }<-{{k}}$."],h24c,['j <= 2*k'])])
ma=("Mauvais sens","Regarde le chiffre qui suit le rang demandé : à partir de cinq, on arrondit au-dessus ; sinon, on garde.")
mr=("Mauvais rang","Relis le rang demandé et compte les chiffres après la virgule.")
h25="Repère le chiffre du rang demandé, puis regarde seulement le chiffre qui le suit."
rang={1:'au dixième',2:'au centième',3:'au millième'}
def arr(k):
    # x = u + g/1000 en unités du rang ; g de 1 à 999 ; h = 1 si g>=500
    vars={'u':'11..989' if k>1 else '11..499','g':'1..999','h':'eval:floor((g)/500)'}
    ex={'u':237,'g':681,'h':1}; X='{{eval:(1000*(u)+(g))/10^%d;d}}'%(k+3)
    r='{{eval:((u)+(h))/10^%d;d}}'%k; w='{{eval:((u)+1-(h))/10^%d;d}}'%k; o='{{eval:floor(((u)+(h))/10+0.5)/10^%d;d}}'%(k-1)
    q=lambda z,c=k:'%g'%(z/10**c)
    return V("Arrondis $"+X+"$ "+rang[k]+".\n\n$"+X+"\\approx ?$",vars,ex,[(r,{'precision':{'type':'decimal','digits':k}},[(w,*ma,q(237)),(o,*mr,q(24,k-1))])],[q(238)],
      ["Le chiffre qui suit le rang demandé est ${{eval:floor(g/100)}}$ : on "+"{{if:h==1|arrondit au-dessus|garde le chiffre du rang demandé}}.","$"+X+"\\approx "+r+"$."],h25,['mod(u,10) != 9','mod(u,10) != 0'])
modele(D,'O25a-decimal-au-rang-demande','Arrondir un nombre au rang demandé : cas 1','Nombre décimal, sans retenue.',AR,'2-254',[arr(1),arr(2),arr(3)],shared=SD,options=ZO)
h25b="Quand le chiffre du rang demandé est $9$ et qu'on arrondit au-dessus, il y a une retenue."
def ret(k,U,ux,ecr,rep):
    X='{{eval:(100*(u)-(z))/10^%d;d}}'%(k+2); q=lambda z,c:'%g'%(z/10**c)
    return V("Arrondis $"+X+"$ "+({0:"à l'unité"}|rang)[k]+".\n\n$"+X+"\\approx ?$",{**U,'z':'3..48'},{**ux,'z':4},[('{{eval:(u)/10^%d;d}}'%k,{'precision':{'type':'decimal','digits':k}},[('{{eval:((u)-1)/10^%d;d}}'%k,'Retenue oubliée',"Le chiffre qui suit est supérieur ou égal à cinq : on arrondit au-dessus, avec une retenue.",q(ux['u']-1,k))])],[rep],
      ["Le chiffre du rang demandé est $9$ et le suivant est ${{eval:floor((100-z)/10)}}$ : on arrondit au-dessus, avec une retenue.","$"+X+"\\approx "+ecr+"$."+(" On écrit les zéros : ils montrent le rang de l'arrondi." if k else "")],h25b)
modele(D,'O25b-avec-retenue','Arrondir un nombre au rang demandé : cas 2','Nombre décimal, avec retenue.',AR,'2-254',[
 ret(2,{'v':'2..60','u':'eval:10*(v)'},{'v':30,'u':300},'{{eval:floor((v)/10)}}{,}{{eval:mod(v,10)}}0','3{,}00'),ret(1,{'v':'2..60','u':'eval:10*(v)'},{'v':5,'u':50},'{{v}}{,}0','5{,}0'),ret(0,{'v':'2..30','u':'eval:10*(v)'},{'v':13,'u':130},'{{u}}','130')],shared=SD,options=ZO)
h25c="Calcule à la calculatrice, puis regarde le chiffre des millièmes."
def calcu(sym,val,vars,ex,v,cond=()):
    k=math.floor(v*100);h=math.floor(v*100+.5)-k; q=lambda z:'%g'%(z/100)
    F='floor((%s)*100)'%val; H='floor((%s)*100+0.5)'%val
    return V("Arrondis $"+sym+"$ au centième, à l'aide de la calculatrice.\n\n$"+sym+"\\approx ?$",vars,ex,[('{{eval:%s/100;d}}'%H,{'precision':{'type':'decimal','digits':2}},[('{{eval:(2*%s+1-%s)/100;d}}'%(F,H),*ma,q(k+1-h)),('{{eval:floor((%s)*10+0.5)/10;d}}'%val,*mr,'%g'%(math.floor(v*10+.5)/10))])],[q(k+h)],
      ["La calculatrice affiche ${{eval:floor((%s)*10^5)/10^5;d}}\\ldots$"%val,"Le chiffre des millièmes est ${{eval:floor((%s)*1000)-10*%s}}$ : $%s\\approx {{eval:%s/100;d}}$."%(val,F,sym,H)],h25c,cond)
modele(D,'O25c-a-la-calculatrice','Arrondir un nombre au rang demandé : cas 3','Racine carrée ou quotient, à la calculatrice.',AR,'2-254',[
 calcu('\\sqrt{ {{N}} }','sqrt(N)',{'N':'5|6|7|10|11|13|14|15|19|21|22|23|29|31|33|35|37|38'},{'N':7},math.sqrt(7)),
 calcu('\\dfrac{ {{p}} }{ {{q}} }','(p)/(q)',{'q':'7|13|17','p':'2|3|4|5|8|9|10|11|15|16|18|19|20'},{'q':7,'p':11},11/7)],shared=SD,options=ZO)
h26="Le premier chiffre significatif est le premier chiffre différent de $0$ en partant de la gauche."
def cs(n,exp,a,b,g,ch_,extra_err,exv):
    # x=(1000*u+g)/10^exp
    X='{{eval:(1000*(u)+(g))/10^(%d);d}}'%exp; U,G=exv;H=1 if G>=500 else 0;q=lambda z:'%g'%(z*1000/10**exp)
    er=[('{{eval:((u)+1-(h))*1000/10^(%d);d}}'%exp,*ma,q(U+1-H))]
    er+=extra_err(U+H) if extra_err else []
    return V("Arrondis $"+X+"$ à ${{n}}$ chiffres significatifs.\n\n$"+X+"\\approx ?$",{'n':str(n),'u':'%d..%d'%(a,b),'g':'%s'%g,'h':'eval:floor((g)/500)'},{'n':n,'u':U,'g':G,'h':H},[('{{eval:((u)+(h))*1000/10^(%d);d}}'%exp,{'precision':{'type':'significant','digits':n}},er)],[q(U+H)],
      ["Les zéros écrits au début ne comptent pas." if ch_ else "Tous les chiffres comptent ici, en partant de la gauche.","On garde ${{n}}$ chiffres significatifs, en regardant le suivant : $"+X+"\\approx {{eval:((u)+(h))*1000/10^(%d);d}}$."%exp],h26,['mod(u,10) != 9','mod(u,10) != 0'])
z=lambda exp,dg:lambda R:[('{{eval:floor(((u)+(h))/10+0.5)*10000/10^(%d);d}}'%exp,'Zéros comptés',"Les zéros du début ne sont pas des chiffres significatifs.",'%g'%(math.floor(R/10+.5)*10000/10**exp))]
modele(D,'O26a-arrondir-a-n-chiffres-significatifs','Donner un résultat avec le bon nombre de chiffres significatifs : cas 1','Arrondir un nombre à n chiffres significatifs.',AR,'2-254',[
 cs(2,6,12,98,'10..990',True,z(6,2),(34,560)),cs(3,5,112,988,'10..990',False,None,(456,730)),cs(3,7,112,988,'10..990',True,z(7,3),(235,470))],shared=SD,options=ZO)
AD="arrondi{} au nombre de chiffres significatifs adapté"
def tab(l): # liste -> {{if:m==..}}
    s=l[-1]
    for k in range(len(l)-2,-1,-1): s='{{if:m==%d|%s|%s}}'%(k,l[k],s)
    return s
fv=lambda z:z.replace('.','{,}')
def mes(txt,couples,op,dec,steps,lab,op2,msg,m0=0):
    def rd(v,d): return ('%.'+str(d)+'f')%(math.floor(v*10**d+.5)/10**d)
    def bon(a,b):
        v=op(float(a),float(b)); r=rd(v,dec)
        return abs((v*10**dec)%1-.5)>.02 and len(r.replace('.',''))==2 and r[-1]!='0' and rd(v,dec+1)[-1]!='0'
    rej=[c for c in couples if not bon(*c)]
    if rej: print('écartés',rej)
    couples=[c for c in couples if bon(*c)]; assert len(couples)>=4
    vs=[op(float(a),float(b)) for a,b in couples]; R=[rd(v,dec) for v in vs]; P=[rd(v,dec+1) for v in vs]
    def s2(v): e=1-int(math.floor(math.log10(v))); return ('%.'+str(max(e,0))+'f')%(math.floor(v*10**e+.5)/10**e)
    Q=[s2(op2(float(a),float(b))) for a,b in couples]
    return V(txt%(fv(tab([a for a,_ in couples])),fv(tab([b for _,b in couples]))),{'m':'0..%d'%(len(couples)-1)},{'m':m0},[(tab(R),{'precision':{'type':'significant','digits':2}},[(tab(Q),'Mauvaise opération',msg,Q[m0])])],[R[m0]],[s%fv(tab(P)) if '%s' in s else s for s in steps]+["La mesure la moins précise a deux chiffres significatifs : $"+lab+"\\approx "+fv(tab(R))+"$."],"Compte les chiffres significatifs de chaque mesure : le résultat en garde autant que la mesure la moins précise.")
modele(D,'O26b-mesure-physique','Donner un résultat avec le bon nombre de chiffres significatifs : cas 2',"Grandeur physique calculée à partir de deux mesures.",AR,'2-254',[
 mes("Une cycliste parcourt $%s$ km en $%s$ h.\n\nSa vitesse moyenne, "+AD.format('e')+", est $?$ km/h.",[('23.6','1.3'),('31.7','1.4'),('48.5','2.1'),('56.3','2.4'),('37.9','1.6')],lambda a,b:a/b,0,["On divise la distance par la durée : environ $%s$ km/h."],'v',lambda a,b:a*b,"Tu as multiplié : relis l'unité demandée, elle indique une division."),
 mes("Un robinet remplit un seau de $%s$ L en $%s$ min.\n\nSon débit, "+AD.format('')+", est $?$ L/min.",[('12.5','1.7'),('10.4','2.3'),('15.2','3.2'),('11.8','1.4'),('14.6','2.6')],lambda a,b:a/b,1,["On divise le volume par la durée : environ $%s$ L/min."],'D',lambda a,b:a*b,"Tu as multiplié : relis l'unité demandée, elle indique une division."),
 mes("Un objet a une masse de $%s$ g et un volume de $%s$ cm³.\n\nSa masse volumique, "+AD.format('e')+", est $?$ g/cm³.",[('24.3','8.9'),('61.5','7.8'),('35.6','4.7'),('18.4','6.7'),('52.9','6.1')],lambda a,b:a/b,1,["On divise la masse par le volume : environ $%s$ g/cm³."],'\\rho',lambda a,b:a*b,"Tu as multiplié : relis l'unité demandée, elle indique une division.")],delay=90,shared=SD,options=ZO)
modele(D,'O26c-longueur-ou-aire','Donner un résultat avec le bon nombre de chiffres significatifs : cas 3',"Longueur ou aire calculée à partir de mesures.",AR,'2-254',[
 mes("Un rectangle, mesuré à la règle, a pour longueur $%s$ cm et pour largeur $%s$ cm.\n\nSon aire, "+AD.format('e')+", est $?$ cm².",[('4.2','3.6'),('5.7','2.4'),('8.3','6.1'),('7.4','3.3'),('9.2','4.8')],lambda a,b:a*b,0,["On multiplie la longueur par la largeur : environ $%s$ cm²."],'\\mathcal{A}',lambda a,b:2*(a+b),"Tu as calculé le périmètre : on demande l'aire."),
 mes("Dans un triangle rectangle, les côtés de l'angle droit mesurent $%s$ cm et $%s$ cm.\n\nLa longueur de l'hypoténuse, "+AD.format('e')+", est $?$ cm.",[('2.3','4.1'),('3.4','5.2'),('2.8','6.7'),('4.6','5.9'),('1.7','3.8')],lambda a,b:math.hypot(a,b),1,["D'après le théorème de Pythagore, l'hypoténuse mesure environ $%s$ cm."],'L',lambda a,b:a+b,"On n'additionne pas les longueurs : on utilise le théorème de Pythagore."),
 mes("Un triangle a une base de $%s$ cm et une hauteur de $%s$ cm.\n\nSon aire, "+AD.format('e')+", est $?$ cm².",[('7.2','5.3'),('6.4','8.6'),('9.7','4.5'),('8.1','6.8'),('5.9','7.3')],lambda a,b:a*b/2,0,["On multiplie la base par la hauteur et on divise par $2$ : environ $%s$ cm²."],'\\mathcal{A}',lambda a,b:a*b,"Tu as oublié de diviser par deux : c'est l'aire du rectangle.")],delay=90,shared=SD,options=ZO)
OG="Sans calculatrice, un ordre de grandeur de $%s$ est :\n\n"
h27="Remplace chaque nombre par un nombre proche avec un seul chiffre significatif, puis calcule de tête."
def og(e,vars,ex,opts,steps,h=h27,cond=(),m=None):
    m=m or ["Le résultat est dix fois trop grand : vérifie la place de la virgule.","Le résultat est dix fois trop petit : vérifie la place de la virgule.","Le résultat est cent fois trop grand : vérifie la place de la virgule."]
    l=["Dix fois trop grand","Dix fois trop petit","Cent fois trop grand"] if len(set(m))==3 and 'dix' in m[0] else ["Exposants","Exposants ou nombres","Nombres"]
    return V(OG%e+ch(*['$'+o+'$' for o in opts],melanger=True),vars,ex,[('0',{},[(str(j+1),l[j],m[j],str(j+1)) for j in range(3)])],['0'],steps,h,cond)
ab={'a':'2..9','b':'2..9','dx':'3..19','dy':'1..4'}
modele(D,'O27a-produit','Donner un ordre de grandeur : cas 1','Un produit.',AR,'2-502',[
 og('{{eval:(100*(a)-(dx))/10;d}}\\times {{eval:(100*(b)+10*(dy))/1000;d}}',ab,{'a':5,'b':2,'dx':13,'dy':1},['{{eval:a*b}}','{{eval:10*a*b}}','{{eval:a*b/10;d}}','{{eval:100*a*b}}'],["On remplace par ${{eval:10*a}}\\times {{eval:b/10;d}}$.","${{eval:10*a}}\\times {{eval:b/10;d}}={{eval:a*b}}$."]),
 og('{{eval:100*(a)+(dx)}}\\times {{eval:(100*(b)-10*(dy))/10;d}}',ab,{'a':3,'b':4,'dx':12,'dy':2},['{{eval:1000*a*b}}','{{eval:10000*a*b}}','{{eval:100*a*b}}','{{eval:100000*a*b}}'],["On remplace par ${{eval:100*a}}\\times {{eval:10*b}}$.","${{eval:100*a}}\\times {{eval:10*b}}={{eval:1000*a*b}}$."])])
modele(D,'O27b-quotient','Donner un ordre de grandeur : cas 2','Un quotient.',AR,'2-502',[
 og('\\dfrac{ {{eval:(100*(b)*(k)+(dx))/10;d}} }{ {{eval:(100*(b)-10*(dy))/1000;d}} }',{'b':'2..5','k':'2|3|4','dx':'3..19','dy':'1|2'},{'b':2,'k':3,'dx':13,'dy':1},['{{eval:100*k}}','{{eval:1000*k}}','{{eval:10*k}}','{{eval:10000*k}}'],["On remplace par $\\dfrac{ {{eval:10*b*k}} }{ {{eval:b/10;d}} }$.","Diviser par ${{eval:b/10;d}}$, c'est diviser par ${{b}}$ puis multiplier par $10$ : ${{eval:100*k}}$."]),
 og('\\dfrac{ {{eval:1000*(b)*(k)-10*(dx)}} }{ {{eval:(100*(b)+10*(dy))/10;d}} }',{'b':'2..5','k':'2|3|4','dx':'3..19','dy':'1|2'},{'b':3,'k':2,'dx':13,'dy':1},['{{eval:100*k}}','{{eval:1000*k}}','{{eval:10*k}}','{{eval:10000*k}}'],["On remplace par $\\dfrac{ {{eval:1000*b*k}} }{ {{eval:10*b}} }$.","$\\dfrac{ {{eval:1000*b*k}} }{ {{eval:10*b}} }={{eval:100*k}}$."])])
h27c="Calcule séparément avec les nombres écrits devant et avec les puissances de $10$."
mm="Vérifie le calcul sur les nombres écrits devant les puissances de dix."
modele(D,'O27c-puissances-de-10','Donner un ordre de grandeur : cas 3','Écritures avec des puissances de 10.',AR,'2-502',[
 og('\\left({{eval:(10*(a)+1)/10;d}}\\times 10^{ {{m}} }\\right)\\times \\left({{eval:(10*(b)-1)/10;d}}\\times 10^{ -{{n}} }\\right)',{'a':'3|4','b':'2','m':'5..9','n':'2..4'},{'a':3,'b':2,'m':5,'n':2},['{{eval:a*b}}\\times 10^{ {{eval:m-n}} }','{{eval:a*b}}\\times 10^{ {{eval:m+n}} }','{{eval:a*b}}\\times 10^{ -{{eval:m*n}} }','{{eval:a+b}}\\times 10^{ {{eval:m-n}} }'],["${{a}}\\times {{b}}={{eval:a*b}}$ et $10^{ {{m}} }\\times 10^{ -{{n}} }=10^{ {{eval:m-n}} }$.","L'ordre de grandeur est ${{eval:a*b}}\\times 10^{ {{eval:m-n}} }$."],h27c,m=["Un des exposants est négatif : tiens compte de son signe.","Dans un produit, les exposants s'ajoutent, ils ne se multiplient pas.",mm]),
 og('\\dfrac{ {{eval:(10*(b)*(k)+1)/10;d}}\\times 10^{ {{m}} } }{ {{eval:(10*(b)-1)/10;d}}\\times 10^{ {{n}} } }',{'b':'2','k':'3|4','m':'6..9','n':'2..4'},{'b':2,'k':4,'m':7,'n':3},['{{k}}\\times 10^{ {{eval:m-n}} }','{{k}}\\times 10^{ {{eval:m+n}} }','{{k}}\\times 10^{ {{eval:n-m}} }','{{eval:b*k-b}}\\times 10^{ {{eval:m-n}} }'],["$\\dfrac{ {{eval:b*k}} }{ {{b}} }={{k}}$ et $\\dfrac{ 10^{ {{m}} } }{ 10^{ {{n}} } }=10^{ {{eval:m-n}} }$.","L'ordre de grandeur est ${{k}}\\times 10^{ {{eval:m-n}} }$."],h27c,m=["Dans un quotient, les exposants se soustraient.","Soustrais les exposants dans le bon ordre : celui du numérateur d'abord.",mm])])
def unf(q,opts,vars,ex,msgs,steps,h,cond=(),mel=True):
    return V(q+"\n\n"+ch(*opts,melanger=mel),vars,ex,[('0',{},[(str(j+1),'Choix %d'%(j+2),m,str(j+1)) for j,m in enumerate(msgs)])],['0'],steps,h,cond)
mj="Vérifie avec un ordre de grandeur : ce résultat-là convient."
h28="Calcule de tête un ordre de grandeur de chaque résultat, et compare."
P=lambda A,B:'$'+A+'\\times '+B
modele(D,'O28a-un-calcul-au-resultat-faux',"Dire si un résultat est vraisemblable : cas 1",'Trouver le calcul dont le résultat est faux.',AR,'2-503',[
 unf("Un seul de ces résultats est faux. Lequel ?",['$4{,}{{a}}\\times 0{,}5{{b}}={{eval:(40+(a))*(50+(b))/100;d}}$','$2{,}{{b}}\\times 31={{eval:(20+(b))*31/10;d}}$','$0{,}{{a}}\\times 52={{eval:(a)*52/10;d}}$','$19\\times 3{,}{{b}}={{eval:19*(30+(b))/10;d}}$'],{'a':'2|3|4|6|7|8','b':'1..4'},{'a':8,'b':2},[mj]*3,["Le premier facteur est proche de $4$ ou $5$, le second de $0{,}5$ : le produit est proche de $2$, pas de $20$.","Le résultat juste est ${{eval:(40+(a))*(50+(b))/1000;d}}$. Les trois autres ont le bon ordre de grandeur."],h28),
 unf("Un seul de ces résultats est faux. Lequel ?",['$\\dfrac{ {{eval:24*(a)}} }{ 0{,}{{a}} }=24$','$\\dfrac{ {{eval:12*(b)}} }{ {{b}} }=12$','$\\dfrac{ {{eval:31*(b)/10;d}} }{ {{b}} }=3{,}1$','$\\dfrac{ {{a}} }{ 0{,}1 }={{eval:10*(a)}}$'],{'a':'2..9','b':'3..9'},{'a':3,'b':4},[mj]*3,["Diviser par un nombre plus petit que $1$ donne un résultat plus grand que le nombre de départ : $24$ est impossible.","Le résultat juste est $240$. Les trois autres ont le bon ordre de grandeur."],h28)],delay=90)
def gr(q,vals,u,step):
    f=lambda t:'$'+t+'~\\unit{'+u+'}$'
    return V(q+" est environ :\n\n"+ch(*[f(t) for t in vals]),{},{},[('2',{},[('0','Beaucoup trop petit',"C'est beaucoup trop petit : compare avec un objet ou une situation que tu connais.",'0'),('1','Trop petit',"C'est trop petit : compare avec un objet ou une situation que tu connais.",'1'),('3','Trop grand',"C'est trop grand : compare avec un objet ou une situation que tu connais.",'3')])],['2'],step,"Compare avec une grandeur que tu connais bien, comme ta taille, ta masse ou une distance de tous les jours.")
modele(D,'O28b-valeur-d-une-grandeur',"Dire si un résultat est vraisemblable : cas 2","Choisir la valeur vraisemblable d'une grandeur.",AR,'2-503',[
 gr("La hauteur d'une porte",['0{,}02','0{,}2','2','20'],'m',["Une porte est un peu plus haute qu'une personne.","Sa hauteur est environ $2$ m."]),
 gr("La masse d'une voiture",['12','120','1\\,200','12\\,000'],'kg',["Une voiture est bien plus lourde qu'une personne, et moins qu'un camion chargé.","Sa masse est environ $1\\,200$ kg."]),
 gr("La vitesse d'une personne qui marche",['0{,}05','0{,}5','5','50'],'km/h',["En une heure, on parcourt quelques kilomètres à pied.","La vitesse est environ $5$ km/h."]),
 gr("La distance de Paris à Marseille",['8','80','800','8\\,000'],'km',["En train à grande vitesse, il faut environ trois heures, à près de $300$ km/h.","La distance est environ $800$ km."]),
 gr("La contenance d'un verre d'eau",['0{,}2','2','20','200'],'cL',["Une bouteille de $1$ L, soit $100$ cL, remplit environ cinq verres.","La contenance est environ $20$ cL."]),
 gr("L'épaisseur d'une feuille de papier",['0{,}001','0{,}01','0{,}1','1'],'mm',["Un paquet de $500$ feuilles mesure environ $5$ cm, soit $50$ mm.","$50\\div500=0{,}1$ : une feuille a une épaisseur d'environ $0{,}1$ mm."])])
QI="Quatre élèves donnent un résultat. Un seul est impossible. Lequel ?"
mp="Ce résultat est possible : cherche une limite que l'un des autres dépasse."
h28c="Pour chaque résultat, cherche une limite : entre quelles valeurs doit-il se trouver ?"
pr=lambda v:"La probabilité d'un événement est $"+v+"$."
mo=lambda v:"Les notes d'un élève vont de ${{x}}$ à ${{y}}$ ; sa moyenne est $"+v+"$."
hy=lambda v:"Un triangle rectangle a une hypoténuse de $10$ cm ; un autre côté mesure $"+v+"$ cm."
re_=lambda v:"Après une remise de ${{r}}\\,\\%$ sur un article à $80$ euros, on paie $"+v+"$ euros."
vv={'x':'5..9','y':'13..17','r':'10|20|30|40','p':'1..9','c':'6|7|8|9','j':'1..2'};xx={'x':8,'y':15,'r':20,'p':3,'c':8,'j':1}
ok=[pr('0{,}{{p}}'),mo('{{eval:(x+y)/2;d}}'),hy('{{c}}'),re_('{{eval:80*(100-r)/100;d}}')]
bad=[(pr('1{,}{{p}}'),"Une probabilité est comprise entre $0$ et $1$."),(mo('{{eval:y+j}}'),"Une moyenne est comprise entre la plus petite et la plus grande note."),(hy('1{{c}}'),"L'hypoténuse est le plus long côté d'un triangle rectangle."),(re_('{{eval:80*(100+r)/100;d}}'),"Après une remise, on paie moins que le prix de départ.")]
modele(D,'O28c-resultat-impossible',"Dire si un résultat est vraisemblable : cas 3",'Trouver le résultat impossible.',AR,'2-503',[
 unf(QI,[bad[i][0]]+[ok[j] for j in range(4) if j!=i],vv,xx,[mp]*3,[bad[i][1],"Les trois autres résultats sont possibles."],h28c) for i in range(4)],delay=90)
