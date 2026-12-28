from lib import *
D='tspe-objectifs-convexite-graphique'
CX='Convexité'
def cb(expr,desc,x='{{eval:h-4}} ; {{eval:h+4}}',y='-5 ; 5',nom='f(x)',col='bleu   nom=C_f',plus='',sur='',t='moyenne'):
    return '```courbe\nx: %s\ny: %s\ngrille: 1 ; 1\n%s = %s%s   %s\n%staille: %s\ndescription: %s\n```'%(x,y,nom,expr,sur,col,plus,t,desc)
AD="On admet qu'en dehors de la fenêtre, la courbe garde l'allure qu'elle a sur ses bords."
u='(x-({{h}}))'
INF="La courbe de $f$ a un point d'inflexion d'abscisse $x=?$"
IN2="La courbe de $f$ a deux points d'inflexion. Leurs abscisses, de gauche à droite, sont $x=?$ et $x=?$"
def intro(q):
    n={0:"Voici la courbe d'une fonction $f$ deux fois dérivable sur $\\mathbb{R}$. ",1:"Voici la courbe de la **dérivée $f'$** d'une fonction $f$ deux fois dérivable sur $\\mathbb{R}$. ",2:"Voici la courbe de la **dérivée seconde $f''$** d'une fonction $f$ deux fois dérivable sur $\\mathbb{R}$. "}[q]
    return n+AD+(" Les nombres à lire sont entiers." )+"\n\n"
SHV={'s':'1|-1','h':'-2..2'}
MA={0:"C'est l'autre intervalle : une courbe convexe est tournée vers le haut, une courbe concave vers le bas.",1:"C'est l'autre intervalle : $f$ est convexe quand $f'$ est croissante, concave quand $f'$ est décroissante.",2:"C'est l'autre intervalle : $f$ est convexe quand $f''(x)$ est positif, concave quand $f''(x)$ est négatif."}
HI={0:"Cherche où la courbe cesse d'être tournée vers le bas pour se tourner vers le haut, ou l'inverse.",1:"La convexité de $f$ se lit sur le sens de variation de $f'$.",2:"La convexité de $f$ se lit sur le signe de $f''(x)$ : regarde la position de la courbe par rapport à l'axe des abscisses."}
def un(q,c,r,cadre,ep,ei,vs,dr,st,cond=()):
    "un seul changement : convexe si c>0 apres r ; ep : erreurs d'abscisse ; ei : erreurs d'intervalle"
    return V(intro(q)+cadre+"\n\n"+CCV+"\n\n"+INF,vs,[I(si(c,d_(r),g_(r)),(si(c,g_(r),d_(r)),'Autre côté',MA[q]),*ei),I(si(c,g_(r),d_(r)),(si(c,d_(r),g_(r)),'Autre côté',MA[q]),*ei),B(r,*ep)],st+["$f$ est convexe sur $"+si(c,d_(r),g_(r))+"$ et concave sur $"+si(c,g_(r),d_(r))+"$. La convexité change en $"+r+"$ : c'est l'abscisse du point d'inflexion."],HI[q],dr,cond)
def deux2(q,c,a,b,cadre,ep,ei,vs,dr,st,cond=()):
    "f concave sur [a;b] si c>0, convexe sinon"
    A='{{%s}}'%a if a in vs else '{{eval:%s}}'%a; Z='{{%s}}'%b if b in vs else '{{eval:%s}}'%b
    mot=si(c,'concave','convexe')
    return V(intro(q)+cadre+"\n\nLe plus grand intervalle borné sur lequel $f$ est "+mot+" est $?$\n\n"+IN2,vs,
     [I('['+A+';'+Z+']',(g_(A),'Partie gauche',MA[q]),(d_(Z),'Partie droite',MA[q]),*ei),B(A,(Z,'Ordre',"Range les abscisses de gauche à droite."),*ep),B(Z,(A,'Ordre',"Range les abscisses de gauche à droite."),*ep)],
     st+["$f$ est "+mot+" sur $["+A+';'+Z+"]$. La convexité change en $"+A+"$ et en $"+Z+"$ : ce sont les abscisses des points d'inflexion."],HI[q],dr,cond)
dS={'s':1,'h':1}
som=lambda a:('{{eval:%s}}'%a,'Sommet de la courbe',"C'est l'abscisse d'un sommet de la courbe, pas d'un point d'inflexion.")
T="Lire la convexité sur la courbe de %s : cas %d"
st0=["La courbe est tournée {{if:s>0|vers le bas puis vers le haut|vers le haut puis vers le bas}}."]
M(D,'O15a-courbe-de-f-un-point-d-inflexion',T%('f',1),"Un point d'inflexion.",CX,'TSPE-419',2,90,[
 un(0,'s','{{h}}',cb('{{s}}*('+u+'^3-12*'+u+')/8',"Courbe avec deux sommets, l'un en haut, l'autre en bas."),[som('h-2'),som('h+2')],[],SHV,dS,st0),
 un(0,'s','{{h}}',cb('{{s}}*('+u+'^3/8+'+u+'/2)',"Courbe sans sommet, qui {{if:s>0|monte|descend}} de gauche à droite.",x='{{eval:h-3}} ; {{eval:h+3}}'),[('{{eval:h+3}}','Bord de la fenêtre',"C'est le bord du dessin : cherche où la courbe change de courbure.")],[],SHV,dS,st0)],OPT)
W='(x-({{h}}))^2'
M(D,'O15b-courbe-de-f-deux-points-d-inflexion',T%('f',2),"Deux points d'inflexion.",CX+" > point d'inflexion",'TSPE-587',3,90,[
 deux2(0,'s','h-2','h+2',cb('{{s}}*('+u+'^4/24-'+W+'+3)',"Courbe à trois sommets, symétrique par rapport à une droite verticale.",x='{{eval:h-5}} ; {{eval:h+5}}'),[('{{h}}','Sommet de la courbe',"C'est l'abscisse d'un sommet de la courbe, pas d'un point d'inflexion.")],[],SHV,dS,["Entre les deux points d'inflexion, la courbe est tournée {{if:s>0|vers le bas|vers le haut}} ; à l'extérieur, c'est le contraire."]),
 deux2(0,'s','h-2','h+2',cb('{{s}}*(5*exp(-'+W+'/8)-1)',"Courbe en forme de cloche{{if:s>0|| renversée}}.",x='{{eval:h-6}} ; {{eval:h+6}}'),[('{{h}}','Sommet de la courbe',"C'est l'abscisse d'un sommet de la courbe, pas d'un point d'inflexion.")],[],SHV,dS,["Autour du sommet, la courbe est tournée {{if:s>0|vers le bas|vers le haut}} ; loin du sommet, c'est le contraire."])],OPT)
G1=dict(nom='g(x)',col="rouge   nom=C_{f'}"); G2=dict(nom='g(x)',col="violet   nom=C_{f''}")
s1_=["$f'$ est {{if:s>0|décroissante puis croissante|croissante puis décroissante}}, avec un sommet d'abscisse ${{h}}$."]
z1=lambda a:('{{eval:%s}}'%a,"Zéro de f′","C'est là où $f'$ s'annule : $f$ y a un extremum, pas un point d'inflexion.")
M(D,'O16a-courbe-de-f-prime-un-sommet',T%('f′',1),"f′ a un seul sommet.",CX,'TSPE-588',2,90,[
 un(1,'s','{{h}}',cb('{{s}}*('+W+'/2-2)',"Parabole tournée vers le {{if:s>0|haut|bas}}, qui coupe l'axe des abscisses en deux points.",**G1),[z1('h-2'),z1('h+2')],[('[{{eval:h-2}};{{eval:h+2}}]','Signe de f′',"Tu as lu le signe de $f'(x)$ : il donne les variations de $f$, pas sa convexité.")],SHV,dS,s1_),
 un(1,'s','{{h}}',cb('{{s}}*('+W+'/2+1)',"Parabole tournée vers le {{if:s>0|haut|bas}}, qui ne coupe pas l'axe des abscisses.",y='{{if:s>0|-2|-7}} ; {{if:s>0|7|2}}',**G1),[('{{s}}','Valeur de f′',"C'est la valeur de $f'$ au sommet : on cherche son abscisse.")],[('\\mathbb{R}','Signe de f′',"$f'(x)$ garde le même signe, mais la convexité se lit sur les variations de $f'$.")],SHV,{'s':1,'h':2},s1_,['h != s'])],OPT)
z0=('{{h}}',"Zéro de f′","C'est là où $f'$ s'annule : les points d'inflexion correspondent aux sommets de la courbe de $f'$.")
s2_=lambda c:["Entre ses deux sommets, $f'$ est "+si(c,'décroissante','croissante')+" ; à l'extérieur, c'est le contraire."]
M(D,'O16b-courbe-de-f-prime-deux-sommets',T%('f′',2),"f′ a deux sommets.",CX+" > point d'inflexion",'TSPE-589',3,90,[
 deux2(1,'s','h-2','h+2',cb('{{s}}*('+u+'^3-12*'+u+')/8',"Courbe avec deux sommets, l'un en haut, l'autre en bas.",**G1),[z0],[],SHV,dS,s2_('s')),
 deux2(1,'-s','h-2','h+2',cb('{{s}}*14*'+u+'/('+W+'+4)',"Courbe avec deux sommets, qui se rapproche de l'axe des abscisses sur les bords.",x='{{eval:h-7}} ; {{eval:h+7}}',**G1),[z0],[],SHV,dS,s2_('-s'))],OPT)
sg2=lambda c:["Entre les deux zéros, $f''(x)$ est "+si(c,'négatif','positif')+" ; à l'extérieur, c'est le contraire."]
sm2=('{{h}}',"Sommet de f″","C'est l'abscisse du sommet : un point d'inflexion correspond à un changement de signe de $f''(x)$.")
M(D,'O17a-courbe-de-f-seconde-coupe-l-axe',T%('f″',1),"f″ change deux fois de signe.",CX,'TSPE-590',2,75,[
 deux2(2,'s','p','q',cb('{{s}}*(x-({{p}}))*(x-({{q}}))/2',"Parabole tournée vers le {{if:s>0|haut|bas}}, qui coupe l'axe des abscisses en deux points.",x='{{eval:p-2}} ; {{eval:q+2}}',**G2),[('{{eval:(p+q)/2}}',"Sommet de f″","C'est l'abscisse du sommet : un point d'inflexion correspond à un changement de signe de $f''(x)$.")],[],{'s':'1|-1','p':'-4..1','d':'3..5','q':'eval:p+d'},{'s':1,'p':-1,'d':4},sg2('s')),
 deux2(2,'s','h-2','h+2',cb('{{s}}*('+u+'^4/8-2)',"Courbe tournée vers le {{if:s>0|haut|bas}}, aplatie autour de son sommet, qui coupe l'axe des abscisses en deux points.",x='{{eval:h-3}} ; {{eval:h+3}}',**G2),[sm2],[],SHV,dS,sg2('s'))],OPT)
tz=("Zéro sans changement de signe","En ${{p}}$, la courbe touche l'axe sans le traverser : $f''(x)$ ne change pas de signe.")
M(D,'O17b-courbe-de-f-seconde-touche-l-axe',T%('f″',2),"f″ s'annule sans changer de signe.",CX+" > point d'inflexion",'TSPE-591',3,75,[
 un(2,'s','{{q}}',cb('{{s}}*(x-({{p}}))^2*(x-({{q}}))/2',"Courbe qui touche l'axe des abscisses en un point et le traverse en un autre.",x='{{eval:min(p,q)-2}} ; {{eval:max(p,q)+2}}',**G2),[('{{p}}',)+tz],[(si('s',d_('{{p}}'),g_('{{p}}')),)+tz] if 0 else [],{'s':'1|-1','p':'-2..2','t':'3|-3','q':'eval:p+t'},{'s':1,'p':-1,'t':3},["En ${{p}}$, la courbe touche l'axe sans le traverser : $f''(x)$ ne change pas de signe. En ${{q}}$, elle le traverse."]),
 V(intro(2)+cb('{{s}}*'+W+'/2',"Parabole tournée vers le {{if:s>0|haut|bas}}, qui touche l'axe des abscisses en son sommet.",y='{{if:s>0|-2|-7}} ; {{if:s>0|7|2}}',**G2)+"\n\nLa fonction $f$ est :\n\n"+choix(["{{if:s>0|convexe|concave}} sur $\\mathbb{R}$","{{if:s>0|concave|convexe}} sur $\\mathbb{R}$","convexe d'un côté de ${{h}}$, concave de l'autre"])+"\n\nLe nombre de points d'inflexion de la courbe de $f$ est $?$",SHV,
  [B('0',('1','Autre sens',"$f$ est convexe quand $f''(x)$ est positif, concave quand $f''(x)$ est négatif."),('2','Zéro sans changement de signe',"La courbe touche l'axe sans le traverser : $f''(x)$ ne change pas de signe.")),B('0',('1','Zéro sans changement de signe',"$f''$ s'annule en ${{h}}$, mais sans changer de signe : ce n'est pas un point d'inflexion."))],
  ["$f''(x)$ est {{if:s>0|positif|négatif}} partout, et nul seulement en ${{h}}$ : $f$ est {{if:s>0|convexe|concave}} sur $\\mathbb{R}$.","$f''(x)$ ne change jamais de signe : il n'y a aucun point d'inflexion."],HI[2],dS)],OPT)
# O18
def sgn(n,c): return "Le nombre $"+n+"$ est :\n\n"+(choix(["strictement {{if:%s>0|positif|négatif}}"%c,"strictement {{if:%s>0|négatif|positif}}"%c,"nul"]) if c else choix(["nul","strictement positif","strictement négatif"]))
B1=lambda c:B('0',('1','Signe',"Regarde si la tangente en $A$ monte ou descend."),('2','Tangente horizontale',"La tangente en $A$ n'est pas horizontale.")) if c else B('0',*[(str(k),'Tangente horizontale',"La tangente en $A$ est horizontale : son coefficient directeur est nul.") for k in (1,2)])
B2=lambda c:B('0',('1','Signe',"Regarde si la courbe est au-dessus ou en dessous de sa tangente en $A$."),('2',"Point d'inflexion","La courbe ne traverse pas sa tangente en $A$ : ce n'est pas un point d'inflexion.")) if c else B('0',*[(str(k),"Point d'inflexion","La courbe traverse sa tangente en $A$ : c'est un point d'inflexion.") for k in (1,2)])
def o18(tv,c1,c2,dr,st):
    return V("Voici la courbe d'une fonction $f$ deux fois dérivable sur $\\mathbb{R}$, et sa tangente au point $A$ d'abscisse ${{a}}$.\n\n"+cb('{{s}}*('+u+'^3-12*'+u+')/8',"Courbe avec deux sommets, et sa tangente au point A.",plus='points: A({{a}} ; f({{a}}))\ntangente: f ; {{a}}\n')+"\n\n"+sgn("f'({{a}})",c1)+"\n\n"+sgn("f''({{a}})",c2),{**SHV,**tv,'a':'eval:h+t'},[B1(c1),B2(c2)],st,"Pour $f'$, regarde la pente de la tangente. Pour $f''$, regarde de quel côté de la tangente se trouve la courbe.",dr)
pe=lambda c:"La tangente en $A$ {{if:%s>0|monte|descend}} : $f'({{a}})$ est strictement {{if:%s>0|positif|négatif}}."%(c,c)
co=lambda c:"Autour de $A$, la courbe est {{if:%s>0|au-dessus|en dessous}} de sa tangente : $f$ y est {{if:%s>0|convexe|concave}} et $f''({{a}})$ est strictement {{if:%s>0|positif|négatif}}."%(c,c,c)
M(D,'O18a-signes-de-f-prime-et-f-seconde',"Lire les signes de f′(a) et de f″(a) sur la courbe de f","Les deux signes au même point.",CX,'TSPE-419',2,75,[
 o18({'t':'-3|-1|1|3'},'s*(t^2-4)','s*t',{**dS,'t':-1},[pe('s*(t^2-4)'),co('s*t')]),
 o18({'t':'-2|2'},None,'s*t',{**dS,'t':2},["La tangente en $A$ est horizontale : $f'({{a}})=0$.",co('s*t')]),
 o18({'t':'0'},'-s',None,{**dS,'t':0},[pe('-s'),"La courbe traverse sa tangente en $A$ : c'est un point d'inflexion, donc $f''({{a}})=0$."])])
# O19
def quatre(c): return '````choix\n'+'\n'.join('- '+x.replace('\n','\n  ') for x in c)+'\n````'
def pc(expr,desc,x,y,sur=''): return cb(expr,desc,x=x,y=y,col='bleu',sur=sur,t='petite')
def o19(txt,t,cs,errs,vs,dr,st,h): return V(txt+"\n\n"+t+"\n\nLa courbe qui peut représenter $f$ est :\n\n"+quatre(cs),vs,[B('0',*[(str(i+1),l,m) for i,(l,m) in enumerate(errs)])],st,h,dr)
T19="Reconnaître l'allure d'une courbe à partir d'un tableau : cas %d"
v=lambda d:'(x-({{eval:h+%s}}))'%d
ST={'s':'1|-1','t':'1|-1','h':'-2..2'}; dT={'s':1,'t':1,'h':1}
cub=lambda w:'('+w+'^3-12*'+w+')/8'
xx='{{eval:h-5}} ; {{eval:h+5}}'; yy='-6 ; 6'
M(D,'O19a-allure-avec-le-tableau-de-f',T19%1,"Tableau de variations de f.",CX,'TSPE-418',2,75,[
 o19("Voici le tableau de variations d'une fonction $f$ dérivable sur $\\mathbb{R}$.",tab('-inf, {{p}}, {{q}}, +inf',(),['-inf: '+i_('-s')+', '+bt('s'),'{{p}}: {{eval:2*s}}, '+tb('s'),'{{q}}: {{eval:-2*s}}, '+bt('s'),'+inf: '+i_('s')+', '+tb('s')]),
  [pc('{{s}}*'+cub(u),"Sommets d'abscisses {{p}} et {{q}} ; la courbe {{if:s>0|monte, descend, puis monte|descend, monte, puis descend}}.",xx,yy),pc('{{eval:-s}}*'+cub(u),"Sommets d'abscisses {{p}} et {{q}} ; la courbe {{if:s>0|descend, monte, puis descend|monte, descend, puis monte}}.",xx,yy),pc('{{s}}*'+cub(v('2*t')),"Sommets d'abscisses {{eval:p+2*t}} et {{eval:q+2*t}} ; la courbe {{if:s>0|monte, descend, puis monte|descend, monte, puis descend}}.",xx,yy),pc('{{s}}*'+cub(u)+'+({{eval:2*t}})',"Sommets d'abscisses {{p}} et {{q}}, d'ordonnées {{eval:2*s+2*t}} et {{eval:-2*s+2*t}}.",xx,yy)],
  [('Sens de variation',"Regarde le sens des flèches du tableau, de gauche à droite."),('Abscisses des sommets',"Les sommets doivent avoir pour abscisses ${{p}}$ et ${{q}}$."),('Ordonnées des sommets',"Les sommets doivent avoir pour ordonnées ${{eval:2*s}}$ et ${{eval:-2*s}}$.")],{**ST,'p':'eval:h-2','q':'eval:h+2'},dT,["La courbe a deux sommets, de coordonnées $({{p}}\\,;{{eval:2*s}})$ et $({{q}}\\,;{{eval:-2*s}})$, et elle {{if:s>0|monte, descend, puis monte|descend, monte, puis descend}}."],"Place les sommets : leur abscisse est sur la ligne de $x$, leur ordonnée sur la ligne de $f(x)$."),
 o19("Voici le tableau de variations d'une fonction $f$ dérivable sur $\\mathbb{R}$.",tab('-inf, {{h}}, +inf',(),['-inf: {{k}}, '+bt('s'),'{{h}}: {{eval:k+4*s}}, '+tb('s'),'+inf: {{k}}, '+bt('s')]),
  [pc('{{k}}+{{eval:4*s}}*exp(-'+W+'/2)',"Courbe en cloche{{if:s>0|| renversée}} de sommet d'abscisse {{h}}, qui se rapproche d'une droite horizontale sur les bords.",xx,yy),pc('{{eval:k+4*s}}+({{eval:-s}})*'+W+'/2',"Parabole de sommet d'abscisse {{h}}.",xx,yy),pc('{{k}}+{{eval:4*s}}*exp(-'+v('2*t')+'^2/2)',"Courbe en cloche{{if:s>0|| renversée}} de sommet d'abscisse {{eval:h+2*t}}.",xx,yy),pc('{{k}}+{{eval:-4*s}}*exp(-'+W+'/2)',"Courbe en cloche{{if:s>0| renversée|}} de sommet d'abscisse {{h}}.",xx,yy)],
  [('Limites',"En l'infini, $f(x)$ tend vers ${{k}}$ : la courbe doit se rapprocher d'une droite horizontale."),('Abscisse du sommet',"Le sommet doit avoir pour abscisse ${{h}}$."),('Sens de variation',"Regarde le sens des flèches du tableau, de gauche à droite.")],{**ST,'k':'-1|1'},{**dT,'k':1},["Le sommet a pour coordonnées $({{h}}\\,;{{eval:k+4*s}})$ : c'est un {{if:s>0|maximum|minimum}}.","En l'infini, la courbe se rapproche de la droite d'équation $y={{k}}$."],"Regarde le sommet, puis ce que devient la courbe sur les bords.")],OPT)
x3='{{eval:h-4}} ; {{eval:h+4}}'; y7='-7 ; 7'; S3=' sur [{{eval:h-3}} ; {{eval:h+3}}]'
seg='$\\left[{{eval:h-3}}\\,;{{eval:h+3}}\\right]$'
cc_=lambda c:"{{if:%s>0|tournée vers le bas puis vers le haut|tournée vers le haut puis vers le bas}}"%c
T1="Voici le tableau de variations de la **dérivée $f'$** d'une fonction $f$ définie sur "+seg+"."
H19="Le signe de $f'(x)$ donne les variations de $f$ ; les variations de $f'$ donnent sa convexité."
M(D,'O19b-allure-avec-le-tableau-de-f-prime',T19%2,"Tableau de variations de f′.",CX,'TSPE-418',3,90,[
 o19(T1,tab('{{eval:h-3}}, {{h}}, {{eval:h+3}}',(),['{{eval:h-3}}: {{eval:4*s}}, '+tb('s'),'{{h}}: {{s}}, '+bt('s'),'{{eval:h+3}}: {{eval:4*s}}, '+tb('s')],"f'(x)"),
  [pc('{{s}}*('+u+'^3/9+'+u+')',"Courbe qui {{if:s>0|monte|descend}}, "+cc_('s')+".",x3,y7,S3),pc('{{eval:-s}}*('+u+'^3/9+'+u+')',"Courbe qui {{if:s>0|descend|monte}}, "+cc_('-s')+".",x3,y7,S3),pc('{{s}}*(3*'+u+'-'+u+'^3/10)',"Courbe qui {{if:s>0|monte|descend}}, "+cc_('-s')+".",x3,y7,S3),pc('{{s}}*('+u+'^3/3-2*'+u+')',"Courbe à deux sommets, "+cc_('s')+".",x3,y7,S3)],
  [('Signe de f′',"$f'(x)$ est toujours {{if:s>0|positif : $f$ est croissante|négatif : $f$ est décroissante}}."),('Convexité inversée',"$f'$ est {{if:s>0|décroissante puis croissante|croissante puis décroissante}} : $f$ est {{if:s>0|concave puis convexe|convexe puis concave}}."),('Sommets en trop',"$f'(x)$ ne s'annule jamais : la courbe de $f$ n'a pas de sommet.")],SHV,dS,
  ["$f'(x)$ est toujours {{if:s>0|positif : $f$ est croissante|négatif : $f$ est décroissante}}.","$f'$ est {{if:s>0|décroissante puis croissante : $f$ est concave puis convexe|croissante puis décroissante : $f$ est convexe puis concave}}."],H19),
 o19(T1,tab('{{eval:h-3}}, {{h}}, {{eval:h+3}}',(),['{{eval:h-3}}: {{eval:-3*s}}, '+bt('s'),'{{h}}: 0, center','{{eval:h+3}}: {{eval:3*s}}, '+tb('s')],"f'(x)"),
  [pc('{{s}}*('+W+'/2-2)',"Courbe tournée vers le {{if:s>0|haut|bas}}, de sommet d'abscisse {{h}}.",x3,y7,S3),pc('{{eval:-s}}*('+W+'/2-2)',"Courbe tournée vers le {{if:s>0|bas|haut}}, de sommet d'abscisse {{h}}.",x3,y7,S3),pc('{{s}}*('+v('t')+'^2/2-2)',"Courbe tournée vers le {{if:s>0|haut|bas}}, de sommet d'abscisse {{eval:h+t}}.",x3,y7,S3),pc('{{s}}*('+u+'^3/9+'+u+')',"Courbe qui {{if:s>0|monte|descend}} sans sommet.",x3,y7,S3)],
  [('Signe de f′',"$f'(x)$ est {{if:s>0|négatif puis positif : $f$ est décroissante puis croissante|positif puis négatif : $f$ est croissante puis décroissante}}."),('Abscisse du sommet',"$f'(x)$ s'annule en ${{h}}$ : c'est l'abscisse du sommet."),('Variations de f′ prises pour celles de f',"C'est $f'$ qui est {{if:s>0|croissante|décroissante}}, pas $f$.")],ST,dT,
  ["$f'(x)$ est {{if:s>0|négatif avant ${{h}}$, positif après : $f$ est décroissante puis croissante|positif avant ${{h}}$, négatif après : $f$ est croissante puis décroissante}}.","$f'$ est {{if:s>0|croissante : $f$ est convexe|décroissante : $f$ est concave}}."],H19)],OPT)
T2="Voici le tableau de signes de la **dérivée seconde** $f''(x)$ d'une fonction $f$ deux fois dérivable sur $\\mathbb{R}$."
H20="$f$ est convexe quand $f''(x)$ est positif, concave quand $f''(x)$ est négatif."
M(D,'O19c-allure-avec-le-tableau-de-f-seconde',T19%3,"Tableau de signes de f″.",CX,'TSPE-418',3,75,[
 o19(T2,tab('-inf, {{h}}, +inf',[("f''(x)",['-inf,{{h}}: '+s_('-s'),'{{h}}: z','{{h}},+inf: '+s_('s')])]),
  [pc('{{s}}*'+cub(u),"Courbe "+cc_('s')+", changement en {{h}}.",xx,yy),pc('{{eval:-s}}*'+cub(u),"Courbe "+cc_('-s')+", changement en {{h}}.",xx,yy),pc('{{s}}*'+cub(v('2*t')),"Courbe "+cc_('s')+", changement en {{eval:h+2*t}}.",xx,yy),pc('{{s}}*('+W+'/2-3)',"Courbe tournée vers le {{if:s>0|haut|bas}}, de sommet d'abscisse {{h}}.",xx,yy)],
  [('Convexité inversée',H20),('Abscisse du point d\'inflexion',"$f''(x)$ change de signe en ${{h}}$ : c'est l'abscisse du point d'inflexion."),("Signe de f″ pris pour celui de f′","C'est le signe de $f''(x)$, pas celui de $f'(x)$ : il donne la convexité, pas les variations.")],ST,dT,
  ["$f''(x)$ est {{if:s>0|négatif avant ${{h}}$, positif après : $f$ est concave puis convexe|positif avant ${{h}}$, négatif après : $f$ est convexe puis concave}}.","La courbe a un point d'inflexion d'abscisse ${{h}}$."],H20),
 o19(T2,tab('-inf, {{p}}, {{q}}, +inf',[("f''(x)",['-inf,{{p}}: '+s_('s'),'{{p}}: z','{{p}},{{q}}: '+s_('-s'),'{{q}}: z','{{q}},+inf: '+s_('s')])]),
  [pc('{{s}}*('+u+'^4/24-'+W+'+3)',"Courbe à trois sommets, tournée vers le {{if:s>0|bas|haut}} au milieu.",xx,yy),pc('{{eval:-s}}*('+u+'^4/24-'+W+'+3)',"Courbe à trois sommets, tournée vers le {{if:s>0|haut|bas}} au milieu.",xx,yy),pc('{{s}}*'+cub(u),"Courbe à deux sommets, "+cc_('s')+".",xx,yy),pc('{{s}}*('+W+'/2-3)',"Courbe à un sommet, tournée vers le {{if:s>0|haut|bas}}.",xx,yy)],
  [('Convexité inversée',H20),("Un seul point d'inflexion","$f''(x)$ change deux fois de signe : la courbe doit avoir deux points d'inflexion."),("Aucun point d'inflexion","$f''(x)$ change deux fois de signe : la courbe doit avoir deux points d'inflexion.")],{**SHV,'p':'eval:h-2','q':'eval:h+2'},dS,
  ["$f$ est {{if:s>0|convexe, puis concave entre ${{p}}$ et ${{q}}$, puis convexe|concave, puis convexe entre ${{p}}$ et ${{q}}$, puis concave}}.","La courbe a deux points d'inflexion, d'abscisses ${{p}}$ et ${{q}}$."],H20)],OPT)
