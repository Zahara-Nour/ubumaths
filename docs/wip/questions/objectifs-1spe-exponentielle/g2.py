"""Équations, inéquations et signe : 13 modèles (objectifs 5 à 8)."""
from lib import *
D='1spe-objectifs-exponentielle-resoudre'
RS='Résous.'; P5='1SPE-405'; VA='Fonction exponentielle > variations'
POS="Une exponentielle est toujours strictement positive."
CR="La fonction exponentielle est strictement croissante"
def cmp3(l,r): return choix(['$'+l+'<'+r+'$','$'+l+'>'+r+'$','$'+l+'='+r+'$'],fixe=True)
def idx(l,r): return '{{if:%s<%s|0|{{if:%s>%s|1|2}}}}'%(l,r,l,r)
sg="{{if:%s<%s|<|{{if:%s>%s|>|=}}}}"
# O5
H5="Écris les deux nombres sous la forme d'une seule exponentielle, puis compare les exposants."
def cp(l,r,L_,R_,vs,dr,err,cond,st): return V("Compare ces deux nombres.\n\n"+cmp3(l,r),vs,[B(idx(L_,R_),*err)],[st,CR+" et ${{eval:%s}}%s{{eval:%s}}$, donc $%s%s%s$."%(L_,sg%(L_,R_,L_,R_),R_,l,sg%(L_,R_,L_,R_),r)],H5,dr,cond)
M(D,'O5a-comparer-deux-nombres',"Comparer deux nombres écrits avec des exponentielles","Comparer sans calculatrice, un seul couple.",VA,P5,1,45,[
 cp(ex('-{{a}}'),ex('-{{b}}'),'-a','-b',{'a':'2..9','b':'2..9'},{'a':5,'b':3},[('{{if:a<b|0|1}}','Signes oubliés',"Les exposants sont négatifs : compare $-{{a}}$ et $-{{b}}$, pas ${{a}}$ et ${{b}}$.")],['a != b'],"Les exposants sont $-{{a}}$ et $-{{b}}$."),
 cp(fr('1',ex('{{a}}')),ex('-{{b}}'),'-a','-b',{'a':'2..9','b':'2..9'},{'a':4,'b':7},[('{{if:a<b|0|1}}','Signes oubliés',"$\\dfrac{1}{"+ex('{{a}}')+"}="+ex('-{{a}}')+"$ : compare $-{{a}}$ et $-{{b}}$.")],['a != b'],"$\\dfrac{1}{"+ex('{{a}}')+"}="+ex('-{{a}}')+"$."),
 cp('\\left('+ex('{{a}}')+'\\right)^{ {{n}} }',ex('{{b}}'),'n*a','b',{'a':'2..5','n':'2..4','k':'-3..3','b':'eval:n*a+k'},{'a':3,'n':2,'k':-1},[('{{if:a+n<b|0|{{if:a+n>b|1|2}}}}','Exposants ajoutés',"Pour une puissance, les exposants se multiplient.")],['(a+n-b)*(n*a-b) <= 0','a+n != n*a'],"$\\left("+ex('{{a}}')+"\\right)^{ {{n}} }="+ex('{{eval:n*a}}')+"$."),
 cp(ex('{{s}}{{a}}'.replace('{{s}}','-')),'1','-a','0',{'a':'2..9'},{'a':3},[('1','Nombre négatif oublié',"$1="+e+"^{0}$ : compare $-{{a}}$ et $0$."),('2','Exponentielle prise pour 1',"$"+e+"^{u}=1$ seulement pour $u=0$.")],[],"$1="+e+"^{0}$.")])
H5b="Écris chaque nombre sous la forme $"+e+"^{\\cdots}$, puis range les exposants."
def RG(et,vs,st,dr,cond,faux): return V("Range ces nombres du plus petit au plus grand.\n\n```ranger\nsigne: <\n"+'\n'.join('- $'+x+'$' for x in et)+"\n```",vs,[],st,H5b,dr,cond,extra=faux)
M(D,'O5b-ranger-quatre-nombres',"Comparer des exponentielles : cas 1","Quatre nombres à ranger.",VA,P5,2,75,[
 RG([fr('1',ex('{{b}}')),ex('-{{a}}'),'1','\\left('+ex('{{c}}')+'\\right)^{ {{d}} }'],{'a':'1..4','b':'2..7','c':'2..4','d':'2..4'},["$\\dfrac{1}{"+ex('{{b}}')+"}="+ex('-{{b}}')+"$, $1="+e+"^{0}$ et $\\left("+ex('{{c}}')+"\\right)^{ {{d}} }="+ex('{{eval:c*d}}')+"$.",CR+" et $-{{b}}<-{{a}}<0<{{eval:c*d}}$."],{'a':2,'b':3,'c':2,'d':3},['a > 1','a < b'],[('exposants négatifs inversés',(1,0,2,3)),('1 placé en premier',(2,0,1,3))]),
 RG([ex('-{{b}}'),fr(ex('{{a}}'),ex('{{eval:a+1}}')),e,ex('{{a}}')+'\\times '+ex('{{c}}')],{'a':'2..5','b':'2..6','c':'2..5'},["$"+fr(ex('{{a}}'),ex('{{eval:a+1}}'))+"="+ex('-1')+"$, $"+e+"="+e+"^{1}$ et $"+ex('{{a}}')+"\\times "+ex('{{c}}')+"="+ex('{{eval:a+c}}')+"$.",CR+" et $-{{b}}<-1<1<{{eval:a+c}}$."],{'a':2,'b':3,'c':4},['a != c'],[('exposants négatifs inversés',(1,0,2,3)),('ordre décroissant',(3,2,1,0))]),
 RG([ex('-{{b}}'),'1',ex('0.5'),fr('1',ex('-{{a}}'))],{'a':'2..6','b':'2..6'},["$1="+e+"^{0}$ et $\\dfrac{1}{"+ex('-{{a}}')+"}="+ex('{{a}}')+"$.",CR+" et $-{{b}}<0<0.5<{{a}}$."],{'a':2,'b':4},['a != b'],[('inverse mal placé',(3,0,1,2)),('1 placé après la racine',(0,2,1,3))])])
H5c="Compare d'abord les exposants : multiplier une inégalité par un nombre négatif change son sens."
IMP="on ne peut pas savoir"
def XY(l,r,ok,vs,st,dr,m): return V("Soit $x$ et $y$ deux réels tels que $x<y$. Alors :\n\n"+choix(['$'+l+'<'+r+'$','$'+l+'>'+r+'$',IMP],fixe=True),vs,[B(ok,(str(1-int(ok)),'Sens inversé',m),('2','Pas de conclusion',"L'ordre des exposants suffit : la fonction exponentielle est strictement croissante."))],st,H5c,dr)
MN="Multiplier par un nombre négatif change le sens de l'inégalité."
M(D,'O5c-comparer-avec-x-inferieur-a-y',"Comparer des exponentielles : cas 2","Deux exponentielles de x et de y, avec x < y.",VA,P5,2,45,[
 XY(ex('-{{k}}x'),ex('-{{k}}y'),'1',{'k':'2..9'},["$x<y$ et $-{{k}}<0$, donc $-{{k}}x>-{{k}}y$.",CR+" : l'ordre reste le même, $"+ex('-{{k}}x')+">"+ex('-{{k}}y')+"$."],{'k':2},MN),
 XY(ex('{{a}}-{{k}}x'),ex('{{a}}-{{k}}y'),'1',{'k':'2..9','a':'1..9'},["$x<y$ donne $-{{k}}x>-{{k}}y$, puis ${{a}}-{{k}}x>{{a}}-{{k}}y$.",CR+" : l'ordre reste le même, $"+ex('{{a}}-{{k}}x')+">"+ex('{{a}}-{{k}}y')+"$."],{'k':3,'a':5},MN),
 XY(ex('{{k}}x{{b;+}}'),ex('{{k}}y{{b;+}}'),'0',{'k':'2..9','b':'1..9;±'},["$x<y$ et ${{k}}>0$, donc ${{k}}x{{b;+}}<{{k}}y{{b;+}}$.",CR+" : l'ordre reste le même, $"+ex('{{k}}x{{b;+}}')+"<"+ex('{{k}}y{{b;+}}')+"$."],{'k':2,'b':-3},"${{k}}$ est positif : le sens de l'inégalité ne change pas."),
 XY('-'+ex('{{k}}x'),'-'+ex('{{k}}y'),'1',{'k':'2..9'},["$x<y$ donne $"+ex('{{k}}x')+"<"+ex('{{k}}y')+"$.","On multiplie par $-1$ : $-"+ex('{{k}}x')+">-"+ex('{{k}}y')+"$."],{'k':2},MN)])
# O6
T6="Résoudre une équation avec des exponentielles : cas %d"
H6="$"+e+"^{u}="+e+"^{v}$ quand $u=v$ : compare les exposants."
SB="En passant ${{b}}$ dans l'autre membre, on change son signe."
M(D,'O6a-equation-deux-exponentielles',T6%1,"Égalité de deux exponentielles.",EE,P5,1,75,[
 eq(ex('{{a}}x{{b;+}}')+'='+ex('{{c}}x{{d;+}}'),{'a':'2..7','b':'1..9;±','c':'2..7;±','d':'1..9;±'},S(st_('{{eval:(d-b)/(a-c)}}'),(st_('{{eval:(d+b)/(a-c)}}'),'Signe de b',SB),(st_('{{eval:(d-b)/(a+c)}}'),'Signe de c',"En passant ${{c}}x$ dans l'autre membre, on change son signe.")),
  ["Les exposants sont égaux : ${{a}}x{{b;+}}={{c}}x{{d;+}}$.","${{eval:a-c}}x={{eval:d-b}}$, donc $x={{eval:(d-b)/(a-c)}}$."],H6,{'a':5,'b':2,'c':3,'d':6},['d != b','abs(a-c) > 1','a+c != 0','a+c != a-c']),
 eq(ex('x^2')+'='+ex('{{eval:r+s}}x{{eval:-r*s;+}}'),{'r':'-6..6','s':'2..7'},S(st_('{{r}}','{{s}}'),(st_('{{eval:-r}}','{{eval:-s}}'),'Signes',"Vérifie les signes des racines : remplace $x$ dans l'équation."),(st_('{{s}}'),'Une seule solution',"L'équation des exposants est du second degré : cherche ses deux racines.")),
  ["Les exposants sont égaux : $x^2={{eval:r+s}}x{{eval:-r*s;+}}$, soit $x^2{{eval:-(r+s);+}}x{{eval:r*s;+}}=0$.","Les racines sont ${{r}}$ et ${{s}}$."],H6,{'r':-2,'s':5},['r != 0','r < s','abs(r+s) > 1']),
 eq(ex('x^2')+'='+ex('{{eval:k^2}}'),{'k':'2..9'},S(st_('-{{k}}','{{k}}'),(st_('{{k}}'),'Solution oubliée',"$(-{{k}})^2$ vaut aussi ${{eval:k^2}}$."),(st_('{{eval:k^2}}'),'Carré oublié',"L'exposant est $x^2$, pas $x$.")),
  ["Les exposants sont égaux : $x^2={{eval:k^2}}$.","$x=-{{k}}$ ou $x={{k}}$."],H6,{'k':3})],consigne=RS)
H6b="Écris le membre de droite comme une exponentielle : $1="+e+"^{0}$, $"+e+"="+e+"^{1}$, $\\dfrac{1}{"+e+"}="+e+"^{-1}$."
E1=lambda x:(x,'Exposant égal à 1',"$1="+e+"^{0}$ : l'exposant vaut $0$, pas $1$.")
M(D,'O6b-equation-second-membre-a-ecrire',T6%2,"Second membre égal à 1, à e ou à 1/e.",EE,P5,1,60,[
 eq(ex('{{a}}x{{b;+}}')+'=1',{'a':'2..7','b':'1..9;±'},S(st_('{{eval:-b/a}}'),E1(st_('{{eval:(1-b)/a}}')),(st_('{{eval:b/a}}'),'Signe de b',SB),(VIDE,'Aucune solution',"$1="+e+"^{0}$ : l'exposant peut être nul.")),
  ["$1="+e+"^{0}$, donc ${{a}}x{{b;+}}=0$.","$x={{eval:-b/a}}$."],H6b,{'a':2,'b':5}),
 eq(ex('{{a}}x{{b;+}}')+'=\\dfrac{1}{'+e+'}',{'a':'2..7','b':'2..9;±'},S(st_('{{eval:(-1-b)/a}}'),(st_('{{eval:(1-b)/a}}'),"Signe de l'exposant","$\\dfrac{1}{"+e+"}="+e+"^{-1}$ : l'exposant vaut $-1$, pas $1$."),(st_('{{eval:-b/a}}'),'Exposant nul',"$"+e+"^{0}=1$, pas $\\dfrac{1}{"+e+"}$.")),
  ["$\\dfrac{1}{"+e+"}="+e+"^{-1}$, donc ${{a}}x{{b;+}}=-1$.","${{a}}x={{eval:-1-b}}$, donc $x={{eval:(-1-b)/a}}$."],H6b,{'a':3,'b':5}),
 eq(ex('{{b}}-{{a}}x')+'='+e,{'a':'2..7','b':'2..9'},S(st_('{{eval:(b-1)/a}}'),(st_('{{eval:b/a}}'),'Exposant nul',"$"+e+"="+e+"^{1}$ : l'exposant vaut $1$, pas $0$."),(st_('{{eval:(1-b)/a}}'),'Signe',"On divise par $-{{a}}$ : vérifie le signe de la solution.")),
  ["$"+e+"="+e+"^{1}$, donc ${{b}}-{{a}}x=1$.","$-{{a}}x={{eval:1-b}}$, donc $x={{eval:(b-1)/a}}$."],H6b,{'a':2,'b':6}),
 eq(ex('x^2-{{eval:k^2}}')+'=1',{'k':'2..9'},S(st_('-{{k}}','{{k}}'),(st_('{{k}}'),'Solution oubliée',"$(-{{k}})^2$ vaut aussi ${{eval:k^2}}$."),E1(st_('-\\sqrt{ {{eval:k^2+1}} }','\\sqrt{ {{eval:k^2+1}} }'))),
  ["$1="+e+"^{0}$, donc $x^2-{{eval:k^2}}=0$, soit $x^2={{eval:k^2}}$.","$x=-{{k}}$ ou $x={{k}}$."],H6b,{'k':3})],consigne=RS)
H6c="Quelles valeurs une exponentielle peut-elle prendre ?"
NJ="Quand l'exposant est nul, l'exponentielle vaut $1$, pas $0$."
M(D,'O6c-equation-second-membre-negatif-ou-nul',T6%3,"Exponentielle égale à un nombre négatif ou nul.",EE,P5,1,60,[
 eq(ex('{{a}}x{{b;+}}')+'=0',{'a':'2..7','b':'1..9;±'},S(VIDE,(st_('{{eval:-b/a}}'),'Exposant nul',NJ),(R,'Tous les réels',POS+" Elle ne vaut jamais $0$.")),
  [POS,"Elle ne s'annule jamais : l'équation n'a pas de solution."],H6c,{'a':2,'b':1}),
 eq(ex('{{a}}x{{b;+}}')+'=-{{k}}',{'a':'2..7','b':'1..9;±','k':'1..9'},S(VIDE,(st_('{{eval:(-k-b)/a}}'),'Exponentielle oubliée',"L'équation compare l'exponentielle à $-{{k}}$, pas l'exposant."),(st_('{{eval:-b/a}}'),'Exposant nul',"Quand l'exposant est nul, l'exponentielle vaut $1$, pas $-{{k}}$.")),
  [POS,"Elle ne peut pas valoir $-{{k}}$ : l'équation n'a pas de solution."],H6c,{'a':2,'b':1,'k':5}),
 eq('{{m}}'+ex('{{a}}x')+'+{{p}}={{q}}',{'m':'2..5','a':'2..7;±','k':'1..4','q':'1..9','p':'eval:q+m*k'},S(VIDE,(st_('0'),'Exponentielle prise pour 1',"Pour $x=0$, le membre de gauche vaut ${{eval:m+p}}$, pas ${{q}}$."),(R,'Tous les réels',"Le membre de gauche est toujours strictement plus grand que ${{p}}$.")),
  ["${{m}}"+ex('{{a}}x')+"={{q}}-{{p}}={{eval:-m*k}}$, donc $"+ex('{{a}}x')+"={{eval:-k}}$.",POS+" L'équation n'a pas de solution."],H6c,{'m':3,'a':2,'k':2,'q':1})],consigne=RS)
H6d="Un produit est nul quand l'un de ses facteurs est nul. Quels facteurs peuvent s'annuler ?"
JA="$"+ex('{{k}}x')+"$ ne s'annule jamais : ce facteur ne donne pas de solution."
r_='{{eval:-b/a}}'
M(D,'O6d-equation-produit-nul',T6%4,"Produit nul.",EE,P5,2,75,[
 eq('({{a}}x{{b;+}})'+ex('{{k}}x')+'=0',{'a':'2..7','b':'1..9;±','k':'2..5;±'},S(st_(r_),(st_(r_,'0'),'Exponentielle prise pour nulle en 0',JA),(st_('{{eval:b/a}}'),'Signe',"Résous ${{a}}x{{b;+}}=0$ : attention au signe de la solution."),(VIDE,'Aucune solution',"L'autre facteur, ${{a}}x{{b;+}}$, peut s'annuler.")),
  ["$"+ex('{{k}}x')+"$ ne s'annule jamais, donc ${{a}}x{{b;+}}=0$.","$x="+r_+"$."],H6d,{'a':2,'b':-3,'k':3}),
 eq('({{a}}x{{b;+}})\\left('+ex('{{k}}x')+'-1\\right)=0',{'a':'2..7','b':'1..9;±','k':'2..5;±'},S(st_(r_,'0'),(st_(r_),'Solution oubliée',"$"+ex('{{k}}x')+"-1$ peut s'annuler : $"+ex('{{k}}x')+"=1$ pour $x=0$."),(st_('{{eval:b/a}}','0'),'Signe',"Résous ${{a}}x{{b;+}}=0$ : attention au signe de la solution.")),
  ["${{a}}x{{b;+}}=0$ donne $x="+r_+"$.","$"+ex('{{k}}x')+"=1="+e+"^{0}$ donne $x=0$."],H6d,{'a':3,'b':4,'k':2}),
 eq('({{a}}x{{b;+}})\\left('+ex('{{k}}x')+'+{{c}}\\right)=0',{'a':'2..7','b':'1..9;±','k':'2..5;±','c':'1..9'},S(st_(r_),(st_(r_,'0'),'Facteur qui ne s\'annule pas',"$"+ex('{{k}}x')+"+{{c}}$ est strictement positif : il ne s'annule jamais."),(st_('{{eval:b/a}}'),'Signe',"Résous ${{a}}x{{b;+}}=0$ : attention au signe de la solution.")),
  ["$"+ex('{{k}}x')+"+{{c}}>0$ : ce facteur ne s'annule jamais.","Il reste ${{a}}x{{b;+}}=0$, donc $x="+r_+"$."],H6d,{'a':2,'b':5,'k':2,'c':4}),
 eq('(x^2-{{eval:m^2}})'+ex('{{k}}x')+'=0',{'m':'2..9','k':'2..5;±'},S(st_('-{{m}}','{{m}}'),(st_('{{m}}'),'Solution oubliée',"$(-{{m}})^2$ vaut aussi ${{eval:m^2}}$."),(st_('-{{m}}','0','{{m}}'),'Exponentielle prise pour nulle en 0',JA)),
  ["$"+ex('{{k}}x')+"$ ne s'annule jamais, donc $x^2={{eval:m^2}}$.","$x=-{{m}}$ ou $x={{m}}$."],H6d,{'m':4,'k':-2})],consigne=RS)
# O7
T7="Résoudre une inéquation avec des exponentielles : cas %d"
H7="L'exponentielle est strictement croissante : les exposants sont dans le même ordre. Attention si tu divises par un nombre négatif."
SE="Vérifie le sens : il change seulement quand on divise par un nombre négatif."
def go(r): return ']-\\infty;%s['%r
def do(r): return ']%s;+\\infty['%r
def INE(l,op_,r,vs,c,rac,errs,st,h,dr,cond=()):
    "u op v équivaut à c·x op … ; c = coefficient de x, rac = racine"
    large=op_ in('\\leqslant','\\geqslant'); inf_=op_ in('\\leqslant','<')
    G,Dd=(g_,d_) if large else (go,do); G2,D2=(go,do) if large else (g_,d_)
    a,b=(G,Dd) if inf_ else (Dd,G); a2,b2=(G2,D2) if inf_ else (D2,G2)
    fin="$x{{if:%s>0|%s|%s}}%s$."%(c,op_,{'\\leqslant':'\\geqslant ','\\geqslant':'\\leqslant ','<':'>','>':'<'}[op_],rac)
    return eq(l+op_+' '+r,vs,S(si(c,a(rac),b(rac)),(si(c,b(rac),a(rac)),'Sens',SE),(si(c,a2(rac),b2(rac)),'Borne',"L'inégalité est %s : la borne est %s."%(('large','comprise') if large else ('stricte','exclue'))),*[(si(c,a(x),b(x)),l_,m) for x,l_,m in errs]),st+["On divise par ${{eval:%s}}$, qui est {{if:%s>0|positif|négatif}} : %s"%(c,c,fin)],h,dr,cond)
rc='{{eval:(d-b)/(a-c)}}'
def two(op_,dr): return INE(ex('{{a}}x{{b;+}}'),op_,ex('{{c}}x{{d;+}}'),{'a':'2..7;±','b':'1..9;±','c':'2..7;±','d':'1..9;±'},'a-c',rc,[('{{eval:(d+b)/(a-c)}}','Signe de b',SB)],["On compare les exposants : ${{a}}x{{b;+}}"+op_+" {{c}}x{{d;+}}$.","${{eval:a-c}}x"+op_+" {{eval:d-b}}$."],H7,dr,['d != b','abs(a-c) > 1'])
def un(op_,dr): return INE(ex('{{a}}x{{b;+}}'),op_,ex('{{d}}'),{'a':'2..7;±','b':'1..9;±','d':'2..9;±'},'a','{{eval:(d-b)/a}}',[('{{eval:(d+b)/a}}','Signe de b',SB)],["On compare les exposants : ${{a}}x{{b;+}}"+op_+" {{d}}$.","${{a}}x"+op_+" {{eval:d-b}}$."],H7,dr,['d != b','d+b != 0'])
M(D,'O7a-inequation-deux-exponentielles',T7%1,"Comparer deux exponentielles.",EE,P5,2,75,[two('\\leqslant',{'a':5,'b':1,'c':2,'d':7}),two('>',{'a':2,'b':3,'c':5,'d':-4}),un('<',{'a':-3,'b':1,'d':4}),un('\\geqslant',{'a':-2,'b':5,'d':3})],consigne=RS)
def um(op_,mem,v,ecr,vs,dr,err,cond): return INE(ex('{{a}}x{{b;+}}'),op_,mem,vs,'a','{{eval:(%s-b)/a}}'%v,err,["$"+mem+"="+ecr+"$, donc ${{a}}x{{b;+}}"+op_+" %s$."%v,"${{a}}x"+op_+" {{eval:%s-b}}$."%v],H6b,dr,cond)
vab={'a':'2..7;±','b':'2..9;±'}
M(D,'O7b-inequation-second-membre-a-ecrire',T7%2,"Second membre égal à 1, à e ou à 1/e.",EE,P5,2,75,[
 um('\\geqslant','1','0',e+'^{0}',vab,{'a':-2,'b':5},[('{{eval:(1-b)/a}}','Exposant égal à 1',"$1="+e+"^{0}$ : on compare l'exposant à $0$, pas à $1$.")],[]),
 um('<','\\dfrac{1}{'+e+'}','-1',e+'^{-1}',vab,{'a':3,'b':5},[('{{eval:(1-b)/a}}',"Signe de l'exposant","$\\dfrac{1}{"+e+"}="+e+"^{-1}$ : on compare l'exposant à $-1$, pas à $1$.")],[]),
 um('\\leqslant',e,'1',e+'^{1}',vab,{'a':-3,'b':4},[('{{eval:-b/a}}','Exposant nul',"$"+e+"="+e+"^{1}$ : on compare l'exposant à $1$, pas à $0$.")],[]),
 um('>','1','0',e+'^{0}',vab,{'a':2,'b':-3},[('{{eval:(1-b)/a}}','Exposant égal à 1',"$1="+e+"^{0}$ : on compare l'exposant à $0$, pas à $1$.")],[])],consigne=RS)
def TV(l,op_,r,ok,vs,errs,st,dr): return eq(l+op_+' '+r,vs,S(R if ok else VIDE,(VIDE if ok else R,'Conclusion inverse',"Une exponentielle est toujours strictement positive : l'inégalité est %s vraie."%('toujours' if ok else 'jamais')),*errs),st,H6c,dr)
ab={'a':'2..7;±','b':'1..9;±'}; rb='{{eval:-b/a}}'
M(D,'O7c-inequation-toujours-ou-jamais-vraie',T7%3,"Second membre négatif ou nul.",EE,P5,2,60,[
 TV(ex('{{a}}x{{b;+}}'),'>','0',1,ab,[(si('a',do(rb),go(rb)),"Signe de l'exposant","L'exposant peut être négatif : l'exponentielle, elle, reste positive.")],[POS,"L'inégalité est vraie pour tout réel $x$ : $S=\\mathbb{R}$."],{'a':2,'b':-5}),
 TV(ex('{{a}}x{{b;+}}'),'\\leqslant','0',0,ab,[(si('a',g_(rb),d_(rb)),"Signe de l'exposant","L'exposant peut être négatif : l'exponentielle, elle, reste positive."),(st_(rb),'Exposant nul',NJ)],[POS,"Elle n'est jamais négative ni nulle : $S=\\emptyset$."],{'a':3,'b':4}),
 TV(ex('{{a}}x{{b;+}}'),'\\geqslant','-{{k}}',1,{**ab,'k':'1..9'},[(si('a',d_('{{eval:(-k-b)/a}}'),g_('{{eval:(-k-b)/a}}')),'Exponentielle oubliée',"C'est l'exponentielle qu'on compare à $-{{k}}$, pas l'exposant.")],[POS,"Elle est donc toujours plus grande que $-{{k}}$ : $S=\\mathbb{R}$."],{'a':-2,'b':1,'k':3}),
 TV('{{m}}'+ex('{{a}}x')+'+{{p}}','<','{{q}}',0,{'m':'2..5','a':'2..7;±','k':'1..4','q':'1..9','p':'eval:q+m*k'},[(si('a',go('0'),do('0')),'Exponentielle comparée à 1',"L'inéquation donne $"+ex('{{a}}x')+"<{{eval:-k}}$, pas $"+ex('{{a}}x')+"<1$.")],["L'inéquation donne ${{m}}"+ex('{{a}}x')+"<{{eval:-m*k}}$, soit $"+ex('{{a}}x')+"<{{eval:-k}}$.",POS+" $S=\\emptyset$."],{'m':3,'a':2,'k':2,'q':1})],consigne=RS)
# O8
T8="Étudier le signe d'une expression avec une exponentielle : cas %d"
P8='1SPE-292'
def SGN_(expr,t,bl,vs,js,st,h,dr,cond=(),extra=()): return V("Complète le tableau de signes de $f(x)="+expr+"$.\n\n"+t,vs,bl,st+[sol(t)],h,dr,cond,js,extra)
def l3(z,a,b,c): return ['-inf,'+z+': ?'+a,z+': '+b,z+',+inf: ?'+c]
nq=lambda c:s_('-(%s)'%c)
def ta(k):
    z='{{eval:-b/a}}'
    return tab('-inf, ?'+z+', +inf',[('{{a}}x{{b;+}}',l3(z,nq('a'),'z',s_('a'))),(ex(k),['-inf,'+z+': ?+',z+',+inf: ?+']),('f(x)',l3(z,nq('a'),'z',s_('a')))])
RA=('{{eval:b/a}}','Signe',"Résous ${{a}}x{{b;+}}=0$ : attention au signe.")
RI=lambda:(('{{eval:-a/b}}','Fraction inversée',"${{a}}x={{eval:-b}}$ : divise par ${{a}}$."))
def sa(k,dr):
    kk='{{k}}x' if k else 'x'; vs={'a':'2..6;±','b':'1..9;±'}
    if k: vs['k']='2..5;±' if k>0 else '-5..-2'
    x=tex(F(-dr['b'],dr['a'])) ; u,w=('-','+') if dr['a']>0 else ('+','-')
    j=[x,u,w,'+','+',u,w]
    return SGN_('({{a}}x{{b;+}})'+ex(kk),ta(kk),[E(RA,RI())]+[E0]*6,vs,j,["$"+ex(kk)+">0$ pour tout réel $x$ : $f(x)$ a le signe de ${{a}}x{{b;+}}$.","${{a}}x{{b;+}}$ s'annule en ${{eval:-b/a}}$."],"Quel est le signe d'une exponentielle ?",dr,['a != b','a != -b'],[('exponentielle prise pour négative',[x,u,w,'-','-',w,u])])
M(D,'O8a-signe-affine-fois-exponentielle',T8%1,"Produit d'une expression affine et d'une exponentielle.",VA,P8,2,120,[sa(-1,{'a':2,'b':-3,'k':-2}),sa(0,{'a':-2,'b':5}),sa(1,{'a':3,'b':4,'k':4})])
H8b="Cherche d'abord pour quels $x$ l'expression est positive : écris $1="+e+"^{0}$ ou $"+e+"="+e+"^{1}$."
def sb(expr,z,c,errs,vs,st,dr,j,cond=()):
    t=tab('-inf, ?'+z+', +inf',[('f(x)',l3(z,nq(c),'z',s_(c)))]); u,w=('-','+') if j[1]>0 else ('+','-')
    return SGN_(expr,t,[E(*errs),E0,E0],vs,[j[0],u,w],st,H8b,dr,cond,[('signes inversés',[j[0],w,u])])
SIG="$f(x)$ est {{if:%s>0|négatif, puis positif|positif, puis négatif}}."
M(D,'O8b-signe-exponentielle-moins-un-nombre',T8%2,"Différence entre une exponentielle et 1 ou e.",VA,P8,2,90,[
 sb(ex('{{a}}x{{b;+}}')+'-1','{{eval:-b/a}}','a',[('{{eval:(1-b)/a}}','Exposant égal à 1',"$1="+e+"^{0}$ : l'exposant vaut $0$, pas $1$."),('{{eval:b/a}}','Signe',"Résous ${{a}}x{{b;+}}=0$ : attention au signe.")],{'a':'2..6;±','b':'1..9;±'},["$f(x)>0$ quand $"+ex('{{a}}x{{b;+}}')+">"+e+"^{0}$, soit ${{a}}x{{b;+}}>0$.",SIG%'a'],{'a':-2,'b':3},(tex(F(3,2)),-1)),
 sb(ex('{{a}}x{{b;+}}')+'-'+e,'{{eval:(1-b)/a}}','a',[('{{eval:-b/a}}','Exposant nul',"$"+e+"="+e+"^{1}$ : l'exposant vaut $1$, pas $0$."),('{{eval:(1+b)/a}}','Signe',"Résous ${{a}}x{{b;+}}=1$ : attention au signe.")],{'a':'2..6;±','b':'2..9;±'},["$f(x)>0$ quand $"+ex('{{a}}x{{b;+}}')+">"+e+"^{1}$, soit ${{a}}x{{b;+}}>1$.",SIG%'a'],{'a':2,'b':6},(tex(F(-5,2)),1)),
 sb('1-'+ex('{{a}}x{{b;+}}'),'{{eval:-b/a}}','-a',[('{{eval:(1-b)/a}}','Exposant égal à 1',"$1="+e+"^{0}$ : l'exposant vaut $0$, pas $1$."),('{{eval:b/a}}','Signe',"Résous ${{a}}x{{b;+}}=0$ : attention au signe.")],{'a':'2..6;±','b':'1..9;±'},["$f(x)>0$ quand $"+ex('{{a}}x{{b;+}}')+"<"+e+"^{0}$, soit ${{a}}x{{b;+}}<0$.",SIG%'-a'],{'a':3,'b':-4},(tex(F(4,3)),-1))])
Q4=['strictement positif pour tout réel $x$','strictement négatif pour tout réel $x$','du signe de $x$','du signe contraire de $x$']
MX="Une exponentielle est positive même quand $x$ est négatif : son signe ne dépend pas de $x$."
def sc(expr,ok,vs,st,dr,msg):
    er=[(str(1-ok),'Signe contraire',msg),('2','Signe de x',MX),('3',"Signe contraire de x",MX)]
    return V("Pour tout réel $x$, on pose $f(x)="+expr+"$.\n\n$f(x)$ est :\n\n"+choix(Q4,fixe=True),vs,[B(str(ok),*er)],st,"Quel est le signe d'une exponentielle ? Applique ensuite la règle des signes.",dr)
k5={'k':'2..5'}
M(D,'O8c-signe-constant',T8%3,"Signe d'une expression qui ne change pas de signe.",VA,P8,1,45,[
 sc('-{{m}}'+ex('-{{k}}x'),1,{'m':'2..9','k':'2..5'},["$"+ex('-{{k}}x')+">0$ et $-{{m}}<0$.","Le produit est strictement négatif pour tout réel $x$."],{'m':2,'k':3},"$-{{m}}$ est négatif et l'exponentielle est positive : le produit est négatif."),
 sc('{{m}}'+ex('-{{k}}x'),0,{'m':'2..9','k':'2..5'},["$"+ex('-{{k}}x')+">0$ et ${{m}}>0$.","Le produit est strictement positif pour tout réel $x$."],{'m':4,'k':2},"Le signe moins est dans l'exposant : il ne change pas le signe de l'exponentielle."),
 sc('-'+ex('{{k}}x')+'-{{m}}',1,{'m':'1..9','k':'2..5'},["$-"+ex('{{k}}x')+"<0$ et $-{{m}}<0$.","La somme de deux nombres négatifs est négative : $f(x)$ est strictement négatif."],{'m':3,'k':2},"$-"+ex('{{k}}x')+"$ et $-{{m}}$ sont négatifs : leur somme aussi."),
 sc('(x^2+{{m}})'+ex('-{{k}}x'),0,{'m':'1..9','k':'2..5'},["$x^2+{{m}}>0$ et $"+ex('-{{k}}x')+">0$.","Le produit est strictement positif pour tout réel $x$."],{'m':1,'k':2},"$x^2+{{m}}$ et l'exponentielle sont positifs : le produit aussi.")])
