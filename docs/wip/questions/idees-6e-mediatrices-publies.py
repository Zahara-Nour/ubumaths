"""Ajoute les variations validées à deux modèles publiés de la médiatrice (6-166), exportés de prod
dans scripts/questions/idees-6e-mediatrices-publies/ (chantier idees-6e-mediatrices) :

- ed444b1d « Construire la médiatrice d'un segment » : fiche F1, la médiatrice à la règle graduée et
  à l'équerre sur papier uni (outil n° 38) ;
- 9e90342c « Propriété caractéristique de la médiatrice » : fiches F2 (d, e, f) et F3 (g).

Phase 0 validée par David le 2026-11-29 (« je valide », journal
docs/archive/wip/idees-6e-mediatrices/idees-6e-mediatrices-progress.md).

Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur variation) ;
la migration de contenu est générée par scripts/questions/migration-contenu.ts. Seuls `variations`
et `testSpecs` changent. Une case choix ou figure ne porte pas d'erreurs prévues : les erreurs
typiques sont des specs refusées.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) : le
relancer réécrit l'ajout sans le doubler.

Usage : python3 docs/wip/questions/idees-6e-mediatrices-publies.py scripts/questions/idees-6e-mediatrices-publies
"""
import json
import math
import os
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'

# id court → (variations, specs) d'origine en prod (export du 2026-11-29)
ORIGINE = {'ed444b1d': (1, 5), '9e90342c': (3, 8)}


def spec(desc, vi, variables_, status, answers):
    return {'description': desc, 'variationIndex': vi, 'variables': variables_,
            'expected': {'status': status}, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def variation(statement, variables, steps, hint, blanks=None):
    v = {}
    if blanks is not None:
        v['blanks'] = blanks
    v.update({'statement': statement, 'variables': variables, 'correction': {'steps': steps},
              'hint': hint})
    return v


def couleur(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def selon_k(textes):
    """{{if:k==1|t1|{{if:k==2|t2|t3}}}} (k de 1 à len(textes))."""
    texte = textes[-1]
    for i in range(len(textes) - 2, -1, -1):
        texte = '{{if:k==' + str(i + 1) + '|' + textes[i] + '|' + texte + '}}'
    return texte


def n(x):
    """Nombre d'une réponse de figure (flottant brut, comme l'écran)."""
    x = round(x, 12)
    return repr(int(x)) if x == int(x) else repr(x)


def ajouter(court, variations, specs):
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    nv, ns = ORIGINE[court]
    m['variations'] = m['variations'][:nv] + variations
    m['testSpecs'] = m['testSpecs'][:ns] + specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')


# ---------------------------------------------------------------------------------------------
# ed444b1d — F1 : à la règle graduée et à l'équerre (papier uni, outil n° 38)
# ---------------------------------------------------------------------------------------------

# [AB] en nombre pair de mm : 6 cm horizontal, 6 cm oblique (4,8 ; 3,6), 5,6 cm vertical
SEGMENTS = [((2, 3), (8, 3), '6', '3'), ((1.5, 2), (6.3, 5.6), '6', '3'),
            ((5, 1.2), (5, 6.8), '5,6', '2,8')]


def figure_regle():
    corps = selon_k(['A = point({}, {})\nB = point({}, {})'.format(a[0], a[1], b[0], b[1])
                     for a, b, _, _ in SEGMENTS])
    return ('```figure-a-completer\nfenetre: 0 ; 10 ; 0 ; 8\noutils: droite, regle, point, equerre\n'
            'verifier: droite m = mediatrice(A, B)\n---\n' + corps + '\nsegment(A, B)\n```')


def perpendiculaire(a, b, m):
    """Le trait de l'équerre posée le long de [AB] et glissée jusqu'à m (perpendicularThrough)."""
    ux, uy = b[0] - a[0], b[1] - a[1]
    return 'droite({};{};{};{})'.format(n(m[0]), n(m[1]), n(m[0] - uy), n(m[1] + ux))


def graduation(o, b, mm):
    """Point de la règle posée en o vers b, à mm millimètres (rulerGraduation)."""
    ux, uy = b[0] - o[0], b[1] - o[1]
    nrm = math.hypot(ux, uy)
    return (o[0] + mm / 10 * ux / nrm, o[1] + mm / 10 * uy / nrm)


def regle(o, b):
    return 'regle({};{};{};{};1)'.format(n(o[0]), n(o[1]), n(b[0]), n(b[1]))


def point(p):
    return 'point({};{})'.format(n(p[0]), n(p[1]))


def f1():
    statement = ("Construis la médiatrice du segment $[AB]$ avec la règle graduée et l'équerre.\n\n"
                 + figure_regle())
    steps = [
        '**Le milieu.** On pose la règle graduée le long de $[AB]$, le 0 en $A$ : '
        + selon_k(['$AB = {}~\\unit{{cm}}$, le milieu $I$ est à ${}~\\unit{{cm}}$ de $A$.'.format(l, h)
                   for _, _, l, h in SEGMENTS]),
        "**La perpendiculaire.** On pose l'équerre le long de $[AB]$, l'angle droit en $I$ : la droite "
        'tracée est ' + '$' + couleur('\\text{la médiatrice de } [AB]') + '$' + '.',
    ]
    v = variation(statement, [var('k', '1..3')], steps,
                  'Commence par placer le milieu de $[AB]$ avec la règle graduée.')
    specs = []
    for i, (a, b, _, _) in enumerate(SEGMENTS):
        k = str(i + 1)
        m = graduation(a, b, round(math.hypot(b[0] - a[0], b[1] - a[1]) * 5))
        specs.append(spec('Segment {} : règle de A vers B, milieu, équerre'.format(k), 1, {'k': k},
                          'correct', ['|'.join([regle(a, b), point(m), perpendiculaire(a, b, m)])]))
    a, b, _, _ = SEGMENTS[0]
    m = graduation(b, a, 30)
    specs.append(spec('Le 0 en B : juste aussi', 1, {'k': '1'}, 'correct',
                      ['|'.join([regle(b, a), point(m), perpendiculaire(a, b, m)])]))
    m = graduation(a, b, 30)
    faux = graduation(a, b, 33)
    specs.append(spec('Erreur : milieu décalé de 3 mm, perpendiculaire par ce point', 1, {'k': '1'},
                      'incorrect', ['|'.join([regle(a, b), point(faux), perpendiculaire(a, b, faux)])]))
    specs.append(spec('Erreur : droite par le milieu, pas perpendiculaire', 1, {'k': '1'}, 'incorrect',
                      ['|'.join([regle(a, b), point(m), 'droite(5;3;6;5)'])]))
    a, b, _, _ = SEGMENTS[1]
    m = graduation(a, b, 30)
    specs.append(spec('Erreur : [AB] oblique, perpendiculaire en A', 1, {'k': '2'}, 'incorrect',
                      ['|'.join([regle(a, b), point(m), perpendiculaire(a, b, a)])]))
    ajouter('ed444b1d', [v], specs)


# ---------------------------------------------------------------------------------------------
# 9e90342c — F2 (d, e, f) et F3 (g)
# ---------------------------------------------------------------------------------------------

def choix(options, melanger=True):
    tete = '' if melanger else 'melanger: non\n'
    return '```choix\n' + tete + '\n'.join('- ' + o for o in options) + '\n```'


def f2d():
    """Compléter la propriété, dans un sens (k = 1) ou dans l'autre (k = 2)."""
    debut = selon_k(["Si un point est sur la médiatrice d'un segment, alors …",
                     "Si un point est à égale distance des extrémités d'un segment, alors …"])
    options = [
        selon_k(['il est à égale distance des extrémités du segment', 'il est sur la médiatrice du segment']),
        'il est le milieu du segment',
        'il est sur le segment',
        selon_k(["il est plus près d'une extrémité que de l'autre",
                 'il est sur la perpendiculaire au segment passant par une extrémité']),
    ]
    statement = '« ' + debut + ' »\n\nComment finit cette propriété ?\n\n' + choix(options)
    steps = [
        "**La propriété de la médiatrice.** Tout point de la médiatrice d'un segment est à égale distance "
        'de ses extrémités ; et tout point à égale distance des extrémités est sur la médiatrice.',
        selon_k(["« Si un point est sur la médiatrice d'un segment, alors $"
                 + couleur('\\text{il est à égale distance des extrémités du segment}') + '$ ».',
                 "« Si un point est à égale distance des extrémités d'un segment, alors $"
                 + couleur('\\text{il est sur la médiatrice du segment}') + '$ ».']),
    ]
    v = variation(statement, [var('k', '1..2')], steps,
                  'Que sait-on des distances entre un point de la médiatrice et les deux extrémités ?',
                  [{'expectedAnswer': '0'}])
    specs = []
    for k in ('1', '2'):
        specs.append(spec('Sens {} : la bonne fin'.format(k), 3, {'k': k}, 'correct', ['0']))
        specs.append(spec('Sens {}, erreur : le milieu du segment'.format(k), 3, {'k': k}, 'incorrect', ['1']))
        specs.append(spec('Sens {}, erreur : sur le segment'.format(k), 3, {'k': k}, 'incorrect', ['2']))
    specs.append(spec('Sens 1, erreur : plus près d\'une extrémité', 3, {'k': '1'}, 'incorrect', ['3']))
    return v, specs


# F2e : A(-3 ; 0), B(3 ; 0), CA = c/10, CB = q ; C au point où les deux cercles se coupent
def f2e():
    variables = [
        var('k', '1..2'), var('c', '40..55'), var('d', '2..5'), var('s', '1..2'),
        var('u', 'eval:2*s-3'),
        var('q', 'eval:(c+u*d*(k-1))/10'),
        var('x', 'eval:((c/10)^2-q^2)/12'),
        var('y', 'eval:sqrt((c/10)^2-(x+3)^2)'),
        var('j', 'eval:k-1'),
    ]
    fig = ('```figure\nfenetre: -4.6 ; 4.6 ; -1 ; {{eval:y+1;d}}\n'
           'description: Un segment [AB] de 6 cm et un point C ; CA = {{eval:c/10;d}} cm et '
           'CB = {{eval:q;d}} cm sont écrits sur les segments en tirets.\n---\n'
           'A = point(-3, 0, etiquette="bas-gauche")\nB = point(3, 0, etiquette="bas-droite")\n'
           'C = point({{eval:x;d}}, {{eval:y;d}}, etiquette="haut")\nsegment(A, B)\n'
           'segment(C, A, trait="tirets")\nsegment(C, B, trait="tirets")\n'
           'texte({{eval:(x-3)/2-1.1;d}}, {{eval:y/2;d}}, "{{eval:c/10;d}} cm")\n'
           'texte({{eval:(x+3)/2+1.1;d}}, {{eval:y/2;d}}, "{{eval:q;d}} cm")\n```')
    options = ['oui, car $CA = CB$', 'non, car $CA \\neq CB$',
               'oui, car $C$ est au-dessus du milieu de $[AB]$']
    statement = ('Sur cette figure, on a mesuré $CA$ et $CB$.\n\n' + fig
                 + '\n\nLe point $C$ est-il sur la médiatrice du segment $[AB]$ ?\n\n'
                 + choix(options, melanger=False))
    steps = [
        "**La médiatrice** de $[AB]$ est l'ensemble des points à égale distance de $A$ et de $B$ : "
        "on compare $CA$ et $CB$, sans se fier à l'œil.",
        selon_k(['$CA = CB = {{eval:c/10;d}}~\\unit{cm}$ : $C$ est $' + couleur('\\text{sur la médiatrice}')
                 + '$ de $[AB]$.',
                 '$CA = {{eval:c/10;d}}~\\unit{cm}$ et $CB = {{eval:q;d}}~\\unit{cm}$ : $CA \\neq CB$, '
                 '$C$ $' + couleur("\\text{n'est pas sur la médiatrice}") + '$ de $[AB]$.']),
    ]
    v = variation(statement, variables, steps, 'Compare les deux longueurs écrites sur la figure.',
                  [{'expectedAnswer': '{{j}}'}])

    def vals(k, c, d, s):
        e = 2 * s - 3
        q = (c + e * d * (k - 1)) / 10
        x = ((c / 10) ** 2 - q ** 2) / 12
        y = math.sqrt((c / 10) ** 2 - (x + 3) ** 2)
        return {'k': str(k), 'c': str(c), 'd': str(d), 's': str(s), 'u': str(e),
                'q': n(q), 'x': n(x), 'y': n(y), 'j': str(k - 1)}

    specs = [
        spec('CA = CB = 4,5 : oui', 4, vals(1, 45, 3, 1), 'correct', ['0']),
        spec('CA = CB, erreur : non', 4, vals(1, 45, 3, 1), 'incorrect', ['1']),
        spec('CA = 4,8 et CB = 4,4 : non', 4, vals(2, 48, 4, 1), 'correct', ['1']),
        spec('CA ≠ CB, erreur : au-dessus du milieu (à l\'œil)', 4, vals(2, 48, 4, 1), 'incorrect', ['2']),
        spec('CA ≠ CB, erreur : oui', 4, vals(2, 50, 2, 2), 'incorrect', ['0']),
    ]
    return v, specs


# F2f : la médiatrice codée, C dessus (k = 1) ou décalé de o mm (k = 2)
def f2f():
    variables = [
        var('k', '1..2'), var('h', '20..35'), var('o', '6..10'), var('s', '1..2'),
        var('x', 'eval:(2*s-3)*o*(k-1)/10'),
        var('j', 'eval:k-1'),
    ]
    fig = ('```figure\nfenetre: -4 ; 4 ; -1.4 ; {{eval:h/10+1;d}}\n'
           'description: Un segment [AB], sa médiatrice d (codée : milieu I, angle droit) et un point C'
           '{{if:k==1| sur d.| à côté de d.}}\n---\n'
           'A = point(-3, 0, etiquette="bas-gauche")\nB = point(3, 0, etiquette="bas-droite")\n'
           'I = point(0, 0, visible=faux)\nP = point(0, 1, visible=faux)\n'
           'C = point({{eval:x;d}}, {{eval:h/10;d}}, etiquette="droite")\nsegment(A, B)\n'
           'd = mediatrice(A, B, couleur="bleu")\ntexte(0.3, -1, "d")\n'
           'marque_segment(A, I)\nmarque_segment(I, B)\nangle(B, I, P, marque="carre")\n```')
    options = ['oui, car $C$ est sur la médiatrice de $[AB]$',
               "non, car $C$ n'est pas sur la médiatrice de $[AB]$",
               'on ne peut pas savoir sans mesurer']
    statement = ('La droite $d$ est la médiatrice du segment $[AB]$.\n\n' + fig
                 + '\n\nLe point $C$ est-il à la même distance de $A$ et de $B$ ?\n\n'
                 + choix(options, melanger=False))
    steps = [
        '**La propriété de la médiatrice.** Tout point de la médiatrice de $[AB]$ est à égale distance de '
        "$A$ et de $B$ ; un point qui n'est pas dessus n'est pas à égale distance.",
        selon_k(['$C$ est sur $d$ : $CA = CB$, $C$ est $' + couleur('\\text{à la même distance}')
                 + '$ de $A$ et de $B$.',
                 "$C$ n'est pas sur $d$ : $C$ $" + couleur("\\text{n'est pas à la même distance}")
                 + '$ de $A$ et de $B$.']),
    ]
    v = variation(statement, variables, steps, 'Regarde si le point $C$ est sur la droite $d$.',
                  [{'expectedAnswer': '{{j}}'}])

    def vals(k, h, o, s):
        return {'k': str(k), 'h': str(h), 'o': str(o), 's': str(s),
                'x': n((2 * s - 3) * o * (k - 1) / 10), 'j': str(k - 1)}

    specs = [
        spec('C sur d : oui', 5, vals(1, 28, 8, 1), 'correct', ['0']),
        spec('C sur d, erreur : on ne peut pas savoir', 5, vals(1, 28, 8, 1), 'incorrect', ['2']),
        spec('C à côté de d : non', 5, vals(2, 25, 7, 2), 'correct', ['1']),
        spec('C à côté de d, erreur : oui', 5, vals(2, 25, 7, 2), 'incorrect', ['0']),
        spec('C à côté de d, erreur : on ne peut pas savoir', 5, vals(2, 25, 7, 1), 'incorrect', ['2']),
    ]
    return v, specs


# F3 : demi-plan du côté de A (k = 1), du côté de B (k = 2), ou la médiatrice seule (k = 3)
def f3():
    variables = [var('k', '1..3'), var('j', 'eval:k-1')]
    region = selon_k([
        'E1 = point(-9, -6, visible=faux)\nE2 = point(0, -6, visible=faux)\n'
        'E3 = point(0, 7, visible=faux)\nE4 = point(-9, 7, visible=faux)\n'
        'polygone(E1, E2, E3, E4, remplissage="bleu", opacite_fond=0.25)\n'
        'd = mediatrice(A, B, couleur="bleu")',
        'E1 = point(0, -6, visible=faux)\nE2 = point(9, -6, visible=faux)\n'
        'E3 = point(9, 7, visible=faux)\nE4 = point(0, 7, visible=faux)\n'
        'polygone(E1, E2, E3, E4, remplissage="bleu", opacite_fond=0.25)\n'
        'd = mediatrice(A, B, couleur="bleu")',
        'd = mediatrice(A, B, couleur="rouge", epaisseur=3)',
    ])
    fig = ('```figure\nfenetre: -4.6 ; 4.6 ; -2.4 ; 3.4\n'
           'description: Un segment [AB] et sa médiatrice d (codée : milieu I, angle droit)'
           + selon_k(['. Le demi-plan limité par d du côté de A est colorié en bleu.',
                      '. Le demi-plan limité par d du côté de B est colorié en bleu.',
                      ', tracée en rouge et en trait épais.'])
           + '\n---\n'
           'A = point(-3, 0, etiquette="bas-gauche")\nB = point(3, 0, etiquette="bas-droite")\n'
           'I = point(0, 0, visible=faux)\nP = point(0, 1, visible=faux)\n'
           + region + '\nsegment(A, B)\ntexte(0.3, -1.6, "d")\n'
           'marque_segment(A, I)\nmarque_segment(I, B)\nangle(B, I, P, marque="carre")\n```')
    options = ['$M$ est plus près de $A$ que de $B$', '$M$ est plus près de $B$ que de $A$', '$MA = MB$']
    statement = (fig + '\n\n' + selon_k(['$M$ est un point de la partie coloriée en bleu.',
                                          '$M$ est un point de la partie coloriée en bleu.',
                                          '$M$ est un point de la droite rouge.'])
                 + ' Que peut-on dire de $M$ ?\n\n' + choix(options, melanger=False))
    steps = [
        '**La médiatrice** $d$ de $[AB]$ partage le plan en deux : du côté de $A$, les points plus près '
        'de $A$ ; du côté de $B$, les points plus près de $B$ ; sur $d$, les points à égale distance.',
        selon_k(['La partie bleue est du côté de $A$ : $M$ est $' + couleur('\\text{plus près de } A')
                 + '$ que de $B$.',
                 'La partie bleue est du côté de $B$ : $M$ est $' + couleur('\\text{plus près de } B')
                 + '$ que de $A$.',
                 '$M$ est sur la médiatrice : $' + couleur('MA = MB') + '$.']),
    ]
    hint = selon_k(['Prends un point de la partie bleue et compare ses distances à $A$ et à $B$.',
                    'Prends un point de la partie bleue et compare ses distances à $A$ et à $B$.',
                    'Que sait-on des points de la médiatrice ?'])
    v = variation(statement, variables, steps, hint, [{'expectedAnswer': '{{j}}'}])
    specs = [
        spec('Côté de A : plus près de A', 6, {'k': '1', 'j': '0'}, 'correct', ['0']),
        spec('Côté de A, erreur : le côté inversé', 6, {'k': '1', 'j': '0'}, 'incorrect', ['1']),
        spec('Côté de B : plus près de B', 6, {'k': '2', 'j': '1'}, 'correct', ['1']),
        spec('Côté de B, erreur : le côté inversé', 6, {'k': '2', 'j': '1'}, 'incorrect', ['0']),
        spec('Sur la médiatrice : MA = MB', 6, {'k': '3', 'j': '2'}, 'correct', ['2']),
        spec('Sur la médiatrice, erreur : plus près de A', 6, {'k': '3', 'j': '2'}, 'incorrect', ['0']),
    ]
    return v, specs


def main():
    f1()
    vs, ss = [], []
    for f in (f2d, f2e, f2f, f3):
        v, s = f()
        vs.append(v)
        ss.extend(s)
    ajouter('9e90342c', vs, ss)


main()
