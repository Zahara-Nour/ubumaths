"""Écrit les 10 modèles neufs du groupe « Droites et graphiques » (objectifs 11 à 14).

Usage : python3 docs/wip/questions/objectifs-2de-droites/g3.py scripts/questions/2de-objectifs-droites-graphiques
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], EQD, N)
P4 = var('p', '1..4;±')
QN = [var('q', '2|3|4'), var('n', '1..5;±')]
REPERE = DESC + '.'


def tracer(debut, droite, variables, etapes, hint, conditions=None):
    consigne = '' if debut.startswith('Trace') else '\n\nTrace la droite $d$ : place deux de ses points.'
    return variation(debut + consigne + '\n\n' + courbe('tracer: ' + droite, REPERE), variables, [], etapes, hint, conditions)


def solution(f, a, b):
    return courbe(f'f(x) = {f}   bleu   nom=d\npoints: {pt("A", *a)}, {pt("B", *b)}', 'Droite d et deux de ses points, A et B.')


def verticale(k, a, b):
    return courbe(f'asymptotes: x={k}\npoints: {pt("A", *a)}, {pt("B", *b)}', 'Droite verticale d, en pointillés, et deux de ses points, A et B.')


# --- Objectif 11 : équation réduite ---------------------------------------------------------------------------
H11 = 'Le terme constant donne le point de la droite sur l\'axe des ordonnées. La pente donne le déplacement jusqu\'à un autre point.'
A0 = f'Pour $x=0$, $y={{{{p}}}}$ : la droite passe par ${point("A", "0", "{{p}}")}$.'
J = {'m': -2, 'p': 3}
modele('O11a-tracer-reduite-entiere', 'Tracer une droite avec son équation réduite : cas 1', 'Pente entière.', '2-316',
       [tracer('Trace la droite $d$ d\'équation $y={{m}}x{{p;+}}$ : place deux de ses points.', 'y = {{m}}x + {{p}}', [var('m', '1..3;±'), P4],
               [A0, f'La pente est ${{{{m}}}}$ : quand on avance de $1$, on {{{{if:m>0|monte|descend}}}} de ${{{{eval:abs(m)}}}}$. On arrive en ${point("B", "1", E("p+m"))}$.', solution('({{m}})*x+({{p}})', ('0', 'p'), ('1', 'p+m'))], H11, dedans('p+m', borne=6) + ['m != p'])],
       [[]], delay=45, en_plus=gestes(0, J, ['0;3/1;1', '-1;5/3;-3'], {'signe de la pente': '0;3/1;5', 'pente et ordonnée à l\'origine échangées': '0;-2/1;1', 'signe du terme constant': '0;-3/1;-5', 'un seul point': '0;3/'}))
JF = {'q': 3, 'n': -2, 'p': 1}
FRAC = ['gcd(abs(n),q) == 1']
modele('O11b-tracer-reduite-fraction', 'Tracer une droite avec son équation réduite : cas 2', 'Pente en fraction.', '2-316',
       [tracer('Trace la droite $d$ d\'équation $y=' + frac('n', 'q') + 'x{{p;+}}$ : place deux de ses points.', 'y = {{n}}/{{q}}x + {{p}}', [*QN, P4],
               [A0, f'La pente est ${frac("n", "q")}$ : quand on avance de ${{{{q}}}}$, on {{{{if:n>0|monte|descend}}}} de ${{{{eval:abs(n)}}}}$. On arrive en ${point("B", "{{q}}", E("p+n"))}$.', solution('({{n}})/({{q}})*x+({{p}})', ('0', 'p'), ('q', 'p+n'))],
               'Pars du point de la droite sur l\'axe des ordonnées, puis avance du dénominateur de la pente.', FRAC + dedans('p+n', borne=6))],
       [[]], delay=60, en_plus=gestes(0, JF, ['0;1/3;-1', '-3;3/6;-3'], {'fraction renversée': '0;1/2;-2', 'signe de la pente': '0;1/3;3', 'dénominateur oublié': '0;1/1;-1'}))
K = [var('k', '1..5;±')]


def particuliere(horizontale, debut, droite, k, variables, etape, conditions=None):
    e = (f'{etape} Tous les points de $d$ ont l\'{"ordonnée" if horizontale else "abscisse"} ${E(k)}$ : la droite est {"horizontale" if horizontale else "verticale"}.').strip()
    fig = solution(E(k), ('0', k), ('3', k)) if horizontale else verticale(E(k), (k, '0'), (k, '3'))
    return tracer(debut, droite, variables, [e, fig], 'Cherche deux points dont les coordonnées vérifient l\'équation : que valent toujours leur abscisse, ou leur ordonnée ?', conditions)


modele('O11c-tracer-horizontale-verticale', 'Tracer une droite avec son équation réduite : cas 3', 'y = k ou x = k.', '2-316',
       [particuliere(True, 'Trace la droite $d$ d\'équation $y={{k}}$ : place deux de ses points.', 'y = {{k}}', 'k', K, ''), particuliere(False, 'Trace la droite $d$ d\'équation $x={{k}}$ : place deux de ses points.', 'x = {{k}}', 'k', K, '')],
       [[], []], delay=30, en_plus=gestes(0, {'k': 3}, ['0;3/3;3'], {'droite verticale': '3;0/3;3', 'droite par l\'origine': '0;0/1;3'}) + gestes(1, {'k': -2}, ['-2;0/-2;3'], {'droite horizontale': '0;-2/3;-2', 'droite par l\'origine': '0;0/1;-2'}))

# --- Objectif 12 : équation cartésienne -----------------------------------------------------------------------
H12 = 'Choisis une valeur simple pour $x$ et calcule $y$ ; recommence avec une autre valeur, jusqu\'à avoir deux points sur le quadrillage.'
CARTD = 'Trace la droite $d$ d\'équation $' + carte('a', 'b', 'c') + '$ : place deux de ses points.'
TC = '{{a}}x + {{b}}y + {{c}} = 0'
FC = '-({{a}})/({{b}})*x-({{c}})/({{b}})'


def calcul(nom, x, y):
    return f'Pour $x={E(x)}$ : ${{{{b}}}}y={E(f"-c-a*({x})")}$, donc $y={E(y)}$. Le point ${point(nom, E(x), E(y))}$ est sur $d$.'


modele('O12a-tracer-cartesienne', 'Tracer une droite avec une équation cartésienne : cas 1', 'Droite oblique.', '2-445',
       [tracer(CARTD, TC, [var('b', '2|3;±'), var('m', '1..3;±'), P4, var('a', 'eval:-m*b'), var('c', 'eval:-p*b')], [calcul('A', '0', 'p'), calcul('B', '1', 'p+m'), solution(FC, ('0', 'p'), ('1', 'p+m'))], H12, dedans('p+m', borne=6)),
        tracer(CARTD, TC, [var('a', '2|3|4;±'), var('b', '2|3|4;±'), var('x0', '1..3;±'), var('y0', '-3..3'), var('c', 'eval:-(a*x0+b*y0)')],
               [calcul('A', 'x0', 'y0'), calcul('B', 'x0-b', 'y0+a'), solution(FC, ('x0', 'y0'), ('x0-b', 'y0+a'))], H12, ['gcd(abs(a),abs(b)) == 1', 'mod(abs(c),abs(b)) != 0', 'c != 0', 'y0 != 0'] + dedans('x0-b', 'y0+a', borne=6))],
       [[], []], delay=90, en_plus=gestes(0, {'b': 2, 'm': -2, 'p': 3}, ['0;3/1;1', '3;-3/-1;5'], {'signe de la pente': '0;3/1;5', 'division oubliée': '0;6/3;-6', 'signe du terme constant': '0;-3/1;-5'})
       + gestes(1, {'a': 2, 'b': 3, 'x0': 2, 'y0': 1}, ['2;1/-1;3', '5;-1/2;1'], {'signes changés': '-2;-1/1;-3', 'coefficients pris pour un point': '0;0/2;3', 'coordonnées échangées': '1;2/3;-1'}))
modele('O12b-tracer-cartesienne-axe', 'Tracer une droite avec une équation cartésienne : cas 2', 'x ou y absent de l\'équation.', '2-445',
       [particuliere(True, 'Trace la droite $d$ d\'équation ${{b}}y{{c;+}}=0$ : place deux de ses points.', '{{b}}y + {{c}} = 0', 'k', [var('b', '2..5;±'), *K, var('c', 'eval:-b*k')], '${{b}}y={{eval:-c}}$, donc $y={{k}}$.', ['abs(c) >= 6 || abs(k) < 6']),
        particuliere(False, 'Trace la droite $d$ d\'équation ${{a}}x{{c;+}}=0$ : place deux de ses points.', '{{a}}x + {{c}} = 0', 'k', [var('a', '2..5;±'), *K, var('c', 'eval:-a*k')], '${{a}}x={{eval:-c}}$, donc $x={{k}}$.')],
       [[], []], delay=45, en_plus=gestes(0, {'b': 2, 'k': 3}, ['0;3/3;3'], {'signe': '0;-3/3;-3', 'droite verticale': '3;0/3;3', 'division oubliée': '0;6/3;6'})
       + gestes(1, {'a': 3, 'k': -2}, ['-2;0/-2;3'], {'signe': '2;0/2;3', 'droite horizontale': '0;-2/3;-2', 'division oubliée': '-6;0/-6;3'}))

# --- Objectif 13 : un point et une direction ------------------------------------------------------------------
XY = [var('xa', '-4..4'), var('ya', '-4..4')]
PASSE = f'La droite $d$ passe par le point ${point("A", "{{xa}}", "{{ya}}")}$'
NONSYM = ['xa != ya', 'xa != 0', 'ya != 0']
PENTE_C = '{{n}}x - {{q}}y + ' + E('q*ya-n*xa') + ' = 0'
AF = '({{n}})/({{q}})*(x-({{xa}}))+({{ya}})'


def par_pente(ecrite, variables, conditions):
    return tracer(f'{PASSE} et a pour pente ${ecrite}$.', PENTE_C, variables,
                  [f'On place ${point("A", "{{xa}}", "{{ya}}")}$. La pente est ${ecrite}$ : quand on avance de ${{{{q}}}}$, on {{{{if:n>0|monte|descend}}}} de ${{{{eval:abs(n)}}}}$. On arrive en ${point("B", E("xa+q"), E("ya+n"))}$.',
                   solution(AF, ('xa', 'ya'), ('xa+q', 'ya+n'))], 'Place d\'abord $A$, puis pars de $A$ : la pente donne le déplacement jusqu\'à un autre point.', conditions + NONSYM + dedans('xa+q', 'ya+n', borne=6))


JA = {'xa': 1, 'ya': -2}
modele('O13a-tracer-point-pente', 'Tracer une droite avec un point et sa direction : cas 1', 'Un point et la pente.', '2-441',
       [par_pente('{{n}}', [var('q', '1'), var('n', '2..4;±'), *XY], []), par_pente(frac('n', 'q'), [*QN, *XY], FRAC)],
       [[], []], delay=60, en_plus=gestes(0, {'q': 1, 'n': 3, **JA}, ['1;-2/2;1', '0;-5/3;4'], {'signe de la pente': '1;-2/2;-5', 'pente renversée': '1;-2/4;-1', 'coordonnées de A échangées': '-2;1/-1;4'})
       + gestes(1, {'q': 3, 'n': -2, **JA}, ['1;-2/4;-4', '-2;0/4;-4'], {'fraction renversée': '1;-2/3;-5', 'signe de la pente': '1;-2/4;0', 'coordonnées de A échangées': '-2;1/1;-1'}))


def par_vecteur(u, w, droite, fig, variables, conditions):
    return tracer(f'{PASSE} et a pour vecteur directeur ${U}{col(u, w)}$.', droite, variables,
                  [f'On place ${point("A", "{{xa}}", "{{ya}}")}$, puis on fait le déplacement du vecteur ${U}$ à partir de $A$. On arrive en ${point("B", E("xa+(" + u.strip("{}") + ")"), E("ya+(" + w.strip("{}") + ")"))}$.', fig],
                  'Place d\'abord $A$ ; les coordonnées du vecteur donnent le déplacement jusqu\'à un autre point de la droite.', conditions + NONSYM)


modele('O13b-tracer-point-vecteur', 'Tracer une droite avec un point et sa direction : cas 2', 'Un point et un vecteur directeur.', '2-440',
       [par_vecteur('{{u}}', '{{v}}', '{{v}}x - {{u}}y + ' + E('u*ya-v*xa') + ' = 0', solution('({{v}})/({{u}})*(x-({{xa}}))+({{ya}})', ('xa', 'ya'), ('xa+u', 'ya+v')), [var('u', '1..4;±'), var('v', '1..4;±'), *XY], ['abs(u) != abs(v)'] + dedans('xa+u', 'ya+v', borne=6)),
        par_vecteur('{{u}}', '0', 'y = {{ya}}', solution('{{ya}}', ('xa', 'ya'), ('xa+u', 'ya')), [var('u', '2..4;±'), *XY], dedans('xa+u', borne=6)),
        par_vecteur('0', '{{v}}', 'x = {{xa}}', verticale('{{xa}}', ('xa', 'ya'), ('xa', 'ya+v')), [var('v', '2..4;±'), *XY], dedans('ya+v', borne=6))],
       [[], [], []], delay=60, en_plus=gestes(0, {'u': -3, 'v': 2, **JA}, ['1;-2/-2;0', '1;-2/4;-4'], {'coordonnées du vecteur échangées': '1;-2/3;-5', 'signe': '1;-2/4;0', 'vecteur pris pour un point': '1;-2/-3;2'})
       + gestes(1, {'u': 3, **JA}, ['1;-2/4;-2'], {'droite verticale': '1;-2/1;1'}) + gestes(2, {'v': 3, **JA}, ['1;-2/1;1'], {'droite horizontale': '1;-2/4;-2'}))

# --- Objectif 14 : lire l'équation réduite --------------------------------------------------------------------
LIRE = '\n\nL\'équation réduite de la droite $d$ est $?$.'
H14 = 'Lis où la droite coupe l\'axe des ordonnées, puis trouve la pente avec un autre point placé sur le quadrillage.'
SG = 'Signe de la pente', 'Vérifie le signe de la pente : la droite monte-t-elle ou descend-elle ?'
ECH = 'Pente et ordonnée à l\'origine échangées', 'Tu as échangé la pente et l\'ordonnée à l\'origine : la pente multiplie x.'


def lire(eq, erreurs, variables, conditions):
    f = '({{n}})/({{q}})*x+({{p}})'
    return variation('La droite $d$ est tracée ci-dessous.\n\n' + courbe(f'f(x) = {f}   bleu   nom=d') + LIRE, variables, [equation(eq, erreurs, 'reduite')],
                     [solution(f, ('0', 'p'), ('q', 'p+n')), 'La droite coupe l\'axe des ordonnées en ${}$ : l\'ordonnée à l\'origine est ${{{{p}}}}$.'.format(point('A', '0', '{{p}}')),
                      f'De $A$ à ${point("B", "{{q}}", E("p+n"))}$, on avance de ${{{{q}}}}$ et on {{{{if:n>0|monte|descend}}}} de ${{{{eval:abs(n)}}}}$ : la pente est ${E("n/q")}$. L\'équation réduite est $y={E("n/q")}x{{{{p;+}}}}$.'], H14,
                     conditions + dedans('p+n', borne=6))


modele('O14a-lire-equation-entiere', 'Lire l\'équation réduite d\'une droite sur un graphique : cas 1', 'Pente entière.', '2-314',
       [lire('y={{n}}x{{p;+}}', [err('y={{eval:-n}}x{{p;+}}', *SG), err('y={{p}}x{{n;+}}', *ECH)], [var('q', '1'), var('n', '2|3;±'), P4], ['n != p', 'n + p != 0'])], [[{'q': 1, 'n': -2, 'p': 3}, {'q': 1, 'n': 3, 'p': -1}]], delay=60)
modele('O14b-lire-equation-fraction', 'Lire l\'équation réduite d\'une droite sur un graphique : cas 2', 'Pente en fraction.', '2-314',
       [lire(f'y={E("n/q")}x{{{{p;+}}}}', [err(f'y={E("-n/q")}x{{{{p;+}}}}', *SG), err(f'y={E("q/n")}x{{{{p;+}}}}', 'Pente renversée', 'Tu as renversé la pente : c\'est le déplacement vertical divisé par le déplacement horizontal.')], [*QN, P4], FRAC)],
       [[{'q': 3, 'n': -2, 'p': 1}, {'q': 2, 'n': 3, 'p': -2}]], delay=75)
modele('O14c-lire-equation-axe', 'Lire l\'équation réduite d\'une droite sur un graphique : cas 3', 'Droite horizontale ou verticale.', '2-314',
       [variation('La droite $d$ est tracée ci-dessous.\n\n' + courbe('f(x) = {{k}}   bleu   nom=d') + LIRE, K, [equation('y={{k}}', [err('x={{k}}', 'x au lieu de y', 'C\'est l\'ordonnée des points qui est toujours la même, pas leur abscisse.'), err('y={{k}}x', 'x en trop', 'Avec cette équation, la droite passerait par l\'origine et ne serait pas horizontale.')], 'reduite')],
                  ['La droite est horizontale : tous ses points ont l\'ordonnée ${{k}}$. Son équation réduite est $y={{k}}$.'], 'Lis les coordonnées de deux points de la droite : qu\'ont-elles en commun ?'),
        variation('La droite $d$ est tracée en pointillés ci-dessous.\n\n' + courbe('asymptotes: x={{k}}') + LIRE, K, [equation('x={{k}}', [err('y={{k}}', 'y au lieu de x', 'C\'est l\'abscisse des points qui est toujours la même, pas leur ordonnée.'), err('y={{k}}x', 'x en trop', 'Avec cette équation, la droite passerait par l\'origine et ne serait pas verticale.')], 'reduite')],
                  ['La droite est verticale : tous ses points ont l\'abscisse ${{k}}$. Son équation réduite est $x={{k}}$.'], 'Lis les coordonnées de deux points de la droite : qu\'ont-elles en commun ?')],
       [{'k': -3}, {'k': 4}], delay=45)
