# Groupe 6 « Calculer une aire » : O24 à O27. Relancer : python3 g6.py
from lib import *
D='tspe-objectifs-integrales-domaines'
UA=' (en unités d\'aire, valeur exacte)'
A_,B_,C_='{{a}}','{{b}}','{{c}}'
fg=pa('f(x)-g(x)'); gf=pa('g(x)-f(x)')
# O24
T24="Écrire une aire avec des intégrales : cas %d"
def coupe(o):
    "une formule par intégrale : la proposition peut passer à la ligne sur téléphone"
    return '$'+re.sub(r'(\\mathrm\{d\}x)(?=[+\-{])',r'\1$ $',o)+'$'
def exp4(txt,fig,opts,er,vs,st,h,dr,cond=()): return V(txt+"\n\n"+fig+"\n\nQuelle expression donne l'aire du domaine colorié, en unités d'aire ?\n\n"+choix([coupe(o) for o in opts]),vs,[B('0',*er_(er))],st,h,dr,cond)
AL=('Intégrale seule',"C'est une intégrale, pas une aire : ce qui est en dessous de l'axe des abscisses se retranche au lieu de s'ajouter.")
SI=('Signes échangés',"Vérifie les signes : cette expression est négative, et une aire est positive.")
H24="Une aire est positive. Découpe là où la courbe coupe l'axe, et regarde de quel côté elle se trouve à chaque fois."
M(D,'O24a-courbe-et-axe',T24%1,"Courbe et axe des abscisses, f change de signe.",NAA,'TSPE-475',2,60,[
 exp4("Voici la courbe d'une fonction $f$ continue sur $\\left[{{a}}\\,;{{b}}\\right]$.",cou('{{eval:a-1}} ; {{eval:b+1}}','-6 ; 6',['f(x) = {{s}}*(x-({{c}}))*(x+8-({{c}}))/4 sur [{{a}} ; {{b}}]   bleu   nom=C_f'],"Courbe {{if:s>0|en dessous puis au-dessus|au-dessus puis en dessous}} de l'axe des abscisses, qu'elle coupe en x = {{c}}, domaine colorié entre la courbe et l'axe.",['f ; {{a}} ; {{b}}']),
  [si('s','-','')+it(A_,C_)+si('s','+','-')+it(C_,B_),it(A_,B_),si('s','','-')+it(A_,C_)+si('s','-','+')+it(C_,B_),it(A_,C_)],[AL,SI,('Un morceau oublié',"Le domaine colorié a deux morceaux : il en manque un.")],
  {'s':'1|-1','c':'-2..3','L':'2|3','a':'eval:c-L','b':'eval:c+2'},["De ${{a}}$ à ${{c}}$, $f$ est "+si('s','négative : l\'aire est l\'opposé de l\'intégrale','positive : l\'aire est l\'intégrale')+".","De ${{c}}$ à ${{b}}$, $f$ est "+si('s','positive : l\'aire est l\'intégrale','négative : l\'aire est l\'opposé de l\'intégrale')+". On ajoute les deux aires."],H24,{'s':-1,'c':1,'L':3},['a != 0','c != 0','b != 0']),
 exp4("Voici la courbe d'une fonction $f$ continue sur $\\left[{{a}}\\,;{{b}}\\right]$.",cou('{{eval:a-1}} ; {{eval:b+1}}','-5 ; 5',['f(x) = {{s}}*(x-({{c}}))*(x-({{d}})) sur [{{a}} ; {{b}}]   bleu   nom=C_f'],"Parabole qui coupe l'axe des abscisses en x = {{c}} et en x = {{d}}, {{if:s>0|en dessous|au-dessus}} de l'axe entre ces deux points, domaine colorié entre la courbe et l'axe.",['f ; {{a}} ; {{b}}']),
  [si('s','','-')+it(A_,C_)+si('s','-','+')+it(C_,'{{d}}')+si('s','+','-')+it('{{d}}',B_),it(A_,B_),si('s','-','')+it(A_,C_)+si('s','+','-')+it(C_,'{{d}}')+si('s','-','+')+it('{{d}}',B_),it(C_,'{{d}}')],[AL,SI,('Morceaux oubliés',"Le domaine colorié a trois morceaux : il en manque deux.")],
  {'s':'1|-1','c':'-3..2','L':'2|3','d':'eval:c+L','a':'eval:c-1','b':'eval:c+L+1'},["Entre ${{c}}$ et ${{d}}$, $f$ est "+si('s','négative','positive')+" ; ailleurs, elle est "+si('s','positive','négative')+".","L'aire est l'intégrale là où $f$ est positive, son opposé là où $f$ est négative. On ajoute les trois aires."],H24,{'s':1,'c':-1,'L':3})])
H24b="Une aire est positive : à chaque morceau, on retranche la fonction dont la courbe est en dessous. Où les courbes se croisent-elles ?"
CX=('Une seule intégrale',"Les courbes se croisent : après le croisement, la différence change de signe et se retranche au lieu de s'ajouter.")
M(D,'O24b-deux-courbes',T24%2,"Deux courbes qui se croisent.",NAA,'TSPE-475',2,60,[
 exp4("Voici les courbes de deux fonctions $f$ et $g$ continues sur $\\left[{{a}}\\,;{{b}}\\right]$.",cou('{{eval:a-1}} ; {{eval:b+1}}','-1 ; 8',['f(x) = 4-({{s}})*(x-({{c}})) sur [{{a}} ; {{b}}]   bleu   nom=C_f','g(x) = 4+({{s}})*((x-({{c}}))+(x-({{c}}))^2/4) sur [{{a}} ; {{b}}]   rouge   nom=C_g'],"Les deux courbes se croisent en x = {{c}} ; la courbe de f est {{if:s>0|au-dessus avant, en dessous après|en dessous avant, au-dessus après}} ; domaine colorié entre les courbes.",['f ; g ; {{a}} ; {{b}}']),
  [it(A_,C_,si('s',fg,gf))+'+'+it(C_,B_,si('s',gf,fg)),it(A_,B_,fg),it(A_,C_,si('s',gf,fg))+'+'+it(C_,B_,si('s',fg,gf)),it(A_,B_,pa('f(x)+g(x)'))],[CX,SI,('Somme',"Entre deux courbes, on retranche : l'aire est celle sous la courbe du dessus moins celle sous la courbe du dessous.")],
  {'s':'1|-1','c':'-2..3','a':'eval:c-2','b':'eval:c+2'},["De ${{a}}$ à ${{c}}$, la courbe de $"+si('s','f','g')+"$ est au-dessus ; de ${{c}}$ à ${{b}}$, c'est celle de $"+si('s','g','f')+"$.","Sur chaque intervalle, on intègre la fonction du dessus moins celle du dessous, puis on ajoute."],H24b,{'s':1,'c':1}),
 exp4("Voici les courbes de deux fonctions $f$ et $g$ continues sur $\\left[{{a}}\\,;{{b}}\\right]$.",cou('{{eval:a-1}} ; {{eval:b+1}}','-2 ; 9',['f(x) = 4+({{s}})*(x-({{c}}))*(x-({{d}}))/1.5 sur [{{a}} ; {{b}}]   bleu   nom=C_f','g(x) = 4 sur [{{a}} ; {{b}}]   rouge   nom=C_g'],"Une parabole et une droite horizontale qui se croisent en x = {{c}} et en x = {{d}} ; entre ces deux points, la courbe de f est {{if:s>0|en dessous|au-dessus}} ; domaine colorié entre les courbes.",['f ; g ; {{a}} ; {{b}}']),
  [it(A_,C_,si('s',fg,gf))+'+'+it(C_,'{{d}}',si('s',gf,fg))+'+'+it('{{d}}',B_,si('s',fg,gf)),it(A_,B_,si('s',fg,gf)),it(A_,C_,si('s',gf,fg))+'+'+it(C_,'{{d}}',si('s',fg,gf))+'+'+it('{{d}}',B_,si('s',gf,fg)),it(C_,'{{d}}',si('s',gf,fg))],[CX,SI,('Morceaux oubliés',"Le domaine colorié a trois morceaux : il en manque deux.")],
  {'s':'1|-1','c':'-3..2','d':'eval:c+3','a':'eval:c-1','b':'eval:c+4'},["Entre ${{c}}$ et ${{d}}$, la courbe de $"+si('s','g','f')+"$ est au-dessus ; ailleurs, c'est celle de $"+si('s','f','g')+"$.","Sur chaque intervalle, on intègre la fonction du dessus moins celle du dessous, puis on ajoute."],H24b,{'s':1,'c':-1})])
# O25
T25="Calculer l'aire entre une courbe et l'axe des abscisses : cas %d"
def aire(f,a,b,ans,er,vs,st,h,dr,cond=(),un=UA): return V("Soit $f$ la fonction définie sur $\\mathbb{R}$ par $f(x)="+f+"$. On considère le domaine compris entre sa courbe, l'axe des abscisses et les droites d'équations $x="+a+"$ et $x="+b+"$.\n\nAire du domaine"+un+" : $?$",vs,[B(ans,*er)],st,h,dr,cond)
IS="C'est l'intégrale de $f$. $f$ change de signe : la partie en dessous de l'axe s'est retranchée au lieu de s'ajouter."
NE="Une aire est positive. $f$ est négative sur cet intervalle : l'aire est l'opposé de l'intégrale."
UM="C'est l'aire d'un seul des deux morceaux : le domaine a une partie de chaque côté de l'axe."
H25="Étudie d'abord le signe de $f$ entre les deux bornes. Où s'annule-t-elle ?"
M(D,'O25a-signe',T25%1,"Fonction négative ou qui change de signe.",NAA,'TSPE-479',3,150,[
 aire('x^2{{eval:-p-q;+}}x{{eval:p*q;+}}','{{p}}','{{q}}',ev('(q-p)^3/6'),[(ev('-(q-p)^3/6'),'Intégrale négative',NE),(ev('(q-p)^3/3'),'Facteur 2',"Vérifie ta primitive : dérive-la, terme par terme.")],{'p':'-3..2','q':'2..6'},
  ["$f$ a pour racines ${{p}}$ et ${{q}}$ : elle est négative entre les deux.","L'aire est $-"+it('{{p}}','{{q}}')+"={{eval:(q-p)^3/6}}$."],H25,{'p':1,'q':3},['p < q','p+q != 0','p+q != 1','p != 0','p*q != -1']),
 aire('{{eval:2*k}}x{{eval:-2*k*c;+}}','0','{{b}}',ev('k*(c^2+(b-c)^2)'),[(ev('k*(b^2-2*b*c)'),'Intégrale',IS),(ev('k*(b-c)^2'),'Un seul morceau',UM),(ev('k*c^2'),'Un seul morceau',UM)],{'k':'1..3','c':'1..4','b':'2..7'},
  ["$f$ s'annule en ${{c}}$ : elle est négative avant, positive après.","L'aire est $-"+it('0','{{c}}')+"+"+it('{{c}}','{{b}}')+"={{eval:k*c^2}}+{{eval:k*(b-c)^2}}={{eval:k*(c^2+(b-c)^2)}}$."],H25,{'k':1,'c':1,'b':3},['b > c','b != 2*c']),
 aire('x^2-{{eval:c^2}}','0','{{b}}',ev('b^3/3-c^2*b+4*c^3/3'),[(ev('b^3/3-c^2*b'),'Intégrale',IS),(ev('2*c^3/3'),'Un seul morceau',UM),(ev('b^3/3-c^2*b+2*c^3/3'),'Un seul morceau',UM)],{'c':'1..3','b':'2..5'},
  ["Sur $\\left[0\\,;{{b}}\\right]$, $f$ s'annule en ${{c}}$ : elle est négative avant, positive après.","L'aire est $-"+it('0','{{c}}')+"+"+it('{{c}}','{{b}}')+"={{eval:2*c^3/3}}+{{eval:b^3/3-c^2*b+2*c^3/3}}={{eval:b^3/3-c^2*b+4*c^3/3}}$."],H25,{'c':1,'b':3},['b > c','b != 2*c','b^2 != 3*c^2']),
 aire(ex('x')+'-1','{{eval:-a}}','{{b}}',pe('b')+'+'+ex('-{{a}}')+ev('a-b-2',';+'),[(pe('b')+'-'+ex('-{{a}}')+ev('-a-b',';+'),'Intégrale',IS),(pe('b')+ev('-b-1',';+'),'Un seul morceau',UM),(ex('-{{a}}')+ev('a-1',';+'),'Un seul morceau',UM)],{'a':'2..4','b':'1..4'},
  ["$f(x)=0$ quand $x=0$ : $f$ est négative avant $0$, positive après.","L'aire est $-"+it('{{eval:-a}}','0')+"+"+it('0','{{b}}')+"$.","Elle vaut $"+pa(ex('-{{a}}')+ev('a-1',';+'))+"+"+pa(pe('b')+ev('-b-1',';+'))+"="+pe('b')+"+"+ex('-{{a}}')+ev('a-b-2',';+')+"$."],H25,{'a':2,'b':1},['a-b-2 != 0'])])
H25b="Calcule l'aire en unités d'aire. Combien de cm² vaut le rectangle dont les côtés sont les unités des deux axes ?"
def cm(f,b,I_,er,vs,st,dr,cond=()): return V("Dans un repère orthogonal, l'unité est ${{u}}$ cm sur l'axe des abscisses et ${{w}}$ cm sur l'axe des ordonnées. On considère le domaine compris entre la courbe de la fonction $f$ définie par $f(x)="+f+"$, l'axe des abscisses et les droites d'équations $x="+b[0]+"$ et $x="+b[1]+"$.\n\nAire du domaine (valeur exacte) : $?$ cm²",vs,[B(I_('u*w'),(I_('1'),'Unités d\'aire',"C'est l'aire en unités d'aire. Une unité d'aire ne mesure pas $1$ cm² ici."),(I_('(u+w)'),'Unités ajoutées',"Une unité d'aire est un rectangle : son aire est le produit des deux unités, pas leur somme."))],["$f$ est positive sur cet intervalle : l'aire est $"+it(b[0],b[1])+"="+I_('1')+"$ unités d'aire.","Une unité d'aire mesure ${{u}}\\times{{w}}={{eval:u*w}}$ cm². L'aire du domaine est $"+I_('u*w')+"$ cm²."],H25b,dr,list(cond)+['u*w != 1','u != w','u*w != u+w'])
UW={'u':'1..4','w':'1..5'}
M(D,'O25b-en-cm2',T25%2,"Unités des axes différentes de 1 cm.",NAA,'TSPE-479',2,120,[
 cm('{{eval:3*k}}x^2+{{c}}',('0','{{b}}'),lambda x:ev(x+'*(k*b^3+c*b)'),[],{**UW,'k':'1|2','c':'1..5','b':'1..3'},[],{'u':2,'w':3,'k':1,'c':2,'b':2}),
 cm(fr('{{k}}','x'),('1','{{n}}'),lambda x:ev(x+'*k')+'\\ln({{n}})',[],{**UW,'k':'2..5','n':'2..9'},[],{'u':2,'w':1,'k':3,'n':2}),
 cm('{{k}}'+ex('x'),('0','{{n}}'),lambda x:ev(x+'*k')+pa(pe('n')+'-1'),[],{**UW,'k':'2..5','n':'1..3'},[],{'u':3,'w':2,'k':2,'n':1})])
# O26
T26="Calculer l'aire entre deux courbes : cas %d"
def entre(f,g,ph,ans,er,vs,st,h,dr,cond=()): return V("Soient $f$ et $g$ les fonctions définies par $f(x)="+f+"$ et $g(x)="+g+"$. "+ph+"\n\nAire du domaine"+UA+" : $?$",vs,[B(ans,*er)],st,h,dr,cond)
DS=lambda a,b:"Sur $\\left["+a+"\\,;"+b+"\\right]$, la courbe de $f$ est au-dessus de celle de $g$. On considère le domaine compris entre les deux courbes et les droites d'équations $x="+a+"$ et $x="+b+"$."
OR=lambda x:(x,'Ordre',"Une aire est positive : c'est la fonction du dessus moins celle du dessous.")
PR=lambda x:(x,'Parenthèse oubliée',"Le signe moins porte sur toute l'expression de $g(x)$ : mets-la entre parenthèses.")
FS=lambda x:(x,'Aire sous f seule',"C'est l'aire sous la courbe de $f$ seule : il reste à retrancher celle qui est sous la courbe de $g$.")
H26="L'aire est l'intégrale d'une différence. Quelle fonction faut-il retrancher ? Mets-la entre parenthèses."
FI=lambda a,b,s,F_,ans:["La courbe de $f$ est au-dessus : l'aire est $"+it(a,b,fg)+"$, avec $f(x)-g(x)="+s+"$.","Cette intégrale est $\\left["+F_+"\\right]_{ "+a+" }^{ "+b+" }$. Elle vaut $"+ans+"$."]
a0=ev('-b^3/3+p*b^2+(q-r)*b'); a1=pe('b')+ev('c*b-b^2/2-1',';+'); a2=ev('k*(n-1)')+'-\\ln({{n}})'
M(D,'O26a-position-donnee',T26%1,"La courbe du dessus est donnée.",NA2,'TSPE-490',2,120,[
 entre('{{eval:2*p}}x{{q;+}}','x^2{{r;+}}',DS('0',B_),a0,[OR(ev('b^3/3-p*b^2-(q-r)*b')),PR(ev('-b^3/3+p*b^2+(q+r)*b')),FS(ev('p*b^2+q*b'))],{'p':'1..3','q':'2..9','r':'1..5','b':'1..4'},FI('0',B_,'-x^2+{{eval:2*p}}x{{eval:q-r;+}}','-\\dfrac{x^3}{3}+'+co('p')+'x^2{{eval:q-r;+}}x',a0),H26,{'p':1,'q':5,'r':1,'b':3},['q-r > 1','-b^2+2*p*b+q-r > 0']),
 entre(ex('x'),'x-{{c}}',DS('0',B_),a1,[OR('-'+pe('b')+ev('-c*b+b^2/2+1',';+')),PR(pe('b')+ev('-c*b-b^2/2-1',';+')),FS(pe('b')+'-1')],{'c':'2..6','b':'1..4'},FI('0',B_,ex('x')+'-x+{{c}}',ex('x')+'-\\dfrac{x^2}{2}+{{c}}x',a1),H26,{'c':3,'b':2},['c*b-b^2/2-1 != 0']),
 entre('{{k}}',fr('1','x'),DS('1','{{n}}'),a2,[OR('\\ln({{n}})'+ev('-k*(n-1)',';+')),FS(ev('k*(n-1)')),(ev('k*n')+'-\\ln({{n}})','F(1) oublié',"Retranche aussi la valeur de la primitive en $1$ : elle n'est pas nulle.")],{'k':'2..5','n':'2..6'},FI('1','{{n}}','{{k}}-\\dfrac{1}{x}','{{k}}x-\\ln x',a2),H26,{'k':2,'n':3})])
# O27
T27="Calculer l'aire entre deux courbes sans figure : cas %d"
FE="Les deux courbes se coupent en deux points et délimitent un domaine fermé."
H27="Résous $f(x)=g(x)$ pour trouver les bornes. Cherche ensuite quelle courbe est au-dessus entre elles."
F27=lambda s,f:["$f(x)=g(x)$ quand $"+f+"=0$, c'est-à-dire pour $x={{p}}$ et $x={{q}}$. Entre ces valeurs, $g(x)\\geqslant f(x)$.","L'aire est $"+it('{{p}}','{{q}}',gf)+"="+s+"$."]
CP=['p < q','p+q != 0','p != 0','q-p != 6']
OG=lambda x:(x,'Ordre',"Une aire est positive : cherche quelle courbe est au-dessus entre les points d'intersection.")
M(D,'O27a-domaine-ferme',T27%1,"Domaine fermé, points d'intersection à trouver.",NA2,'TSPE-490',3,210,[
 entre('x^2{{r;+}}','{{eval:p+q}}x{{eval:r-p*q;+}}',FE,ev('(q-p)^3/6'),[OG(ev('-(q-p)^3/6')),(ev('q^2*(q-3*p)/6'),'F(p) oublié',"Retranche aussi la valeur de la primitive en ${{p}}$ : elle n'est pas nulle.")],{'p':'-3..2','q':'1..5','r':'1..6;±'},F27(ev('(q-p)^3/6'),'x^2{{eval:-p-q;+}}x{{eval:p*q;+}}'),H27,{'p':-1,'q':3,'r':3},CP+['r != p*q','q != 3*p','p+q != 1','p+q != -1','p*q != -1']),
 entre('x^2{{v;+}}x{{r;+}}','-x^2{{eval:2*(p+q)+v;+}}x{{eval:r-2*p*q;+}}',FE,ev('(q-p)^3/3'),[OG(ev('-(q-p)^3/3')),(ev('q^2*(q-3*p)/3'),'F(p) oublié',"Retranche aussi la valeur de la primitive en ${{p}}$ : elle n'est pas nulle.")],{'p':'-3..2','q':'1..5','r':'1..6;±','v':'2..5;±'},F27(ev('(q-p)^3/3'),'2x^2{{eval:-2*(p+q);+}}x{{eval:2*p*q;+}}'),H27,{'p':1,'q':2,'r':1,'v':-2},CP+['r != 2*p*q','q != 3*p','abs(2*(p+q)+v) > 1'])])
H27b="Cherche où les courbes se croisent dans l'intervalle. Quelle courbe est au-dessus de chaque côté du croisement ?"
DM="On considère le domaine compris entre les deux courbes et les droites d'équations $x=0$ et $x={{b}}$."
XS="C'est une seule intégrale. Les courbes se croisent dans l'intervalle : il faut découper en deux."
XM="C'est l'aire d'un seul des deux morceaux : les courbes se croisent dans l'intervalle."
def cro(f,g,tot,p1,p2,vs,dr,cond): return entre(f,g,DM,ev(tot),[(ev(p2+'-('+p1+')'),'Une seule intégrale',XS),(ev(p1+'-('+p2+')'),'Une seule intégrale',XS),(ev(p2),'Un seul morceau',XM)],vs,["Sur $\\left[0\\,;{{b}}\\right]$, les courbes se croisent en $0$ et en ${{c}}$. Celle de $g$ est au-dessus avant ${{c}}$, celle de $f$ après.","De $0$ à ${{c}}$, l'aire est $"+it('0',C_,gf)+"$ ; de ${{c}}$ à ${{b}}$, c'est $"+it(C_,B_,fg)+"$.","L'aire totale est ${{eval:"+p1+"}}+{{eval:"+p2+"}}={{eval:"+tot+"}}$."],H27b,dr,list(cond)+['b > c',p1+' != '+p2,tot+' != 0'])
M(D,'O27b-courbes-qui-se-croisent',T27%2,"Intervalle donné, courbes qui se croisent à l'intérieur.",NA2,'TSPE-490',3,210,[
 cro('x^2{{r;+}}',co('c')+'x{{r;+}}','b^3/3-c*b^2/2+c^3/3','c^3/6','b^3/3-c*b^2/2+c^3/6',{'c':'1..4','b':'2..6','r':'1..9;±'},{'c':1,'b':2,'r':1},[]),
 cro('x^3{{r;+}}',co('c^2').replace('{{c^2}}','{{eval:c^2}}')+'x{{r;+}}','b^4/4-c^2*b^2/2+c^4/2','c^4/4','b^4/4-c^2*b^2/2+c^4/4',{'c':'1|2','b':'2..4','r':'1..9;±'},{'c':1,'b':2,'r':-3},[])])
