from objectifs_2de_reels_commun import *
D='intervalles'
NN='Ensembles > Ensembles de nombres > ℕ, ℤ, 𝔻, ℚ, ℝ'
IN='Ensembles > Ensembles de nombres > intervalles'
OP='Ensembles > Opérations sur les ensembles'
LO='Logique > Proposition mathématique > et, ou, non'
IV={'answerKind':'intervalles'}
SI={'blankDefaults':{'answerKind':'intervalles'}}
OS={'constraints':{'spaces':'off'}}
SD={'blankDefaults':{'acceptDecimal':True},'cleanCoefficients':True}
OF={'constraints':{'form':'off'}}
INC='incorrect'
def line(**k): return '```line\n'+''.join(f'{a}: {b}\n' for a,b in k.items())+'```'
GA=('Compté vers la gauche',"Tu as compté vers la gauche : les nombres augmentent vers la droite.")
TR=('Trait de départ compté',"On compte les intervalles entre les traits, pas les traits : le trait de départ ne compte pas.")
UN="Regarde en combien de parts est partagé l'écart entre deux nombres écrits : une graduation n'a pas cette valeur."
h11="Cherche d'abord la valeur d'une graduation : en combien de parts est partagé l'écart entre deux nombres écrits ?"
L="Lis l'abscisse du point $A$.%s\n\n%s\n\n$A=?$"
def lire(vars,ex,ln,att,good,errs,steps,extra='',cond=()):
    return V(L%(extra,ln),vars,ex,[(att,{},errs)],[good],steps,h11,cond)
modele(D,'O11a-graduee-en-dixiemes',"Lire l'abscisse d'un point sur une droite graduée : cas 1",'Droite graduée en dixièmes, nombres négatifs compris.',NN,'2-249',[
 lire({'n':'1..4','k':'1..9'},{'n':2,'k':7},line(start='-{{n}}',end='{{eval:2-(n)}}',step='1/10',major=10,points='A={{eval:(k)-10*(n)}}/10'),'{{eval:(k)/10-(n);d}}','-1.3',
   [('{{eval:-(n)-(k)/10}}',*GA,'-2.7'),('{{eval:1-(n)-(k)/10}}','Compté depuis le nombre de droite',"Pars du nombre écrit à gauche du point et compte vers la droite.",'-1.7'),('{{eval:(k)-(n)}}','Graduation lue 1',UN,'5')],
   ["Entre deux entiers, la droite est partagée en $10$ : une graduation vaut $0{,}1$.","$A$ est à ${{k}}$ graduation{{if:k>1|s}} à droite de $-{{n}}$ : $A=-{{n}}+{{eval:k/10;d}}={{eval:(k)/10-(n);d}}$."],cond=['k != 5']),
 lire({'n':'0..5','k':'1..9'},{'n':2,'k':7},line(start='{{n}}',end='{{eval:(n)+2}}',step='1/10',major=10,points='A={{eval:10*(n)+10+(k)}}/10'),'{{eval:(n)+1+(k)/10;d}}','3.7',
   [('{{eval:(n)+(k)/10}}','Mauvais entier de départ',"Pars de l'entier écrit juste à gauche du point.",'2.7'),('{{eval:(n)+1+((k)+1)/10}}',*TR,'3.8'),('{{eval:(n)+1+(k)}}','Graduation lue 1',UN,'10')],
   ["Entre deux entiers, la droite est partagée en $10$ : une graduation vaut $0{,}1$.","$A$ est à ${{k}}$ graduation{{if:k>1|s}} à droite de ${{eval:n+1}}$ : $A={{eval:n+1}}+{{eval:k/10;d}}={{eval:(n)+1+(k)/10;d}}$."])],shared=SD)
FR=" Donne-la sous la forme d'une fraction irréductible."
modele(D,'O11b-reponse-en-fraction',"Lire l'abscisse d'un point sur une droite graduée : cas 2",'Droite graduée en tiers, en quarts ou en cinquièmes ; réponse en fraction.',NN,'2-249',[
 lire({'q':'3|4|5','n':'1..3','k':'1..4','N':'eval:(q)*(n)-(k)'},{'q':3,'n':2,'k':1,'N':5},line(start='-{{n}}',end='{{eval:2-(n)}}',step='1/{{q}}',major='{{q}}',points='A=-{{N}}/{{q}}'),'-\\frac{ {{N}} }{ {{q}} }','-\\frac{5}{3}',
   [('-\\frac{ {{eval:(q)*(n)+(k)}} }{ {{q}} }',*GA,'-\\frac{7}{3}'),('{{eval:(k)/10-(n)}}','Graduation lue 0,1',UN,'-1.9'),('-\\frac{ {{eval:(N)-1}} }{ {{q}} }',*TR,'-\\frac{4}{3}')],
   ["Entre deux entiers, la droite est partagée en ${{q}}$ : une graduation vaut $\\dfrac{1}{ {{q}} }$.","$A$ est à ${{N}}$ graduations à gauche de $0$ : $A=-\\dfrac{ {{N}} }{ {{q}} }$."],FR,['k < q','gcd(k,q) == 1']),
 lire({'q':'3|4|5','n':'0..2','k':'1..9','N':'eval:(q)*(n)+(k)'},{'q':3,'n':1,'k':2,'N':5},line(start='{{n}}',end='{{eval:2+(n)}}',step='1/{{q}}',major='{{q}}',points='A={{N}}/{{q}}'),'\\frac{ {{N}} }{ {{q}} }','\\frac{5}{3}',
   [('{{eval:(n)+(k)/10}}','Graduation lue 0,1',UN,'1.2'),('\\frac{ {{eval:(N)+1}} }{ {{q}} }',*TR,'2')],
   ["Entre deux entiers, la droite est partagée en ${{q}}$ : une graduation vaut $\\dfrac{1}{ {{q}} }$.","$A$ est à ${{N}}$ graduation{{if:N>1|s}} à droite de $0$ : $A=\\dfrac{ {{N}} }{ {{q}} }$."],FR,['k < 2*q','gcd(k,q) == 1'])])
modele(D,'O11c-graduation-fine',"Lire l'abscisse d'un point sur une droite graduée : cas 3",'Graduation fine entre deux décimaux.',NN,'2-249',[
 lire({'c':'1..39','k':'1..9','lo':'eval:(c)/10;d','hi':'eval:((c)+1)/10;d','x':'eval:(10*(c)+(k))/100;d'},{'c':23,'k':7,'lo':2.3,'hi':2.4,'x':2.37},line(start='{{lo}}',end='{{hi}}',step='0.01',major=10,labels='{{lo}}, {{hi}}',points='A={{x}}'),'{{x}}','2.37',
   [('{{eval:(lo)+(k)/10}}','Graduation lue 0,1',UN,'3'),('{{eval:(lo)+((k)+1)/100}}',*TR,'2.38'),('{{eval:(lo)+(k)}}','Graduation lue 1',UN,'9.3')],
   ["L'écart entre ${{lo}}$ et ${{hi}}$ est $0{,}1$, partagé en $10$ : une graduation vaut $0{,}01$.","$A$ est à ${{k}}$ graduation{{if:k>1|s}} à droite de ${{lo}}$ : $A={{x}}$."]),
 lire({'c':'1..29','k':'1..9','lo':'eval:-((c)+1)/10;d','hi':'eval:-(c)/10;d','x':'eval:((k)-10*((c)+1))/100;d'},{'c':11,'k':3,'lo':-1.2,'hi':-1.1,'x':-1.17},line(start='{{lo}}',end='{{hi}}',step='0.01',major=10,labels='{{lo}}, {{hi}}',points='A={{x}}'),'{{x}}','-1.17',
   [('{{eval:(lo)-(k)/100}}',*GA,'-1.23'),('{{eval:(hi)-(k)/100}}','Compté depuis le nombre de droite',"Pars du nombre écrit à gauche du point et compte vers la droite.",'-1.13'),('{{eval:(lo)+(k)/10}}','Graduation lue 0,1',UN,'-0.9')],
   ["L'écart entre ${{lo}}$ et ${{hi}}$ est $0{,}1$, partagé en $10$ : une graduation vaut $0{,}01$.","$A$ est à ${{k}}$ graduation{{if:k>1|s}} à droite de ${{lo}}$ : $A={{x}}$."],cond=['k != 5']),
 lire({'c':'1..29','k':'1..4','lo':'eval:(c)/10;d','hi':'eval:((c)+1)/10;d','x':'eval:(5*(c)+(k))/50;d'},{'c':12,'k':3,'lo':1.2,'hi':1.3,'x':1.26},line(start='{{lo}}',end='{{hi}}',step='0.02',major=5,labels='{{lo}}, {{hi}}',points='A={{x}}'),'{{x}}','1.26',
   [('{{eval:(lo)+(k)/100}}','Graduation lue 0,01',UN,'1.23'),('{{eval:(lo)+(k)/10}}','Graduation lue 0,1',UN,'1.5'),('{{eval:(lo)+((k)+1)/50}}',*TR,'1.28')],
   ["L'écart entre ${{lo}}$ et ${{hi}}$ est $0{,}1$, partagé en $5$ : une graduation vaut $0{,}02$.","$A$ est à ${{k}}$ graduation{{if:k>1|s}} à droite de ${{lo}}$ : $A={{x}}$."])],shared=SD)
def placer(x,vars,ex,ln,good,bad,steps,h,cond=()):
    return V("Place le nombre $%s$ sur la droite graduée.\n\n%s"%(x,ln),vars,ex,[],[good],steps,h,cond,[(d,[a],INC) for d,a in bad])
hd="Entre quels nombres écrits se trouve-t-il ? Un nombre négatif est à gauche de $0$."
modele(D,'O12a-decimal-negatif','Placer un nombre sur une droite graduée : cas 1','Un décimal négatif.',NN,'2-250',[
 placer('-{{b}}{,}{{c}}',{'b':'0..3','c':'1..9'},{'b':1,'c':3},line(start='{{eval:-(b)-2}}',end='{{eval:1-(b)}}',step='1/10',major=10,placer='{{eval:-10*(b)-(c)}}/10'),'-1.3',[('compté à droite de l\'entier','-0.7'),('compté depuis −2','-1.7')],
   ["Une graduation vaut $0{,}1$, et $-{{b}}{,}{{c}}$ est entre $-{{eval:b+1}}$ et ${{if:b>0|-}}{{b}}$.","On part de ${{if:b>0|-}}{{b}}$ et on compte ${{c}}$ graduation{{if:c>1|s}} vers la gauche."],hd),
 placer('{{x}}',{'c':'1..29','k':'1..9','lo':'eval:-((c)+1)/10;d','hi':'eval:-(c)/10;d','x':'eval:-(10*(c)+(k))/100;d'},{'c':11,'k':7,'lo':-1.2,'hi':-1.1,'x':-1.17},line(start='{{lo}}',end='{{hi}}',step='0.01',major=10,labels='{{lo}}, {{hi}}',placer='{{x}}'),'-1.17',[('compté depuis la gauche','-1.13')],
   ["Une graduation vaut $0{,}01$.","On part de ${{hi}}$, à droite, et on compte ${{k}}$ graduation{{if:k>1|s}} vers la gauche."],hd),
 placer('-{{b}}{,}{{eval:2*(k)}}',{'b':'0..3','k':'1..4'},{'b':1,'k':2},line(start='{{eval:-(b)-2}}',end='{{eval:1-(b)}}',step='1/5',major=5,placer='{{eval:-5*(b)-(k)}}/5'),'-1.4',[('graduation lue 0,1','-1.8'),('compté depuis −2','-1.6')],
   ["Entre deux entiers, la droite est partagée en $5$ : une graduation vaut $0{,}2$.","On part de ${{if:b>0|-}}{{b}}$ et on compte ${{k}}$ graduation{{if:k>1|s}} vers la gauche."],hd)],shared=SD,options=OF)
hf="Que vaut une graduation ? Pars de $0$, et compte du bon côté selon le signe."
sg='{{if:s==1|-}}'
modele(D,'O12b-fraction','Placer un nombre sur une droite graduée : cas 2','Une fraction, positive ou négative.',NN,'2-250',[
 placer(sg+'\\dfrac{ {{n}} }{ {{q}} }',{'s':'0|1','q':'3|4|5','n':'1..9'},{'s':1,'q':3,'n':5},line(start=-2,end=2,step='1/{{q}}',major='{{q}}',placer=sg+'{{n}}/{{q}}'),'-5/3',[('signe oublié','5/3'),('compté depuis −2','-1/3')],
   ["Entre deux entiers, la droite est partagée en ${{q}}$ : une graduation vaut $\\dfrac{1}{ {{q}} }$.","On part de $0$ et on compte ${{n}}$ graduation{{if:n>1|s}} vers la {{if:s==1|gauche|droite}}."],hf,['n < 2*q','gcd(n,q) == 1']),
 placer(sg+'\\dfrac{ {{n}} }{2}',{'s':'0|1','n':'1|3'},{'s':1,'n':3},line(start=-2,end=2,step='1/4',major=4,placer=sg+'{{eval:2*(n)}}/4'),'-3/2',[('graduation prise pour un demi','-3/4')],
   ["Une graduation vaut $\\dfrac{1}{4}$, et $\\dfrac{ {{n}} }{2}=\\dfrac{ {{eval:2*n}} }{4}$.","On part de $0$ et on compte ${{eval:2*n}}$ graduations vers la {{if:s==1|gauche|droite}}."],"Une graduation vaut un quart : écris la fraction avec le dénominateur $4$."),
 placer(sg+'\\dfrac{ {{n}} }{3}',{'s':'0|1','n':'1|2|4|5'},{'s':0,'n':4},line(start=-2,end=2,step='1/6',major=6,placer=sg+'{{eval:2*(n)}}/6'),'4/3',[('graduation prise pour un tiers','2/3')],
   ["Une graduation vaut $\\dfrac{1}{6}$, et $\\dfrac{ {{n}} }{3}=\\dfrac{ {{eval:2*n}} }{6}$.","On part de $0$ et on compte ${{eval:2*n}}$ graduations vers la {{if:s==1|gauche|droite}}."],"Une graduation vaut un sixième : écris la fraction avec le dénominateur $6$.")],options=OF)
va={'a':'-9..5','l':'2..8','b':'eval:(a)+(l)','sa':'0|1','sb':'0|1'}; xa={'a':-2,'l':7,'b':5,'sa':0,'sb':1}
g=lambda s,x='a',inv=False:'{{if:%s==1|%s}}'%(s,'[|]' if not inv else ']|[')
dr=lambda s,x='b',inv=False:'{{if:%s==1|%s}}'%(s,']|[' if not inv else '[|]')
ine=lambda s,op='<':'{{if:%s==1|%s|%s}}'%(s,'\\leqslant' if op=='<' else '\\geqslant',op)
E="Écris l'ensemble des réels $x$ tels que $%s$ sous la forme d'un intervalle.\n\n$?$"
h13="Une borne comprise (inégalité large) a un crochet tourné vers l'intérieur de l'intervalle ; une borne exclue, vers l'extérieur."
mg="Regarde l'inégalité du côté de la borne de gauche : large, la borne est comprise ; stricte, elle est exclue."
md="Regarde l'inégalité du côté de la borne de droite : large, la borne est comprise ; stricte, elle est exclue."
mb="Tu as échangé crochet ouvert et crochet fermé aux deux bornes."
bon=g('sa')+'{{a}};{{b}}'+dr('sb')
eb=[(g('sa',inv=True)+'{{a}};{{b}}'+dr('sb'),'Crochet de gauche',mg,'[-2;5]'),(g('sa')+'{{a}};{{b}}'+dr('sb',inv=True),'Crochet de droite',md,']-2;5['),(g('sa',inv=True)+'{{a}};{{b}}'+dr('sb',inv=True),'Deux crochets inversés',mb,'[-2;5[')]
st=["${{a}}$ est {{if:sa==1|compris|exclu}} et ${{b}}$ est {{if:sb==1|compris|exclu}}.","C'est l'intervalle $"+g('sa')+'{{a}}\\,;\\,{{b}}'+dr('sb')+"$."]
modele(D,'O13a-encadrement-vers-intervalle',"Passer d'une inégalité à un intervalle, et inversement : cas 1","Un encadrement à écrire sous la forme d'un intervalle.",IN,'2-407',[
 V(E%('{{a}}'+ine('sa')+' x'+ine('sb')+' {{b}}'),va,xa,[(bon,IV,eb)],[']-2;5]'],st,h13),
 V(E%('{{b}}'+ine('sb','>')+' x'+ine('sa','>')+' {{a}}'),va,xa,[(bon,IV,eb)],[']-2;5]'],["On lit l'encadrement dans l'autre sens : ${{a}}"+ine('sa')+" x"+ine('sb')+" {{b}}$."]+st[1:],"Écris d'abord l'encadrement dans l'autre sens, du plus petit nombre au plus grand."),
],shared={'cleanCoefficients':True})
v1={'a':'-9..9','s':'0|1'}; x1={'a':3,'s':1}
PI=g('s')+'{{a}};+\\infty['; MI=']-\\infty;{{a}}'+dr('s')
ms="Regarde si le nombre écrit est compris : cela décide du sens du crochet."
mc="Tu es du mauvais côté : cherche si les réels qui conviennent sont plus grands ou plus petits que ce nombre."
h13b="Les réels qui conviennent sont-ils à gauche ou à droite de ce nombre ? Ce nombre est-il compris ?"
def ineq(txt,plus,ex=x1,dem=None):
    a,b=(PI,MI) if plus else (MI,PI)
    f=(g('s',inv=True)+'{{a}};+\\infty[') if plus else (']-\\infty;{{a}}'+dr('s',inv=True))
    A=ex['a'];s=ex['s']
    cp=('[' if s else ']')+str(A)+';+\\infty['; cm=']-\\infty;'+str(A)+(']' if s else '[')
    cf=((']' if s else '[')+str(A)+';+\\infty[') if plus else (']-\\infty;'+str(A)+('[' if s else ']'))
    return V(E%txt,v1,ex,[(a,IV,[(b,'Mauvais côté',mc,cm if plus else cp),(f,'Crochet inversé',ms,cf)])],[cp if plus else cm],
      ([dem] if dem else [])+["Les réels qui conviennent sont à "+("droite" if plus else "gauche")+" de ${{a}}$, qui est {{if:s==1|compris|exclu}}.","C'est l'intervalle $"+a.replace(';','\\,;\\,')+"$."],h13b)
modele(D,'O13b-une-inegalite',"Passer d'une inégalité à un intervalle, et inversement : cas 2","Une seule inégalité : l'intervalle a une borne infinie.",IN,'2-407',[
 ineq('x'+ine('s','>')+' {{a}}',True),ineq('x'+ine('s')+' {{a}}',False,{'a':-1,'s':0}),
 ineq('{{a}}'+ine('s')+' x',True,{'a':2,'s':0},"${{a}}"+ine('s')+" x$ veut dire $x"+ine('s','>')+" {{a}}$."),ineq('{{a}}'+ine('s','>')+' x',False,{'a':4,'s':1},"${{a}}"+ine('s','>')+" x$ veut dire $x"+ine('s')+" {{a}}$."),
],shared={'cleanCoefficients':True})
Q="Le réel $x$ appartient à l'intervalle $%s$ quand :\n\n"
modele(D,'O13c-intervalle-vers-inegalite',"Passer d'une inégalité à un intervalle, et inversement : cas 3",'Un intervalle à traduire par une inégalité.',IN,'2-407',[
 V(Q%(g('sa')+'{{a}}\\,;\\,{{b}}'+dr('sb'))+ch('${{a}}\\leqslant x\\leqslant {{b}}$','${{a}}\\leqslant x<{{b}}$','${{a}}<x\\leqslant {{b}}$','${{a}}<x<{{b}}$'),va,xa,
  [('{{eval:2*(1-(sa))+1-(sb)}}',{},[('{{eval:2*(sa)+1-(sb)}}','Borne de gauche',"Regarde le crochet de gauche : tourné vers l'intérieur, la borne est comprise.",'0'),('{{eval:2*(1-(sa))+(sb)}}','Borne de droite',"Regarde le crochet de droite : tourné vers l'intérieur, la borne est comprise.",'3'),('{{eval:2*(sa)+(sb)}}','Deux bornes',mb,'1')])],['2'],
  ["Un crochet tourné vers l'intérieur : borne comprise, inégalité large. Tourné vers l'extérieur : borne exclue, inégalité stricte.","${{a}}$ est {{if:sa==1|compris|exclu}} et ${{b}}$ est {{if:sb==1|compris|exclu}} : ${{a}}"+ine('sa')+" x"+ine('sb')+" {{b}}$."],h13),
 V(Q%(g('s')+'{{a}}\\,;\\,+\\infty[')+ch('$x\\geqslant {{a}}$','$x>{{a}}$','$x\\leqslant {{a}}$','$x<{{a}}$'),v1,x1,
  [('{{eval:1-(s)}}',{},[('{{s}}','Borne',ms,'1'),('{{eval:3-(s)}}','Mauvais côté',mc,'2'),('{{eval:2+(s)}}','Côté et borne',mc,'3')])],['0'],
  ["L'intervalle est à droite de ${{a}}$, qui est {{if:s==1|compris|exclu}}.","$x"+ine('s','>')+" {{a}}$."],h13b),
 V(Q%(']-\\infty\\,;\\,{{a}}'+dr('s'))+ch('$x\\geqslant {{a}}$','$x>{{a}}$','$x\\leqslant {{a}}$','$x<{{a}}$'),v1,x1,
  [('{{eval:3-(s)}}',{},[('{{eval:2+(s)}}','Borne',ms,'3'),('{{eval:1-(s)}}','Mauvais côté',mc,'0'),('{{s}}','Côté et borne',mc,'1')])],['2'],
  ["L'intervalle est à gauche de ${{a}}$, qui est {{if:s==1|compris|exclu}}.","$x"+ine('s')+" {{a}}$."],h13b)],shared={'cleanCoefficients':True})
h14="Place chaque borne, puis choisis le sens de son crochet : vers l'intérieur si elle est comprise, vers l'extérieur sinon."
vb={'a0':'0..7','a':'eval:(a0)-5','l':'2..6','b':'eval:(a)+(l)','sa':'0|1','sb':'0|1'}; xb={'a0':4,'a':-1,'l':4,'b':3,'sa':0,'sb':1}
AX=dict(start=-6,end=6,step=1)
sb=["${{a}}$ est {{if:sa==1|compris|exclu}}, ${{b}}$ est {{if:sb==1|compris|exclu}}.","On obtient l'intervalle $"+g('sa')+"{{a}}\\,;\\,{{b}}"+dr('sb')+"$ : tous les réels entre ${{a}}$ et ${{b}}$."]
bad=[('crochets inversés',['[-1 ; 3['],INC),('un crochet faux',['[-1 ; 3]'],INC)]
RP=line(**AX,representer=g('sa')+'{{a}}, {{b}}'+dr('sb'))
modele(D,'O14a-intervalle-borne','Représenter un intervalle sur une droite graduée : cas 1','Intervalle borné.',IN,'2-251',[
 V("Représente sur la droite graduée l'intervalle $"+g('sa')+"{{a}}\\,;\\,{{b}}"+dr('sb')+"$.\n\n"+RP,vb,xb,[],[']-1 ; 3]'],sb,h14,['b <= 5'],bad),
 V("Représente sur la droite graduée l'ensemble des réels $x$ tels que ${{a}}"+ine('sa')+" x"+ine('sb')+" {{b}}$.\n\n"+RP,vb,xb,[],[']-1 ; 3]'],sb,h14,['b <= 5'],bad)],delay=90)
vi={'a0':'0..8','a':'eval:(a0)-4','s':'0|1'}; xi={'a0':6,'a':2,'s':1}
h14b="Place la borne, choisis le sens de son crochet, puis cherche de quel côté se trouvent les réels qui conviennent."
def inf(txt,plus):
    r=(g('s')+'{{a}}, +inf[') if plus else (']-inf, {{a}}'+dr('s'))
    ok,f,c=('[2 ; +∞[',']2 ; +∞[',']-∞ ; 2]') if plus else (']-∞ ; 2]',']-∞ ; 2[','[2 ; +∞[')
    return V(txt+"\n\n"+line(**AX,representer=r),vi,xi,[],[ok],["${{a}}$ est {{if:s==1|compris|exclu}}.","Les réels qui conviennent sont à "+('droite' if plus else 'gauche')+" de ${{a}}$ : le trait va jusqu'au bout de la droite."],h14b,extra=[('crochet inversé',[f],INC),('mauvais côté',[c],INC)])
R1="Représente sur la droite graduée l'intervalle $%s$."; R2="Représente sur la droite graduée l'ensemble des réels $x$ tels que $%s$."
modele(D,'O14b-avec-l-infini','Représenter un intervalle sur une droite graduée : cas 2','Intervalle avec une borne infinie.',IN,'2-251',[
 inf(R1%(g('s')+'{{a}}\\,;\\,+\\infty['),True),inf(R1%(']-\\infty\\,;\\,{{a}}'+dr('s')),False),
 inf(R2%('x'+ine('s','>')+' {{a}}'),True),inf(R2%('x'+ine('s')+' {{a}}'),False)],delay=90)
C="Coche tous les nombres qui appartiennent à l'intervalle $%s$.\n\n"
h15="Compare chaque nombre aux deux bornes, puis regarde le sens des crochets quand il est égal à l'une d'elles."
def app(I,opts,ok,msgs,steps,vars={},ex={},h=h15,cond=()):
    G=';'.join(map(str,ok))
    er=[(str(j),l,m,';'.join(map(str,sorted(ok+[j])))) for j,l,m in msgs]
    return V(C%I+ch(*opts,plusieurs=True),vars,ex,[(G,{},er)],[G],steps,h,cond)
mx="Le crochet est tourné vers l'extérieur de ce côté : cette borne est exclue."
mo="Ce nombre est à l'extérieur de l'intervalle : compare-le aux deux bornes."
modele(D,'O15a-entiers-et-decimaux','Dire si un nombre appartient à un intervalle : cas 1','Entiers et décimaux, les deux bornes comprises dans la liste.',IN,'2-252',[
 app('[{{a}}\\,;\\,{{b}}[',['${{a}}$','${{b}}$','${{eval:b-1}}{,}99$','${{b}}{,}01$','${{eval:a-1}}{,}9$'],[0,2],[(1,'Borne exclue cochée',mx),(3,'Hors de l\'intervalle, à droite',mo),(4,'Hors de l\'intervalle, à gauche',mo)],
  ["${{a}}$ est compris et ${{b}}$ est exclu.","${{eval:b-1}}{,}99$ est entre ${{a}}$ et ${{b}}$ ; ${{b}}{,}01$ est plus grand que ${{b}}$ et ${{eval:a-1}}{,}9$ est plus petit que ${{a}}$."],{'a':'1..5','l':'2..4','b':'eval:(a)+(l)'},{'a':1,'l':3,'b':4}),
 app(']-{{b}}\\,;\\,-{{a}}]',['$-{{a}}$','$-{{b}}$','$-{{a}}{,}01$','$-{{eval:a-1}}{,}9$','$-{{b}}{,}1$'],[0,2],[(1,'Borne exclue cochée',mx),(3,'Hors de l\'intervalle, à droite',mo),(4,'Hors de l\'intervalle, à gauche',mo)],
  ["$-{{a}}$ est compris et $-{{b}}$ est exclu.","$-{{a}}{,}01$ est un peu plus petit que $-{{a}}$ : il est dans l'intervalle. $-{{eval:a-1}}{,}9$ est plus grand que $-{{a}}$ et $-{{b}}{,}1$ est plus petit que $-{{b}}$."],{'a':'1..5','l':'2..4','b':'eval:(a)+(l)'},{'a':1,'l':3,'b':4}),
 app(']-{{a}}\\,;\\,{{b}}]',['$0$','${{b}}$','$-{{a}}$','$-{{a}}{,}5$','${{b}}{,}1$'],[0,1],[(2,'Borne exclue cochée',mx),(3,'Hors de l\'intervalle, à gauche',mo),(4,'Hors de l\'intervalle, à droite',mo)],
  ["$-{{a}}$ est exclu et ${{b}}$ est compris.","$0$ est entre $-{{a}}$ et ${{b}}$ ; $-{{a}}{,}5$ est plus petit que $-{{a}}$ et ${{b}}{,}1$ est plus grand que ${{b}}$."],{'a':'1..5','b':'1..5'},{'a':2,'b':3})],delay=90)
h15b="Écris une valeur approchée de chaque nombre, puis compare-la aux deux bornes."
modele(D,'O15b-fractions-racines-et-pi','Dire si un nombre appartient à un intervalle : cas 2','Fractions, racines carrées et π.',IN,'2-252',[
 app('[1{,}4\\,;\\,1{,}5[',['$\\sqrt{2}$','$\\dfrac{10}{7}$','$\\dfrac{3}{2}$','$\\dfrac{4}{3}$','$\\sqrt{3}$'],[0,1],[(2,'Borne exclue cochée',"Ce nombre est égal à une borne, et cette borne est exclue."),(3,'Trop petit',mo),(4,'Trop grand',mo)],
  ["$\\sqrt{2}\\approx1{,}414$ et $\\dfrac{10}{7}\\approx1{,}429$ : ils sont dans l'intervalle.","$\\dfrac{3}{2}=1{,}5$, borne exclue ; $\\dfrac{4}{3}\\approx1{,}33$ et $\\sqrt{3}\\approx1{,}73$ sont à l'extérieur."],h=h15b),
 app(']3\\,;\\,3{,}2]',['$\\pi$','$\\sqrt{10}$','$\\dfrac{16}{5}$','$\\sqrt{9}$','$\\dfrac{10}{3}$'],[0,1,2],[(3,'Borne exclue cochée',"Ce nombre est égal à une borne, et cette borne est exclue."),(4,'Trop grand',mo)],
  ["$\\pi\\approx3{,}14$, $\\sqrt{10}\\approx3{,}16$ et $\\dfrac{16}{5}=3{,}2$, borne comprise : ils sont dans l'intervalle.","$\\sqrt{9}=3$, borne exclue ; $\\dfrac{10}{3}\\approx3{,}33$ est trop grand."],h=h15b),
 app('[-2\\,;\\,-1]',['$-\\sqrt{2}$','$-\\dfrac{5}{4}$','$-\\sqrt{5}$','$-\\dfrac{2}{3}$','$-\\dfrac{7}{3}$'],[0,1],[(2,'Trop petit',mo),(3,'Trop grand',mo),(4,'Trop petit',mo)],
  ["$-\\sqrt{2}\\approx-1{,}41$ et $-\\dfrac{5}{4}=-1{,}25$ : ils sont dans l'intervalle.","$-\\sqrt{5}\\approx-2{,}24$ et $-\\dfrac{7}{3}\\approx-2{,}33$ sont trop petits.","$-\\dfrac{2}{3}\\approx-0{,}67$ est trop grand."],h=h15b),
 app('\\left[0\\,;\\,\\dfrac{1}{3}\\right]',['$\\dfrac{1}{3}$','$0{,}33$','$\\dfrac{2}{7}$','$0{,}34$','$\\dfrac{2}{5}$'],[0,1,2],[(3,'0,34 coché',mo),(4,'2/5 coché',mo)],
  ["La borne $\\dfrac{1}{3}\\approx0{,}3333$ est comprise.","$0{,}33$ et $\\dfrac{2}{7}\\approx0{,}286$ sont plus petits : ils sont dans l'intervalle.","$0{,}34$ et $\\dfrac{2}{5}=0{,}4$ sont trop grands."],h=h15b)],delay=90)
U="On considère les intervalles $I=%s$ et $J=%s$. Écris chaque résultat sous la forme d'un intervalle ou d'une réunion d'intervalles ; l'ensemble vide s'écrit $\\varnothing$.\n\n$I\\cap J=?$\n\n$I\\cup J=?$"
h16="Représente les deux intervalles sur une même droite. L'intersection est la partie commune ; la réunion, tout ce qui est couvert."
v4={'a':'-9..2','p':'1..3','q':'1..3','r':'1..3','b':'eval:(a)+(p)','c':'eval:(b)+(q)','d':'eval:(c)+(r)'}; x4={'a':-3,'p':2,'q':2,'r':3,'b':-1,'c':1,'d':4}
import re
def con(t,ex): return re.sub(r'\{\{(\w+)\}\}',lambda m:str(ex[m[1]]),t)
mI="Tu as donné la réunion : l'intersection est la partie commune aux deux intervalles."
mU="Tu as donné l'intersection : la réunion prend tout ce qui est dans l'un ou dans l'autre."
def ens(I,J,n,u,steps,en=(),eu=(),vars=v4,ex=x4):
    f=lambda L:[(t,l,m,con(t,ex)) for t,l,m in L]
    return V(U%(I,J),vars,ex,[(n,{},f([(u,'Réunion au lieu d\'intersection',mI),*en])),(u,{},f([(n,'Intersection au lieu de réunion',mU),*eu]))],[con(n,ex),con(u,ex)],steps,h16)
mbo="Vérifie les crochets : un nombre est dans l'intersection s'il est dans les deux intervalles."
mbu="Vérifie les crochets : un nombre est dans la réunion s'il est dans l'un des deux intervalles."
def st16(n,u): return ["Partie commune : $I\\cap J="+n+"$.","Tout ce qui est couvert : $I\\cup J="+u+"$."]
modele(D,'O16a-qui-se-chevauchent',"Trouver la réunion et l'intersection de deux intervalles : cas 1",'Intervalles qui se chevauchent.',OP,'2-405',[
 ens('[{{a}};{{c}}]',']{{b}};{{d}}[',']{{b}};{{c}}]','[{{a}};{{d}}[',st16(']{{b}};{{c}}]','[{{a}};{{d}}['),[('[{{b}};{{c}}]','Crochet',mbo)],[('[{{a}};{{d}}]','Crochet',mbu)]),
 ens(']{{b}};{{d}}]','[{{a}};{{c}}[',']{{b}};{{c}}[','[{{a}};{{d}}]',st16(']{{b}};{{c}}[','[{{a}};{{d}}]'),[('[{{b}};{{c}}]','Crochets',mbo)],[(']{{a}};{{d}}]','Crochet',mbu)])],delay=120,options=OS,shared=SI)
modele(D,'O16b-disjoints-ou-l-un-dans-l-autre',"Trouver la réunion et l'intersection de deux intervalles : cas 2","Intervalles disjoints, ou l'un inclus dans l'autre.",OP,'2-404',[
 ens('[{{a}};{{b}}[','[{{c}};{{d}}]','\\varnothing','[{{a}};{{b}}[\\cup[{{c}};{{d}}]',["Aucun réel n'est dans les deux intervalles : $I\\cap J=\\varnothing$.","Les deux morceaux ne se touchent pas : $I\\cup J=[{{a}};{{b}}[\\cup[{{c}};{{d}}]$."],[('[{{b}};{{c}}[','Trou entre les deux intervalles',"Tu as donné ce qui sépare les deux intervalles : ce n'est pas leur partie commune.")],[('[{{a}};{{d}}]','Trou oublié',"Entre les deux intervalles, des réels ne sont dans aucun des deux.")]),
 ens('[{{a}};{{d}}]',']{{b}};{{c}}[',']{{b}};{{c}}[','[{{a}};{{d}}]',["$J$ est inclus dans $I$ : $I\\cap J=J=]{{b}};{{c}}[$.","Pour la même raison, $I\\cup J=I=[{{a}};{{d}}]$."],[('[{{b}};{{c}}]','Crochets',mbo)])],delay=120,options=OS,shared=SI)
v2={'a':'-9..5','p':'1..6','b':'eval:(a)+(p)'}; x2={'a':-2,'p':5,'b':3}
RR=']-\\infty;+\\infty['
modele(D,'O16c-avec-l-infini',"Trouver la réunion et l'intersection de deux intervalles : cas 3",'Intervalles avec une borne infinie.',OP,'2-405',[
 ens(']-\\infty;{{b}}]',']{{a}};+\\infty[',']{{a}};{{b}}]',RR,["Partie commune : $I\\cap J=]{{a}};{{b}}]$.","Tous les réels sont dans l'un ou dans l'autre : $I\\cup J=\\mathbb{R}$."],[('[{{a}};{{b}}]','Crochet',mbo)],[],v2,x2),
 ens(']-\\infty;{{a}}[','[{{b}};+\\infty[','\\varnothing',']-\\infty;{{a}}[\\cup[{{b}};+\\infty[',["Aucun réel n'est dans les deux intervalles : $I\\cap J=\\varnothing$.","Les deux morceaux ne se touchent pas : $I\\cup J=]-\\infty;{{a}}[\\cup[{{b}};+\\infty[$."],[('[{{a}};{{b}}[','Trou entre les deux intervalles',"Tu as donné ce qui sépare les deux intervalles : ce n'est pas leur partie commune.")],[(RR,'Trou oublié',"Entre les deux intervalles, des réels ne sont dans aucun des deux.")],v2,x2),
 ens('[{{a}};+\\infty[',']{{b}};+\\infty[',']{{b}};+\\infty[','[{{a}};+\\infty[',["$J$ est inclus dans $I$ : $I\\cap J=J=]{{b}};+\\infty[$.","Pour la même raison, $I\\cup J=I=[{{a}};+\\infty[$."],[('[{{b}};+\\infty[','Crochet',mbo)],[],v2,x2)],delay=120,options=OS,shared=SI)
P="Donne l'ensemble des réels $x$ tels que « $%s$ %s $%s$ ». Écris-le sous la forme d'un intervalle ou d'une réunion d'intervalles ; l'ensemble vide s'écrit $\\varnothing$.\n\n$S=?$"
h17="Avec « et », les deux inégalités doivent être vraies en même temps ; avec « ou », une seule suffit."
def pr(p,c,q,ok,errs,steps,extra=()):
    return V(P%(p,c,q),v2,x2,[(ok,{},[(t,l,m,con(t,x2)) for t,l,m in errs])],[con(ok,x2)],steps,h17,extra=extra)
mE="Avec « et », les deux inégalités doivent être vraies en même temps."
mO="Avec « ou », il suffit qu'une des deux inégalités soit vraie."
mk="Vérifie les crochets : une inégalité stricte exclut la borne."
modele(D,'O17a-et-sens-contraires','Traduire « et », « ou » par un ensemble de réels : cas 1','« et » entre deux inégalités de sens contraires.',LO,'2-210',[
 pr('x>{{a}}','et','x\\leqslant {{b}}',']{{a}};{{b}}]',[(RR,'« ou » au lieu de « et »',mE),('[{{a}};{{b}}]','Crochet',mk)],["$x$ est à la fois plus grand que ${{a}}$ et inférieur ou égal à ${{b}}$.","$S=]{{a}};{{b}}]$."]),
 pr('x<{{a}}','et','x\\geqslant {{b}}','\\varnothing',[(']-\\infty;{{a}}[\\cup[{{b}};+\\infty[','« ou » au lieu de « et »',mE),('[{{a}};{{b}}]','Entre les bornes',"Prends un nombre de ton intervalle : il ne vérifie pas les deux inégalités.")],["Aucun réel n'est à la fois plus petit que ${{a}}$ et supérieur ou égal à ${{b}}$.","$S=\\varnothing$."])],options=OS,shared=SI)
modele(D,'O17b-ou-sens-contraires','Traduire « et », « ou » par un ensemble de réels : cas 2','« ou » entre deux inégalités de sens contraires.',LO,'2-408',[
 pr('x<{{a}}','ou','x\\geqslant {{b}}',']-\\infty;{{a}}[\\cup[{{b}};+\\infty[',[('\\varnothing','« et » au lieu de « ou »',mO),('[{{a}};{{b}}[','Entre les bornes',"Prends un nombre de ton intervalle : il ne vérifie aucune des deux inégalités."),(']-\\infty;{{a}}]\\cup[{{b}};+\\infty[','Crochet',mk)],["Les réels plus petits que ${{a}}$ conviennent, et ceux supérieurs ou égaux à ${{b}}$ aussi.","$S=]-\\infty;{{a}}[\\cup[{{b}};+\\infty[$."]),
 pr('x\\leqslant {{b}}','ou','x>{{a}}',RR,[(']{{a}};{{b}}]','« et » au lieu de « ou »',mO)],["Tout réel est inférieur ou égal à ${{b}}$, ou plus grand que ${{a}}$.","$S=\\mathbb{R}$."],[('ℝ écrit en lettre',['\\mathbb{R}'],'correct')])],options=OS,shared=SI)
GE='x\\geqslant ';LT='x<'
modele(D,'O17c-meme-sens','Traduire « et », « ou » par un ensemble de réels : cas 3','Deux inégalités de même sens.',LO,'2-210',[
 pr(GE+'{{a}}','et',GE+'{{b}}','[{{b}};+\\infty[',[('[{{a}};+\\infty[','« ou » au lieu de « et »',mE),('[{{a}};{{b}}]','Entre les bornes',"Les deux inégalités sont dans le même sens : il n'y a pas de borne à droite.")],["Pour vérifier les deux, il faut être supérieur ou égal au plus grand des deux nombres, ${{b}}$.","$S=[{{b}};+\\infty[$."]),
 pr(GE+'{{b}}','ou',GE+'{{a}}','[{{a}};+\\infty[',[('[{{b}};+\\infty[','« et » au lieu de « ou »',mO),('[{{a}};{{b}}]','Entre les bornes',"Les deux inégalités sont dans le même sens : il n'y a pas de borne à droite.")],["Il suffit d'être supérieur ou égal au plus petit des deux nombres, ${{a}}$.","$S=[{{a}};+\\infty[$."]),
 pr(LT+'{{b}}','et',LT+'{{a}}',']-\\infty;{{a}}[',[(']-\\infty;{{b}}[','« ou » au lieu de « et »',mE),(']{{a}};{{b}}[','Entre les bornes',"Les deux inégalités sont dans le même sens : il n'y a pas de borne à gauche.")],["Pour vérifier les deux, il faut être plus petit que le plus petit des deux nombres, ${{a}}$.","$S=]-\\infty;{{a}}[$."]),
 pr(LT+'{{a}}','ou',LT+'{{b}}',']-\\infty;{{b}}[',[(']-\\infty;{{a}}[','« et » au lieu de « ou »',mO),(']{{a}};{{b}}[','Entre les bornes',"Les deux inégalités sont dans le même sens : il n'y a pas de borne à gauche.")],["Il suffit d'être plus petit que le plus grand des deux nombres, ${{b}}$.","$S=]-\\infty;{{b}}[$."])],options=OS,shared=SI)
