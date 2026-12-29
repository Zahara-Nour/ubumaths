import json, os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../scripts/questions/2de-objectifs-reels-publies/')
sy="Ce qui est à gauche est-il un élément ou un ensemble ? Cela décide entre les symboles."
inc="Un ensemble est inclus dans un autre si tous ses éléments sont aussi dans l'autre. Cherche un élément qui n'y serait pas."
ele="Cherche les éléments un par un. Attention aux bornes : inégalité large, borne comprise ; inégalité stricte, borne exclue."
U="La réunion prend tous les éléments de $A$ et tous ceux de $B$, chacun écrit une seule fois."
I="L'intersection garde seulement les éléments qui sont à la fois dans $A$ et dans $B$."
vi="Cherche les éléments un par un. S'il n'y en a aucun, c'est l'ensemble vide ; s'il y en a un seul, même $0$, ce n'est pas l'ensemble vide."
pe="Calcule d'abord $x$ et simplifie-le, puis regarde le résultat, pas les nombres de départ."
de="Simplifie la fraction : elle est décimale si son dénominateur n'a que des facteurs premiers égaux à $2$ ou $5$."
fr="Combien de chiffres après la virgule ? Écris la fraction de dénominateur $10$, $100$ ou $1\\,000$, puis simplifie-la."
iv="Représente les deux intervalles sur une même droite. L'intersection est la partie commune ; la réunion, tout ce qui est couvert."
et="Avec « et », les deux propositions doivent être vraies en même temps."
ou="Avec « ou », il suffit qu'une des deux propositions soit vraie."
ap="Compare le nombre aux deux bornes. S'il est égal à une borne, regarde le sens du crochet."
va="Calcule ce qu'il y a entre les barres. Si le résultat est négatif, prends son opposé."
di="Lis l'inégalité comme une distance : $a$ est le centre de l'intervalle et $r$ son rayon."
H={
'e41081cc':[sy]*4,'c22d387e':["$\\in$ relie un élément à un ensemble, $\\subset$ relie deux ensembles ; $\\cap$ et $\\cup$ donnent un nouvel ensemble.",sy],
'5062197a':[inc]*3,'99af2696':["Un nombre appartient à $D$ s'il divise l'entier donné : fais la division.",ele],
'9724dc3d':[U,"Écris d'abord la liste des éléments de $A$ et celle de $B$, puis réunis-les sans répétition.",U],
'0598a535':[I,"Écris d'abord la liste des éléments de $A$ et celle de $B$, puis garde les éléments communs.",I],
'e7db99fc':[vi]*2,'da94a049':[pe]*6,'d7392618':[de,de],'b6ece43a':[fr]*2,
'30585711':["La diagonale partage le carré en deux triangles rectangles : utilise le théorème de Pythagore.","La hauteur tombe au milieu du côté : utilise le théorème de Pythagore dans un des deux triangles rectangles.","Le périmètre d'un cercle est le produit de $\\pi$ par son diamètre.","Un nombre rationnel s'écrit comme quotient de deux entiers. Méfie-toi des racines carrées qui se simplifient."],
'd9a627e4':["On suppose le contraire de ce qu'on veut démontrer.","Les nombres sont positifs : la racine carrée garde l'ordre des carrés.","Où se trouve $n$ par rapport aux deux entiers qui l'encadrent ?","On commence par supposer le contraire, et on finit par la conclusion."],
'8c31675a':[iv,iv,"Le complémentaire d'un intervalle contient tous les réels qui n'y sont pas. Une borne comprise dans l'un est exclue de l'autre.",iv],
'98eee50d':[ap,ap,"Compare le nombre aux deux bornes à l'aide d'une valeur approchée."],
'219c9470':[et]*2,'1e9a534f':[ou]*2,
'6c3ee9e6':["Avec « et », $x$ vérifie les deux inégalités à la fois : cherche la partie commune sur une droite."]*2,
'55341e85':["Avec « ou », $x$ vérifie au moins une des deux inégalités : réunis les deux parties sur une droite."]*2,
'd540f96e':["La valeur absolue d'un nombre est sa distance à $0$ : elle n'est jamais négative."]*6,'6ece66a6':[va]*2,
'939153b6':["Cherche les nombres situés à la distance donnée du centre : il y en a un de chaque côté."],
'62b99aa7':["Quels nombres sont à cette distance de $0$ ? Il y en a un de chaque côté."],
'f4a12cab':["Lis l'inégalité comme une distance : de quel nombre $x$ est-il proche, et à quelle distance au plus ?"]*2+["$a$ est le milieu des deux bornes, et $r$ la distance de $a$ à une borne."],
'22b0a9d6':["Compte à partir du premier chiffre différent de $0$ ; les zéros écrits à la fin d'un nombre décimal comptent.","Le résultat garde autant de chiffres significatifs que la mesure de départ.","Le résultat garde autant de chiffres significatifs que la mesure la moins précise."]}
assert len(H)==24
for k,hs in H.items():
    d=json.load(open(R+k+'.json')); assert len(hs)==len(d['variations']),(k,len(d['variations']))
    for v,h in zip(d['variations'],hs):
        assert not v.get('hint') and not v.get('hintFromFirstStep') or v.get('hint')==h; v['hint']=h
    if k=='22b0a9d6':
        v=json.dumps(d['variations'][2],ensure_ascii=False)
        for a,b in [('87{,}5','88{,}5'),('405','408'),('3{,}5|','3{,}50|'),('4{,}5}}','4{,}50}}'),('|59.3|90}}','|59.3|90.7}}'),('m==3|70|{{if:m==4|59.3','m==3|70.8|{{if:m==4|59.3'),
          ('m==3|70|{{if:m==4|59{,}273|90}}','m==3|70{,}8|{{if:m==4|59{,}273|90{,}667}}'),('m==3|70|{{if:m==4|59{,}3|90}}','m==3|70{,}8|{{if:m==4|59{,}3|90{,}7}}')]:
            assert a in v or b in v,a; v=v.replace(a,b)
        d['variations'][2]=json.loads(v)
        if len(d['testSpecs'])==8:
            for m,a,t in [('3','70.8','88,5 km en 1,25 h : 70,8 km/h'),('5','90.7','408 km en 4,50 h : 90,7 km/h')]:
                d['testSpecs'].append({'description':t,'variationIndex':2,'variables':{'m':m},'answers':[a],'expected':{'status':'correct'}})
    json.dump(d,open(R+k+'.json','w'),ensure_ascii=False,indent='\t'); open(R+k+'.json','a').write('\n')
