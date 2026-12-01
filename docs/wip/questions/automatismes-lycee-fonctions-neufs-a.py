"""Écrit N1 et N2 du chantier automatismes-lycee-fonctions dans
scripts/questions/automatismes-lycee-fonctions-neufs/ (brouillons, jamais publiés par ce script).

Fiches validées par David (docs/archive/wip/automatismes-lycee-fonctions/automatismes-lycee-fonctions-fiches.md, § Modèles neufs, N1 et N2).
Modèles de Seconde : grades ["2"], niveau 1, `rangement` (nœud + point) écrit dans le fichier, ni theme,
ni domain, ni subdomain, ni id. Forme et règles : docs/pratiques/couvrir-un-niveau.md § 3 bis et § 5 ;
gabarit : docs/wip/questions/automatismes-lycee-evolutions-neufs.py.

Les deux modèles sont des cases choix (pas d'`expectedErrors`, interdit sur un choix) : les mauvais
choix SONT les erreurs prévues, chacun a sa spec `incorrect` (trois mauvais choix par tirage testé).
Chaque variation a un coup de pouce qui ne donne pas la réponse. Aucune variable `e` ni `i`.

N1 « Point au-dessus, sur ou en dessous d'une courbe » (3 variations, trois propositions en ORDRE FIXE :
au-dessus / sur / en dessous). L'ordonnée de M vaut f(x) + 1, f(x) ou f(x) − 1 (variable `r` : 0 au-dessus,
1 sur, 2 en dessous ; `r` est aussi l'indice de la bonne réponse).
- v1 : droite tracée, fenêtre de −6 à 6 (écart mineur à la fiche : −5 à 5 ; −6 à 6 comme f5585668, pour
  que A(0 ; p) et B(1 ; m + p) restent dans le cadre), pente m entière de −3 à 3 (non nulle), p de −4 à
  4, A et B marqués (comme f5585668) pour lire m et p ; condition |m + p| ≤ 5 pour que B soit dans le
  cadre. Point d'abscisse 20 à 100 (signe tiré) : hors cadre, donc à calculer.
- v2 : droite donnée par son équation seule. ÉCART À LA FICHE (« m décimal ou fractionnaire simple ») :
  seulement fractionnaire, m = n/q avec q de 2 à 5, n de −9 à 9, n et q premiers entre eux (jamais un
  entier, jamais une fraction réductible) ; l'abscisse du point est un multiple de q (q × k, 20 à 100,
  signe tiré) pour que f(x) soit entier. Pas de pente décimale : le décimal ne change pas le geste.
- v3 : y = ax² + c (a de ±1 à ±4, c de ±1 à ±5) ou y = a/x + c (a de ±1 à ±4, c de ±1 à ±5), tirés au
  hasard (variable `k` : 0 parabole, 1 inverse). Abscisse x = ±s/2, s de 1 à 8 : entière ou demi-entière.
  Pour l'inverse, s doit diviser 2|a| (condition `mod`) pour que a/x soit un entier (sinon 2/3…) ; pour
  la parabole, f(x) = a s²/4 + c peut valoir un quart (2,25) : c'est un décimal exact, gardé.
- Écart : la fiche ne dit pas où est la courbe en v3 (aucun tracé) ; l'énoncé ne trace rien.
- Les erreurs de la fiche (x comparé à f(x) au lieu de y ; f(x) mal calculé pour x négatif ; lecture sur
  le dessin d'un point hors cadre) ne sont pas distinguables dans une case choix : elles sont nommées
  dans la correction (troisième étape) et dans les coups de pouce.

N2 « Reconnaître la famille d'une courbe » (2 variations).
- Quatre familles : affine ax + b (a de ±1 à ±2, b de −3 à 3), parabole a(x − h)² + k (a de ±1 à ±2,
  h de −2 à 2, k de −3 à 3), hyperbole a/x (a de ±1 à ±4), cubique ± x³/2 ou ± x³/4. Fenêtre de −6 à 6
  en x et en y.
- v1 : une courbe tracée (`fam`), son expression parmi QUATRE, une de chaque famille (ordre d'origine :
  affine, parabole, hyperbole, cubique ; les choix sont mélangés à l'affichage, la bonne réponse est
  toujours l'indice d'ORIGINE `fam`). Les quatre expressions ont chacune leurs paramètres (la courbe
  tracée a ceux de son expression). Droite décroissante prise pour 1/x : tirée (a de ±1 à ±2).
- v2 : une expression donnée (`fam`) ; quatre tracés C_1 à C_4 d'une couleur chacun, une courbe de
  chaque famille. Le rang de chaque famille parmi les noms est tiré par `p` (rotation) et `q` (inversion
  du pas : 1 ou 3 modulo 4) : huit permutations des vingt-quatre. Les couleurs suivent le NOM de la
  courbe (C_1 bleu, C_2 rouge, C_3 vert, C_4 orange), jamais la famille. Choix en ORDRE FIXE
  (`melanger: non`) : C_1 à C_4, comme les tracés nommés de 0612be84.
- Parabole : condition `abs(a) == 1 or a*k <= 0` (le sommet d'une parabole de pente 2 reste du côté
  où ses branches rentrent dans la fenêtre : sinon l'arc visible tient dans 2,4 unités de large).
- Contrôle fait par le script (énumération complète des combinaisons) : chaque courbe a au moins 20 %
  de ses abscisses dans la fenêtre ; deux courbes de familles différentes se confondent (écart
  < 0,35) sur au plus 16 % de la largeur, sur TOUTES les paires de paramètres permis.

Usage : python3 docs/wip/questions/automatismes-lycee-fonctions-neufs-a.py [dossier]
"""
import json
import os
import sys
from fractions import Fraction as Fr
from math import gcd

DOSSIER = sys.argv[1] if len(sys.argv) > 1 else 'scripts/questions/automatismes-lycee-fonctions-neufs'
NOEUD = 'Fonctions > Généralités sur les fonctions > appartenance à une courbe'


# =============================================================================================
# Outils
# =============================================================================================

def spec(desc, vi, variables_, status, answers):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': {'status': status}, 'answers': answers}


def modele(title, description, grades, delay, point, variations, specs):
    return {'title': title, 'description': description, 'grades': grades, 'level': 1,
            'delay': delay, 'status': 'draft', 'rangement': {'noeud': NOEUD, 'point': point},
            'variations': variations, 'testSpecs': specs}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def couleur(contenu):
    return '\\textcolor{{{color:primary.0}}}{' + contenu + '}'


def chaine(nom, table, defaut=None):
    """Chaîne de `{{if}}` : table = [(valeur, texte), …] ; la dernière sert de défaut si absent."""
    if defaut is None:
        defaut = table[-1][1]
        table = table[:-1]
    s = defaut
    for valeur, texte in reversed(table):
        s = '{{if:' + nom + '==' + str(valeur) + '|' + texte + '|' + s + '}}'
    return s


def bloc_choix(*items, melanger=True):
    lignes = ['```choix']
    if not melanger:
        lignes.append('melanger: non')
    lignes += ['- ' + i for i in items]
    lignes.append('```')
    return '\n'.join(lignes)


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    print(f'{nom} : {len(m["variations"])} variations, {len(m["testSpecs"])} specs')


def num(x):
    """Valeur d'une variable de spec : entier ou décimal exact avec un point."""
    x = Fr(x)
    if x.denominator == 1:
        return str(x.numerator)
    txt = format(float(x), '.10f').rstrip('0').rstrip('.')
    assert Fr(txt) == x, x
    return txt


def coef(v, suffixe):
    """Coefficient devant `suffixe` : 1 → rien, −1 → « - »."""
    return '{{if:abs(' + v + ')==1|{{if:' + v + '<0|-}}|{{' + v + '}}}}' + suffixe


def cst(v):
    """Terme constant écrit avec son signe, rien s'il est nul."""
    return '{{if:' + v + '!=0|{{' + v + ';+}}}}'


def specs_choix(vi, v, nom, bon, n):
    """Specs d'une case choix à n propositions : la bonne ; chaque mauvaise ; vide."""
    s = [spec(f'{nom} : la bonne proposition', vi, v, 'correct', [str(bon)])]
    for i in range(n):
        if i != bon:
            s.append(spec(f'{nom} : erreur, la proposition {i + 1}', vi, v, 'incorrect', [str(i)]))
    s.append(spec(f'{nom} : réponse vide', vi, v, 'empty', ['']))
    return s


# =============================================================================================
# N1 — Point au-dessus, sur ou en dessous d'une courbe
# =============================================================================================

def n1_propositions(objet):
    return [f'$M$ est **au-dessus de** {objet}.', f'$M$ est **sur** {objet}.',
            f'$M$ est **en dessous de** {objet}.']


VERDICT = chaine('r', [(0, '**au-dessus de**'), (1, '**sur**')], '**en dessous de**')
COMPARE = chaine('r', [(0, 'plus grande que'), (1, 'égale à')], 'plus petite que')


def n1_etape_compare(fx, objet):
    return ('L\'ordonnée de $M$ est $ {{y0;d}} $, ' + COMPARE + ' $ ' + fx + ' $ : $M$ est ' +
            VERDICT + ' ' + objet + '. (On compare des **ordonnées** : l\'abscisse de $M$ ne sert qu\'à '
            'calculer $f(x)$.)')


def n1_v1():
    stmt = ('La droite $d$ est tracée dans le repère ci-dessous ; elle passe par les points $A$ et $B$.\n\n'
            '```courbe\nx: -6 ; 6\ny: -6 ; 6\ngrille: 1 ; 1\n'
            'f(x) = ({{m}})*x+({{p}})   bleu   nom=d\n'
            'points: A(0 ; {{p}}), B(1 ; {{yB}})\ntaille: moyenne\n'
            'description: Droite d tracée dans un repère gradué de 1 en 1, passant par les points A et B.\n```\n\n'
            'Le point $M({{x0}}\\,;\\,{{y0}})$ est hors du cadre. Où est-il par rapport à la droite $d$ ?\n\n' +
            bloc_choix(*n1_propositions('la droite $d$'), melanger=False))
    variables = [var('m', '1..3;±'), var('p', '-4..4'), var('x0', '20..100;±'), var('r', '0..2'),
                 var('yB', 'eval:m+p'), var('fx', 'eval:m*x0+p'), var('y0', 'eval:fx+1-r')]
    eq = 'y=' + coef('m', 'x') + cst('p')
    corrige = [
        'On lit l\'équation de $d$ : elle coupe l\'axe des ordonnées en $A(0 ; {{p}})$, donc $p={{p}}$ ; de $A$ '
        'à $B$, on avance de $1$ et on {{if:m>0|monte|descend}} de ${{eval:abs(m)}}$, donc $m={{m}}$. '
        'Équation de $d$ : $ ' + eq + ' $.',
        'Le point de $d$ qui a la même abscisse que $M$ : $y={{m}}\\times\\left({{x0}}\\right)' +
        '{{if:p!=0|{{p;+}}}}=' + couleur('{{fx}}') + '$.',
        n1_etape_compare('{{fx}}', 'la droite $d$')]
    hint = ('Le point $M$ est hors du cadre : ne le cherche pas sur le dessin. Écris d\'abord l\'équation de '
            '$d$, puis demande-toi quelle ordonnée a le point de $d$ qui a la même abscisse que $M$.')
    return variation(stmt, variables, [{'expectedAnswer': '{{r}}'}], corrige, hint, ['abs(m+p) <= 5'])


def n1_v2():
    stmt = ('La droite $d$ a pour équation $ y=' + '{{if:n<0|-}}\\dfrac{ {{eval:abs(n)}} }{ {{q}} }x' +
            cst('p') + ' $.\n\n'
            'Le point $M({{x0}}\\,;\\,{{y0}})$ est-il au-dessus de la droite $d$, sur la droite $d$ ou '
            'en dessous de la droite $d$ ?\n\n' + bloc_choix(*n1_propositions('la droite $d$'), melanger=False))
    variables = [var('n', '1..9;±'), var('q', '2..5'), var('kk', '4..50'), var('sg', '1|-1'),
                 var('p', '-4..4'), var('r', '0..2'), var('x0', 'eval:sg*q*kk'),
                 var('fx', 'eval:n*sg*kk+p'), var('y0', 'eval:fx+1-r')]
    corrige = [
        'Le point de $d$ qui a la même abscisse que $M$ a pour ordonnée '
        '$y={{if:n<0|-}}\\dfrac{ {{eval:abs(n)}} }{ {{q}} }\\times\\left({{x0}}\\right)' +
        '{{if:p!=0|{{p;+}}}}=' + couleur('{{fx}}') + '$ (on simplifie d\'abord par ${{q}}$).',
        n1_etape_compare('{{fx}}', 'la droite $d$')]
    hint = ('Calcule l\'ordonnée du point de $d$ qui a la même abscisse que $M$, puis compare-la à celle '
            'de $M$. Une pente fractionnaire se calcule bien quand on simplifie par le dénominateur.')
    return variation(stmt, variables, [{'expectedAnswer': '{{r}}'}], corrige, hint,
                     ['gcd(abs(n), q) == 1', 'q*kk >= 20', 'q*kk <= 100'])


def n1_v3():
    f_expr = ('{{if:k==0|' + coef('a', 'x^2') + '|\\dfrac{ {{a}} }{x}}}' + cst('c'))
    stmt = ('Soit $f$ la fonction définie par $f(x)=' + f_expr + '$' +
            '{{if:k==1| (pour $x\\neq 0$)|}}' + ', et $\\mathcal{C}$ sa courbe représentative.\n\n'
            'Le point $M({{x0;d}}\\,;\\,{{y0;d}})$ est-il au-dessus de la courbe $\\mathcal{C}$, sur '
            'la courbe $\\mathcal{C}$ ou en dessous ?\n\n' +
            bloc_choix(*n1_propositions('la courbe $\\mathcal{C}$'), melanger=False))
    variables = [var('k', '0..1'), var('a', '1..4;±'), var('c', '1..5;±'), var('s', '1..8'),
                 var('sg', '1|-1'), var('r', '0..2'), var('x0', 'eval:sg*s/2'),
                 var('fx', 'eval:(1-k)*(a*s*s/4+c)+k*(2*a*sg/s+c)'), var('y0', 'eval:fx+1-r')]
    calcul = ('{{if:k==0|f({{x0;d}})={{a}}\\times\\left({{x0;d}}\\right)^2{{c;+}}|'
              'f({{x0;d}})=\\dfrac{ {{a}} }{ {{x0;d}} }{{c;+}}}}=' + couleur('{{fx;d}}'))
    corrige = [
        'Pour situer $M$ par rapport à $\\mathcal{C}$, on compare l\'ordonnée de $M$ à $f(x)$, où $x$ est '
        'l\'abscisse de $M$ : c\'est l\'ordonnée du point de $\\mathcal{C}$ qui a la même abscisse.',
        'On calcule : $' + calcul + '$.',
        n1_etape_compare('{{fx;d}}', 'la courbe $\\mathcal{C}$')]
    hint = ('Calcule $f$ de l\'abscisse de $M$ : c\'est l\'ordonnée du point de la courbe qui a cette '
            'abscisse. Attention au signe quand l\'abscisse est négative. Compare ensuite cette valeur à '
            'l\'ordonnée de $M$.')
    return variation(stmt, variables, [{'expectedAnswer': '{{r}}'}], corrige, hint,
                     ['k == 0 or mod(2*abs(a), s) == 0'])


def n1():
    vs = [n1_v1(), n1_v2(), n1_v3()]

    # --- énumération des tirages permis : valeurs exactes, fenêtre, simplicité
    nb1 = nb2 = nb3 = 0
    for m in [x for x in range(-3, 4) if x]:
        for p in range(-4, 5):
            if abs(m + p) <= 5:
                assert abs(p) <= 4 and abs(m + p) <= 6
                nb1 += 1
    for n in [x for x in range(-9, 10) if x]:
        for q in range(2, 6):
            if gcd(abs(n), q) != 1:
                continue
            for kk in range(4, 51):
                if 20 <= q * kk <= 100:
                    nb2 += 1  # f(x0) = n * sg * kk + p : entier
    for k in (0, 1):
        for a in [x for x in range(-4, 5) if x]:
            for s in range(1, 9):
                if k == 1 and (2 * abs(a)) % s != 0:
                    continue
                nb3 += 1
                fx = Fr(a * s * s, 4) if k == 0 else Fr(2 * a, s)
                assert (fx * 4).denominator == 1, (k, a, s)  # décimal exact (au plus deux décimales)
    print(f'N1 : tirages permis (hors p, c, signes, r) v1 {nb1}, v2 {nb2}, v3 {nb3}')

    def v1(m, p, x0, r):
        fx = m * x0 + p
        return {'m': m, 'p': p, 'x0': x0, 'r': r, 'yB': m + p, 'fx': fx, 'y0': fx + 1 - r}

    def v2(n, q, kk, sg, p, r):
        fx = n * sg * kk + p
        return {'n': n, 'q': q, 'kk': kk, 'sg': sg, 'p': p, 'r': r, 'x0': sg * q * kk, 'fx': fx,
                'y0': fx + 1 - r}

    def v3(k, a, c, s, sg, r):
        fx = (Fr(a * s * s, 4) if k == 0 else Fr(2 * a * sg, s)) + c
        return {'k': k, 'a': a, 'c': c, 's': s, 'sg': sg, 'r': r, 'x0': Fr(sg * s, 2),
                'fx': fx, 'y0': fx + 1 - r}

    specs = []
    for m, p, x0, r in ((2, -1, 60, 0), (-3, 4, -40, 1), (1, 0, -25, 2), (-2, -3, 100, 0), (3, -4, -20, 2)):
        v = {k: num(x) for k, x in v1(m, p, x0, r).items()}
        specs += specs_choix(0, v, f'Droite y = {m}x + {p}, x = {x0}', r, 3)
    for n, q, kk, sg, p, r in ((3, 2, 20, 1, -2, 1), (-1, 3, 10, -1, 4, 0), (4, 5, 15, 1, 0, 2),
                               (-5, 4, 8, -1, 3, 2), (7, 2, 10, 1, 1, 0)):
        v = {k: num(x) for k, x in v2(n, q, kk, sg, p, r).items()}
        specs += specs_choix(1, v, f'Pente {n}/{q}, x = {sg * q * kk}', r, 3)
    for k, a, c, s, sg, r in ((0, 2, -3, 4, 1, 0), (0, -1, 5, 3, -1, 1), (0, 3, 2, 1, -1, 2),
                              (1, 2, -1, 4, 1, 2), (1, -3, 4, 6, -1, 0), (1, 4, 1, 2, -1, 1)):
        v = {x: num(y) for x, y in v3(k, a, c, s, sg, r).items()}
        nom = 'Parabole' if k == 0 else 'Hyperbole'
        specs += specs_choix(2, v, f'{nom} a={a}, c={c}, x={num(Fr(sg * s, 2))}', r, 3)
    ecrire('n1-dessus-sur-dessous-courbe', modele(
        "Point au-dessus, sur ou en dessous d'une courbe",
        "Situer un point par rapport à une droite (tracée, ou donnée par son équation) ou à une courbe "
        "(parabole, hyperbole) en comparant son ordonnée à f(x) : au-dessus, sur ou en dessous.",
        ['2'], 45, '2-331', vs, specs))


# =============================================================================================
# N2 — Reconnaître la famille d'une courbe
# =============================================================================================

# Expression LaTeX (avec `if`) de chaque famille, dans l'ordre d'origine
EXPR = ['f(x)=' + coef('a1', 'x') + cst('b1'),
        'f(x)=' + coef('a2', '') + '{{if:h2==0|x^2|\\left(x{{hn;+}}\\right)^2}}' + cst('k2'),
        'f(x)=\\dfrac{ {{a3}} }{x}',
        'f(x)={{if:s4<0|-}}\\dfrac{x^3}{ {{d4}} }']
# Expression en syntaxe du bloc courbe
COURBE = ['({{a1}})*x+({{b1}})', '({{a2}})*(x-({{h2}}))^2+({{k2}})', '({{a3}})/x', '({{s4}})*x^3/{{d4}}']
FAMILLES = ['**droite**', '**parabole**', '**hyperbole**', '**courbe de la fonction cube**']
PARAMS = [var('a1', '1..2;±'), var('b1', '-3..3'), var('a2', '1..2;±'), var('h2', '-2..2'),
          var('k2', '-3..3'), var('hn', 'eval:-h2'), var('a3', '1..4;±'), var('s4', '1|-1'),
          var('d4', '2|4')]
COND_PARABOLE = 'abs(a2) == 1 or a2*k2 <= 0'

# Ce qui reconnaît chaque famille : dit dans la correction, sans nombre du tirage
FORMES = ['une **droite**',
          'une **parabole** (en forme de U, ou de U renversé), symétrique par rapport à une droite verticale',
          'une **hyperbole** : deux branches séparées, de part et d\'autre de l\'axe des ordonnées, qui '
          's\'approchent des axes sans les couper',
          'une courbe en **S** étiré, qui passe par l\'origine et la traverse']
NATURES = ['c\'est la courbe d\'une fonction **affine** $x\\mapsto ax+b$',
           'c\'est la courbe d\'une fonction de la forme $x\\mapsto a(x-h)^2+k$',
           'c\'est la courbe de $x\\mapsto \\dfrac{a}{x}$',
           'c\'est la courbe de $x\\mapsto ax^3$']
SIGNES = [f + ' : ' + n for f, n in zip(FORMES, NATURES)]


def n2_v1():
    f = chaine('fam', [(j, COURBE[j]) for j in range(3)], COURBE[3])
    stmt = ('Voici la courbe représentative d\'une fonction $f$.\n\n'
            '```courbe\nx: -6 ; 6\ny: -6 ; 6\ngrille: 1 ; 1\nf(x) = ' + f + '   bleu   nom=C_f\n'
            'taille: moyenne\n'
            'description: Courbe représentative de la fonction f dans un repère gradué de 1 en 1.\n```\n\n'
            'Quelle expression est celle de $f(x)$ ?\n\n' +
            bloc_choix(*['$ ' + e + ' $' for e in EXPR]))
    variables = [var('fam', '0..3')] + PARAMS
    expr = chaine('fam', [(j, '$ ' + EXPR[j] + ' $') for j in range(3)], '$ ' + EXPR[3] + ' $')
    signe = chaine('fam', [(j, SIGNES[j]) for j in range(3)], SIGNES[3])
    corrige = [
        'La courbe est ' + signe + '.',
        'La bonne expression est donc ' + expr + '.',
        'Les trois autres expressions ont une autre famille de courbe : une expression de la forme '
        '$ax+b$ donne une droite, $a(x-h)^2+k$ une parabole, $\\dfrac{a}{x}$ une hyperbole, $ax^3$ une '
        'courbe en S. Ce sont **les formes** qui permettent de reconnaître la famille, pas les nombres.']
    hint = ('Avant de regarder les nombres, regarde la forme de la courbe : une droite, une courbe en U, '
            'deux branches séparées ou une courbe en S ? Associe cette forme à l\'écriture de $f(x)$.')
    return variation(stmt, variables, [{'expectedAnswer': '{{fam}}'}], corrige, hint, [COND_PARABOLE])


def etiquette(j):
    """Nom de la courbe de la famille j : `C_{l_j + 1}` ; couleur selon ce nom."""
    return 'l' + str(j)


def n2_v2():
    lignes = []
    for j, nomf in enumerate('uvwz'):
        coul = chaine('l' + str(j), [(0, 'bleu'), (1, 'rouge'), (2, 'vert')], 'orange')
        lignes.append(f'{nomf}(x) = ' + COURBE[j] + '   ' + coul + '   nom=C_{{n' + str(j) + '}}')
    expr = chaine('fam', [(j, '$ ' + EXPR[j] + ' $') for j in range(3)], '$ ' + EXPR[3] + ' $')
    stmt = ('Voici quatre courbes tracées dans le même repère.\n\n'
            '```courbe\nx: -6 ; 6\ny: -6 ; 6\ngrille: 1 ; 1\n' + '\n'.join(lignes) + '\ntaille: moyenne\n'
            'description: Quatre courbes de couleurs différentes, nommées C_1 à C_4, tracées dans un repère '
            'gradué de 1 en 1.\n```\n\n'
            'Quelle courbe est la représentation graphique de la fonction $f$ définie par ' + expr + ' ?\n\n' +
            bloc_choix('$C_1$', '$C_2$', '$C_3$', '$C_4$', melanger=False))
    variables = [var('fam', '0..3'), var('p', '0..3'), var('q', '0..1')] + PARAMS
    for j in range(4):
        variables.append(var('l' + str(j), f'eval:mod(p+{j}*(1+2*q),4)'))
    for j in range(4):
        variables.append(var('n' + str(j), f'eval:l{j}+1'))
    variables += [var('ok', 'eval:mod(p+fam*(1+2*q),4)'), var('okn', 'eval:ok+1')]
    forme = chaine('fam', [(j, FORMES[j]) for j in range(3)], FORMES[3])
    corrige = [
        'La fonction $f$ est de la forme ' + chaine('fam', [(0, '$ax+b$'), (1, '$a(x-h)^2+k$'),
                                                              (2, '$\\dfrac{a}{x}$')], '$ax^3$') +
        ' : sa courbe est ' + forme + '.',
        'Parmi les quatre tracés, c\'est $' + couleur('C_{ {{okn}} }') + '$ qui a cette forme. Les '
        'trois autres tracés sont de familles différentes : les quatre courbes sont une droite, une '
        'parabole, une hyperbole et une courbe en S.']
    hint = ('Pour chaque tracé, repère sa forme : une droite, une courbe en U, deux branches séparées '
            'ou une courbe en S. Demande-toi laquelle correspond à l\'écriture de $f(x)$.')
    return variation(stmt, variables, [{'expectedAnswer': '{{ok}}'}], corrige, hint, [COND_PARABOLE])


# ---- contrôle exhaustif des tracés -------------------------------------------------------------

W = 6
XS = [-W + i * 0.02 for i in range(int(2 * W / 0.02) + 1)]


def courbes():
    """Toutes les courbes permises par famille : (paramètres, fonction)."""
    lig = [((a, b), (lambda x, a=a, b=b: a * x + b)) for a in (-2, -1, 1, 2) for b in range(-3, 4)]
    par = [((a, h, k), (lambda x, a=a, h=h, k=k: a * (x - h) ** 2 + k))
           for a in (-2, -1, 1, 2) for h in range(-2, 3) for k in range(-3, 4) if abs(a) == 1 or a * k <= 0]
    hyp = [((a,), (lambda x, a=a: a / x if abs(x) > 1e-9 else None)) for a in (-4, -3, -2, -1, 1, 2, 3, 4)]
    cub = [((s, d), (lambda x, s=s, d=d: s * x ** 3 / d)) for s in (1, -1) for d in (2, 4)]
    return [lig, par, hyp, cub]


def visible(f):
    n = 0
    for x in XS:
        y = f(x)
        if y is not None and abs(y) <= W:
            n += 1
    return n / len(XS)


def recouvrement(f, g, tol=0.35):
    n = 0
    for x in XS:
        y, z = f(x), g(x)
        if y is None or z is None:
            continue
        if abs(y) <= W and abs(z) <= W and abs(y - z) < tol:
            n += 1
    return n / len(XS)


def controle_trace():
    fam = courbes()
    pire_vis = min(visible(f) for c in fam for _, f in c)
    assert pire_vis >= 0.2, pire_vis
    pire_rec = 0
    for i in range(4):
        for j in range(i + 1, 4):
            for _, f in fam[i]:
                for _, g in fam[j]:
                    pire_rec = max(pire_rec, recouvrement(f, g))
    assert pire_rec <= 0.16, pire_rec
    print(f'N2 : part la plus basse de la courbe dans la fenêtre {pire_vis:.0%}, plus fort recouvrement '
          f'de deux courbes {pire_rec:.0%} (toutes paires de paramètres permis)')


def n2():
    controle_trace()
    vs = [n2_v1(), n2_v2()]

    def base(fam, a1, b1, a2, h2, k2, a3, s4, d4):
        assert abs(a2) == 1 or a2 * k2 <= 0
        return {'fam': fam, 'a1': a1, 'b1': b1, 'a2': a2, 'h2': h2, 'k2': k2, 'hn': -h2, 'a3': a3,
                's4': s4, 'd4': d4}

    specs = []
    tirages1 = [(0, 2, -1, 1, 0, -2, 3, 1, 2), (1, -1, 2, 1, 1, -2, -2, -1, 4), (2, 1, 0, -2, -1, 2, 4, 1, 2),
                (3, -2, 3, -1, 2, 1, 1, -1, 4), (2, -2, 1, 2, 0, -3, -3, 1, 4), (0, -1, 0, -1, 0, 2, 2, 1, 2),
                (1, 2, -2, 2, 2, -1, 1, 1, 2)]
    noms = ['droite', 'parabole', 'hyperbole', 'cubique']
    for t in tirages1:
        v = base(*t)
        extra = ' (décroissante)' if t[0] == 0 and t[1] < 0 else ''
        if t[0] == 2 and t[6] < 0:
            extra = ' (a < 0)'
        specs += specs_choix(0, v, f'Courbe tracée : {noms[t[0]]}{extra}', t[0], 4)
    for fam, p, q, t in ((0, 0, 0, (2, -1, 1, 0, -2, 3, 1, 2)), (1, 1, 1, (-1, 2, -1, 1, 2, -2, -1, 4)),
                         (2, 2, 0, (1, 0, -2, -1, 2, -3, 1, 2)), (3, 3, 1, (-2, 3, 1, 2, -1, 4, -1, 4)),
                         (3, 1, 0, (1, 1, 2, 0, -2, 2, 1, 2)), (1, 2, 1, (2, -2, -2, 1, 3, -4, 1, 4))):
        v = base(fam, *t)
        l = [(p + j * (1 + 2 * q)) % 4 for j in range(4)]
        assert sorted(l) == [0, 1, 2, 3]
        v.update({'p': p, 'q': q})
        for j in range(4):
            v['l' + str(j)] = l[j]
            v['n' + str(j)] = l[j] + 1
        v['ok'] = l[fam]
        v['okn'] = l[fam] + 1
        specs += specs_choix(1, v, f'Expression {noms[fam]}, rotation {p}, inversion {q}', l[fam], 4)
    ecrire('n2-famille-d-une-courbe', modele(
        "Reconnaître la famille d'une courbe",
        "Reconnaître la forme d'une courbe de fonction (droite, parabole, hyperbole, courbe en S) : "
        "choisir l'expression d'une courbe tracée parmi quatre, ou la courbe d'une expression parmi "
        "quatre tracés.",
        ['2'], 30, '2-327', vs, specs))


n1()
n2()
