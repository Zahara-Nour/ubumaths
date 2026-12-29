# Groupe 3 « Propriétés de l'intégrale » : O9 à O12. Relancer : python3 g3.py
from lib import *
D='tspe-objectifs-integrales-proprietes'
A_,B_,C_,D_='{{a}}','{{b}}','{{c}}','{{d}}'
def su(txt,ask,ans,er,vs,st,h,dr,cond=()): return V(txt+"\n\n$"+ask+"=?$",vs,[B(ans,*er)],st,h,dr,cond)
# O9
T9="Calculer l'intégrale d'une somme de fonctions : cas %d"
H9="L'intégrale d'une somme est la somme des intégrales, et un facteur constant sort de l'intégrale."
AB={'a':'-3..1','b':'2..6'}
mg="{{if:m==1|+|{{if:m==-1|-|{{m;+}}}}}}g(x)"
M(D,'O9a-combinaison',T9%1,"Combinaison de deux fonctions.",NLI,'TSPE-480',1,60,[
 su("$f$ et $g$ sont deux fonctions continues sur $\\left[{{a}}\\,;{{b}}\\right]$, avec $"+it(A_,B_)+"={{p}}$ et $"+it(A_,B_,'g(x)')+"={{q}}$.",it(A_,B_,pa('{{k}}f(x)'+mg)),ev('k*p+m*q'),
  [(ev('k*p-m*q'),'Signe',"Regarde les signes : celui du coefficient de $g$ et celui de son intégrale."),(ev('p+m*q'),'Coefficient de f oublié',"L'intégrale de ${{k}}f$ est ${{k}}$ fois celle de $f$."),(ev('k*(p+m*q)'),'Coefficient de f mis en facteur',"Le coefficient ${{k}}$ ne multiplie que $f$, pas $g$.")],{**AB,'p':'1..9;±','q':'1..9;±','k':'2..5','m':'1..4;±'},
  ["L'intégrale est linéaire : $"+it(A_,B_,pa('{{k}}f(x)'+mg))+"={{k}}\\times{{p;()}}{{m;+}}\\times{{q;()}}$.","${{k}}\\times{{p;()}}{{m;+}}\\times{{q;()}}={{eval:k*p}}{{eval:m*q;+}}={{eval:k*p+m*q}}$."],H9,{'a':0,'b':3,'p':4,'q':-1,'k':3,'m':-2}),
 su("$f$ et $g$ sont deux fonctions continues sur $\\left[{{a}}\\,;{{b}}\\right]$, avec $"+it(A_,B_)+"={{p}}$ et $"+it(A_,B_,pa('{{k}}f(x)+g(x)'))+"={{t}}$.",it(A_,B_,'g(x)'),ev('t-k*p'),
  [(ev('t+k*p'),'Somme au lieu de différence',"L'intégrale de ${{k}}f+g$ est la somme des deux : pour trouver celle de $g$, on retranche."),(ev('t-p'),'Coefficient de f oublié',"Retranche l'intégrale de ${{k}}f$, pas celle de $f$."),(ev('k*p-t'),"Différence à l'envers","C'est l'intégrale de ${{k}}f$ qui se retranche de celle de ${{k}}f+g$.")],{**AB,'p':'1..6;±','k':'2..5','t':'1..9;±'},
  ["Par linéarité, $"+it(A_,B_,pa('{{k}}f(x)+g(x)'))+"$ est égale à ${{k}}"+it(A_,B_)+"+"+it(A_,B_,'g(x)')+"$.","${{t}}={{k}}\\times{{p;()}}+"+it(A_,B_,'g(x)')+"$, donc $"+it(A_,B_,'g(x)')+"={{t}}{{eval:-k*p;+}}={{eval:t-k*p}}$."],"Écris l'intégrale de ${{k}}f+g$ avec celles de $f$ et de $g$. Il reste une petite équation.",{'a':1,'b':4,'p':2,'k':3,'t':5},['t != k*p'])])
CB="L'intégrale d'une constante $c$ est $c\\times(b-a)$ : c'est l'aire d'un rectangle."
M(D,'O9b-avec-une-constante',T9%2,"Fonction plus une constante ou un terme en x.",NLI,'TSPE-480',2,60,[
 su("$f$ est une fonction continue sur $\\left[{{a}}\\,;{{b}}\\right]$, avec $"+it(A_,B_)+"={{p}}$.",it(A_,B_,pa('{{k}}f(x){{c;+}}')),ev('k*p+c*(b-a)'),
  [(ev('k*p+c'),'Intégrale de c égale à c',CB),(ev('k*(p+c*(b-a))'),'Coefficient mis en facteur',"Le coefficient ${{k}}$ ne multiplie que $f$, pas la constante."),(ev('k*p+c*(b+a)'),'Bornes additionnées',"La largeur de l'intervalle est la différence des bornes, pas leur somme.")],{'a':'-3..2','b':'3..6','p':'1..9;±','k':'2..5','c':'1..6;±'},
  ["Par linéarité, $"+it(A_,B_,pa('{{k}}f(x){{c;+}}'))+"$ est égale à ${{k}}"+it(A_,B_)+"+"+it(A_,B_,'{{c;()}}')+"$.","L'intégrale de la constante est ${{c}}\\times{{eval:b-a}}={{eval:c*(b-a)}}$. On obtient ${{eval:k*p}}{{eval:c*(b-a);+}}={{eval:k*p+c*(b-a)}}$."],"Sépare en deux intégrales. Quelle aire représente l'intégrale d'une constante ?",{'a':1,'b':4,'p':2,'k':3,'c':5},['a != 0','b-a != 1']),
 su("$f$ est une fonction continue sur $\\left[0\\,;{{b}}\\right]$, avec $"+it('0',B_)+"={{p}}$.",it('0',B_,pa('{{k}}f(x){{eval:2*c;+}}x')),ev('k*p+c*b^2'),
  [(ev('k*p+2*c*b'),'Primitive de x oubliée',"Une primitive de $x\\mapsto {{eval:2*c}}x$ est $x\\mapsto {{c}}x^2$ : tu as pris la valeur de la fonction."),(ev('p+c*b^2'),'Coefficient de f oublié',"L'intégrale de ${{k}}f$ est ${{k}}$ fois celle de $f$."),(ev('k*(p+c*b^2)'),'Coefficient mis en facteur',"Le coefficient ${{k}}$ ne multiplie que $f$.")],{'b':'1|3|4','p':'1..9;±','k':'2..5','c':'2..4;±'},
  ["Par linéarité, c'est ${{k}}"+it('0',B_)+"+"+it('0',B_,'{{eval:2*c}}x')+"$.","$"+it('0',B_,'{{eval:2*c}}x')+"=\\left[{{c}}x^2\\right]_{ 0 }^{ {{b}} }={{eval:c*b^2}}$. On obtient ${{eval:k*p}}{{eval:c*b^2;+}}={{eval:k*p+c*b^2}}$."],"Sépare en deux intégrales. La seconde se calcule avec une primitive.",{'b':3,'p':4,'k':2,'c':-2})])
# O10
T10="Calculer une intégrale à partir d'autres intervalles : cas %d"
H10="Relation de Chasles : $"+it('a','c')+"="+it('a','b')+"+"+it('b','c')+"$. Écris-la avec les bornes de l'énoncé."
IN_="$f$ est une fonction continue sur $\\mathbb{R}$, avec "
def ch(l,ask,ans,er,vs,st,dr,cond=(),h=H10): return su(IN_+l+".",ask,ans,er,vs,st,h,dr,cond)
AJ="Tu as additionné. Ici, on connaît l'intégrale sur tout l'intervalle : on retranche ce qui est en trop."
EN="C'est l'intégrale sur le petit intervalle qui se retranche de celle sur le grand."
CHA="Relation de Chasles : $%s$ est la somme $%s$."
P3={'a':'-4..-1','b':'0..2','c':'3..6','p':'1..9;±','r':'1..9;±'}
M(D,'O10a-soustraction',T10%1,"L'intégrale sur le grand intervalle est connue.",NCH,'TSPE-482',1,60,[
 ch("$"+it(A_,C_)+"={{r}}$ et $"+it(B_,C_)+"={{p}}$",it(A_,B_),ev('r-p'),[(ev('r+p'),'Addition',AJ),(ev('p-r'),"Différence à l'envers",EN)],P3,
  [CHA%(it(A_,C_),it(A_,B_)+'+'+it(B_,C_)),"${{r}}="+it(A_,B_)+"{{p;+}}$, donc $"+it(A_,B_)+"={{r}}{{eval:-p;+}}={{eval:r-p}}$."],{'a':-1,'b':2,'c':5,'p':4,'r':1},['p != r']),
 ch("$"+it(A_,D_)+"={{r}}$, $"+it(A_,B_)+"={{p}}$ et $"+it(C_,D_)+"={{q}}$",it(B_,C_),ev('r-p-q'),[(ev('r+p+q'),'Addition',AJ),(ev('r-p'),'Un morceau oublié',"L'intervalle total est formé de trois morceaux : il faut en retrancher deux."),(ev('p+q-r'),"Différence à l'envers",EN)],{**P3,'d':'7..9','q':'1..9;±'},
  [CHA%(it(A_,D_),it(A_,B_)+'+'+it(B_,C_)+'+'+it(C_,D_)),"$"+it(B_,C_)+"={{r}}{{eval:-p;+}}{{eval:-q;+}}={{eval:r-p-q}}$."],{'a':-2,'b':1,'c':4,'d':7,'p':3,'q':-2,'r':6},['r-p-q != 0'])])
IV="Échanger les bornes change le signe de l'intégrale."
M(D,'O10b-bornes-inversees',T10%2,"Une des intégrales a ses bornes dans l'ordre décroissant.",NCH,'TSPE-482',2,75,[
 ch("$"+it(A_,B_)+"={{p}}$ et $"+it(C_,B_)+"={{r}}$",it(A_,C_),ev('p-r'),[(ev('p+r'),'Bornes inversées non vues',"Regarde les bornes de la deuxième intégrale. "+IV),(ev('r-p'),'Mauvais signe changé',"C'est la deuxième intégrale qui a ses bornes inversées, pas la première.")],P3,
  ["$"+it(B_,C_)+"=-"+it(C_,B_)+"={{eval:-r}}$.","D'après la relation de Chasles, $"+it(A_,C_)+"={{p}}{{eval:-r;+}}={{eval:p-r}}$."],{'a':-1,'b':1,'c':4,'p':5,'r':2},['p != r'],"Échange d'abord les bornes de l'intégrale qui les a dans l'ordre décroissant. "+IV),
 ch("$"+it(A_,C_)+"={{r}}$ et $"+it(B_,A_)+"={{p}}$",it(B_,C_),ev('p+r'),[(ev('r-p'),'Signe changé à tort',"Relis la relation de Chasles : on va de ${{b}}$ à ${{a}}$, puis de ${{a}}$ à ${{c}}$. Les bornes s'enchaînent déjà."),(ev('p-r'),'Mauvais signe changé',"Les bornes s'enchaînent déjà : de ${{b}}$ à ${{a}}$, puis de ${{a}}$ à ${{c}}$.")],P3,
  ["La relation de Chasles est vraie quel que soit l'ordre des bornes : $"+it(B_,C_)+"$ est la somme $"+it(B_,A_)+"+"+it(A_,C_)+"$.","$"+it(B_,C_)+"={{p}}{{r;+}}={{eval:p+r}}$."],{'a':-2,'b':1,'c':3,'p':4,'r':3},['p != -r'],"La relation de Chasles est vraie quel que soit l'ordre des bornes : il suffit qu'elles s'enchaînent.")])
# O11
T11="Trouver la dérivée d'une fonction définie par une intégrale : cas 1"
FD="Soit $F$ la fonction définie sur $\\mathbb{R}$ par $F(x)="+it(A_,'x','%s','t')+"$.\n\n"
def der(ft,ans,d,fa,vs,dr): return V(FD%ft+"$F'(x)=?$",vs,[B(ans,(d,"Dérivée de la fonction à intégrer","Tu as dérivé la fonction à intégrer. Or $F$ en est une primitive."),(ans+'-'+fa,'f(x) − f(a)',"$f(x)-f(a)$ mélange deux idées : la borne ${{a}}$ est fixe, elle ne change que la constante de $F$, pas sa dérivée."))],
  ["$F$ est la primitive de $x\\mapsto"+ans+"$ qui s'annule en ${{a}}$.","Donc $F'(x)="+ans+"$ : aucun calcul d'intégrale n'est nécessaire."],"Pas besoin de calculer l'intégrale. Quel lien y a-t-il entre $F$ et la fonction à intégrer ?",dr)
M(D,'O11a-derivee',T11,"Fonction dont on ne sait pas écrire de primitive.",NFI,'TSPE-476',2,45,[
 der('\\sqrt{t^2+{{c}}}','\\sqrt{x^2+{{c}}}',fr('x','\\sqrt{x^2+{{c}}}'),'\\sqrt{ {{eval:a^2+c}} }',{'a':'-3..3','c':'2..9'},{'a':1,'c':4}),
 der('\\ln\\left(t^2+{{c}}\\right)','\\ln\\left(x^2+{{c}}\\right)',fr('2x','x^2+{{c}}'),'\\ln\\left({{eval:a^2+c}}\\right)',{'a':'-3..3','c':'2..9'},{'a':0,'c':3}),
 der(fr('{{k}}','t^4+{{c}}'),fr('{{k}}','x^4+{{c}}'),fr('-{{eval:4*k}}x^3','\\left(x^4+{{c}}\\right)^2'),'{{eval:k/(a^4+c)}}',{'a':'0..2','c':'2..9','k':'2..5'},{'a':1,'c':2,'k':3})])
# O12
T12="Trouver les variations d'une fonction définie par une intégrale : cas %d"
H12="$F'=f$ : pour connaître les variations de $F$, étudie le **signe** de $f$."
BO="${{a}}$ est la borne de l'intégrale : $F({{a}})=0$, mais cela ne dit rien des variations de $F$."
AC="C'est l'autre intervalle : $F$ est croissante là où $f$ est positive, décroissante là où $f$ est négative."
M(D,'O12a-expression',T12%1,"Le signe de f s'étudie avec son expression.",NFI,'TSPE-476',2,90,[
 V(FD%('\\left('+si('s','t{{eval:-r;+}}','{{r}}-t')+'\\right)\\sqrt{t^2+{{c}}}')+"$F$ est croissante sur $?$\n\n$F$ est décroissante sur $?$",{'s':'1|-1','r':'1..5;±','a':'0..3','c':'1..9'},
  [I(si('s',d_('{{r}}'),g_('{{r}}')),(si('s',g_('{{r}}'),d_('{{r}}')),'Autre côté',AC),(si('s',d_('{{a}}'),g_('{{a}}')),"Borne de l'intégrale",BO)),I(si('s',g_('{{r}}'),d_('{{r}}')),(si('s',d_('{{r}}'),g_('{{r}}')),'Autre côté',AC),(si('s',g_('{{a}}'),d_('{{a}}')),"Borne de l'intégrale",BO))],
  ["$F'(x)=\\left("+si('s','x{{eval:-r;+}}','{{r}}-x')+"\\right)\\sqrt{x^2+{{c}}}$, et la racine carrée est strictement positive : $F'(x)$ a le signe de $"+si('s','x{{eval:-r;+}}','{{r}}-x')+"$.","$F$ est croissante sur $"+si('s',d_('{{r}}'),g_('{{r}}'))+"$ et décroissante sur $"+si('s',g_('{{r}}'),d_('{{r}}'))+"$."],H12,{'s':1,'r':2,'a':0,'c':3},['a != r']),
 V(FD%fr(si('s','','-')+'t^2{{eval:s*(p+q)*-1;+}}t{{eval:s*p*q;+}}','t^2+{{c}}')+"$F$ est "+si('s','décroissante','croissante')+" sur $?$",{'s':'1|-1','p':'-5..1','q':'2..6','a':'0..3','c':'1..9'},
  [I('[{{p}};{{q}}]',(']-\\infty;{{p}}]\\cup[{{q}};+\\infty[','Autres intervalles',AC),('[{{eval:-q}};{{eval:-p}}]','Signe des racines',"Vérifie les racines du trinôme : remplace $x$ par la valeur trouvée."))],
  ["$F'(x)$ a le signe du trinôme $"+si('s','','-')+"x^2{{eval:s*(p+q)*-1;+}}x{{eval:s*p*q;+}}$, de racines ${{p}}$ et ${{q}}$.","Entre ses racines, il est "+si('s','négatif','positif')+" : $F$ est "+si('s','décroissante','croissante')+" sur $\\left[{{p}}\\,;{{q}}\\right]$."],"Le dénominateur est positif. Cherche les racines du trinôme, puis son signe entre elles.",{'s':1,'p':-1,'q':3,'a':0,'c':1},['p+q != 0','p != 0','abs(p+q) != 1','abs(p*q) != 1'])])
VF="Tu as lu les variations de $f$. Ce sont les signes de $f(x)$ qui donnent les variations de $F$."
FG="Voici la courbe d'une fonction $f$ continue sur $\\left[%s\\,;%s\\right]$. Les nombres à lire sont entiers.\n\n%s\n\nOn pose $F(x)="+it('%s','x','f(t)','t')+"$ pour tout $x$ de cet intervalle.\n\n"
L_,U_='{{eval:r-1}}','{{eval:r+3}}'
K=lambda u,v:'[%s;%s]'%(u,v)
R_,S_='{{r}}','{{eval:r+2}}'
def cst(ex_,de):
    IVL="\\left[{{eval:h-3}}\\,;{{eval:h+3}}\\right]"
    return V(FG%('{{eval:h-3}}','{{eval:h+3}}',cou('{{eval:h-4}} ; {{eval:h+4}}','-6 ; 6',['f(x) = '+ex_+' sur [{{eval:h-3}} ; {{eval:h+3}}]   bleu   nom=C_f'],de),'{{eval:h-3}}')+"Quelle phrase est vraie ?\n\n"+choix(["$F$ est "+si('s','croissante','décroissante')+" sur $"+IVL+"$","$F$ est "+si('s','décroissante','croissante')+" sur $"+IVL+"$","$F$ est décroissante, puis croissante","$F$ est croissante, puis décroissante"]),{'s':'1|-1','h':'-2..2'},
     [B('0',*er_([('Signe',"La courbe de $f$ est toujours "+si('s','au-dessus','en dessous')+" de l'axe des abscisses : $F'(x)$ est "+si('s','positif','négatif')+"."),('Variations de f',"$F$ ne change jamais de sens : $f(x)$ garde le même signe. Tu as sans doute lu les variations de $f$."),('Variations de f',"$F$ ne change jamais de sens : $f(x)$ garde le même signe. Tu as sans doute lu les variations de $f$.")]))],
     ["$F'=f$. La courbe de $f$ est toujours "+si('s','au-dessus','en dessous')+" de l'axe des abscisses.","$F$ est donc "+si('s','croissante','décroissante')+" sur tout l'intervalle, même si $f$ change de sens de variation."],H12,{'s':1,'h':0})
M(D,'O12b-courbe',T12%2,"Le signe de f se lit sur sa courbe.",NFI,'TSPE-476',2,75,[
 V(FG%(L_,U_,cou('{{eval:r-2}} ; {{eval:r+4}}','-6 ; 6',['f(x) = {{s}}*(x-({{r}}))*({{eval:r+4}}-x) sur ['+L_+' ; '+U_+']   bleu   nom=C_f'],"Courbe "+si('s','en dessous puis au-dessus','au-dessus puis en dessous')+" de l'axe des abscisses, qu'elle coupe en x = {{r}}, avec un sommet d'abscisse {{eval:r+2}}."),L_)+"$F$ est croissante sur $?$\n\n$F$ est décroissante sur $?$",{'s':'1|-1','r':'-3..2'},
  [I(si('s',K(R_,U_),K(L_,R_)),(si('s',K(L_,R_),K(R_,U_)),'Autre côté',AC),(si('s',K(L_,S_),K(S_,U_)),'Variations de f',VF)),I(si('s',K(L_,R_),K(R_,U_)),(si('s',K(R_,U_),K(L_,R_)),'Autre côté',AC),(si('s',K(S_,U_),K(L_,S_)),'Variations de f',VF))],
  ["$F'=f$. La courbe de $f$ coupe l'axe des abscisses en ${{r}}$ : elle est "+si('s','en dessous avant, au-dessus après','au-dessus avant, en dessous après')+".","$F$ est croissante sur $"+si('s',K(R_,U_),K(L_,R_))+"$ et décroissante sur $"+si('s',K(L_,R_),K(R_,U_))+"$."],H12,{'s':1,'r':0}),
 cst('{{s}}*((x-({{h}}))^2/3+1)',"Parabole tournée vers le {{if:s>0|haut|bas}}, de sommet ({{h}} ; {{s}}), qui ne coupe pas l'axe des abscisses."),
 cst('{{s}}*(4*exp(-(x-({{h}}))^2/2)+1)',"Courbe en forme de cloche {{if:s>0|vers le haut|vers le bas}}, de sommet ({{h}} ; {{eval:5*s}}), qui ne coupe pas l'axe des abscisses.")])
