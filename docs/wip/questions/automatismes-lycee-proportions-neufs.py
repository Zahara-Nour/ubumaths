"""Écrit N1 (2de), N2 et N3 (4e) du chantier automatismes-lycee-proportions dans
scripts/questions/automatismes-lycee-proportions-neufs/ (brouillons, jamais publiés par ce script).

Fiches validées par David (docs/archive/wip/automatismes-lycee-proportions/automatismes-lycee-proportions-fiches.md, § Modèles neufs).
N1 : grades ["2"] ; N2 et N3 : grades ["4"]. Niveau 1, ni theme, ni domain, ni subdomain, ni id.
Réglages du modèle fixés dès la création (couvrir-un-niveau.md § 3 bis) : titre, description,
grades, level, delay, status « draft ».

Règles suivies (couvrir-un-niveau.md § 5) : un coup de pouce par variation, qui ne donne jamais la
réponse ; chaque variation a ses `testSpecs` (juste, erreurs typiques refusées, réponse partielle).
Les trois modèles sont des cases choix : il n'y a pas d'`expectedErrors` à écrire (les mauvais
choix SONT les erreurs prévues : chacun a sa spec `incorrect`).

Décisions et pièges :
- Tirages à unique plus grand / plus petit : les valeurs comparées sont toutes distinctes
  (conditions deux à deux) ; la bonne réponse est calculée avec un `{{if:x==m|0|…}}` (m = max ou
  min des valeurs, donc un seul `if` vrai). Les choix sont mélangés par défaut : la bonne réponse
  est l'indice d'ORIGINE (celui écrit dans le bloc), jamais la position affichée.
- N1 v1 / v2 : seules les parts qui tombent « juste » en pourcentage entier sont tirées (un dixième,
  un cinquième, un quart, trois dixièmes, deux cinquièmes, la moitié, trois cinquièmes) : le reste
  est alors un pourcentage entier, que la correction peut écrire sans arrondi. « Un tiers » est
  donc absent (le reste ne serait plus décimal) : écart à la fiche, à trancher.
  Le reste vaut au moins 5 %. Les prénoms gardent leur forme d'écriture (Léa : fraction, Hugo :
  pourcentage, Inès : fraction, Karim : le reste) ; l'ordre affiché est mélangé.
- N1 v3 : TROIS classes (« k sur n », « p % », « les a/b ») et non deux : à deux choix, un élève
  qui devine a une chance sur deux. Écart à la fiche, à trancher. Effectifs 20, 25, 40, 50 :
  100k/n est décimal exact (pas de flottant approximé, l'égalité éventuelle serait vue).
- N2 : écritures justes toutes équivalentes à p × N / 100 (fractions, décimal, raccourci). Le piège
  N / p vaut une écriture JUSTE quand p = 10 (N/10) : condition `t == 2 or p != 10`.
  v1 : p multiple de 5 (on ne calcule pas : « 35 % de 240 » n'est jamais calculé). v2 : p parmi
  1, 10, 20, 25, 50 (bornes de 4-056 : a = 100, 50, 25, 10, 1 et « 20 % de 120 » ; 75 % hors bornes).
- N3 : résultats = demi-entiers h/2 (h de 36 à 48), écrits par 50 % de h, 25 % de 2h, 10 % de 5h et,
  sur la 4e ligne, 1 % de 50h ou 20 % de 5h/2 (h pair : quantité entière) : écart d'au moins 0,5
  entre deux résultats, valeurs toutes distinctes, calcul mental par ÷2, ÷4, ÷10 et ÷100 ou ÷5.
  Pas de 5 % (hors bornes de 4-056). 20 % ajouté sur la décision de David du 2026-11-30.

Usage : python3 docs/wip/questions/automatismes-lycee-proportions-neufs.py
"""
import json
import os

DOSSIER = 'scripts/questions/automatismes-lycee-proportions-neufs'


# =============================================================================================
# Outils
# =============================================================================================

def spec(desc, vi, variables_, status, answers):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in variables_.items()},
            'expected': {'status': status}, 'answers': answers}


def modele(title, description, grades, delay, variations, specs):
    return {'title': title, 'description': description, 'grades': grades, 'level': 1,
            'delay': delay, 'status': 'draft', 'variations': variations, 'testSpecs': specs}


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


def choix_de(noms_vars, cible, rangs=None):
    """Indice d'origine de la valeur égale à `cible` (unique) : `{{if:x==m|0|{{if:y==m|1|…}}}}`."""
    return chaine_indices([(v, i) for i, v in enumerate(noms_vars)], cible)


def chaine_indices(paires, cible):
    s = str(paires[-1][1])
    for v, i in reversed(paires[:-1]):
        s = '{{if:' + v + '==' + cible + '|' + str(i) + '|' + s + '}}'
    return s


def bloc_choix(*items, plusieurs=False):
    lignes = ['```choix']
    if plusieurs:
        lignes.append('plusieurs: oui')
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


# =============================================================================================
# N1 — Comparer des proportions écrites sous des formes différentes (2de)
# =============================================================================================

MOTS = {10: 'un dixième', 20: 'un cinquième', 25: 'un quart', 30: 'trois dixièmes',
        40: 'deux cinquièmes', 50: 'la moitié', 60: 'trois cinquièmes'}
MOTS_TABLE = [(k, v) for k, v in MOTS.items()]
PARTS = '10|20|25|30|40|50|60'
NOMS = ['Léa', 'Hugo', 'Inès', 'Karim']


def n1_election(plus):
    """v1 (plus = True : le plus de voix) et v2 (le moins)."""
    ext = 'm' if plus else 'n'          # m = maximum, n = minimum
    qui = 'le plus' if plus else 'le moins'
    stmt = ('Quatre candidats se présentent à une élection. Léa obtient ' + chaine('w', MOTS_TABLE) +
            ' des voix, Hugo $ {{q}}\\,\\% $ des voix, Inès ' + chaine('u', MOTS_TABLE) +
            ' des voix, et Karim obtient le reste.\n\nQui a eu ' + qui + ' de voix ?\n\n' +
            bloc_choix(*NOMS))
    variables = [var('w', PARTS), var('u', PARTS), var('q', '10..45'),
                 var('r', 'eval:100-w-u-q'),
                 var('m', 'eval:max(max(w,q),max(u,r))'), var('n', 'eval:min(min(w,q),min(u,r))')]
    conditions = ['w != u', 'w != q', 'u != q', 'r >= 5', 'r != w', 'r != q', 'r != u']
    gagnant = chaine_indices([('w', 0), ('q', 1), ('u', 2), ('r', 3)], ext)
    nom_gagnant = chaine_indices([('w', 'Léa'), ('q', 'Hugo'), ('u', 'Inès'), ('r', 'Karim')], ext)
    corrige = [
        'Pour comparer, on écrit toutes les parts sous la même forme, par exemple en pourcentages : '
        'Léa a ' + chaine('w', [(k, '$' + str(k) + '\\,\\%$') for k in MOTS]) + ', Hugo a $ {{q}}\\,\\% $, '
        'Inès a ' + chaine('u', [(k, '$' + str(k) + '\\,\\%$') for k in MOTS]) + '.',
        'Le reste de Karim est ce qui manque pour atteindre $100\\,\\%$ : '
        '$$ 100-{{w}}-{{u}}-{{q}}=' + couleur('{{r}}\\,\\%') + ' $$',
        'Le candidat qui a ' + qui + ' de voix est $' + couleur('\\text{' + nom_gagnant + '}') +
        '$, avec $' + couleur('{{' + ext + '}}\\,\\%') + '$ des voix.']
    return variation(
        stmt, variables, [{'expectedAnswer': gagnant}], corrige,
        'Écris chaque part sous la même forme (des pourcentages, par exemple), sans oublier celle '
        'du candidat dont l\'énoncé ne donne pas la part : elle se déduit des autres.',
        conditions)


def n1_classes():
    stmt = ('Dans chacune de trois classes, on regarde la proportion de filles.\n\n'
            '- Dans la classe A, il y a $ {{k}} $ filles sur $ {{n}} $ élèves.\n'
            '- Dans la classe B, il y a $ {{p}}\\,\\% $ de filles.\n'
            '- Dans la classe C, les $ \\dfrac{ {{a}} }{ {{b}} } $ des élèves sont des filles.\n\n'
            'Quelle classe a la plus grande proportion de filles ?\n\n' +
            bloc_choix('la classe A', 'la classe B', 'la classe C'))
    # k et a tirés entre le quart et les trois quarts de n et b (bornes exclues) : tirés sans lien
    # avec n et b, un tirage sur 80 ne passait pas les conditions (revue du lot).
    variables = [var('n', '20|25|40|50'),
                 var('k', '{{eval:floor(n/4)+1}}..{{eval:floor((3*n-1)/4)}}'), var('pp', '6..14'),
                 var('p', 'eval:5*pp'), var('b', '5|8|10|20'),
                 var('a', '{{eval:floor(b/4)+1}}..{{eval:floor((3*b-1)/4)}}'),
                 var('va', 'eval:100*k/n'), var('vc', 'eval:100*a/b'),
                 var('m', 'eval:max(max(va,p),vc)')]
    conditions = ['4*k > n', '4*k < 3*n', '4*a > b', '4*a < 3*b', 'gcd(a,b) = 1',
                  'va != p', 'va != vc', 'p != vc']
    gagnant = chaine_indices([('va', 0), ('p', 1), ('vc', 2)], 'm')
    nom = chaine_indices([('va', 'A'), ('p', 'B'), ('vc', 'C')], 'm')
    corrige = [
        'Pour comparer, on écrit chaque proportion en pourcentage.',
        '$$ \\text{Classe A : } \\dfrac{ {{k}} }{ {{n}} }={{eval:va;d}}\\,\\% $$',
        '$$ \\text{Classe B : } {{p}}\\,\\% \\qquad \\text{Classe C : } \\dfrac{ {{a}} }{ {{b}} }='
        '{{eval:vc;d}}\\,\\% $$',
        'La plus grande proportion est celle de la classe $' + couleur('\\text{' + nom + '}') + '$.']
    return variation(
        stmt, variables, [{'expectedAnswer': gagnant}], corrige,
        'Écris les trois proportions sous la même forme (des pourcentages, par exemple) avant de '
        'les comparer : une fraction se passe en pourcentage en la ramenant à un dénominateur égal à $100$.',
        conditions)


def n1():
    vs = [n1_election(True), n1_election(False), n1_classes()]
    specs = []
    # v1 / v2 : w=25 (Léa), q=20 (Hugo), u=40 (Inès), r=15 (Karim)
    for vi, ext, bon, erreurs in ((0, 'max', 2, ((0, 'Léa : un quart, le dénominateur le plus petit pris pour le plus grand'),
                                                (1, 'Hugo : le seul pourcentage écrit pris pour le plus grand'),
                                                (3, 'Karim : le reste oublié ou pris pour grand'))),
                                  (1, 'min', 3, ((0, 'Léa : un quart pris pour la plus petite part'),
                                                (1, 'Hugo : le pourcentage pris pour le plus petit'),
                                                (2, 'Inès : la fraction deux cinquièmes prise pour la plus petite')))):
        v = {'w': 25, 'u': 40, 'q': 20, 'r': 15, 'm': 40, 'n': 15}
        specs.append(spec(f'25 %, 20 %, 40 %, reste 15 % : {ext}', vi, v, 'correct', [str(bon)]))
        for idx, nom in erreurs:
            specs.append(spec(f'Erreur : {nom}', vi, v, 'incorrect', [str(idx)]))
    # un autre tirage : le reste gagne le plus grand (w=10, u=20, q=12, r=58), Léa le plus petit
    v = {'w': 10, 'u': 20, 'q': 12, 'r': 58, 'm': 58, 'n': 10}
    specs += [spec('10 %, 12 %, 20 %, reste 58 % : le plus grand = Karim', 0, v, 'correct', ['3']),
              spec('10 %, 12 %, 20 %, reste 58 % : le plus petit = Léa', 1, v, 'correct', ['0']),
              spec('Réponse vide : rien de coché', 0, v, 'empty', [''])]
    # v3 : A 12/25 = 48 %, B 45 %, C 3/8 = 37,5 % : A
    v = {'n': 25, 'k': 12, 'pp': 9, 'p': 45, 'b': 8, 'a': 3, 'va': 48, 'vc': 37.5, 'm': 48}
    specs += [spec('12 sur 25 (48 %) contre 45 % et 3/8 : la classe A', 2, v, 'correct', ['0']),
              spec('Erreur : la classe B (le seul pourcentage)', 2, v, 'incorrect', ['1']),
              spec('Erreur : la classe C (le plus petit dénominateur plus grand)', 2, v, 'incorrect', ['2'])]
    v = {'n': 20, 'k': 9, 'pp': 11, 'p': 55, 'b': 8, 'a': 5, 'va': 45, 'vc': 62.5, 'm': 62.5}
    specs += [spec('9 sur 20 (45 %) contre 55 % et 5/8 (62,5 %) : la classe C', 2, v, 'correct', ['2']),
              spec('Erreur : la classe A (plus de filles en effectif ?)', 2, v, 'incorrect', ['0']),
              spec('Erreur : la classe B', 2, v, 'incorrect', ['1'])]
    ecrire('n1-comparer-proportions', modele(
        'Comparer des proportions écrites sous des formes différentes',
        "Comparer des proportions données en fraction (en mots), en pourcentage, en « k sur n » ou "
        "comme le reste : qui a le plus (le moins) de voix, quelle classe a la plus grande proportion.",
        ['2'], 45, vs, specs))


# =============================================================================================
# N2 — Reconnaître les calculs qui donnent p % de N (4e)
# =============================================================================================

def corrige_n2(raccourci):
    return [
        'Prendre $ {{p}}\\,\\% $ d\'une quantité, c\'est en prendre $ {{p}} $ centièmes : on la '
        'multiplie par $\\dfrac{ {{p}} }{100}$, ou on la multiplie par $ {{p}} $ puis on divise par $100$.',
        raccourci]


def n2_v1():
    d = '\\dfrac{ {{N}} }{ {{p}} }'
    items = ['$ \\dfrac{ {{p}}\\times{{N}} }{100} $',
             '$ \\dfrac{ {{p}} }{100}\\times{{N}} $',
             '$ {{eval:p/100;d}}\\times{{N}} $',
             '$ {{if:t==1|\\dfrac{ {{N}} }{ {{p}} }|\\dfrac{ {{N}}\\times100 }{ {{p}} }}} $',
             '$ {{p}}\\times{{N}}\\times0{,}1 $']
    stmt = ('Quelles écritures donnent $ {{p}}\\,\\% $ de $ {{N}} $ ? Coche toutes les bonnes '
            'écritures (sans les calculer).\n\n' + bloc_choix(*items, plusieurs=True))
    return variation(
        stmt,
        [var('pp', '1..19'), var('p', 'eval:5*pp'), var('n', '6..30'), var('N', 'eval:20*n'),
         var('t', '1..2')],
        [{'expectedAnswer': '0;1;2'}],
        corrige_n2('Les trois premières écritures sont justes. Les deux dernières ne le sont pas : '
                   'elles divisent par le taux (ou multiplient par $100$ avant de le diviser), ou '
                   'multiplient par $0{,}1$ au lieu de diviser par $100$.'),
        'Prendre un pourcentage d\'une quantité, c\'est la multiplier par une fraction de '
        'dénominateur $100$. Pour chaque écriture, demande-toi si elle revient à cela.',
        conditions=['t == 2 or p != 10'])


# raccourci et fausses écritures de v2, par taux
V2 = {1: ('\\dfrac{ {{N}} }{100}', '0{,}01\\times{{N}}', '\\dfrac{ {{N}} }{10}', '0{,}1\\times{{N}}',
          'le centième'),
      10: ('\\dfrac{ {{N}} }{10}', '0{,}1\\times{{N}}', '\\dfrac{ {{N}} }{100}', '10\\times{{N}}',
           'le dixième'),
      20: ('\\dfrac{ {{N}} }{5}', '0{,}2\\times{{N}}', '\\dfrac{ {{N}} }{20}', '0{,}02\\times{{N}}',
           'le cinquième'),
      25: ('\\dfrac{ {{N}} }{4}', '0{,}25\\times{{N}}', '\\dfrac{ {{N}} }{25}', '0{,}4\\times{{N}}',
           'le quart'),
      50: ('\\dfrac{ {{N}} }{2}', '0{,}5\\times{{N}}', '\\dfrac{ {{N}} }{50}', '0{,}05\\times{{N}}',
           'la moitié')}


def n2_v2():
    def col(i):
        return chaine('p', [(k, V2[k][i]) for k in V2])
    items = ['$ ' + col(0) + ' $', '$ ' + col(1) + ' $', '$ \\dfrac{ {{p}}\\times{{N}} }{100} $',
             '$ ' + col(2) + ' $', '$ ' + col(3) + ' $']
    stmt = ('Quelles écritures donnent $ {{p}}\\,\\% $ de $ {{N}} $ ? Coche toutes les bonnes '
            'écritures (sans les calculer).\n\n' + bloc_choix(*items, plusieurs=True))
    return variation(
        stmt,
        [var('p', '1|10|20|25|50'), var('n', '6..30'), var('N', 'eval:20*n')],
        [{'expectedAnswer': '0;1;2'}],
        corrige_n2('Pour ce taux, prendre ' + chaine('p', [(k, V2[k][4]) for k in V2]) +
                   ' de la quantité est un raccourci : les trois premières écritures donnent le même '
                   'résultat. Les deux autres ne multiplient pas la quantité par $\\dfrac{ {{p}} }{100}$.'),
        'Certains pourcentages se calculent par un raccourci (la moitié, le quart, le cinquième, le '
        'dixième, le centième). Pour chaque écriture, demande-toi si elle revient à multiplier par $\\dfrac{p}{100}$.')


def n2():
    vs = [n2_v1(), n2_v2()]
    specs = []
    v = {'pp': 7, 'p': 35, 'n': 12, 'N': 240, 't': 1}
    specs += [spec('35 % de 240 : les trois écritures justes', 0, v, 'correct', ['0;1;2']),
              spec('Erreur : N / p cochée en plus', 0, v, 'incorrect', ['0;1;2;3']),
              spec('Erreur : p × N × 0,1 cochée en plus', 0, v, 'incorrect', ['0;1;2;4']),
              spec('Erreur : seulement les deux fausses', 0, v, 'incorrect', ['3;4']),
              spec('Réponse partielle : deux écritures justes sur trois', 0, v, 'unoptimal_form', ['0;1'])]
    v = dict(v, p=45, pp=9, t=2, n=20, N=400)
    specs += [spec('45 % de 400 (N × 100 / p) : juste', 0, v, 'correct', ['0;1;2']),
              spec('Erreur : N × 100 / p cochée', 0, v, 'incorrect', ['0;1;2;3'])]
    for p, ns in ((25, 16), (1, 30), (50, 8), (20, 15)):
        v = {'p': p, 'n': ns, 'N': 20 * ns}
        specs += [spec(f'{p} % de {20 * ns} : raccourci, décimal et fraction', 1, v, 'correct', ['0;1;2']),
                  spec(f'{p} % : la première fausse cochée', 1, v, 'incorrect', ['0;1;2;3']),
                  spec(f'{p} % : la seconde fausse cochée', 1, v, 'incorrect', ['0;1;2;4'])]
    v = {'p': 10, 'n': 12, 'N': 240}
    specs += [spec('10 % de 240 : juste', 1, v, 'correct', ['0;1;2']),
              spec('10 % : le raccourci oublié (partiel)', 1, v, 'unoptimal_form', ['1;2'])]
    ecrire('n2-calculs-de-p-pourcent', modele(
        'Reconnaître les calculs qui donnent p % de N',
        "Cocher toutes les écritures qui donnent p % d'une quantité N, sans calculer : fractions, "
        "écriture décimale, raccourcis (moitié, quart, cinquième, dixième).",
        ['4'], 30, vs, specs))


# =============================================================================================
# N3 — Le plus grand (ou le plus petit) de quatre « p % de N » (4e)
# =============================================================================================

def n3_var(plus):
    ext = 'm' if plus else 'n'
    mot = 'plus grand' if plus else 'plus petit'
    items = ['$ 50\\,\\% $ de $ {{eval:x;d}} $', '$ 25\\,\\% $ de $ {{eval:2*y;d}} $',
             '$ 10\\,\\% $ de $ {{eval:5*z;d}} $', '$ {{r}}\\,\\% $ de $ {{eval:Q;d}} $']
    stmt = ('Sans calculatrice, lequel de ces quatre résultats est le ' + mot + ' ?\n\n' +
            bloc_choix(*items))
    # 4e ligne : 1 % de 50t ou 20 % de 5t/2 (t pair : quantité entière), résultat t/2 dans les deux cas
    variables = [var('x', '36..48'), var('y', '36..48'), var('z', '36..48'), var('t', '36..48'),
                 var('r', '1|20'), var('k4', 'eval:min(abs(r-1),1)'), var('Q', 'eval:t*(100-95*k4)/2'),
                 var('m', 'eval:max(max(x,y),max(z,t))'), var('n', 'eval:min(min(x,y),min(z,t))')]
    conditions = ['x != y', 'x != z', 'x != t', 'y != z', 'y != t', 'z != t', 'r == 1 or mod(t,2) == 0']
    gagnant = chaine_indices([('x', 0), ('y', 1), ('z', 2), ('t', 3)], ext)
    nom = chaine_indices([('x', '50\\,\\%\\text{ de } {{eval:x;d}}'), ('y', '25\\,\\%\\text{ de } {{eval:2*y;d}}'),
                          ('z', '10\\,\\%\\text{ de } {{eval:5*z;d}}'), ('t', '{{r}}\\,\\%\\text{ de } {{eval:Q;d}}')], ext)
    corrige = [
        '$50\\,\\%$ d\'un nombre en est la moitié, $25\\,\\%$ le quart, $20\\,\\%$ le cinquième, '
        '$10\\,\\%$ le dixième et $1\\,\\%$ le centième.',
        '$$ \\begin{array}{rcl} 50\\,\\%\\text{ de } {{eval:x;d}} & = & {{eval:x/2;d}} \\\\ '
        '25\\,\\%\\text{ de } {{eval:2*y;d}} & = & {{eval:y/2;d}} \\\\ '
        '10\\,\\%\\text{ de } {{eval:5*z;d}} & = & {{eval:z/2;d}} \\\\ '
        '{{r}}\\,\\%\\text{ de } {{eval:Q;d}} & = & {{eval:t/2;d}} \\end{array} $$',
        'Le ' + mot + ' résultat est celui de $' + couleur(nom) + '$.']
    return variation(
        stmt, variables, [{'expectedAnswer': gagnant}], corrige,
        'Les résultats sont proches : calcule-les tous. Pour chaque pourcentage, cherche un raccourci '
        '(la moitié, le quart, le cinquième, le dixième, le centième) plutôt que de multiplier.',
        conditions)


def n3():
    vs = [n3_var(True), n3_var(False)]
    specs = []
    # 20, 19, 22, 18,5 ; max = z (2), min = t (3)
    v = {'x': 40, 'y': 38, 'z': 44, 't': 37, 'r': 1, 'k4': 0, 'Q': 1850, 'm': 44, 'n': 37}
    specs += [spec('20 ; 19 ; 22 ; 18,5 : le plus grand = 10 % de 220', 0, v, 'correct', ['2']),
              spec('Erreur : le plus grand taux (50 %)', 0, v, 'incorrect', ['0']),
              spec('Erreur : la plus grande quantité (1 % de 1 850)', 0, v, 'incorrect', ['3']),
              spec('Erreur : 25 % de 76', 0, v, 'incorrect', ['1']),
              spec('20 ; 19 ; 22 ; 18,5 : le plus petit = 1 % de 1 850', 1, v, 'correct', ['3']),
              spec('Erreur : le plus grand taux (50 %) pris pour le plus petit résultat', 1, v, 'incorrect', ['0']),
              spec('Erreur : 10 % de 220 (le plus grand) pour le plus petit', 1, v, 'incorrect', ['2'])]
    v = {'x': 36, 'y': 47, 'z': 39, 't': 42, 'r': 1, 'k4': 0, 'Q': 2100, 'm': 47, 'n': 36}
    specs += [spec('18 ; 23,5 ; 19,5 ; 21 : le plus grand = 25 % de 94', 0, v, 'correct', ['1']),
              spec('18 ; 23,5 ; 19,5 ; 21 : le plus petit = 50 % de 36', 1, v, 'correct', ['0']),
              spec('Réponse vide : rien de coché', 0, v, 'empty', [''])]
    # 4e ligne à 20 % : 20 % de 115 = 23 (t = 46) ; 19 ; 18 ; 22 ; 23 → max = 20 % de 115, min = 25 % de 72
    v = {'x': 38, 'y': 36, 'z': 44, 't': 46, 'r': 20, 'k4': 1, 'Q': 115, 'm': 46, 'n': 36}
    specs += [spec('19 ; 18 ; 22 ; 23 : le plus grand = 20 % de 115', 0, v, 'correct', ['3']),
              spec('Erreur : 10 % de 220 pour le plus grand', 0, v, 'incorrect', ['2']),
              spec('19 ; 18 ; 22 ; 23 : le plus petit = 25 % de 72', 1, v, 'correct', ['1']),
              spec('Erreur : 20 % de 115 pour le plus petit', 1, v, 'incorrect', ['3'])]
    ecrire('n3-comparer-pourcentages-de-quantites', modele(
        'Comparer des pourcentages de quantités',
        "Trouver le plus grand (ou le plus petit) de quatre résultats « p % de N » dont les valeurs "
        "sont proches, en utilisant les raccourcis (moitié, quart, cinquième, dixième, centième).",
        ['4'], 45, vs, specs))


n1()
n2()
n3()
