"""Écrit les 10 modèles neufs du groupe « Résoudre un problème avec des translations ou des vecteurs » (objectifs 16 à 20).

Usage : python3 docs/wip/questions/objectifs-3e-vecteurs/g4.py scripts/questions/3e-objectifs-vecteurs-problemes
"""
import sys

from commun import *  # noqa: F403

DOSSIER = sys.argv[1]
modele = groupe(DOSSIER, TRANS)
T, VE, S = '3-024', '3-025', '3-026'


def pl(x):
    return f'{{{{if:{x}>1|x|}}}}'


# --- Objectif 16 : image d'un motif dans une frise ----------------------------------------------------------
# Six motifs (triangles rectangles), un tous les 3 carreaux, à l'endroit puis retournés ; sg = 1 vers la droite, −1 vers la gauche


def frise(n, variables, options, erreurs, hint):
    """Flèche de n motifs ; départ s."""
    l = []
    for i in range(6):
        x, (b, h) = 3 * i + 1, ((1, 3) if i % 2 == 0 else (3, 1))
        l += [f'P{i} = point({x}, {b}, visible=faux)', f'Q{i} = point({x + 2}, {b}, visible=faux)', f'R{i} = point({x}, {h}, visible=faux)',
              f'polygone(P{i}, Q{i}, R{i}, remplissage="bleu")', f'texte({x + 1}, 0.2, "{i + 1}", ancre="centre")']
    g, d = f'{9.5 - 1.5 * n:g}', f'{1.5 * n:g}'
    l += [f'A = point({E(f"9.5-sg*{d}")}, 5, etiquette="haut")', f'B = point({E(f"9.5+sg*{d}")}, 5, etiquette="haut")', 'vecteur(A, B, couleur="rouge")']
    f = figure('0 ; 19 ; -0.5 ; 6.5', '\n'.join(l), 'Frise de six triangles rectangles numérotés de 1 à 6, à l\'endroit puis retournés, et une flèche de A à B.').replace('grille: 1\n', '')
    return qcm(f'{f}\n\nDans cette frise, l\'image du triangle {{{{s}}}} par la translation qui transforme $A$ en $B$ est :', [f'le triangle {E(o)}' for o in options], 0,
               {i + 1: e for i, e in enumerate(erreurs)}, variables,
               ['Une translation fait glisser sans retourner : l\'image est un triangle à l\'endroit si le triangle de départ l\'est, retourné sinon.',
                f'La flèche fait glisser de {n} triangles vers la {{{{if:sg>0|droite|gauche}}}} : on arrive sur le triangle {E(options[0])}.'], hint, melanger=True)


SG = var('sg', '1|-1')
HF = 'Compare la longueur de la flèche avec l\'écart entre deux triangles voisins, et regarde son sens.'
RET = ('Triangle retourné', 'Ce triangle est retourné : une translation fait glisser sans retourner.')
modele('O16a-frise', 'Trouver l\'image d\'un motif dans une frise', 'Certains motifs sont retournés.', T,
       [frise(2, [var('s', '3..4'), SG], ['s+2*sg', 's+sg', 's-2*sg', 's-sg'], [RET, ('Sens contraire', 'Regarde le sens de la flèche : elle va de $A$ vers $B$.'), RET], HF),
        frise(4, [SG, var('k', '0..1'), var('s', 'eval:(7-5*sg)/2+sg*k')], ['s+4*sg', 's+3*sg', 's+2*sg', 's+sg'],
              [RET, ('Flèche trop courte', 'Le glissement est plus long : mesure la flèche.'), RET], HF)],
       [{'s': 3, 'sg': 1}, {'sg': -1, 'k': 1}], noeud=FRISE, delay=45)

# --- Objectif 17 : trouver la translation -------------------------------------------------------------------
CARRES = {'ABED': 0, 'BCFE': 1, 'DEHG': 3, 'EFIH': 4}


def centre(q):
    i, j = NOEUDS[q[0]]
    return f'{{{{eval:3+4*{i + 0.5}+n*{j + 0.5}}}}}, {{{{eval:3+m*{i + 0.5}+3*{j + 0.5}}}}}'


def du_au(un, deux, justes, faux):
    cible = ecart(un[0] + deux[0])
    plus = [f'polygone({", ".join(un)}, remplissage="bleu")', f'polygone({", ".join(deux)}, remplissage="orange")', f'texte({centre(un)}, "1", ancre="centre")', f'texte({centre(deux)}, "2", ancre="centre")']
    return dans_reseau('Coche **tous** les vecteurs de la translation qui transforme le motif 1 en motif 2.', cible, justes, faux,
                       [f'Le sommet ${un[0]}$ du motif 1 a pour image le sommet ${deux[0]}$ du motif 2.', 'Les vecteurs qui conviennent sont ' + ' et '.join(f'${v(j)}$' for j in justes) + '.'],
                       'Choisis un sommet du motif 1 et cherche le sommet qui lui correspond dans le motif 2.', plus)


CONT = ('Sens contraire', 'Ce vecteur transforme le motif 2 en motif 1 : regarde l\'ordre des lettres.')
LONG = ('Glissement trop long', 'La direction et le sens sont bons, mais ce glissement est deux fois trop long.')
DIRE = ('Autre direction', 'Ce glissement ne mène pas au motif 2 : suis un sommet du motif 1.')
modele('O17a-vecteur-dans-un-pavage', 'Trouver la translation qui transforme un motif en un autre : cas 1', 'Dans un pavage : tous les vecteurs qui conviennent.', T,
       [du_au('ABED', 'EFIH', ['DH', 'BF'], [('EA', *CONT), ('AI', *LONG), ('BD', *DIRE)]), du_au('ABED', 'BCFE', ['DE', 'HI'], [('BA', *CONT), ('AC', *LONG), ('AD', *DIRE)]),
        du_au('DEHG', 'BCFE', ['GE', 'HF'], [('BD', *CONT), ('GC', *LONG), ('DE', *DIRE)])], JRES, noeud=FRISE, delay=60)

L_ = [(0, 0), (3, 0), (3, 1), (1, 1), (1, 2), (0, 2)]


def motif(nom, x, y, couleur):
    return '\n'.join([f'{nom}{i} = point({E(f"{x}+{p}")}, {E(f"{y}+{q}")}, visible=faux)' for i, (p, q) in enumerate(L_)]
                     + [f'polygone({", ".join(f"{nom}{i}" for i in range(6))}, remplissage="{couleur}")'])


def carreaux(x1, y1, sx, sy, h, w):
    def n(e, t):
        return f'{e}{t}'
    f = figure('0 ; 14 ; 0 ; 10', motif('P', x1, y1, 'bleu') + '\n' + motif('Q', f'{x1}+({sx})*a', f'{y1}+({sy})*b', 'orange')
               + f'\ntexte({E(f"{x1}+0.5")}, {E(f"{y1}+0.5")}, "1", ancre="centre")\ntexte({E(f"{x1}+({sx})*a+0.5")}, {E(f"{y1}+({sy})*b+0.5")}, "2", ancre="centre")',
               'Quadrillage ; deux motifs en L, numérotés 1 et 2.')
    return variation(f'{f}\n\nPour passer du motif 1 au motif 2, on glisse de $?$ carreaux vers {h}, puis de $?$ carreaux vers {w}.', [var('a', '5..9'), var('b', '4..6')],
                     [case('{{a}}', [err('{{eval:a-3}}', 'Espace entre les motifs', 'Tu as compté l\'espace entre les motifs : suis plutôt un sommet du motif 1.'),
                                     err('{{eval:a+3}}', 'Motifs compris', 'Tu as compté aussi la largeur d\'un motif : suis plutôt un sommet du motif 1.')]),
                      case('{{b}}', [err('{{eval:b-2}}', 'Espace entre les motifs', 'Tu as compté l\'espace entre les motifs : suis plutôt un sommet du motif 1.'),
                                     err('{{eval:b+2}}', 'Motifs compris', 'Tu as compté aussi la hauteur d\'un motif : suis plutôt un sommet du motif 1.')])],
                     ['On suit un sommet du motif 1 jusqu\'au sommet qui lui correspond dans le motif 2.', f'On compte {{{{a}}}} carreaux vers {h} et {{{{b}}}} vers {w}.'],
                     'Choisis un sommet du motif 1, cherche le même sommet dans le motif 2, puis compte les carreaux de l\'un à l\'autre.')


modele('O17b-compter-les-carreaux', 'Trouver la translation qui transforme un motif en un autre : cas 2', 'Sur un quadrillage, compter les carreaux.', T,
       [carreaux('1', '1', 1, 1, 'la droite', 'le haut'), carreaux('10', '7', -1, -1, 'la gauche', 'le bas'), carreaux('1', '7', 1, -1, 'la droite', 'le bas')], [{'a': 7, 'b': 5}] * 3, delay=60)

# --- Objectif 18 : un seul déplacement ----------------------------------------------------------------------
# a et d sont positifs et grands : assez de tirages donnent un total positif
TROIS = [var('a', '5..9'), var('b', '2..6;±'), var('c', '2..6;±'), var('d', '5..9'), var('g', '2..6;±'), var('h', '2..6;±')]


def etape_(x, y, u, mots):
    d, g, h, b = mots
    return f'- {{{{eval:abs({x})}}}} {u} vers {{{{if:{x}>0|{d}|{g}}}}}, puis {{{{eval:abs({y})}}}} {u} vers {{{{if:{y}>0|{h}|{b}}}}}'


def remplacer(debut, u, mots):
    def une(s, absolu, deux):
        return case(E(s), [err(E(absolu), 'Sens oubliés', 'Tu as tout ajouté : des déplacements en sens contraires se compensent.'), err(E(deux), 'Une étape oubliée', 'Tu as oublié la troisième étape.')])
    x, y = 'a+c+g', 'b+d+h'
    ax, ay = 'abs(a)+abs(c)+abs(g)', 'abs(b)+abs(d)+abs(h)'
    return variation(debut + '\n\n' + '\n'.join([etape_('a', 'b', u, mots), etape_('c', 'd', u, mots), etape_('g', 'h', u, mots)])
                     + f'\n\nUn seul déplacement mène au même endroit : $?$ {u} vers {mots[0]}, puis $?$ {u} vers {mots[2]}.', TROIS, [une(x, ax, 'a+c'), une(y, ay, 'b+d')],
                     [f'On compte en plus ce qui va vers {mots[0]}, en moins ce qui va vers {mots[1]} : ${{{{a}}}}{{{{c;+}}}}{{{{g;+}}}}={E(x)}$',
                      f'On fait de même avec {mots[2]} et {mots[3]} : ${{{{b}}}}{{{{d;+}}}}{{{{h;+}}}}={E(y)}$'],
                     f'Occupe-toi d\'abord de ce qui va vers {mots[0]} ou vers {mots[1]}, puis du reste.', [f'{x} >= 2', f'{y} >= 2', f'{x} != {ax}', f'{y} != {ay}', 'a+c >= 1', 'b+d >= 1'])


CARD, GRIL = ('l\'est', 'l\'ouest', 'le nord', 'le sud'), ('la droite', 'la gauche', 'le haut', 'le bas')
J18 = {'a': 7, 'b': 3, 'c': -2, 'd': 6, 'g': 4, 'h': -5}
modele('O18a-un-seul-deplacement', 'Remplacer plusieurs déplacements par un seul', 'Trois déplacements, certains en sens contraires.', S,
       [remplacer('Un drone fait trois étapes :', 'km', CARD), remplacer('Sur un quadrillage, un robot fait trois étapes :', 'carreaux', GRIL)], [J18] * 2, noeud=SOMME, delay=90)


def retour(debut, u, mots, sujet):
    """Les deux déplacements vers l'est et le nord l'emportent : total (X ; Y), X et Y positifs."""
    x, y = 'a+c', 'b+d'

    def o(p, q, sx, sy):
        return f'{E(p)} {u} vers {mots[sx]}, puis {E(q)} {u} vers {mots[sy]}'
    return qcm(debut + '\n\n' + '\n'.join([etape_('a', 'b', u, mots), etape_('c', 'd', u, mots)]) + f'\n\nQuel déplacement {sujet} ramène à son point de départ ?',
               [o(x, y, 1, 3), o(x, y, 0, 2), o(x, y, 1, 2), o('abs(a)+abs(c)', 'abs(b)+abs(d)', 1, 3)], 0,
               {1: ('Déplacement total', 'C\'est le déplacement du départ à l\'arrivée : pour revenir, il faut faire l\'opposé.'), 2: ('Un seul sens changé', 'Pour revenir, il faut changer les deux sens.'),
                3: ('Sens oubliés', 'Tu as tout ajouté : des déplacements en sens contraires se compensent.')}, TROIS[:4],
               [f'Les deux étapes reviennent à un seul déplacement : {o(x, y, 0, 2)}.', f'Pour revenir, on fait le déplacement opposé : {o(x, y, 1, 3)}.'],
               'Remplace d\'abord les deux étapes par un seul déplacement. Quel est le déplacement opposé ?', [f'{x} >= 2', f'{y} >= 2', f'abs(a)+abs(c)+abs(b)+abs(d) > {x}+{y}'], melanger=True)


modele('O18b-revenir-au-depart', 'Trouver le déplacement qui ramène au départ', 'L\'opposé du déplacement total.', S,
       [retour('Un bateau fait deux étapes :', 'km', CARD, 'le'), retour('Sur un quadrillage, un robot fait deux étapes :', 'carreaux', GRIL, 'le')], [{'a': 8, 'b': -2, 'c': -3, 'd': 7}] * 2, noeud=SOMME, delay=60)

# --- Objectif 19 : distance entre le départ et l'arrivée ----------------------------------------------------
# (p² − q² ; 2pq ; p² + q²) : côtés entiers
PYT = [var('p', '2..4'), var('q', '1..3'), var('a', 'eval:p^2-q^2'), var('b', 'eval:2*p*q'), var('c', 'eval:p^2+q^2')]


def perpendiculaire(texte, u, fin):
    return variation(f'{texte}\n\n{fin} $?~\\unit{{{u}}}$', PYT,
                     [case('{{c}}', [err(E('a+b'), 'Longueurs ajoutées', 'C\'est la longueur du trajet : en ligne droite, c\'est plus court.'),
                                     err(E('a^2+b^2'), 'Racine carrée oubliée', 'Tu as trouvé le carré de la distance : il reste à prendre sa racine carrée.'),
                                     err(E('abs(a-b)'), 'Longueurs soustraites', 'Les deux directions sont perpendiculaires : elles ne se compensent pas.')])],
                     ['Les deux déplacements sont perpendiculaires : le départ, l\'étape et l\'arrivée forment un triangle rectangle.',
                      'On utilise le théorème de Pythagore : ${{a}}^2+{{b}}^2={{eval:a^2+b^2}}$', 'Or ${{c}}^2={{eval:a^2+b^2}}$, donc la distance est ${{c}}~\\unit{%s}$' % u],
                     'Fais un dessin : les deux déplacements forment un angle droit. Quel théorème donne la troisième longueur ?', ['p > q', 'a != b'])


FIN = 'En ligne droite, la distance entre le départ et l\'arrivée est'
modele('O19a-distance-perpendiculaires', 'Calculer la distance entre le départ et l\'arrivée : cas 1', 'Deux directions perpendiculaires.', S,
       [perpendiculaire('Une randonneuse marche {{a}} km vers l\'est, puis {{b}} km vers le nord.', 'km', FIN),
        perpendiculaire('Un drone part du sol. Il monte de {{a}} m à la verticale, puis avance de {{b}} m à l\'horizontale.', 'm', FIN)], [{'p': 3, 'q': 2}, {'p': 4, 'q': 1}], noeud=SOMME, delay=90)


def alignes(texte, u, contraire, conditions=()):
    bon, faux = ('abs(a-b)', 'a+b') if contraire else ('a+b', 'abs(a-b)')
    return variation(f'{texte}\n\n{FIN} $?~\\unit{{{u}}}$', [var('a', '3..15'), var('b', '3..15')],
                     [case(E(bon), [err(E(faux), 'Longueurs ajoutées' if contraire else 'Longueurs soustraites',
                                        'C\'est la longueur du trajet : le second déplacement revient en arrière.' if contraire else 'Les deux déplacements vont dans le même sens : ils ne se compensent pas.'),
                                    err('{{a}}', 'Premier déplacement seul', 'Tu as oublié le second déplacement.'), err('{{b}}', 'Second déplacement seul', 'Tu as oublié le premier déplacement.')])],
                     ['Les deux déplacements ont la même direction et ' + ('des sens contraires : on soustrait les longueurs.' if contraire else 'le même sens : on ajoute les longueurs.'),
                      f'{{{{eval:max(a,b)}}}} − {{{{eval:min(a,b)}}}} = {E(bon)}, donc la distance est ${E(bon)}~\\unit{{{u}}}$' if contraire else f'{{{{a}}}} + {{{{b}}}} = {E(bon)}, donc la distance est ${E(bon)}~\\unit{{{u}}}$'],
                     'Fais un dessin sur une ligne droite, avec les deux flèches bout à bout.', ['abs(a-b) >= 2'] + distinctes('abs(a-b)', 'a', 'b') + list(conditions))


modele('O19b-distance-alignes', 'Calculer la distance entre le départ et l\'arrivée : cas 2', 'Même direction, même sens ou sens contraires.', S,
       [alignes('Un cycliste roule {{a}} km vers l\'est, puis {{b}} km vers l\'ouest.', 'km', True), alignes('Un bateau avance de {{a}} km vers le nord, fait une pause, puis avance de {{b}} km vers le nord.', 'km', False),
        alignes('Dans une tour, un ascenseur monte de {{a}} m, puis descend de {{b}} m.', 'm', True)], [{'a': 12, 'b': 5}] * 3, noeud=SOMME, delay=45)

# --- Objectif 20 : prouver ----------------------------------------------------------------------------------
L, V, J = alphabet('ABCDEF', 'MNPQRS', 'GHIJKL')
AUC = 'on ne peut prouver aucune de ces trois phrases'


def prouver(donnees, options, juste, erreurs, etapes, hint):
    return qcm('On sait que :\n\n' + '\n'.join(f'- {d}' for d in donnees) + '\n\nQue peut-on prouver ?', options, juste, erreurs, [J], etapes, hint, melanger=True)


def para(q):
    return f'${L(q)}$ est un parallélogramme'


def mil(i, s):
    return f'${L(i)}$ est le milieu du segment $[{L(s)}]$'


NA = f'${L("A")}$, ${L("B")}$ et ${L("C")}$ ne sont pas alignés'
ORD = ('Mauvais ordre des sommets', 'Regarde l\'ordre des lettres : ce quadrilatère serait croisé.')
DIA = ('Mauvais ordre des sommets', 'Dans ce quadrilatère, les deux vecteurs égaux ne sont pas sur des côtés opposés.')
SAIT = ('On peut prouver', 'Deux vecteurs égaux à un même troisième sont égaux entre eux : que peux-tu en déduire ?')
LGS = ('Longueurs seulement', 'Ce sont des longueurs, pas des vecteurs : elles ne disent rien de la direction.')
HP = 'Les deux égalités ont un vecteur en commun. Quelle égalité obtiens-tu en les enchaînant ?'


def enchaine(x, z):
    return f'${V(x)}={V("EF")}$ et ${V("EF")}={V(z)}$, donc ${V(x)}={V(z)}$'


modele('O20a-prouver-parallelogramme', 'Prouver avec des vecteurs : un parallélogramme', 'Deux égalités à enchaîner ; aussi des longueurs, qui ne prouvent rien.', VE,
       [prouver([NA, f'${V("AB")}={V("EF")}$', f'${V("EF")}={V("DC")}$'], [para('ABCD'), para('ABDC'), para('ACBD'), AUC], 0, {1: ORD, 2: DIA, 3: SAIT}, [enchaine('AB', 'DC'), 'Donc ' + para('ABCD') + '.'], HP),
        prouver([NA, f'${V("AB")}={V("EF")}$', f'${V("EF")}={V("CD")}$'], [para('ABDC'), para('ABCD'), para('ACBD'), AUC], 0, {1: ORD, 2: DIA, 3: SAIT}, [enchaine('AB', 'CD'), 'Donc ' + para('ABDC') + '.'], HP),
        prouver([NA, f'les longueurs ${L("AB")}$ et ${L("EF")}$ sont égales', f'les longueurs ${L("EF")}$ et ${L("DC")}$ sont égales'], [AUC, para('ABCD'), para('ABDC'), para('ACBD')], 0, {1: LGS, 2: LGS, 3: LGS},
                [f'On peut seulement dire que les longueurs ${L("AB")}$ et ${L("DC")}$ sont égales.', 'Les deux segments peuvent avoir des directions différentes : on ne peut rien prouver de plus.'],
                'Est-ce une égalité de vecteurs ou de longueurs ?')],
       [{'j': 0}, {'j': 1}, {'j': 2}], noeud=EGAL, delay=60)
MAU = ('Mauvais point', 'Regarde les lettres : le milieu est l\'extrémité du premier vecteur et l\'origine du second.')
HM = 'Fais un dessin : trace les deux vecteurs égaux, bout à bout.'
modele('O20b-prouver-milieu', 'Prouver avec des vecteurs : un milieu', 'Une ou deux égalités ; aussi des longueurs, qui ne prouvent rien.', VE,
       [prouver([f'${V("AB")}={V("BC")}$'], [mil('B', 'AC'), mil('A', 'BC'), mil('C', 'AB'), AUC], 0, {1: MAU, 2: MAU, 3: ('On peut prouver', 'On fait deux fois le même déplacement : que peux-tu en déduire ?')},
                [f'On fait deux fois le même déplacement, de ${L("A")}$ à ${L("B")}$, puis de ${L("B")}$ à ${L("C")}$.', 'Donc ' + mil('B', 'AC') + '.'], HM),
        prouver([f'${V("CA")}={V("EF")}$', f'${V("EF")}={V("AB")}$'], [mil('A', 'BC'), mil('B', 'AC'), mil('C', 'AB'), AUC], 0, {1: MAU, 2: MAU, 3: SAIT}, [enchaine('CA', 'AB'), 'Donc ' + mil('A', 'BC') + '.'], HP),
        prouver([f'les longueurs ${L("AB")}$ et ${L("BC")}$ sont égales'], [AUC, mil('B', 'AC'), mil('A', 'BC'), mil('C', 'AB')], 0, {1: LGS, 2: LGS, 3: LGS},
                [f'Le point ${L("B")}$ est à la même distance de ${L("A")}$ et de ${L("C")}$, mais il peut être en dehors du segment $[{L("AC")}]$.', 'On ne peut donc rien prouver de plus.'],
                'Est-ce une égalité de vecteurs ou de longueurs ? Essaie de dessiner plusieurs figures.')],
       [{'j': 0}, {'j': 1}, {'j': 2}], noeud=EGAL, delay=60)

R = 'Remets les étapes de la preuve dans l\'ordre.'
AB_, DC_, EF_ = v('AB'), v('DC'), v('EF')


def preuve(but, lignes, hint):
    return ranger(f'On veut prouver que {but}. {R}', lignes, [], ['On part de ce qu\'on sait, on en déduit une égalité de vecteurs, puis une translation, et enfin la conclusion.'], hint)


DEP = 'Commence par l\'étape qui dit ce qu\'on sait ; termine par ce qu\'on veut prouver.'
modele('O20c-ranger-une-preuve', 'Prouver avec des vecteurs : étapes à ranger', 'Un parallélogramme, puis un milieu.', VE,
       [preuve('le quadrilatère $ABCD$ est un parallélogramme', [f'On sait que ${AB_}={EF_}$ et que ${EF_}={DC_}$', f'On en déduit que ${AB_}={DC_}$', 'Donc la translation qui transforme $A$ en $B$ transforme $D$ en $C$',
                                                                 'Donc $ABCD$ est un parallélogramme'], DEP),
        preuve('le point $I$ est le milieu du segment $[AB]$', [f'On sait que ${v("AI")}={v("CD")}$ et que ${v("CD")}={v("IB")}$', f'On en déduit que ${v("AI")}={v("IB")}$',
                                                                'Donc la translation qui transforme $A$ en $I$ transforme $I$ en $B$', 'Donc $I$ est le milieu du segment $[AB]$'], DEP)],
       [{}, {}], noeud=EGAL, delay=90, en_plus=[spec('provisoire', 0, ['0', '1', '2', '3'], 'correct', {})])
positions(DOSSIER, 'O20c-ranger-une-preuve', 2)
