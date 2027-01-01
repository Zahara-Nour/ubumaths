"""Écrit les 5 modèles neufs du groupe « Reconnaître et utiliser des vecteurs égaux » (objectifs 7, 9 et 10).

Usage : python3 docs/wip/questions/objectifs-3e-vecteurs/g2.py scripts/questions/3e-objectifs-vecteurs-egalite
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], EGAL)
P = '3-025'

# --- Objectif 7 : vecteurs opposés --------------------------------------------------------------------------
AB = [var('a', '1..3;±'), var('b', '1..3;±')]
CASES = [(9, 9), (15, 9), (3, 3), (9, 3), (15, 3)]
NOMS = ['v', 'w', 's', 't', 'z']
GENRES = {'opp': ('-a', '-b'), 'egal': ('a', 'b'), 'mir': ('a', '-b'), 'ech': ('-b', '-a')}
FAUX = {'egal': ('Vecteur égal', 'Ce vecteur est égal : il va dans le même sens. L\'opposé va dans le sens contraire.'),
        'mir': ('Autre direction', 'Cette flèche a la même longueur, mais pas la même direction.'),
        'ech': ('Carreaux échangés', 'Tu as échangé les carreaux horizontaux et les carreaux verticaux.')}


def fleches(ordre):
    corps = [centree('a', 'b', 3, 9, 'u')] + [centree(*GENRES[g], *CASES[i], NOMS[i]) for i, g in enumerate(ordre)]
    justes = [i for i, g in enumerate(ordre) if g == 'opp']
    noms = ' et '.join(f'${v(NOMS[i])}$' for i in justes)
    return cocher('Coche **tous** les vecteurs qui sont opposés à $\\vec{u}$.\n\n' + figure('0 ; 18 ; 0 ; 12', '\n'.join(corps), 'Quadrillage ; six flèches nommées u, v, w, s, t et z.'),
                  [f'${v(n)}$' for n in NOMS], justes, {i: FAUX[g] for i, g in enumerate(ordre) if g != 'opp'}, AB,
                  ['Le vecteur $\\vec{u}$ avance de {{eval:abs(a)}} carreau{{if:abs(a)>1|x|}} vers la {{if:a>0|droite|gauche}} et de {{eval:abs(b)}} vers le {{if:b>0|haut|bas}}.',
                   'Son opposé fait le déplacement contraire : {{eval:abs(a)}} vers la {{if:a>0|gauche|droite}} et {{eval:abs(b)}} vers le {{if:b>0|bas|haut}}.',
                   f'Les vecteurs opposés à $\\vec{{u}}$ sont {noms}.'],
                  'Deux vecteurs opposés ont la même direction et la même longueur, mais des sens contraires.', ['abs(a) != abs(b)'])


modele('O7a-opposes-fleches', 'Reconnaître des vecteurs opposés sur une figure : cas 1', 'Des flèches sur un quadrillage.', P,
       [fleches(o) for o in [('opp', 'egal', 'mir', 'opp', 'ech'), ('egal', 'opp', 'ech', 'mir', 'opp'), ('ech', 'mir', 'opp', 'opp', 'egal')]],
       [{'a': 3, 'b': 1}, {'a': -2, 'b': 1}, {'a': 1, 'b': -3}], delay=60)

EG = 'Ce vecteur est égal : il va dans le même sens. L\'opposé va dans le sens contraire.'
LONG = 'Le sens est bien contraire, mais ce vecteur est deux fois plus long.'
DIRE = 'Ce vecteur n\'a pas la même direction.'


def opposes(mot, justes, egal, double, autre):
    x, y = ecart(mot)
    assert ecart(egal) == (x, y) and ecart(double) == (-2 * x, -2 * y)
    return dans_reseau(f'Coche **tous** les vecteurs qui sont opposés au vecteur ${v(mot)}$.', (-x, -y), justes,
                       [(egal, 'Vecteur égal', EG), (double, 'Deux fois trop long', LONG), (autre, 'Autre direction', DIRE)],
                       [f'On cherche les vecteurs qui font le déplacement contraire de ${v(mot)}$ : même direction, même longueur, sens contraire.',
                        'Ce sont ' + ' et '.join(f'${v(j)}$' for j in justes) + '.'],
                       'Fais glisser la flèche, puis retourne-la. Regarde l\'ordre des lettres : la première est l\'origine.')


modele('O7b-opposes-reseau', 'Reconnaître des vecteurs opposés sur une figure : cas 2', 'Dans un réseau de parallélogrammes, vecteurs nommés par leurs points.', P,
       [opposes('AB', ['BA', 'FE'], 'EF', 'IG', 'DA'), opposes('AE', ['FB', 'IE'], 'DH', 'IA', 'DB'), opposes('HE', ['AD', 'CF'], 'FC', 'AG', 'GH')], JRES, delay=60)

# --- Objectif 9 : égalité et parallélogramme ----------------------------------------------------------------
L, V, J = alphabet('ABCD', 'EFGH', 'RSTU')
NA = 'Les points ${}$, ${}$ et ${}$ ne sont pas alignés. '.format(*(L(x) for x in 'ABC'))
CROISE = ('Mauvais ordre des sommets', 'Regarde l\'ordre des lettres : ce quadrilatère serait croisé.')
DIAG = ('Mauvais ordre des sommets', 'Dans ce quadrilatère, les deux vecteurs égaux ne sont pas sur des côtés opposés.')


def vers_quadri(g, d, juste, faux):
    return qcm(NA + f'On sait que ${V(g)}={V(d)}$' + '\n\nLequel de ces quadrilatères est un parallélogramme ?',
               [f'${L(q)}$' for q in [juste, *(f[0] for f in faux)]] + ['on ne peut pas savoir'], 0,
               {**{i + 1: f[1] for i, f in enumerate(faux)}, 3: ('On peut savoir', 'On peut savoir : deux vecteurs égaux donnent deux côtés parallèles et de même longueur.')}, [J],
               [f'La translation qui transforme ${L(g[0])}$ en ${L(g[1])}$ transforme aussi ${L(d[0])}$ en ${L(d[1])}$.',
                f'On fait le tour sans croiser les côtés : ${L(juste)}$ est un parallélogramme.'],
               'Fais un dessin à main levée : trace les deux flèches, puis relie leurs points sans croiser les côtés.', melanger=True)


modele('O9a-egalite-vers-parallelogramme', 'Passer d\'une égalité de vecteurs à un parallélogramme', 'Sans figure : l\'ordre des lettres.', P,
       [vers_quadri('AB', 'CD', 'ABDC', [('ABCD', CROISE), ('ACBD', DIAG)]), vers_quadri('AB', 'DC', 'ABCD', [('ABDC', CROISE), ('ACBD', DIAG)]),
        vers_quadri('AC', 'BD', 'ACDB', [('ACBD', CROISE), ('ABCD', DIAG)])], [{'j': 0}, {'j': 1}, {'j': 2}], delay=60)

SENS = ('Sens contraire', 'Ces deux vecteurs sont opposés : regarde l\'ordre des lettres.')
AUTRE = ('Autre direction', 'Ces deux vecteurs n\'ont pas la même direction.')


def vers_egalites(quadri, justes, faux):
    options = justes + [f[0] for f in faux]
    return cocher(f'Le quadrilatère ${L(quadri)}$ est un parallélogramme (ce n\'est pas un losange). Coche **toutes** les égalités vraies.',
                  [f'${V(x)}={V(y)}$' for x, y in options], [0, 1], {2 + i: f[1] for i, f in enumerate(faux)}, [J],
                  ['Dans un parallélogramme, les côtés opposés donnent des vecteurs égaux, si on les parcourt dans le même sens.',
                   'Les égalités vraies sont ' + ' et '.join(f'${V(x)}={V(y)}$' for x, y in justes) + '.'],
                  'Fais un dessin à main levée, en plaçant les sommets dans l\'ordre, puis dessine les flèches.')


modele('O9b-parallelogramme-vers-egalites', 'Passer d\'un parallélogramme à une égalité de vecteurs', 'Sans figure : toutes les égalités vraies.', P,
       [vers_egalites('ABCD', [('AB', 'DC'), ('AD', 'BC')], [(('AB', 'CD'), SENS), (('AC', 'BD'), ('Diagonales', 'Ce sont les diagonales : ces deux vecteurs n\'ont pas la même direction.')), (('AD', 'CB'), SENS)]),
        vers_egalites('ABCD', [('BA', 'CD'), ('CB', 'DA')], [(('BA', 'DC'), SENS), (('CB', 'AD'), SENS), (('AB', 'BC'), AUTRE)]),
        vers_egalites('ABDC', [('AB', 'CD'), ('CA', 'DB')], [(('AB', 'DC'), SENS), (('AC', 'DB'), SENS), (('AB', 'BD'), AUTRE)])],
       [{'j': 0}, {'j': 1}, {'j': 2}], delay=60)

# --- Objectif 10 : milieu -----------------------------------------------------------------------------------
M, W, K = alphabet('ABI', 'MNK', 'EFJ')
MIL = f'Coche **toutes** les phrases qui veulent dire que ${M("I")}$ est le milieu du segment $[{M("AB")}]$.'
IMPOS = ('Sens contraires', 'Si c\'est le milieu, ces deux vecteurs ont des sens contraires : ils sont opposés, pas égaux.')
LONGU = ('Longueurs seulement', 'Deux longueurs égales ne suffisent pas : le point peut être en dehors du segment.')
TOUJ = ('Toujours vraie', 'Cette égalité est vraie pour n\'importe quel point : c\'est la relation de Chasles.')
EXT = ('Extrémité prise pour le milieu', 'Cette égalité dit que c\'est une extrémité du segment qui est le milieu.')
ETM = [f'Pour aller de ${M("A")}$ à ${M("I")}$, puis de ${M("I")}$ à ${M("B")}$, on fait deux fois le même déplacement : ${W("AI")}={W("IB")}$',
       'Dans l\'autre sens, l\'égalité est vraie aussi. Une égalité de longueurs ne suffit pas : elle ne dit rien de la direction.']


def milieu(justes, faux):
    options = justes + [f[0] for f in faux]
    return cocher(MIL, options, [0, 1], {2 + i: f[1] for i, f in enumerate(faux)}, [K], ETM, 'Fais un dessin, avec le milieu, et trace les flèches. Regarde leur sens.')


def eg(x, y):
    return f'${W(x)}={W(y)}$'


modele('O10a-milieu', 'Traduire un milieu par une égalité de vecteurs de 3e', 'Sans produit par un nombre : toutes les phrases qui conviennent.', P,
       [milieu([eg('AI', 'IB'), eg('BI', 'IA')], [(eg('AI', 'BI'), IMPOS), (f'${M("AI")}={M("IB")}$ (longueurs)', LONGU), (f'${W("AI")}+{W("IB")}={W("AB")}$', TOUJ)]),
        milieu([eg('IB', 'AI'), f'${W("IA")}$ est l\'opposé de ${W("IB")}$'], [(eg('IA', 'IB'), IMPOS), (eg('AB', 'BI'), EXT), (f'${M("IA")}={M("IB")}$ (longueurs)', LONGU)])],
       [{'j': 0}, {'j': 1}], delay=60)
