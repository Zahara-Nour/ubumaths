from lib import *
D='tspe-objectifs-logarithme-resoudre'
RS='Résous.'
POS="Une exponentielle est toujours strictement positive."
# O6
T6="Résoudre une équation avec une exponentielle : cas %d"
H6="Isole l'exponentielle, puis applique $\\ln$ aux deux membres, si c'est possible."
K='2|3|5|6|7|10'
def frl(n,d): return '\\dfrac{ '+n+' }{ '+d+' }'
M(D,'O6a-equation-exponentielle-valeur-positive',T6%1,"Exponentielle égale à un nombre positif.",EE,'TSPE-445',2,75,[
 eq(ex('{{a}}x{{b;+}}')+'={{k}}',{'a':'2..5','b':'1..9;±','k':K},S(st_(frl('\\ln {{k}}{{eval:-b;+}}','{{a}}')),(st_(frl('\\ln {{k}}{{b;+}}','{{a}}')),'Signe de b',"En passant ${{b}}$ dans l'autre membre, on change son signe."),(st_('\\dfrac{\\ln {{k}}}{ {{a}} }{{eval:-b;+}}'),'Division partielle',"On divise tout le membre de droite par ${{a}}$."),(st_('{{eval:(k-b)/a}}'),'ln oublié',"L'exponentielle ne disparaît pas toute seule : applique $\\ln$ aux deux membres.")),
  ["${{k}}>0$ : on applique $\\ln$ aux deux membres, ${{a}}x{{b;+}}=\\ln {{k}}$.","${{a}}x=\\ln {{k}}{{eval:-b;+}}$, donc $x="+frl('\\ln {{k}}{{eval:-b;+}}','{{a}}')+"$."],H6,{'a':2,'b':1,'k':5}),
 eq('{{m}}'+ex('{{a}}x')+'-{{eval:m*k}}=0',{'m':'2..5','a':'2..5','k':K},S(st_('\\dfrac{\\ln {{k}}}{ {{a}} }'),(st_('\\dfrac{\\ln {{eval:m*k}}}{ {{eval:a*m}} }'),'Division trop tôt',"Isole d'abord l'exponentielle : divise par ${{m}}$ avant d'appliquer $\\ln$."),(st_(frl('{{k}}','{{a}}')),'ln oublié',"L'exponentielle ne disparaît pas toute seule : applique $\\ln$ aux deux membres."),(st_('{{a}}\\ln {{k}}'),'Multiplié au lieu de divisé',"On divise par ${{a}}$, on ne multiplie pas.")),
  ["${{m}}"+ex('{{a}}x')+"={{eval:m*k}}$, donc $"+ex('{{a}}x')+"={{k}}$.","${{a}}x=\\ln {{k}}$, donc $x=\\dfrac{\\ln {{k}}}{ {{a}} }$."],H6,{'m':3,'a':2,'k':5}),
 eq(ex('{{b}}-x')+'={{k}}',{'b':'1..9','k':K},S(st_('{{b}}-\\ln {{k}}'),(st_('\\ln {{k}}-{{b}}'),'Signe',"On cherche $x$, pas $-x$ : change tous les signes."),(st_('{{b}}+\\ln {{k}}'),'Signe de ln',"${{b}}-x=\\ln {{k}}$ donne $x={{b}}-\\ln {{k}}$."),(st_('{{eval:b-k}}'),'ln oublié',"L'exponentielle ne disparaît pas toute seule : applique $\\ln$ aux deux membres.")),
  ["${{k}}>0$ : on applique $\\ln$ aux deux membres, ${{b}}-x=\\ln {{k}}$.","$x={{b}}-\\ln {{k}}$."],H6,{'b':4,'k':3})],consigne=RS)
M(D,'O6b-equation-exponentielle-impossible',T6%2,"Exponentielle égale à un nombre négatif ou nul.",EE,'TSPE-445',2,60,[
 eq(ex('{{a}}x{{b;+}}')+'=-{{k}}',{'a':'2..5','b':'1..9;±','k':K},S(VIDE,(st_(frl('-\\ln {{k}}{{eval:-b;+}}','{{a}}')),'ln d\'un nombre négatif',"$\\ln(-{{k}})$ n'existe pas : ce n'est pas $-\\ln {{k}}$."),(st_(frl('\\ln {{k}}{{eval:-b;+}}','{{a}}')),'Signe ignoré',"Le membre de droite est négatif. "+POS)),
  [POS,"Elle ne peut pas valoir $-{{k}}$ : l'équation n'a pas de solution."],H6,{'a':2,'b':1,'k':5}),
 eq('{{m}}'+ex('{{a}}x')+'+{{p}}={{q}}',{'m':'2..5','a':'2..5','k':'1..5','q':'1..9','p':'eval:q+m*k'},S(VIDE,(st_('0'),'Exponentielle prise pour 1',"Pour $x=0$, le membre de gauche vaut ${{eval:m+p}}$, pas ${{q}}$."),('\\mathbb{R}','Tous les réels',"Le membre de gauche est toujours strictement plus grand que ${{p}}$.")),
  ["${{m}}"+ex('{{a}}x')+"={{q}}-{{p}}={{eval:-m*k}}$, donc $"+ex('{{a}}x')+"={{eval:-k}}$.",POS+" L'équation n'a pas de solution."],H6,{'m':3,'a':2,'k':2,'q':1}),
 eq(ex('{{a}}x{{b;+}}')+'=0',{'a':'2..5','b':'1..9;±'},S(VIDE,(st_('{{eval:-b/a}}'),'Exposant nul',"Quand l'exposant est nul, l'exponentielle vaut $1$, pas $0$."),(st_('0'),'x = 0',"Pour $x=0$, l'exponentielle vaut $"+e+"{{if:abs(b-1)>0|^{ {{b}} }|}}$, pas $0$.")),
  [POS,"Elle ne s'annule jamais : l'équation n'a pas de solution."],H6,{'a':2,'b':1})],consigne=RS)
H6c="Écris chaque membre sous la forme d'une seule exponentielle, puis compare les exposants."
M(D,'O6c-equation-plusieurs-exponentielles',T6%3,"Exponentielles à regrouper.",EE,'TSPE-445',2,75,[
 eq(ex('{{a}}x')+'\\times '+ex('{{b}}')+'='+ex('{{c}}x{{d;+}}'),{'a':'4..7','b':'2..9','c':'2..3','d':'1..9;±'},S(st_('{{eval:(d-b)/(a-c)}}'),(st_('{{eval:(d+b)/(a-c)}}'),'Signe de b',"En passant ${{b}}$ dans l'autre membre, on change son signe."),(st_('{{eval:d/(a*b-c)}}'),'Exposants multipliés',"Dans un produit d'exponentielles, les exposants s'ajoutent.")),
  ["$"+ex('{{a}}x{{b;+}}')+"="+ex('{{c}}x{{d;+}}')+"$, donc ${{a}}x{{b;+}}={{c}}x{{d;+}}$.","${{eval:a-c}}x={{eval:d-b}}$, donc $x={{eval:(d-b)/(a-c)}}$."],H6c,{'a':5,'b':2,'c':3,'d':6},['d != b','a-c > 1']),
 eq(ex('{{a}}x{{b;+}}')+'='+fr('1',ex('x')),{'a':'2..5','b':'1..9;±'},S(st_('{{eval:-b/(a+1)}}'),(st_('{{eval:-b/a}}'),'Inverse pris pour 1',"$\\dfrac{1}{"+ex('x')+"}="+ex('-x')+"$ : l'exposant de droite est $-x$, pas $0$."),(st_('{{eval:b/(a+1)}}'),'Signe de b',"En passant ${{b}}$ dans l'autre membre, on change son signe.")),
  ["$\\dfrac{1}{"+ex('x')+"}="+ex('-x')+"$, donc ${{a}}x{{b;+}}=-x$.","${{eval:a+1}}x={{eval:-b}}$, donc $x={{eval:-b/(a+1)}}$."],H6c,{'a':2,'b':-6}),
 eq(ex('x^2')+'='+ex('{{eval:r+s}}x')+'\\times '+ex('{{eval:-r*s}}'),{'r':'-6..6','s':'2..7'},S(st_('{{r}}','{{s}}'),(st_('{{eval:-r}}','{{eval:-s}}'),'Signes',"Vérifie les signes des racines : remplace $x$ dans l'équation."),(st_('{{s}}'),'Une seule solution',"L'équation des exposants est du second degré : cherche ses deux racines.")),
  ["On compare les exposants : $x^2={{eval:r+s}}x{{eval:-r*s;+}}$, soit $x^2{{eval:-(r+s);+}}x{{eval:r*s;+}}=0$.","Les racines sont ${{r}}$ et ${{s}}$."],H6c,{'r':-2,'s':5},['r != 0','r < s','abs(r+s) > 1'])],consigne=RS)
# O7
T7="Résoudre une équation avec des logarithmes : cas %d"
H7="Isole le logarithme, puis applique l'exponentielle aux deux membres."
OUB="$\\ln A=c$ donne $A="+e+"^{c}$ : applique l'exponentielle aux deux membres."
M(D,'O7a-equation-un-seul-logarithme',T7%1,"Un logarithme égal à un nombre.",LE,'TSPE-446',2,75,[
 eq(ln('{{a}}x{{b;+}}')+'={{c}}',{'a':'2..5','b':'1..9;±','c':'-3|-2|2|3|4'},S(st_(frl(ex('{{c}}')+'{{eval:-b;+}}','{{a}}')),(st_(frl(ex('{{c}}')+'{{b;+}}','{{a}}')),'Signe de b',"En passant ${{b}}$ dans l'autre membre, on change son signe."),(st_('{{eval:(c-b)/a}}'),'Exponentielle oubliée',OUB),(st_(frl(ex('{{c}}'),'{{a}}')+'{{eval:-b;+}}'),'Division partielle',"On divise tout le membre de droite par ${{a}}$.")),
  ["${{a}}x{{b;+}}="+ex('{{c}}')+"$, qui est bien strictement positif.","$x="+frl(ex('{{c}}')+'{{eval:-b;+}}','{{a}}')+"$."],H7,{'a':2,'b':1,'c':3}),
 eq('{{m}}\\ln x{{eval:-m*k;+}}=0',{'m':'2..5','k':'2..4;±'},S(st_(ex('{{k}}')),(st_(ex('{{eval:-k}}')),'Signe',"En passant ${{eval:-m*k}}$ dans l'autre membre, on change son signe."),(st_('{{k}}'),'Exponentielle oubliée',OUB),(st_(ex('{{eval:m*k}}')),'Division oubliée',"Divise par ${{m}}$ pour isoler $\\ln x$.")),
  ["${{m}}\\ln x={{eval:m*k}}$, donc $\\ln x={{k}}$.","$x="+ex('{{k}}')+"$."],H7,{'m':3,'k':2}),
 eq(ln('{{a}}x{{b;+}}')+'=0',{'a':'2..5','b':'1..9;±'},S(st_('{{eval:(1-b)/a}}'),(st_('{{eval:-b/a}}'),'ln A = 0 lu A = 0',"$\\ln A=0$ quand $A=1$, pas quand $A=0$."),(VIDE,'Aucune solution',"$\\ln$ s'annule : $\\ln 1=0$."),(st_('{{eval:(1+b)/a}}'),'Signe de b',"En passant ${{b}}$ dans l'autre membre, on change son signe.")),
  ["$\\ln A=0$ quand $A=1$, donc ${{a}}x{{b;+}}=1$.","${{a}}x={{eval:1-b}}$, donc $x={{eval:(1-b)/a}}$."],H7,{'a':2,'b':-5},['b != 1'])],consigne=RS)
H7b="$\\ln A=\\ln B$ donne $A=B$, mais seulement si $A>0$ et $B>0$ : vérifie chaque solution."
def lnab(sg):
    pos=sg>0
    err=[(VIDE,'Solution rejetée à tort',"Pour $x={{x0}}$, les deux expressions valent ${{v}}$, qui est strictement positif : c'est une solution.")] if pos else [(st_('{{x0}}'),'Solution interdite',"Pour $x={{x0}}$, les deux expressions valent ${{v}}$, qui est négatif : les logarithmes n'existent pas.")]
    return eq(ln('{{a}}x{{b;+}}')+'='+ln('{{c}}x{{d;+}}'),{'a':'2..5','c':'2..5','x0':'-5..5','v':('1..9' if pos else '-9..-1'),'b':'eval:v-a*x0','d':'eval:v-c*x0'},
     S(st_('{{x0}}') if pos else VIDE,*err,(st_('{{eval:-x0}}'),'Signe',"Vérifie le signe de la solution en la remplaçant dans l'équation.")),
     ["${{a}}x{{b;+}}={{c}}x{{d;+}}$ donne ${{eval:a-c}}x={{eval:d-b}}$, donc $x={{x0}}$.","Pour $x={{x0}}$, les deux expressions valent ${{v}}$ : "+("strictement positif, donc ${{x0}}$ est solution." if pos else "négatif, donc il n'y a pas de solution.")],H7b,{'a':4,'c':2,'x0':3,'v':5 if pos else -5},['a != c','abs(a-c) > 1','b != 0','d != 0','x0 != 0'])
M(D,'O7b-equation-deux-logarithmes',T7%2,"Égalité de deux logarithmes.",LE,'TSPE-446',2,90,[lnab(1),lnab(-1),
 eq(ln('x^2{{eval:r*s;+}}')+'='+ln('{{eval:r+s}}x'),{'r':'2..9','s':'-7..-1'},S(st_('{{r}}'),(st_('{{s}}','{{r}}'),'Solution interdite gardée',"Pour $x={{s}}$, ${{eval:r+s}}x$ est négatif : le logarithme n'existe pas."),(VIDE,'Tout rejeté',"Pour $x={{r}}$, les deux expressions sont strictement positives.")),
  ["$x^2{{eval:-(r+s);+}}x{{eval:r*s;+}}=0$ a pour racines ${{s}}$ et ${{r}}$.","Pour $x={{s}}$, ${{eval:r+s}}x<0$ : on écarte ${{s}}$. Pour $x={{r}}$, tout est strictement positif."],H7b,{'r':5,'s':-2},['r+s > 1'])],consigne=RS)
H7c="Regroupe en un seul logarithme, résous, puis garde seulement les solutions pour lesquelles chaque logarithme de départ existe."
AJ="$\\ln A+\\ln B=\\ln(AB)$, pas $\\ln(A+B)$."
M(D,'O7c-equation-somme-de-logarithmes',T7%3,"Somme de logarithmes, une racine à écarter.",LE,'TSPE-446',3,120,[
 eq('\\ln x+\\ln(x+{{a}})=\\ln {{eval:r*(r+a)}}',{'r':'1..6','a':'1..7'},S(st_('{{r}}'),(st_('{{eval:-r-a}}','{{r}}'),'Racine interdite gardée',"$\\ln x$ n'existe que pour $x>0$ : écarte la racine négative."),(st_('{{eval:(r*(r+a)-a)/2}}'),'Somme dans le logarithme',AJ)),
  ["$\\ln\\left(x(x+{{a}})\\right)=\\ln {{eval:r*(r+a)}}$, donc $x^2+{{if:a==1||{{a}}}}x-{{eval:r*(r+a)}}=0$.","Les racines sont ${{eval:-r-a}}$ et ${{r}}$. Il faut $x>0$ : on garde ${{r}}$."],H7c,{'r':2,'a':3},['r*(r+a)-a != 2*r']),
 eq('\\ln(x-{{a}})+\\ln(x-{{b}})=\\ln {{eval:(r-a)*(r-b)}}',{'a':'1..4','b':'2..6','r':'4..10'},S(st_('{{r}}'),(st_('{{eval:a+b-r}}','{{r}}'),'Racine interdite gardée',"Il faut $x>{{b}}$ pour que les deux logarithmes existent."),(st_('{{eval:((r-a)*(r-b)+a+b)/2}}'),'Somme dans le logarithme',AJ)),
  ["$(x-{{a}})(x-{{b}})={{eval:(r-a)*(r-b)}}$, donc $x^2-{{eval:a+b}}x{{eval:a*b-(r-a)*(r-b);+}}=0$.","Les racines sont ${{eval:a+b-r}}$ et ${{r}}$. Il faut $x>{{b}}$ : on garde ${{r}}$."],H7c,{'a':1,'b':3,'r':5},['a < b','r > b','a*b != (r-a)*(r-b)','(r-a)*(r-b)+a+b != 2*r','(r-a)*(r-b) > 1']),
 eq('2\\ln x=\\ln(x+{{eval:r^2-r}})',{'r':'2..9'},S(st_('{{r}}'),(st_('{{eval:1-r}}','{{r}}'),'Racine interdite gardée',"$\\ln x$ n'existe que pour $x>0$ : écarte la racine négative."),(st_('{{eval:r^2-r}}'),'2 ln x = ln(2x)',"$2\\ln x=\\ln\\left(x^2\\right)$, pas $\\ln(2x)$.")),
  ["$\\ln\\left(x^2\\right)=\\ln(x+{{eval:r^2-r}})$, donc $x^2-x-{{eval:r^2-r}}=0$.","Les racines sont ${{eval:1-r}}$ et ${{r}}$. Il faut $x>0$ : on garde ${{r}}$."],H7c,{'r':3},['r != 2'])],consigne=RS)
# O8
T8="Résoudre une équation du second degré en eˣ ou en ln x : %s"
SOM='{{eval:-(p+q);+}}'; PRO='{{eval:p*q;+}}'
H8="Pose $X="+e+"^{x}$ ou $X=\\ln x$ : tu obtiens une équation du second degré. Reviens ensuite à $x$."
RX="Ce sont les valeurs de $X$, pas celles de $x$ : il reste à revenir à $x$."
def pas(E2,E1,X_,q_neg,SS,errs,vs,dr,cond,fin):
    return V('$$'+E2+SOM+E1+PRO+'=0$$\n\nOn pose $X='+X_+'$. L\'équation devient $?=0$.\n\nLes solutions en $X$ : $?$\n\n$S=?$',vs,
     [B('X^2'+SOM+'X'+PRO,('X^2'+SOM+PRO,'X oublié',"$"+E1+"$ devient $X$ : le terme du milieu contient $X$.")),S(st_('{{p}}','{{q}}'),(st_('{{eval:-p}}','{{eval:-q}}'),'Signes',"Vérifie les signes des racines : leur somme est ${{eval:p+q}}$.")),S(SS,*errs)],
     ["$X^2"+SOM+"X"+PRO+"=0$ a pour racines ${{p}}$ et ${{q}}$.",fin],H8,dr,cond)
E2=ex('2x'); E1x=e+'^{x}'; L2='\\left(\\ln x\\right)^2'; L1='\\ln x'
def esp(c): return '\\ln {{%s}}'%c
M(D,'O8a-second-degre-pas-a-pas',T8%"pas à pas","Changement d'inconnue guidé.",EE,'TSPE-445',2,150,[
 pas(E2,E1x,E1x,0,st_(esp('p'),esp('q')),[(st_('{{p}}','{{q}}'),'X au lieu de x',RX)],{'p':'2..9','q':'2..9'},{'p':2,'q':5},['p < q'],"$"+E1x+"={{p}}$ donne $x=\\ln {{p}}$, et $"+E1x+"={{q}}$ donne $x=\\ln {{q}}$."),
 pas(E2,E1x,E1x,1,st_(esp('p')),[(st_('{{p}}','{{q}}'),'X au lieu de x',RX),(st_(esp('p'),'-\\ln {{eval:-q}}'),'Racine négative gardée',"$"+E1x+"={{q}}$ est impossible : "+POS[0].lower()+POS[1:])],{'p':'2..9','q':'-9..-1'},{'p':5,'q':-2},['abs(p+q) > 1'],"$"+E1x+"={{p}}$ donne $x=\\ln {{p}}$ ; $"+E1x+"={{q}}$ est impossible."),
 pas(L2,L1,L1,0,st_(ex('{{p}}'),ex('{{q}}')),[(st_('{{p}}','{{q}}'),'X au lieu de x',RX)],{'p':'-4..4','q':'-4..4'},{'p':-2,'q':4},['p < q','p != 0','q != 0','p != 1','q != 1','abs(p+q) > 1'],"$\\ln x={{p}}$ donne $x="+ex('{{p}}')+"$, et $\\ln x={{q}}$ donne $x="+ex('{{q}}')+"$.")])
def se(f,S_,errs,vs,dr,cond,st): return eq(f,vs,S(S_,*errs),st,H8,dr,cond)
M(D,'O8b-second-degre-cas-1',T8%"cas 1","En eˣ, deux solutions.",EE,'TSPE-445',3,120,[
 se(E2+SOM+E1x+PRO+'=0',st_(esp('p'),esp('q')),[(st_('{{p}}','{{q}}'),'X au lieu de x',RX),(st_(esp('p')),'Une seule solution',"Les deux racines sont positives : chacune donne une solution."),(st_(ex('{{p}}'),ex('{{q}}')),'Mauvaise réciproque',"$"+E1x+"=X$ donne $x=\\ln X$.")],{'p':'2..9','q':'2..9'},{'p':2,'q':5},['p < q'],["Avec $X="+E1x+"$ : $X^2"+SOM+"X"+PRO+"=0$, de racines ${{p}}$ et ${{q}}$.","Elles sont positives : $x=\\ln {{p}}$ ou $x=\\ln {{q}}$."]),
 se(E2+'-{{eval:1+q}}'+E1x+'+{{q}}=0',st_('0',esp('q')),[(st_('1','{{q}}'),'X au lieu de x',RX),(st_(esp('q')),'Solution oubliée',"$"+E1x+"=1$ a aussi une solution : $x=0$.")],{'q':'2..9'},{'q':3},[],["Avec $X="+E1x+"$ : $X^2-{{eval:1+q}}X+{{q}}=0$, de racines $1$ et ${{q}}$.","$"+E1x+"=1$ donne $x=0$, et $"+E1x+"={{q}}$ donne $x=\\ln {{q}}$."]),
 se(E1x+'+{{eval:p*q}}'+ex('-x')+'={{eval:p+q}}',st_(esp('p'),esp('q')),[(st_('{{p}}','{{q}}'),'X au lieu de x',RX),(st_(esp('p')),'Une seule solution',"Les deux racines sont positives : chacune donne une solution.")],{'p':'2..7','q':'2..7'},{'p':2,'q':3},['p < q'],["On multiplie par $"+E1x+"$ : $"+E2+SOM+E1x+PRO+"=0$.","Avec $X="+E1x+"$, les racines sont ${{p}}$ et ${{q}}$ : $x=\\ln {{p}}$ ou $x=\\ln {{q}}$."])],consigne=RS)
NEG="$"+E1x+"={{q}}$ est impossible : une exponentielle est strictement positive."
M(D,'O8c-second-degre-cas-2',T8%"cas 2","En eˣ, une valeur négative à écarter.",EE,'TSPE-445',3,120,[
 se(E2+SOM+E1x+PRO+'=0',st_(esp('p')),[(st_('{{p}}','{{q}}'),'X au lieu de x',RX),(st_('-\\ln {{eval:-q}}',esp('p')),'Racine négative gardée',NEG),(VIDE,'Tout rejeté',"La racine positive donne une solution.")],{'p':'2..9','q':'-9..-2'},{'p':5,'q':-2},['abs(p+q) > 1'],["Avec $X="+E1x+"$ : $X^2"+SOM+"X"+PRO+"=0$, de racines ${{q}}$ et ${{p}}$.",NEG,"$"+E1x+"={{p}}$ donne $x=\\ln {{p}}$."]),
 se(E2+'+{{eval:u+w}}'+E1x+'+{{eval:u*w}}=0',VIDE,[(st_('-{{u}}','-{{w}}'),'X au lieu de x',RX),(st_('-\\ln {{u}}','-\\ln {{w}}'),'Racines négatives gardées',"Une exponentielle ne peut pas être négative.")],{'u':'1..6','w':'2..9'},{'u':2,'w':5},['u < w'],["Avec $X="+E1x+"$ : $X^2+{{eval:u+w}}X+{{eval:u*w}}=0$, de racines $-{{u}}$ et $-{{w}}$.","Elles sont négatives : aucune ne peut être une exponentielle, il n'y a pas de solution."]),
 se(E1x+'{{eval:p*q;+}}'+ex('-x')+'={{eval:p+q}}',st_(esp('p')),[(st_('{{p}}','{{q}}'),'X au lieu de x',RX),(st_('-\\ln {{eval:-q}}',esp('p')),'Racine négative gardée',NEG)],{'p':'2..9','q':'-9..-2'},{'p':5,'q':-2},['abs(p+q) > 1'],["On multiplie par $"+E1x+"$ : $"+E2+SOM+E1x+PRO+"=0$.","Avec $X="+E1x+"$, les racines sont ${{q}}$ et ${{p}}$. "+NEG,"$"+E1x+"={{p}}$ donne $x=\\ln {{p}}$."])],consigne=RS)
GN="$\\ln x$ peut être négatif : cette racine donne aussi une solution."
M(D,'O8d-second-degre-cas-3',T8%"cas 3","En ln x : une valeur négative se garde.",LE,'TSPE-446',3,120,[
 se(L2+SOM+L1+PRO+'=0',st_(ex('{{p}}'),ex('{{q}}')),[(st_('{{p}}','{{q}}'),'X au lieu de x',RX),(st_(ex('{{q}}')),'Racine négative rejetée',GN)],{'p':'-4..-1','q':'2..5'},{'p':-2,'q':4},['abs(p+q) > 1'],["Avec $X=\\ln x$ : $X^2"+SOM+"X"+PRO+"=0$, de racines ${{p}}$ et ${{q}}$.","$\\ln x={{p}}$ donne $x="+ex('{{p}}')+"$, et $\\ln x={{q}}$ donne $x="+ex('{{q}}')+"$."]),
 se(L2+'={{eval:k^2}}',st_(ex('-{{k}}'),ex('{{k}}')),[(st_(ex('{{k}}')),'Racine négative oubliée',"$X^2={{eval:k^2}}$ a deux solutions, et $\\ln x$ peut être négatif."),(st_('-{{k}}','{{k}}'),'X au lieu de x',RX)],{'k':'2..6'},{'k':3},[],["$\\ln x={{k}}$ ou $\\ln x=-{{k}}$.","$x="+ex('{{k}}')+"$ ou $x="+ex('-{{k}}')+"$."]),
 se(L2+'{{eval:-k;+}}'+L1+'=0',st_('1',ex('{{k}}')),[(st_(ex('{{k}}')),'Solution oubliée',"On ne divise pas par $\\ln x$, qui peut être nul : factorise."),(st_('0','{{k}}'),'X au lieu de x',RX)],{'k':'2..6;±'},{'k':3},[],["$\\ln x\\left(\\ln x{{eval:-k;+}}\\right)=0$, donc $\\ln x=0$ ou $\\ln x={{k}}$.","$x=1$ ou $x="+ex('{{k}}')+"$."])],consigne=RS)
# O9
T9="Résoudre une inéquation avec une exponentielle : cas %d"
H9="Applique $\\ln$, strictement croissante, puis fais attention au signe du nombre par lequel tu divises."
SC_="Le sens de l'inégalité ne change que si on divise par un nombre négatif."; SC2="On divise par un nombre négatif : le sens de l'inégalité change."
CR="Regarde si l'inégalité est stricte ou large : cela décide du crochet."
b1=frl('\\ln {{k}}{{eval:-b;+}}','{{a}}'); b2=frl('{{b}}-\\ln {{k}}','{{a}}')
M(D,'O9a-inequation-exponentielle-valeur-positive',T9%1,"Exponentielle comparée à un nombre positif.",EE,'TSPE-595',2,90,[
 eq(ex('{{a}}x{{b;+}}')+'<{{k}}',{'a':'2..5','b':'1..9;±','k':K},S(Io(MI,b1),(Io(b1,PI),'Sens',SC_),(']-\\infty;'+b1+']','Crochet',CR),(Io(MI,'{{eval:(k-b)/a}}'),'ln oublié',"Applique $\\ln$ aux deux membres pour faire disparaître l'exponentielle.")),
  ["$\\ln$ est strictement croissante : ${{a}}x{{b;+}}<\\ln {{k}}$.","On divise par ${{a}}>0$ : $x<"+b1+"$."],H9,{'a':2,'b':1,'k':5}),
 eq(ex('-{{a}}x+{{b}}')+'\\geqslant {{k}}',{'a':'2..5','b':'1..9','k':K},S(']-\\infty;'+b2+']',('['+b2+';+\\infty[','Sens',SC2),(Io(MI,b2),'Crochet',CR),(']-\\infty;'+b1+']','Signe',"$-{{a}}x\\geqslant \\ln {{k}}-{{b}}$ : diviser par $-{{a}}$ change tous les signes.")),
  ["$\\ln$ est strictement croissante : $-{{a}}x+{{b}}\\geqslant\\ln {{k}}$.","$-{{a}}x\\geqslant\\ln {{k}}-{{b}}$ ; on divise par $-{{a}}<0$, le sens change : $x\\leqslant"+b2+"$."],H9,{'a':2,'b':1,'k':5}),
 eq('{{eval:m*k}}-{{m}}'+ex('{{a}}x')+'<0',{'m':'2..5','a':'2..5','k':K},S(Io('\\dfrac{\\ln {{k}}}{ {{a}} }',PI),(Io(MI,'\\dfrac{\\ln {{k}}}{ {{a}} }'),'Sens',"${{eval:m*k}}<{{m}}"+ex('{{a}}x')+"$ : l'exponentielle est la plus grande."),('[\\dfrac{\\ln {{k}}}{ {{a}} };+\\infty[','Crochet',CR)),
  ["${{m}}"+ex('{{a}}x')+">{{eval:m*k}}$, donc $"+ex('{{a}}x')+">{{k}}$.","${{a}}x>\\ln {{k}}$, donc $x>\\dfrac{\\ln {{k}}}{ {{a}} }$."],H9,{'m':3,'a':2,'k':5})],consigne=RS)
H9b="Avant d'appliquer $\\ln$, regarde le signe du nombre auquel tu compares l'exponentielle."
M(D,'O9b-inequation-exponentielle-toujours-ou-jamais',T9%2,"Exponentielle comparée à un nombre négatif ou nul.",EE,'TSPE-595',2,60,[
 eq(ex('{{a}}x{{b;+}}')+'>-{{k}}',{'a':'2..5;±','b':'1..9;±','k':K},S('\\mathbb{R}',(VIDE,'Aucune solution',POS+" Elle est donc plus grande que $-{{k}}$."),(Io(frl('-\\ln {{k}}{{eval:-b;+}}','{{a}}'),PI),'ln d\'un nombre négatif',"$\\ln(-{{k}})$ n'existe pas.")),
  [POS,"Elle est toujours plus grande que $-{{k}}$ : tous les réels sont solutions."],H9b,{'a':2,'b':1,'k':5}),
 eq('{{m}}'+ex('{{a}}x')+'+{{p}}\\leqslant {{q}}',{'m':'2..5','a':'2..5;±','k':'1..5','q':'1..9','p':'eval:q+m*k'},S(VIDE,('\\mathbb{R}','Tous les réels',"Le membre de gauche est toujours plus grand que ${{p}}$, donc que ${{q}}$."),),
  ["$"+ex('{{a}}x')+"\\leqslant {{eval:-k}}$ est impossible.",POS+" Il n'y a pas de solution."],H9b,{'m':3,'a':2,'k':2,'q':1}),
 eq('-{{m}}'+ex('{{a}}x{{b;+}}')+'<0',{'m':'2..5','a':'2..5;±','b':'1..9;±'},S('\\mathbb{R}',(VIDE,'Aucune solution',"Une exponentielle est positive, multipliée par $-{{m}}$ elle devient négative."),(Io('{{eval:-b/a}}',PI),'Exposant étudié',"Le signe de l'exposant ne donne pas le signe de l'exponentielle.")),
  [POS,"Multipliée par $-{{m}}$, elle est toujours strictement négative : tous les réels sont solutions."],H9b,{'m':3,'a':2,'b':-1})],consigne=RS)
M(D,'O9c-inequation-plusieurs-exponentielles',T9%3,"Exponentielles à regrouper.",EE,'TSPE-595',2,90,[
 eq(ex('{{a}}x')+'\\times '+ex('{{b}}')+'\\geqslant '+ex('{{c}}x{{d;+}}'),{'a':'4..7','b':'2..9','c':'2..3','d':'1..9;±'},S('[{{eval:(d-b)/(a-c)}};+\\infty[',(']-\\infty;{{eval:(d-b)/(a-c)}}]','Sens',SC_),(Io('{{eval:(d-b)/(a-c)}}',PI),'Crochet',CR),('[{{eval:(d+b)/(a-c)}};+\\infty[','Signe de b',"En passant ${{b}}$ dans l'autre membre, on change son signe.")),
  ["L'exponentielle est strictement croissante : ${{a}}x+{{b}}\\geqslant {{c}}x{{d;+}}$.","${{eval:a-c}}x\\geqslant {{eval:d-b}}$, donc $x\\geqslant {{eval:(d-b)/(a-c)}}$."],H6c,{'a':5,'b':2,'c':3,'d':6},['d != b','a-c > 1']),
 eq(fr(ex('x'),ex('{{a}}x{{b;+}}'))+'>1',{'a':'3..6','b':'1..9;±'},S(Io(MI,'{{eval:-b/(a-1)}}'),(Io('{{eval:-b/(a-1)}}',PI),'Sens',SC2),(']-\\infty;{{eval:-b/(a-1)}}]','Crochet',CR),(Io(MI,'{{eval:b/(a-1)}}'),'Signe de b',"On soustrait tout l'exposant du dénominateur : ${{b}}$ change de signe.")),
  ["$1="+e+"^{0}$, donc $x-\\left({{a}}x{{b;+}}\\right)>0$.","${{eval:1-a}}x>{{b}}$ ; on divise par ${{eval:1-a}}<0$, le sens change : $x<{{eval:-b/(a-1)}}$."],H6c,{'a':3,'b':-4}),
 eq(ex('x^2')+'<'+ex('{{eval:r+s}}x')+'\\times '+ex('{{eval:-r*s}}'),{'r':'-6..6','s':'2..7'},S(Io('{{r}}','{{s}}'),(']-\\infty;{{r}}[\\cup]{{s}};+\\infty[','Extérieur des racines',"Le trinôme doit être négatif : on se place entre les racines."),('[{{r}};{{s}}]','Crochets',CR)),
  ["On compare les exposants : $x^2{{eval:-(r+s);+}}x{{eval:r*s;+}}<0$.","Les racines sont ${{r}}$ et ${{s}}$ ; le trinôme est négatif entre elles."],H6c,{'r':-2,'s':5},['r != 0','r < s','abs(r+s) > 1'])],consigne=RS)
# O10
T10="Résoudre une inéquation avec des logarithmes : cas %d"
H10="Écris d'abord la condition pour que chaque logarithme existe. Les solutions doivent aussi la vérifier."
CO_="Un logarithme n'existe que si ce qu'il contient est strictement positif : ajoute cette condition."
bs=frl(ex('{{c}}')+'{{eval:-b;+}}','{{a}}'); m0='{{eval:-b/a}}'
M(D,'O10a-inequation-un-logarithme',T10%1,"Un logarithme comparé à un nombre.",LE,'TSPE-596',3,120,[
 eq(ln('{{a}}x{{b;+}}')+'\\leqslant {{c}}',{'a':'2..5','b':'1..9;±','c':'2..4'},S(']'+m0+';'+bs+']',(']-\\infty;'+bs+']','Condition oubliée',CO_),('['+bs+';+\\infty[','Sens',"L'exponentielle est croissante : elle garde le sens de l'inégalité."),('['+m0+';'+bs+']','Crochet',"Pour $x="+m0+"$, le logarithme n'existe pas : cette borne est exclue.")),
  ["Condition : ${{a}}x{{b;+}}>0$, soit $x>"+m0+"$.","${{a}}x{{b;+}}\\leqslant "+ex('{{c}}')+"$, soit $x\\leqslant "+bs+"$."],H10,{'a':2,'b':-1,'c':3}),
 eq(ln('{{a}}x{{b;+}}')+'>{{c}}',{'a':'2..5','b':'1..9;±','c':'2..4'},S(Io(bs,PI),(Io(m0,PI),'Condition seule',"C'est la condition d'existence : il reste à résoudre l'inéquation."),(']'+m0+';'+bs+'[','Sens',"L'exponentielle est croissante : elle garde le sens de l'inégalité."),('['+bs+';+\\infty[','Crochet',CR)),
  ["${{a}}x{{b;+}}>"+ex('{{c}}')+"$ ; la condition ${{a}}x{{b;+}}>0$ est alors vérifiée.","$x>"+bs+"$."],H10,{'a':2,'b':-1,'c':3}),
 eq(ln('{{b}}-x')+'<0',{'b':'2..9'},S(Io('{{eval:b-1}}','{{b}}'),(Io('{{eval:b-1}}',PI),'Condition oubliée',CO_),(Io('{{b}}',PI),'ln A < 0 lu A < 0',"$\\ln A<0$ quand $0<A<1$, pas quand $A<0$."),(Io(MI,'{{eval:b-1}}'),'Sens',"${{b}}-x<1$ donne $x>{{eval:b-1}}$ : multiplier par $-1$ change le sens.")),
  ["$\\ln A<0$ quand $0<A<1$, donc $0<{{b}}-x<1$.","On obtient ${{eval:b-1}}<x<{{b}}$."],H10,{'b':5})],consigne=RS)
M(D,'O10b-inequation-deux-logarithmes',T10%2,"Comparaison de deux logarithmes.",LE,'TSPE-596',3,120,[
 eq(ln('{{a}}x{{b;+}}')+'<'+ln('{{c}}x{{d;+}}'),{'a':'4..6','c':'2..3','x0':'-4..6','w':'1..4','b':'eval:a*w-a*x0','d':'eval:a*w-c*x0'},S(Io('{{eval:x0-w}}','{{x0}}'),(Io(MI,'{{x0}}'),'Conditions oubliées',CO_),(Io('{{eval:x0-a*w/c}}','{{x0}}'),'Une condition oubliée',"Il faut aussi ${{a}}x{{b;+}}>0$."),(Io('{{x0}}',PI),'Sens',"$\\ln$ est croissante : elle garde le sens de l'inégalité.")),
  ["Conditions : ${{a}}x{{b;+}}>0$ et ${{c}}x{{d;+}}>0$, soit $x>{{eval:x0-w}}$ et $x>{{eval:x0-a*w/c}}$. On garde $x>{{eval:x0-w}}$.","${{a}}x{{b;+}}<{{c}}x{{d;+}}$ donne ${{eval:a-c}}x<{{eval:d-b}}$, donc $x<{{x0}}$."],H10,{'a':4,'c':2,'x0':3,'w':1},['b != 0','d != 0','a-c > 1']),
 eq(ln('{{a}}x{{b;+}}')+'\\leqslant '+ln('{{c}}x{{d;+}}'),{'c':'4..6','a':'2..3','x0':'-4..6','v':'1..9','b':'eval:v-a*x0','d':'eval:v-c*x0'},S('[{{x0}};+\\infty[',(']-\\infty;{{x0}}]','Sens',"${{eval:a-c}}x\\leqslant {{eval:d-b}}$ : on divise par un nombre négatif, le sens change."),(Io('{{x0}}',PI),'Crochet',CR),('\\left]{{eval:x0-v/c}};{{x0}}\\right]','Sens, avec les conditions',"Les conditions sont justes, mais le sens change quand on divise par ${{eval:a-c}}$.")),
  ["Conditions : $x>{{eval:x0-v/a}}$ et $x>{{eval:x0-v/c}}$.","${{a}}x{{b;+}}\\leqslant {{c}}x{{d;+}}$ donne ${{eval:a-c}}x\\leqslant {{eval:d-b}}$, donc $x\\geqslant {{x0}}$. Les conditions sont alors vérifiées."],H10,{'c':4,'a':2,'x0':3,'v':1},['b != 0','d != 0','c-a > 1']),
 eq('2\\ln x\\leqslant '+ln('{{p}}x'),{'p':'3..9'},S(']0;{{p}}]',('[0;{{p}}]','0 gardé',"$\\ln 0$ n'existe pas : $0$ est exclu."),(']-\\infty;{{p}}]','Condition oubliée',CO_),(']0;2]','2 ln x = ln(2x)',"$2\\ln x=\\ln\\left(x^2\\right)$, pas $\\ln(2x)$.")),
  ["Condition : $x>0$. L'inéquation devient $\\ln\\left(x^2\\right)\\leqslant\\ln({{p}}x)$, soit $x^2\\leqslant {{p}}x$.","Comme $x>0$, on divise par $x$ : $x\\leqslant {{p}}$."],H10,{'p':5})],consigne=RS)
# O11
T11="Trouver le plus petit entier n avec un seuil : cas %d"
H11="Isole $q^{n}$, applique $\\ln$, puis divise par $\\ln q$ : quel est son signe ?"
AR="Cette valeur est juste avant le seuil : prends l'entier suivant."
def lg(s,q): return 'ln(%s)/ln(%s)'%(s,q)
def n_(x): return '{{eval:floor(%s)+1}}'%x
def nf(x): return '{{eval:floor(%s)}}'%x
def ap(x): return '{{eval:round(100*%s)/100;d}}'%x
def loin(x): return 'abs(%s-round(%s)) > 0.02'%(x,x)
q='{{eval:k/100;d}}'; Q='{{eval:1+t/100;d}}'
xa=lg('10^(-t)','k/100'); xb=lg('s/c','k/100'); xc=lg('m','1+t/100'); xd=lg('s/c','1+t/100')
PP="Le plus petit entier naturel $n$ tel que $%s$ est $?$."
NE_="$\\ln q$ est négatif, car $q<1$ : le sens de l'inégalité change."
M(D,'O11a-seuil-raison-plus-petite-que-1',T11%1,"q entre 0 et 1.",LE,'TSPE-596',2,120,[
 V(PP%(q+'^{n}<{{eval:10^(-t);d}}'),{'k':'60|65|70|75|80|85|90|95','t':'1..3'},[B(n_(xa),(nf(xa),'Arrondi du mauvais côté',AR))],
  ["$n\\ln "+q+"<\\ln {{eval:10^(-t);d}}$, et $\\ln "+q+"<0$ : le sens change.","$n>\\dfrac{\\ln {{eval:10^(-t);d}}}{\\ln "+q+"}\\approx "+ap(xa)+"$, donc $n="+n_(xa)+"$."],H11,{'k':80,'t':2},[loin(xa)]),
 V("Pour tout entier naturel $n$, $u_n={{c}}\\times "+q+"^{n}$.\n\n"+PP%'u_n<{{s}}',{'c':'200|300|500|800','k':'60|70|75|80|85|90|95','s':'10|20|50'},[B(n_(xb),(nf(xb),'Arrondi du mauvais côté',AR))],
  ["$u_n<{{s}}$ donne $"+q+"^{n}<\\dfrac{ {{s}} }{ {{c}} }$. On applique $\\ln$, et on divise par $\\ln "+q+"<0$ : le sens change.","$n>\\dfrac{ \\ln({{s}}/{{c}}) }{\\ln "+q+"}\\approx "+ap(xb)+"$, donc $n="+n_(xb)+"$."],H11,{'c':500,'k':80,'s':20},[loin(xb)])])
M(D,'O11b-seuil-raison-plus-grande-que-1',T11%2,"q plus grand que 1.",LE,'TSPE-596',2,120,[
 V("Pour tout entier naturel $n$, $u_n={{c}}\\times "+Q+"^{n}$.\n\n"+PP%'u_n>{{s}}',{'c':'50|100|200','t':'2..12|15|20|25','s':'500|1000|1500'},[B(n_(xd),(nf(xd),'Arrondi du mauvais côté',AR),(n_(lg('s','1+t/100')),'Coefficient oublié',"Divise d'abord par ${{c}}$ : $\\ln$ ne s'applique qu'une fois la puissance isolée."))],
  ["$u_n>{{s}}$ donne $"+Q+"^{n}>{{eval:s/c;d}}$, puis $n\\ln "+Q+">\\ln {{eval:s/c;d}}$, avec $\\ln "+Q+">0$.","$n>\\dfrac{\\ln {{eval:s/c;d}}}{\\ln "+Q+"}\\approx "+ap(xd)+"$, donc $n="+n_(xd)+"$."],H11,{'c':100,'t':5,'s':1000},[loin(xd)]),
 V(PP%(Q+'^{n}>{{m}}'),{'t':'2..12|15|20|25','m':'2|3|5|10|100'},[B(n_(xc),(nf(xc),'Arrondi du mauvais côté',AR))],
  ["$n\\ln "+Q+">\\ln {{m}}$, et $\\ln "+Q+">0$ : le sens ne change pas.","$n>\\dfrac{\\ln {{m}}}{\\ln "+Q+"}\\approx "+ap(xc)+"$, donc $n="+n_(xc)+"$."],H11,{'t':5,'m':2},[loin(xc)])])
