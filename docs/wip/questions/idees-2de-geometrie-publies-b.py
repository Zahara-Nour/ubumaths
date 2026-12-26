"""Ajoute les variations validées (fiches V9 à V17 et Q1) à onze modèles publiés, exportés de prod
(chantier idees-2de-geometrie, phase 0 validée par David le 2026-11-29 : « je te suis »).

Fiche → modèle → variations ajoutées (indices à la suite des variations d'origine) :

- V9  → 7d605742 « Reconnaître des vecteurs directeurs » : (c) tracer la droite passant par A de
  vecteur directeur u (geste `tracer:`, équation cartésienne u2·x − u1·y + c = 0), u1 de −4 à 4,
  u2 de −3 à 3, ni nul ni |u1| = |u2|.
- V10 → 2cfae58d « Tracer une droite par une équation cartésienne » : (c) a = 0, by + c = 0, droite
  horizontale ; (d) b = 0, ax + c = 0, droite verticale (corrigé : `solution: oui`, seul moyen de
  dessiner une verticale dans un ` ```courbe `).
- V11 → 7c0f1c1a « Équation cartésienne » : (e) M sur d, sur d' ? Choix à quatre (sans mélange) ;
  d et d' sécantes, le cas « sur les deux » est leur point d'intersection.
- V12 → f381c646 « Lire la pente sur un graphique » : (c) ` ```associer ` de trois courbes (une
  droite chacune) et trois équations réduites voisines : y = mx + p, y = −mx + p, y = mx − p (le
  sens et l'ordonnée à l'origine départagent). Trois étiquettes, sans intrus, comme la fiche.
- V13 → d4f38d30 « Lire » et d4d56c1b « Placer les coordonnées d'un point » (5e) : (d) repère non
  normé, abscisses de 1 en 1, ordonnées de 2 en 2 ou de 5 en 5 ; (e) deux points d'un coup, abscisses
  de 0,5 en 0,5 (les demi-unités de la fiche, écrites en décimal ; aucune fraction en 5e).
- V14 → a69eb7f7 « Angles et droites parallèles » (5e) : (c) figure papillon, (AC) et (BD) se
  coupent en O entre (d) // (d') ; donnés OAB et ODC ; cherchés OBA, OCD (alternes-internes) et AOB
  (somme des angles du triangle, 5e).
- V15 → bd4bc904 « Rectangle, losange, carré » (5e) : (d) parallélogramme codé (angle droit, côtés
  consécutifs égaux, les deux, rien, ou côtés OPPOSÉS égaux : piège « on ne se fie qu'aux codages »),
  choix à plusieurs bonnes réponses (le carré coche aussi rectangle et losange).
- V16 → 22d947f4 « Pythagore » (4e) : (g) losange, côté et demi-diagonale → l'autre diagonale ;
  (h) rectangle, diagonale par les côtés ; (i) hauteur d'un triangle équilatéral, au dixième.
  (g) et (h) par les triplets du modèle (réponses entières), comme ses variations 1 et 2.
- V17 → 6a770d04 « Volume d'une pyramide » (4e) : (h) base triangulaire quelconque (côté, hauteur
  relative, hauteur de la pyramide).
- Q1  → f5585668 « Lire l'équation réduite sur un graphique » : (c) droite verticale x = a. Le
  niveau 2 est ajouté par la migration de rangement, pas ici (`grades` inchangé). La verticale de
  l'énoncé est dessinée par `asymptotes:` (pointillés) : `tracer:` + `solution: oui` serait masqué
  en évaluation notée (la droite à tracer est une réponse).

Les variations s'ajoutent À LA FIN (les réponses des élèves gardent l'indice de leur variation),
seuls `variations` et `testSpecs` changent (options, `shared`, niveaux intacts). Une case choix, un
geste (`tracer:`, `placer:`, associer) ne porte pas d'erreurs prévues : ses erreurs typiques sont
des specs refusées. Chaque variation a un coup de pouce (`hint`) qui ne donne pas la réponse.

Pièges :
- message d'une erreur prévue réécrit à la résolution : écrit ici (et dans la spec) sans formule,
  ou sous sa forme réécrite ;
- erreurs prévues distinctes de la bonne réponse et entre elles : gardé par les `conditions` ;
- associer : la réponse d'un élément est la position AFFICHÉE de son étiquette, relevée sur
  l'instance des specs (`generateInstanceWithFixedVariables`), voir ORDRE_V12 ;
- `;d` d'un `{{eval}}` écrit un décimal à point : il va dans le DSL des figures et dans `placer:`.

Le script repart du contenu de prod (variations et specs d'origine, comptées dans ORIGINE) : le
relancer réécrit l'ajout sans le doubler.

Usage (depuis la racine du dépôt : le script lance ensuite `npx prettier` sur les onze fichiers) :
        python3 docs/wip/questions/idees-2de-geometrie-publies-b.py \
          scripts/questions/idees-2de-geometrie-publies
"""
import json
import os
import subprocess
import sys

DOSSIER = sys.argv[1]

PRIMAIRE = '\\textcolor{{{color:primary.0}}}'
SECONDAIRE = '\\textcolor{{{color:primary.1}}}'

# id court → (variations d'origine, specs d'origine), relevés sur l'export de prod du 2026-11-29
ORIGINE = {
    '7d605742': (2, 4),
    '2cfae58d': (2, 11),
    '7c0f1c1a': (4, 12),
    'f381c646': (2, 5),
    'd4f38d30': (3, 8),
    'd4d56c1b': (3, 7),
    'a69eb7f7': (2, 8),
    'bd4bc904': (3, 12),
    '22d947f4': (6, 16),
    '6a770d04': (7, 19),
    'f5585668': (2, 11),
}


def spec(desc, vi, variables_, status, answers, message=None, violations=None):
    attendu = {'status': status}
    if violations:
        attendu['constraintViolations'] = violations
    if message is not None:
        attendu['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi, 'variables': variables_,
            'expected': attendu, 'answers': answers}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def case(attendue, erreurs=None, **autres):
    c = {'expectedAnswer': attendue}
    c.update(autres)
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def erreur(reponse, message, label):
    return {'answer': reponse, 'message': message, 'label': label}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    v = {'statement': statement, 'variables': variables}
    if conditions:
        v['conditions'] = conditions
    if blanks is not None:
        v['blanks'] = blanks
    v['correction'] = {'steps': steps}
    v['hint'] = hint
    return v


def c1(contenu):
    return PRIMAIRE + '{' + contenu + '}'


def c2(contenu):
    return SECONDAIRE + '{' + contenu + '}'


def bloc(nom, *lignes):
    return '```' + nom + '\n' + '\n'.join(lignes) + '\n```'


def choix(options, melanger=True, plusieurs=False):
    tete = []
    if not melanger:
        tete.append('melanger: non')
    if plusieurs:
        tete.append('plusieurs: oui')
    return bloc('choix', *tete, *['- ' + o for o in options])


def ajouter(court, variations, specs):
    nv, ns = ORIGINE[court]
    chemin = os.path.join(DOSSIER, court + '.json')
    with open(chemin, encoding='utf-8') as f:
        m = json.load(f)
    m['variations'] = m['variations'][:nv] + variations
    m['testSpecs'] = m['testSpecs'][:ns] + specs
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent='\t')
        f.write('\n')
    ECRITS.append(chemin)
    return nv


# Fichiers réécrits, remis à la forme de l'export (prettier du dépôt) en fin de script : sans cela,
# le diff montrerait tout le fichier reformaté, pas seulement l'ajout.
ECRITS = []


def mettre_en_forme():
    subprocess.run(['npx', 'prettier', '--write', '--log-level', 'warn', *ECRITS], check=True)


def affine(a, b):
    """ax + b (a, b noms de variables entières, a ≠ 0) : sans « 1x », sans « + 0 »."""
    return ('{{if:' + a + '==1|x|}}{{if:' + a + '==-1|-x|}}{{if:' + a + '*' + a + '>1|{{' + a + '}}x|}}'
            '{{if:' + b + '!=0|{{' + b + ';+}}|}}')


REPERE_6 = ['x: -6 ; 6', 'y: -6 ; 6', 'grille: 1 ; 1']

# =============================================================================================
# V9 — 7d605742 : tracer la droite passant par A de vecteur directeur u (indice 2)
# =============================================================================================
# d : u2·x − u1·y + (u1·ay − u2·ax) = 0 ; A et A + u sont deux nœuds de la fenêtre.

V9 = variation(
    'Dans un repère du plan, on considère le point $A({{ax}}\\,;\\,{{ay}})$ et le vecteur '
    '$\\vec{u}\\begin{pmatrix}{{u1}}\\\\{{u2}}\\end{pmatrix}$.\n\n'
    'Trace la droite $d$ passant par $A$ et de vecteur directeur $\\vec{u}$ : place deux de ses points.\n\n'
    + bloc('courbe', *REPERE_6,
           'points: A({{ax}} ; {{ay}})',
           'tracer: {{u2}}x + {{eval:-(u1)}}y + {{eval:(u1)*(ay)-(u2)*(ax)}} = 0',
           'taille: moyenne',
           'description: Repère gradué de 1 en 1, de −6 à 6 sur les deux axes, et le point A.'),
    [var('ax', '-3..3'), var('ay', '-3..3'), var('u1', '1..4;±'), var('u2', '1..3;±')],
    None,
    ['Un **vecteur directeur** donne la direction de la droite : en partant d\'un point de $d$ et en '
     'suivant $\\vec{u}$, on arrive sur un autre point de $d$.',
     'Depuis $A$, on avance de ${{eval:abs(u1)}}$ vers la {{if:u1>0|droite|gauche}} et on '
     '{{if:u2>0|monte|descend}} de ${{eval:abs(u2)}}$ : le point '
     '$' + c1('B({{eval:(ax)+(u1)}}\\,;\\,{{eval:(ay)+(u2)}})') + '$ est sur $d$.',
     bloc('courbe', *REPERE_6,
          'f(x) = ({{u2}})/({{u1}})*(x-({{ax}}))+({{ay}})   bleu   nom=d',
          'points: A({{ax}} ; {{ay}}), B({{eval:(ax)+(u1)}} ; {{eval:(ay)+(u2)}})',
          'taille: moyenne',
          'description: Droite d passant par A et par B, obtenu depuis A en suivant le vecteur u.')],
    'Un vecteur directeur $\\vec{u}\\begin{pmatrix}a\\\\b\\end{pmatrix}$ se lit comme un déplacement : '
    '$a$ horizontalement, puis $b$ verticalement. Pars de $A$.',
    conditions=['abs(u1) != abs(u2)', 'abs((ax)+(u1)) <= 6', 'abs((ay)+(u2)) <= 6'],
)
V9_A = {'ax': '1', 'ay': '2', 'u1': '3', 'u2': '-2'}   # −2x − 3y + 8 = 0
SPECS_V9 = [
    spec('A(1 ; 2), u(3 ; −2) : A et A + u = (4 ; 0)', 2, V9_A, 'correct', ['1;2/4;0']),
    spec('Deux autres points : A − u = (−2 ; 4) et A + u', 2, V9_A, 'correct', ['-2;4/4;0']),
    spec('Erreur : coordonnées de u échangées (A + (−2 ; 3))', 2, V9_A, 'incorrect', ['1;2/-1;5']),
    spec('Erreur : signe de u2 (A + (3 ; 2))', 2, V9_A, 'incorrect', ['1;2/4;4']),
    spec('Erreur : u pris pour un point, droite (A, (3 ; −2))', 2, V9_A, 'incorrect', ['1;2/3;-2']),
    spec('Un seul point posé', 2, V9_A, 'incorrect', ['1;2/']),
]

# =============================================================================================
# V10 — 2cfae58d : a = 0 (horizontale), b = 0 (verticale) (indices 2, 3)
# =============================================================================================

V10_C = variation(
    'Dans un repère du plan, on considère la droite $d$ d\'équation ${{b}}y{{eval:-(p)*(b);+}}=0$.\n\n'
    'Trace la droite $d$ : place deux de ses points.\n\n'
    + bloc('courbe', *REPERE_6,
           'tracer: {{b}}y + {{eval:-(p)*(b)}} = 0',
           'taille: moyenne',
           'description: Repère gradué de 1 en 1, de −6 à 6 sur les deux axes.'),
    [var('b', '2..5;±'), var('p', '1..5;±')],
    None,
    ['L\'équation ne contient pas $x$ ($a=0$) : on isole $y$.',
     '$${{b}}y={{eval:(p)*(b)}}\\quad\\text{donc}\\quad y={{p}}$$',
     'Tous les points de $d$ ont pour ordonnée ${{p}}$, quelle que soit leur abscisse : $d$ est la droite '
     '**horizontale** qui passe par $' + c1('(0\\,;\\,{{p}})') + '$.',
     bloc('courbe', *REPERE_6,
          'f(x) = {{p}}   bleu   nom=d',
          'points: A(0 ; {{p}}), B(1 ; {{p}})',
          'taille: moyenne',
          'description: Droite horizontale d et deux de ses points, A et B, d\'abscisses 0 et 1.')],
    'Il n\'y a pas de $x$ dans l\'équation : isole $y$, puis demande-toi quels points ont cette ordonnée.',
)
V10_D = variation(
    'Dans un repère du plan, on considère la droite $d$ d\'équation ${{a}}x{{eval:-(p)*(a);+}}=0$.\n\n'
    'Trace la droite $d$ : place deux de ses points.\n\n'
    + bloc('courbe', *REPERE_6,
           'tracer: {{a}}x + {{eval:-(p)*(a)}} = 0',
           'taille: moyenne',
           'description: Repère gradué de 1 en 1, de −6 à 6 sur les deux axes.'),
    [var('a', '2..5;±'), var('p', '1..5;±')],
    None,
    ['L\'équation ne contient pas $y$ ($b=0$) : on isole $x$.',
     '$${{a}}x={{eval:(p)*(a)}}\\quad\\text{donc}\\quad x={{p}}$$',
     'Tous les points de $d$ ont pour abscisse ${{p}}$, quelle que soit leur ordonnée : $d$ est la droite '
     '**verticale** qui passe par $' + c1('({{p}}\\,;\\,0)') + '$.',
     bloc('courbe', *REPERE_6,
          'tracer: x = {{p}}',
          'solution: oui',
          'taille: moyenne',
          'description: Droite verticale d, d\'équation x = {{p}}, et deux de ses points.')],
    'Il n\'y a pas de $y$ dans l\'équation : isole $x$, puis demande-toi quels points ont cette abscisse.',
)
V10_C1 = {'b': '2', 'p': '3'}    # 2y − 6 = 0
V10_D1 = {'a': '3', 'p': '-2'}   # 3x + 6 = 0
SPECS_V10 = [
    spec('2y − 6 = 0 : y = 3', 2, V10_C1, 'correct', ['0;3/2;3']),
    spec('2y − 6 = 0 : deux autres points', 2, V10_C1, 'correct', ['-4;3/5;3']),
    spec('Erreur : signe (y = −3)', 2, V10_C1, 'incorrect', ['0;-3/1;-3']),
    spec('Erreur : verticale x = 3', 2, V10_C1, 'incorrect', ['3;0/3;1']),
    spec('Erreur : pas divisé par b (y = 6)', 2, V10_C1, 'incorrect', ['0;6/1;6']),
    spec('3x + 6 = 0 : x = −2', 3, V10_D1, 'correct', ['-2;0/-2;3']),
    spec('3x + 6 = 0 : deux autres points', 3, V10_D1, 'correct', ['-2;-5/-2;4']),
    spec('Erreur : signe (x = 2)', 3, V10_D1, 'incorrect', ['2;0/2;1']),
    spec('Erreur : horizontale y = −2', 3, V10_D1, 'incorrect', ['0;-2/1;-2']),
    spec('Erreur : pas divisé par a (x = −6)', 3, V10_D1, 'incorrect', ['-6;0/-6;1']),
]

# =============================================================================================
# V11 — 7c0f1c1a : M sur d, sur d' ? (indice 4)
# =============================================================================================
# w1 (w2) = 1 : M est sur d (d'). Réponse : (1, 0) → 0, (0, 1) → 1, (1, 1) → 2, (0, 0) → 3.

V11 = variation(
    'Dans un repère du plan, on considère les droites $d : {{a}}x{{b;+}}y{{c;+}}=0$ et '
    '$d\' : {{a2}}x{{b2;+}}y{{c2;+}}=0$, et le point $M({{xm}}\\,;\\,{{ym}})$.\n\n'
    'Où se trouve le point $M$ ?\n\n'
    + choix(['sur $d$ seulement', 'sur $d\'$ seulement', 'sur les deux droites', 'sur aucune des deux'],
            melanger=False),
    [var('a', '2..5;±'), var('b', '2..5;±'), var('a2', '2..5;±'), var('b2', '2..5;±'),
     var('xm', '-5..5!0'), var('ym', '-5..5!0'), var('w1', '0|1'), var('w2', '0|1'),
     var('s1', '1..3;±'), var('s2', '1..3;±'),
     var('c', 'eval:-((a)*(xm)+(b)*(ym))+(1-(w1))*(s1)'),
     var('c2', 'eval:-((a2)*(xm)+(b2)*(ym))+(1-(w2))*(s2)')],
    [case('{{eval:3-3*(w1)-2*(w2)+4*(w1)*(w2)}}')],
    ['$M$ appartient à une droite si et seulement si ses coordonnées vérifient son équation : on remplace '
     '$x$ par ${{xm}}$ et $y$ par ${{ym}}$ dans chacune.',
     'Pour $d$ : $${{a}}\\times{{xm;()}}{{b;+}}\\times{{ym;()}}{{c;+}}={{eval:(a)*(xm)+(b)*(ym)+(c)}}$$ '
     '{{if:w1==1|on trouve $0$ : $M$ est sur $d$.|on ne trouve pas $0$ : $M$ n\'est pas sur $d$.}}',
     'Pour $d\'$ : $${{a2}}\\times{{xm;()}}{{b2;+}}\\times{{ym;()}}{{c2;+}}='
     '{{eval:(a2)*(xm)+(b2)*(ym)+(c2)}}$$ '
     '{{if:w2==1|on trouve $0$ : $M$ est sur $d\'$.|on ne trouve pas $0$ : $M$ n\'est pas sur $d\'$.}}',
     'Donc $M$ est **{{if:w1==1|{{if:w2==1|sur les deux droites|sur $d$ seulement}}|'
     '{{if:w2==1|sur $d\'$ seulement|sur aucune des deux}}}}**.'],
    'Remplace $x$ et $y$ par les coordonnées de $M$ dans chaque équation : $M$ est sur la droite quand '
    'on trouve $0$.',
    conditions=['(a)*(b2) - (a2)*(b) != 0', 'c != 0', 'c2 != 0'],
)
# d : 2x − 3y + c = 0, d' : 3x + 2y + c2 = 0, M(1 ; 2) : 2 − 6 = −4, 3 + 4 = 7
V11_BASE = {'a': '2', 'b': '-3', 'a2': '3', 'b2': '2', 'xm': '1', 'ym': '2'}
V11_D = dict(V11_BASE, w1='1', w2='0', s1='1', s2='2')    # d : +4 ; d' : −5 → sur d seulement
V11_2 = dict(V11_BASE, w1='1', w2='1', s1='1', s2='2')    # d' : −7 → sur les deux
V11_0 = dict(V11_BASE, w1='0', w2='0', s1='1', s2='2')    # d : +5, d' : −5 → sur aucune
V11_DP = dict(V11_BASE, w1='0', w2='1', s1='-2', s2='1')  # d : +2, d' : −7 → sur d' seulement
SPECS_V11 = [
    spec('M(1 ; 2) sur 2x − 3y + 4 = 0, pas sur 3x + 2y − 5 = 0 : sur d seulement', 4, V11_D, 'correct',
         ['0']),
    spec('Erreur : « sur les deux » (d\' non vérifiée)', 4, V11_D, 'incorrect', ['2']),
    spec('Intersection : sur les deux droites', 4, V11_2, 'correct', ['2']),
    spec('Erreur : « sur d seulement » (d\' non vérifiée)', 4, V11_2, 'incorrect', ['0']),
    spec('Sur aucune des deux', 4, V11_0, 'correct', ['3']),
    spec('Erreur : « sur les deux » à l\'œil', 4, V11_0, 'incorrect', ['2']),
    spec('Sur d\' seulement', 4, V11_DP, 'correct', ['1']),
    spec('Erreur : d et d\' confondues dans la réponse', 4, V11_DP, 'incorrect', ['0']),
]

# =============================================================================================
# V12 — f381c646 : associer trois droites et trois équations réduites (indice 2)
# =============================================================================================
# L1 : y = Mx + p ; L2 : y = −Mx + p (sens contraire) ; L3 : y = Mx − p (ordonnée opposée).


def courbe_element(expr, description):
    return ('- ```courbe\n  x: -4 ; 4\n  y: -4 ; 4\n  grille: 1 ; 1\n  f(x) = ' + expr + '   bleu\n'
            '  description: ' + description + '\n  ```')


EQ_L1 = '$y=' + affine('M', 'p') + '$'
EQ_L2 = '$y=' + affine('Mn', 'p') + '$'
EQ_L3 = '$y=' + affine('M', 'pn') + '$'
V12 = variation(
    'Relie chaque droite à son équation réduite.\n\n````associer\n'
    + courbe_element('({{M}})*x+({{p}})', 'Droite qui {{if:M>0|monte|descend}} et coupe l\'axe des ordonnées '
                     'en (0 ; {{p}}) ; elle passe par (1 ; {{eval:(M)+(p)}}).') + '\n  -> ' + EQ_L1 + '\n'
    + courbe_element('({{Mn}})*x+({{p}})', 'Droite qui {{if:M>0|descend|monte}} et coupe l\'axe des ordonnées '
                     'en (0 ; {{p}}) ; elle passe par (1 ; {{eval:(Mn)+(p)}}).') + '\n  -> ' + EQ_L2 + '\n'
    + courbe_element('({{M}})*x+({{pn}})', 'Droite qui {{if:M>0|monte|descend}} et coupe l\'axe des '
                     'ordonnées en (0 ; {{pn}}) ; elle passe par (1 ; {{eval:(M)+(pn)}}).') + '\n  -> '
    + EQ_L3 + '\n````',
    [var('m', '1..3'), var('sg', '1|-1'), var('M', 'eval:(sg)*(m)'), var('Mn', 'eval:-(M)'),
     var('p', '1..3'), var('pn', 'eval:-(p)')],
    None,
    ['Pour chaque droite, on lit l\'**ordonnée à l\'origine** (là où elle coupe l\'axe des ordonnées) et '
     'le **sens** : une droite qui monte a une pente positive, une droite qui descend une pente négative.',
     'Droite 1 : elle coupe l\'axe des ordonnées en $(0\\,;\\,{{p}})$ et {{if:M>0|monte|descend}} de '
     '${{m}}$ quand on avance de $1$ : $' + c1('y=' + affine('M', 'p')) + '$.',
     'Droite 2 : même ordonnée à l\'origine ${{p}}$, mais elle {{if:M>0|descend|monte}} : $'
     + c1('y=' + affine('Mn', 'p')) + '$.',
     'Droite 3 : même sens que la droite 1, mais elle coupe l\'axe des ordonnées en $(0\\,;\\,{{pn}})$ : $'
     + c1('y=' + affine('M', 'pn')) + '$.'],
    'Lis d\'abord où chaque droite coupe l\'axe des ordonnées, puis si elle monte ou descend : deux droites '
    'ont la même ordonnée à l\'origine, deux autres le même sens.',
)
# Réponse d'un élément = position AFFICHÉE de son étiquette, relevée sur l'instance des specs
# (generateInstanceWithFixedVariables, variation 2) le 2026-11-29.
V12_VARS = {'m': '2', 'sg': '1', 'p': '1'}   # y = 2x + 1, y = −2x + 1, y = 2x − 1
ORDRE_V12 = ['y=-2x+1', 'y=2x-1', 'y=2x+1']
POS = {e: str(ORDRE_V12.index(e)) for e in ORDRE_V12}
SPECS_V12 = [
    spec('Les trois droites bien reliées', 2, V12_VARS, 'correct',
         [POS['y=2x+1'], POS['y=-2x+1'], POS['y=2x-1']]),
    spec('Erreur : sens de la pente (droites 1 et 2 échangées)', 2, V12_VARS, 'incorrect',
         [POS['y=-2x+1'], POS['y=2x+1'], POS['y=2x-1']]),
    spec('Erreur : signe de l\'ordonnée à l\'origine (droites 1 et 3 échangées)', 2, V12_VARS, 'incorrect',
         [POS['y=2x-1'], POS['y=-2x+1'], POS['y=2x+1']]),
]

# =============================================================================================
# V13 — d4f38d30 Lire, d4d56c1b Placer : repère non normé ; deux points (indices 3, 4)
# =============================================================================================

MSG_ECHANGE = 'Tu as échangé les deux coordonnées : on écrit d\'abord l\'abscisse, lue sur l\'axe horizontal.'
MSG_SIGNE_X = 'Attention au signe : à gauche de l\'axe des ordonnées, l\'abscisse est négative.'
MSG_SIGNE_X_POS = 'Attention au signe : à droite de l\'axe des ordonnées, l\'abscisse est positive.'
MSG_SIGNE_Y = ('Attention au signe : sous l\'axe des abscisses, l\'ordonnée est négative ; au-dessus, '
               'elle est positive.')
MSG_SIGNE_X_GEN = ('Attention au signe : à gauche de l\'axe des ordonnées, l\'abscisse est négative ; à '
                   'droite, elle est positive.')
MSG_CARREAUX_Y = 'Tu as compté les carreaux : sur l\'axe des ordonnées, un carreau vaut {{g}}, pas 1.'
MSG_ECHELLE_X = ('Sur l\'axe des abscisses, la graduation va de 1 en 1 : seul l\'axe des ordonnées va de '
                 '{{g}} en {{g}}.')
MSG_CARREAUX_X = 'Tu as compté les carreaux : sur l\'axe des abscisses, un carreau vaut 0,5, pas 1.'

REPERE_D = ['x: -5 ; 5', 'y: {{eval:-5*(g)}} ; {{eval:5*(g)}}', 'grille: 1 ; {{g}}']
DESC_D = ('description: Repère non normé : abscisses graduées de 1 en 1, de −5 à 5 ; ordonnées de {{g}} en '
          '{{g}}, de {{eval:-5*(g)}} à {{eval:5*(g)}}.')
REPERE_E = ['x: -3 ; 3', 'y: -5 ; 5', 'grille: 0.5 ; 1']
DESC_E = ('description: Repère non normé : abscisses graduées de 0,5 en 0,5, de −3 à 3 ; ordonnées de 1 en '
          '1, de −5 à 5.')
VARS_D = [var('g', '2|5'), var('x', '1..4;±'), var('k', '1..4;±'), var('y', 'eval:(g)*(k)')]
COND_D = ['x != y', 'x != -y', 'x != k']
# xa impair : A a une abscisse en demi-unité ; xb quelconque (non nul)
VARS_E = [var('xa', '-5|-3|-1|1|3|5'), var('ya', '1..4;±'), var('xb', '1..5;±'), var('yb', '1..4;±')]
XA = '{{eval:(xa)/2;d}}'
XB = '{{eval:(xb)/2;d}}'
COND_E = ['xb != xa', 'ya != yb', 'ya != xa', 'yb != xb', '2*(yb) != xb', '2*(yb) != -(xb)']

LIRE_D = variation(
    'Lis les coordonnées du point $A$. Attention : les deux axes ne sont pas gradués de la même façon.\n\n'
    + bloc('courbe', *REPERE_D, 'points: A({{x}} ; {{y}})', 'taille: moyenne', DESC_D + ' Le point A.')
    + '\n\n$A(?\\,;\\,?)$',
    VARS_D,
    [case('{{x}}', [erreur('{{y}}', MSG_ECHANGE, 'Coordonnées échangées'),
                    erreur('{{eval:-(x)}}', MSG_SIGNE_X_GEN, 'Signe de l\'abscisse'),
                    erreur('{{eval:(g)*(x)}}', MSG_ECHELLE_X, 'Échelle des ordonnées appliquée à x')]),
     case('{{y}}', [erreur('{{k}}', MSG_CARREAUX_Y, 'Carreaux comptés au lieu des graduations'),
                    erreur('{{x}}', MSG_ECHANGE, 'Coordonnées échangées'),
                    erreur('{{eval:-(y)}}', MSG_SIGNE_Y, 'Signe de l\'ordonnée')])],
    ['On lit d\'abord les **graduations** : sur l\'axe des abscisses, un carreau vaut $1$ ; sur l\'axe des '
     'ordonnées, un carreau vaut ${{g}}$.',
     'Depuis l\'origine, $A$ est à ${{eval:abs(x)}}$ carreau{{if:x*x>1|x}} vers la {{if:x>0|droite|gauche}} : '
     'abscisse ${{x}}$ ; puis à ${{eval:abs(k)}}$ carreau{{if:k*k>1|x}} vers le {{if:k>0|haut|bas}}, soit '
     '${{eval:abs(k)}}\\times{{g}}={{eval:abs(y)}}$ : ordonnée ${{y}}$.',
     '$A(' + c1('{{x}}') + '\\,;\\,' + c2('{{y}}') + ')$'],
    'Regarde d\'abord les graduations de chaque axe : un carreau ne vaut pas la même chose sur les deux.',
    conditions=COND_D,
)
LIRE_E = variation(
    'Lis les coordonnées des points $A$ et $B$, en écriture décimale. Attention aux graduations des deux '
    'axes.\n\n'
    + bloc('courbe', *REPERE_E, 'points: A({{xa}}/2 ; {{ya}}), B({{xb}}/2 ; {{yb}})', 'taille: moyenne',
           DESC_E + ' Les points A et B.')
    + '\n\n$A(?\\,;\\,?)$\n\n$B(?\\,;\\,?)$',
    VARS_E,
    [case(XA, [erreur('{{ya}}', MSG_ECHANGE, 'Coordonnées échangées'),
               erreur('{{eval:-(xa)/2;d}}', MSG_SIGNE_X_GEN, 'Signe de l\'abscisse'),
               erreur('{{xa}}', MSG_CARREAUX_X, 'Carreaux comptés au lieu des graduations')]),
     case('{{ya}}', [erreur(XA, MSG_ECHANGE, 'Coordonnées échangées'),
                     erreur('{{eval:-(ya)}}', MSG_SIGNE_Y, 'Signe de l\'ordonnée')]),
     case(XB, [erreur('{{yb}}', MSG_ECHANGE, 'Coordonnées échangées'),
               erreur('{{eval:-(xb)/2;d}}', MSG_SIGNE_X_GEN, 'Signe de l\'abscisse'),
               erreur('{{xb}}', MSG_CARREAUX_X, 'Carreaux comptés au lieu des graduations')]),
     case('{{yb}}', [erreur(XB, MSG_ECHANGE, 'Coordonnées échangées'),
                     erreur('{{eval:-(yb)}}', MSG_SIGNE_Y, 'Signe de l\'ordonnée')])],
    ['Sur l\'axe des abscisses, un carreau vaut $0{,}5$ : deux carreaux font une unité. Sur l\'axe des '
     'ordonnées, un carreau vaut $1$.',
     '$A$ est à ${{eval:abs(xa)}}$ carreaux {{if:xa>0|à droite|à gauche}} de l\'axe des ordonnées, soit '
     '${{eval:abs(xa)}}\\times0{,}5={{eval:abs(xa)/2;d}}$ : $A(' + c1(XA) + '\\,;\\,' + c2('{{ya}}') + ')$.',
     '$B$ est à ${{eval:abs(xb)}}$ carreau{{if:xb*xb>1|x}} {{if:xb>0|à droite|à gauche}} de l\'axe des '
     'ordonnées, soit ${{eval:abs(xb)}}\\times0{,}5={{eval:abs(xb)/2;d}}$ : $B(' + c1(XB) + '\\,;\\,'
     + c2('{{yb}}') + ')$.'],
    'Sur l\'axe des abscisses, lis les nombres écrits sous les graduations : un carreau n\'y vaut pas 1.',
    conditions=COND_E,
)
V13D_A = {'g': '2', 'x': '3', 'k': '-2', 'y': '-4'}    # A(3 ; −4), ordonnées de 2 en 2
V13D_B = {'g': '5', 'x': '-2', 'k': '3', 'y': '15'}    # A(−2 ; 15), ordonnées de 5 en 5
V13E_A = {'xa': '3', 'ya': '-2', 'xb': '-4', 'yb': '3'}   # A(1,5 ; −2), B(−2 ; 3)
SPECS_LIRE = [
    spec('Ordonnées de 2 en 2 : A(3 ; −4)', 3, V13D_A, 'correct', ['3', '-4']),
    spec('Erreur : carreaux comptés (A(3 ; −2))', 3, V13D_A, 'incorrect', ['3', '-2'],
         'Tu as compté les carreaux : sur l\'axe des ordonnées, un carreau vaut 2, pas 1.'),
    spec('Erreur : coordonnées échangées (A(−4 ; 3))', 3, V13D_A, 'incorrect', ['-4', '3'], MSG_ECHANGE),
    spec('Erreur : signe de l\'ordonnée (A(3 ; 4))', 3, V13D_A, 'incorrect', ['3', '4'], MSG_SIGNE_Y),
    spec('Erreur : signe de l\'abscisse (A(−3 ; −4))', 3, V13D_A, 'incorrect', ['-3', '-4'], MSG_SIGNE_X_GEN),
    spec('Erreur : abscisse lue de 2 en 2 (A(6 ; −4))', 3, V13D_A, 'incorrect', ['6', '-4'],
         'Sur l\'axe des abscisses, la graduation va de 1 en 1 : seul l\'axe des ordonnées va de 2 en 2.'),
    spec('Ordonnées de 5 en 5 : A(−2 ; 15)', 3, V13D_B, 'correct', ['-2', '15']),
    spec('Erreur : carreaux comptés (A(−2 ; 3))', 3, V13D_B, 'incorrect', ['-2', '3'],
         'Tu as compté les carreaux : sur l\'axe des ordonnées, un carreau vaut 5, pas 1.'),
    spec('Abscisses de 0,5 en 0,5 : A(1,5 ; −2), B(−2 ; 3)', 4, V13E_A, 'correct',
         ['1{,}5', '-2', '-2', '3']),
    spec('Fraction refusée (consigne : écriture décimale)', 4, V13E_A, 'bad_form',
         ['\\frac{3}{2}', '-2', '-2', '3'], violations=['form']),
    spec('Erreur : carreaux comptés (A(3 ; −2))', 4, V13E_A, 'incorrect', ['3', '-2', '-2', '3'],
         MSG_CARREAUX_X),
    spec('Erreur : carreaux comptés pour B (B(−4 ; 3))', 4, V13E_A, 'incorrect', ['1{,}5', '-2', '-4', '3'],
         MSG_CARREAUX_X),
    spec('Erreur : A échangé (A(−2 ; 1,5))', 4, V13E_A, 'incorrect', ['-2', '1{,}5', '-2', '3'],
         MSG_ECHANGE),
    spec('Erreur : signe de l\'abscisse de A (A(−1,5 ; −2))', 4, V13E_A, 'incorrect',
         ['-1{,}5', '-2', '-2', '3'], MSG_SIGNE_X_GEN),
    spec('Erreur : signe de l\'ordonnée de B (B(−2 ; −3))', 4, V13E_A, 'incorrect',
         ['1{,}5', '-2', '-2', '-3'], MSG_SIGNE_Y),
]

PLACER_D = variation(
    'Place le point $A({{x}}\\,;\\,{{y}})$ dans le repère. Attention : les deux axes ne sont pas gradués de '
    'la même façon.\n\n'
    + bloc('courbe', *REPERE_D, 'placer: A=({{x}} ; {{y}})', 'taille: moyenne', DESC_D),
    VARS_D,
    None,
    ['On lit d\'abord les **graduations** : sur l\'axe des abscisses, un carreau vaut $1$ ; sur l\'axe des '
     'ordonnées, un carreau vaut ${{g}}$.',
     'Depuis l\'origine : ${{eval:abs(x)}}$ carreau{{if:x*x>1|x}} vers la {{if:x>0|droite|gauche}}, puis '
     '${{eval:abs(y)}}\\div{{g}}={{eval:abs(k)}}$ carreau{{if:k*k>1|x}} vers le {{if:k>0|haut|bas}}. On place '
     '$' + c1('A({{x}}\\,;\\,{{y}})') + '$.'],
    'Regarde d\'abord les graduations de chaque axe : un carreau ne vaut pas la même chose sur les deux.',
    conditions=COND_D,
)
PLACER_E = variation(
    'Place les points $A(' + XA + '\\,;\\,{{ya}})$ et $B(' + XB + '\\,;\\,{{yb}})$ dans le repère.\n\n'
    + bloc('courbe', *REPERE_E, 'placer: A=(' + XA + ' ; {{ya}}) ; B=(' + XB + ' ; {{yb}})',
           'taille: moyenne', DESC_E),
    VARS_E,
    None,
    ['Sur l\'axe des abscisses, un carreau vaut $0{,}5$ : deux carreaux font une unité. Sur l\'axe des '
     'ordonnées, un carreau vaut $1$.',
     '$A$ : ${{eval:abs(xa)/2;d}}={{eval:abs(xa)}}\\times0{,}5$, donc ${{eval:abs(xa)}}$ carreaux vers la '
     '{{if:xa>0|droite|gauche}}, puis ${{eval:abs(ya)}}$ vers le {{if:ya>0|haut|bas}} : on place $'
     + c1('A(' + XA + '\\,;\\,{{ya}})') + '$.',
     '$B$ : ${{eval:abs(xb)}}$ carreau{{if:xb*xb>1|x}} vers la {{if:xb>0|droite|gauche}}, puis '
     '${{eval:abs(yb)}}$ vers le {{if:yb>0|haut|bas}} : on place $' + c2('B(' + XB + '\\,;\\,{{yb}})') + '$.'],
    'Sur l\'axe des abscisses, lis les nombres écrits sous les graduations : un carreau n\'y vaut pas 1.',
    conditions=COND_E,
)
SPECS_PLACER = [
    spec('Ordonnées de 2 en 2 : A(3 ; −4)', 3, V13D_A, 'correct', ['3;-4']),
    spec('Erreur : carreaux comptés (A(3 ; −2))', 3, V13D_A, 'incorrect', ['3;-2']),
    spec('Erreur : coordonnées échangées', 3, V13D_A, 'incorrect', ['-4;3']),
    spec('Erreur : signe de l\'ordonnée', 3, V13D_A, 'incorrect', ['3;4']),
    spec('Ordonnées de 5 en 5 : A(−2 ; 15)', 3, V13D_B, 'correct', ['-2;15']),
    spec('Erreur : carreaux comptés (A(−2 ; 3))', 3, V13D_B, 'incorrect', ['-2;3']),
    spec('Abscisses de 0,5 en 0,5 : A(1,5 ; −2), B(−2 ; 3)', 4, V13E_A, 'correct', ['1.5;-2', '-2;3']),
    spec('Erreur : carreaux comptés pour A (A(3 ; −2))', 4, V13E_A, 'incorrect', ['3;-2', '-2;3']),
    spec('Erreur : B à −1 (abscisse divisée deux fois)', 4, V13E_A, 'incorrect', ['1.5;-2', '-1;3']),
    spec('Erreur : B échangé', 4, V13E_A, 'incorrect', ['1.5;-2', '3;-2']),
]

# =============================================================================================
# V14 — a69eb7f7 : figure papillon (indice 2)
# =============================================================================================
# (d) : y = 2, (d') : y = −2, O origine ; A, B sur (d), C = −A, D = −B sur (d').
# Angle OAB = al (direction AO à al sous l'horizontale), angle ODC = be.

XA_P = '-2*cos({{al}})/sin({{al}})'
XB_P = '2*cos({{be}})/sin({{be}})'
FIGURE_V14 = bloc(
    'figure',
    'fenetre: -5 ; 5 ; -3.2 ; 3.2',
    'description: Deux droites parallèles (d) et (d\') ; les droites (AC) et (BD) se coupent en O, entre '
    'les deux parallèles : deux triangles OAB et OCD, en papillon. Angle OAB : {{al}} degrés ; angle ODC : '
    '{{be}} degrés.',
    '---',
    'O = point(0, 0, etiquette="droite")',
    'A = point(' + XA_P + ', 2, etiquette="haut-gauche")',
    'B = point(' + XB_P + ', 2, etiquette="haut-droite")',
    'C = point(-(' + XA_P + '), -2, etiquette="bas-droite")',
    'D = point(-(' + XB_P + '), -2, etiquette="bas-gauche")',
    'D1 = point(-5, 2, visible=faux)',
    'D2 = point(5, 2, visible=faux)',
    'D3 = point(-5, -2, visible=faux)',
    'D4 = point(5, -2, visible=faux)',
    'droite(D1, D2)',
    'droite(D3, D4)',
    'droite(A, C)',
    'droite(B, D)',
    'texte(-4.4, 2.35, "(d)")',
    'texte(-4.4, -1.65, "(d\')")',
    'angle(B, A, O, couleur="bleu")',
    'angle(O, D, C, couleur="bleu")',
    'angle(O, B, A, couleur="rouge")',
    'angle(O, C, D, couleur="rouge")',
    'angle(A, O, B, couleur="rouge")',
    'texte(' + XA_P + ' + 1.05*cos({{al}}/2), 2 - 1.05*sin({{al}}/2), "{{al}}°", couleur="bleu")',
    'texte(-(' + XB_P + ') + 1.05*cos({{be}}/2), -2 + 1.05*sin({{be}}/2), "{{be}}°", couleur="bleu")',
)
MSG_V14_PAIRE_B = ('L\'angle en B est alterne-interne avec l\'angle en D : ils sont sur la même sécante (BD). '
                   'Tu as pris l\'angle en A.')
MSG_V14_PAIRE_C = ('L\'angle en C est alterne-interne avec l\'angle en A : ils sont sur la même sécante (AC). '
                   'Tu as pris l\'angle en D.')
MSG_V14_SUPPL = ('Des angles alternes-internes formés par deux parallèles ont la même mesure : ils ne sont '
                 'pas supplémentaires.')
MSG_V14_SOMME = ('Tu as additionné les deux angles : dans un triangle, la somme des trois angles vaut 180°, '
                 'on retranche les deux autres de 180°.')
MSG_V14_UN = ('Dans le triangle OAB, il faut retrancher de 180° les deux autres angles, en A et en B.')
V14 = variation(
    'Les droites $(d)$ et $(d\')$ sont **parallèles** ; les droites $(AC)$ et $(BD)$ se coupent en $O$.\n\n'
    + FIGURE_V14
    + '\n\nCalcule les mesures des angles marqués en rouge.\n\n'
    '$\\widehat{OBA} = ?^\\circ$\n\n$\\widehat{OCD} = ?^\\circ$\n\n$\\widehat{AOB} = ?^\\circ$',
    [var('al', '40..70'), var('be', '40..70')],
    [case('{{be}}', [erreur('{{al}}', MSG_V14_PAIRE_B, 'Angle de l\'autre sécante'),
                     erreur('{{eval:180-(be)}}', MSG_V14_SUPPL, 'Supplémentaire au lieu d\'égal')]),
     case('{{al}}', [erreur('{{be}}', MSG_V14_PAIRE_C, 'Angle de l\'autre sécante'),
                     erreur('{{eval:180-(al)}}', MSG_V14_SUPPL, 'Supplémentaire au lieu d\'égal')]),
     case('{{eval:180-(al)-(be)}}', [erreur('{{eval:(al)+(be)}}', MSG_V14_SOMME, 'Somme des deux angles'),
                                     erreur('{{eval:180-(al)}}', MSG_V14_UN, 'Un seul angle retranché'),
                                     erreur('{{eval:180-(be)}}', MSG_V14_UN, 'Un seul angle retranché')])],
    ['$\\widehat{OBA}$ et $\\widehat{ODC}$ sont **alternes-internes** : formés par les parallèles $(d)$ et '
     '$(d\')$ et la sécante $(BD)$, entre les deux droites, de part et d\'autre de la sécante. Ils ont donc '
     'la même mesure : $\\widehat{OBA} = ' + c1('{{be}}^\\circ') + '$.',
     'De même, avec la sécante $(AC)$ : $\\widehat{OCD}$ et $\\widehat{OAB}$ sont alternes-internes, donc '
     '$\\widehat{OCD} = ' + c1('{{al}}^\\circ') + '$.',
     'Dans le triangle $OAB$, la somme des angles vaut $180^\\circ$ : $\\widehat{AOB} = 180^\\circ - {{al}}^\\circ'
     ' - {{be}}^\\circ = ' + c1('{{eval:180-(al)-(be)}}^\\circ') + '$.'],
    'Pour chaque angle en rouge, cherche l\'angle donné qui lui est alterne-interne, sur la même sécante. '
    'Pour l\'angle en $O$, pense à la somme des angles d\'un triangle.',
    conditions=['abs((al)-(be)) >= 6', '2*(al)+(be) != 180', '(al)+2*(be) != 180', '(al)+(be) != 90'],
)
V14_A = {'al': '50', 'be': '60'}
SPECS_V14 = [
    spec('OAB = 50°, ODC = 60° : OBA = 60°, OCD = 50°, AOB = 70°', 2, V14_A, 'correct', ['60', '50', '70']),
    spec('Erreur : angle en B pris égal à l\'angle en A', 2, V14_A, 'incorrect', ['50', '50', '70'],
         MSG_V14_PAIRE_B),
    spec('Erreur : 180 − 60 = 120 pour l\'angle en B', 2, V14_A, 'incorrect', ['120', '50', '70'],
         MSG_V14_SUPPL),
    spec('Erreur : angle en C pris égal à l\'angle en D', 2, V14_A, 'incorrect', ['60', '60', '70'],
         MSG_V14_PAIRE_C),
    spec('Erreur : 180 − 50 = 130 pour l\'angle en C', 2, V14_A, 'incorrect', ['60', '130', '70'],
         MSG_V14_SUPPL),
    spec('Erreur : AOB = 50 + 60 = 110', 2, V14_A, 'incorrect', ['60', '50', '110'], MSG_V14_SOMME),
    spec('Erreur : AOB = 180 − 50 = 130', 2, V14_A, 'incorrect', ['60', '50', '130'], MSG_V14_UN),
    spec('Erreur : AOB = 180 − 60 = 120', 2, V14_A, 'incorrect', ['60', '50', '120'], MSG_V14_UN),
]

# =============================================================================================
# V15 — bd4bc904 : parallélogramme codé, plusieurs bonnes réponses (indice 3)
# =============================================================================================
# k = 1 angle droit ; 2 côtés consécutifs égaux ; 3 les deux ; 4 rien ; 5 côtés OPPOSÉS égaux.

RECT = ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(5, 1, etiquette="bas-droite")',
        'C = point(4.4, 4, etiquette="haut-droite")', 'D = point(-0.6, 3, etiquette="haut-gauche")',
        'polygone(A, B, C, D)']
LOSA = ['A = point(0, 0, etiquette="gauche")', 'B = point(2.5, -1.6, etiquette="bas")',
        'C = point(5, 0, etiquette="droite")', 'D = point(2.5, 1.6, etiquette="haut")', 'polygone(A, B, C, D)']
CARRE = ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(3.6, 1, etiquette="bas-droite")',
         'C = point(2.6, 4.6, etiquette="haut-droite")', 'D = point(-1, 3.6, etiquette="haut-gauche")',
         'polygone(A, B, C, D)']
QUELC = ['A = point(0, 0, etiquette="bas-gauche")', 'B = point(5.2, -0.6, etiquette="bas-droite")',
         'C = point(7.4, 2.8, etiquette="haut-droite")', 'D = point(2.2, 3.4, etiquette="haut-gauche")',
         'polygone(A, B, C, D)']
ANGLE_A = 'angle(D, A, B, marque="carre")'
CONSEC = ['marque_segment(A, B)', 'marque_segment(A, D)']
OPPOSES = ['marque_segment(A, B)', 'marque_segment(D, C)', 'marque_segment(A, D, traits=2)',
           'marque_segment(B, C, traits=2)']
CORPS_V15 = ['\n'.join(RECT + [ANGLE_A]), '\n'.join(LOSA + CONSEC), '\n'.join(CARRE + CONSEC + [ANGLE_A]),
             '\n'.join(QUELC), '\n'.join(RECT + OPPOSES)]
FIGURE_V15 = (
    '```figure\nfenetre: -2 ; 8.4 ; -2.6 ; 5.6\ndescription: Un parallélogramme ABCD et ses codages.\n---\n'
    '{{if:k==1|' + CORPS_V15[0] + '|{{if:k==2|' + CORPS_V15[1] + '|{{if:k==3|' + CORPS_V15[2]
    + '|{{if:k==4|' + CORPS_V15[3] + '|' + CORPS_V15[4] + '}}}}}}}}\n```')
V15 = variation(
    '$ABCD$ est un **parallélogramme**. On ne se fie qu\'aux **codages**, jamais à l\'œil.\n\n' + FIGURE_V15
    + '\n\nCoche **tout** ce que l\'on peut affirmer : $ABCD$ est…\n\n'
    + choix(['un rectangle', 'un losange', 'un carré',
             'on ne peut affirmer ni rectangle, ni losange, ni carré'], plusieurs=True),
    [var('k', '1..5')],
    [case('{{if:k==1|0|}}{{if:k==2|1|}}{{if:k==3|0;1;2|}}{{if:k>3|3|}}')],
    ['{{if:k==1|Le codage dit : un **angle droit** en $A$.|{{if:k==2|Le codage dit : $AB = AD$, deux '
     '**côtés consécutifs** de même longueur.|{{if:k==3|Le codage dit : un **angle droit** en $A$ et '
     '$AB = AD$, deux côtés consécutifs de même longueur.|{{if:k==4|Rien n\'est codé : ni angle droit, ni '
     'côtés égaux.|Le codage dit : $AB = DC$ et $AD = BC$. Ce sont des côtés **opposés** : c\'est vrai de '
     'tout parallélogramme, cela n\'apprend rien.}}}}}}}}',
     '**Propriétés.** Un parallélogramme qui a un angle droit est un rectangle ; qui a deux côtés '
     'consécutifs de même longueur, un losange ; les deux, un carré. Un carré est à la fois un rectangle et '
     'un losange.',
     '{{if:k==1|$ABCD$ est $' + c1('\\text{un rectangle}') + '$ ; rien ne dit que ses côtés sont égaux.|'
     '{{if:k==2|$ABCD$ est $' + c1('\\text{un losange}') + '$ ; rien ne dit qu\'il a un angle droit.|'
     '{{if:k==3|$ABCD$ est $' + c1('\\text{un carré}') + '$, donc aussi un rectangle et un losange : on coche '
     'les trois.|$' + c1('\\text{On ne peut rien affirmer}') + '$ de plus : $ABCD$ est un parallélogramme, '
     'peut-être quelconque.}}}}}}'],
    'Un parallélogramme qui a un angle droit est un rectangle ; deux côtés consécutifs de même longueur, un '
    'losange. Lis seulement ce qui est codé.',
)
SPECS_V15 = [
    spec('Angle droit codé : rectangle', 3, {'k': '1'}, 'correct', ['0']),
    spec('Erreur : carré à l\'œil (rectangle et carré)', 3, {'k': '1'}, 'incorrect', ['0;2']),
    spec('Côtés consécutifs égaux : losange', 3, {'k': '2'}, 'correct', ['1']),
    spec('Erreur : rectangle (pas d\'angle droit codé)', 3, {'k': '2'}, 'incorrect', ['0;1']),
    spec('Les deux codés : carré, rectangle et losange', 3, {'k': '3'}, 'correct', ['0;1;2']),
    spec('Partiel : carré coché seul (rectangle et losange oubliés)', 3, {'k': '3'}, 'unoptimal_form', ['2']),
    spec('Rien de codé : on ne peut rien affirmer', 3, {'k': '4'}, 'correct', ['3']),
    spec('Côtés opposés égaux : on ne peut rien affirmer', 3, {'k': '5'}, 'correct', ['3']),
    spec('Erreur : losange (côtés opposés lus comme consécutifs)', 3, {'k': '5'}, 'incorrect', ['1']),
    spec('Erreur : rectangle à l\'œil', 3, {'k': '5'}, 'incorrect', ['0']),
]

# =============================================================================================
# V16 — 22d947f4 : losange, rectangle, triangle équilatéral (indices 6, 7, 8)
# =============================================================================================

TRIPLETS = [
    var('t', '0..4'),
    var('k', '1..6'),
    var('p', '{{if:t==0|3|}}{{if:t==1|5|}}{{if:t==2|8|}}{{if:t==3|7|}}{{if:t==4|20|}}'),
    var('q', '{{if:t==0|4|}}{{if:t==1|12|}}{{if:t==2|15|}}{{if:t==3|24|}}{{if:t==4|21|}}'),
    var('hy', '{{if:t==0|5|}}{{if:t==1|13|}}{{if:t==2|17|}}{{if:t==3|25|}}{{if:t==4|29|}}'),
    var('r', '0..1'),
]

# (g) losange : OA = oa et OB = ob côtés de l'angle droit, AB = c l'hypoténuse
MSG_V16_MOITIE = 'Tu as calculé OB, la moitié de la diagonale : [BD] mesure le double.'
MSG_V16_AUTRE = 'Tu as calculé l\'autre diagonale, [AC] : on demande [BD].'
MSG_V16_RACINE = 'Tu as oublié la racine carrée : le théorème de Pythagore donne OB², pas OB.'
X_LOS = '{{eval:round(100*4*(oa)/max(oa, ob))/100;d}}'
Y_LOS = '{{eval:round(100*4*(ob)/max(oa, ob))/100;d}}'
V16_G = variation(
    '$ABCD$ est un **losange** ; ses diagonales se coupent en $O$. On donne $AB = {{c}}~\\unit{cm}$ et '
    '$OA = {{oa}}~\\unit{cm}$. Calcule la longueur de la diagonale $[BD]$.\n\n'
    + bloc('figure',
           'fenetre: -5 ; 5 ; {{eval:-round(10*(max(4*(ob)/max(oa, ob), 1.5) + 0.9))/10;d}} ; '
           '{{eval:round(10*(max(4*(ob)/max(oa, ob), 1.5) + 0.9))/10;d}}',
           'description: Losange ABCD et ses diagonales [AC] et [BD], perpendiculaires, qui se coupent en O.',
           '---',
           'A = point(-' + X_LOS + ', 0, etiquette="gauche")',
           'B = point(0, -' + Y_LOS + ', etiquette="bas")',
           'C = point(' + X_LOS + ', 0, etiquette="droite")',
           'D = point(0, ' + Y_LOS + ', etiquette="haut")',
           'O = point(0, 0, etiquette="haut-droite")',
           'polygone(A, B, C, D)',
           'segment(A, C)',
           'segment(B, D)',
           'angle(A, O, B, marque="carre")')
    + '\n\n$BD = ?~\\unit{cm}$',
    TRIPLETS + [var('oa', 'eval:(k)*((r)*(q) + (1-(r))*(p))'), var('ob', 'eval:(k)*((r)*(p) + (1-(r))*(q))'),
                var('c', 'eval:(k)*(hy)')],
    [case('{{eval:2*(ob)}}', [erreur('{{ob}}', MSG_V16_MOITIE, 'Demi-diagonale OB'),
                              erreur('{{eval:2*(oa)}}', MSG_V16_AUTRE, 'Autre diagonale AC'),
                              erreur('{{eval:(ob)^2}}', MSG_V16_RACINE, 'Racine carrée oubliée')])],
    ['Les diagonales d\'un losange sont **perpendiculaires** et se coupent en leur **milieu** : le triangle '
     '$AOB$ est rectangle en $O$, d\'hypoténuse $[AB]$.',
     'D\'après le **théorème de Pythagore** : $$OB^2 = AB^2 - OA^2 = {{c}}^2 - {{oa}}^2 = {{eval:(c)^2}} - '
     '{{eval:(oa)^2}} = {{eval:(ob)^2}}$$ donc $OB = \\sqrt{ {{eval:(ob)^2}} } = {{ob}}~\\unit{cm}$.',
     '$O$ est le milieu de $[BD]$ : $BD = 2\\times OB = ' + c1('{{eval:2*(ob)}}~\\unit{cm}') + '$.'],
    'Les diagonales d\'un losange sont perpendiculaires et se coupent en leur milieu : cherche un triangle '
    'rectangle dont $[AB]$ est l\'hypoténuse.',
    conditions=['(k)*(hy) <= 30'],
)
V16_G_A = {'t': '0', 'k': '1', 'r': '0'}   # OA = 3, OB = 4, AB = 5 → BD = 8

# (h) rectangle : AB = L, BC = l, AC = d
MSG_V16_SOMME = 'Les longueurs ne s\'additionnent pas : dans le théorème de Pythagore, ce sont leurs carrés.'
MSG_V16_RACINE_H = 'Tu as oublié la racine carrée : le théorème de Pythagore donne AC², pas AC.'
W_REC = '{{eval:round(100*7*(lo)/max(lo, la))/100;d}}'
H_REC = '{{eval:round(100*7*(la)/max(lo, la))/100;d}}'
V16_H = variation(
    '$ABCD$ est un **rectangle** avec $AB = {{lo}}~\\unit{cm}$ et $BC = {{la}}~\\unit{cm}$. Calcule la '
    'longueur de sa diagonale $[AC]$.\n\n'
    + bloc('figure',
           'fenetre: -1 ; 8.2 ; -1 ; {{eval:round(10*(7*(la)/max(lo, la) + 1))/10;d}}',
           'description: Rectangle ABCD et sa diagonale [AC].',
           '---',
           'A = point(0, 0, etiquette="bas-gauche")',
           'B = point(' + W_REC + ', 0, etiquette="bas-droite")',
           'C = point(' + W_REC + ', ' + H_REC + ', etiquette="haut-droite")',
           'D = point(0, ' + H_REC + ', etiquette="haut-gauche")',
           'polygone(A, B, C, D)',
           'segment(A, C)',
           'angle(A, B, C, marque="carre")')
    + '\n\n$AC = ?~\\unit{cm}$',
    TRIPLETS + [var('lo', 'eval:(k)*((r)*(p) + (1-(r))*(q))'), var('la', 'eval:(k)*((r)*(q) + (1-(r))*(p))'),
                var('dg', 'eval:(k)*(hy)')],
    [case('{{dg}}', [erreur('{{eval:(lo)+(la)}}', MSG_V16_SOMME, 'Longueurs additionnées'),
                     erreur('{{eval:(dg)^2}}', MSG_V16_RACINE_H, 'Racine carrée oubliée')])],
    ['Un rectangle a quatre angles droits : le triangle $ABC$ est rectangle en $B$, d\'hypoténuse $[AC]$.',
     'D\'après le **théorème de Pythagore** : $$AC^2 = AB^2 + BC^2 = {{lo}}^2 + {{la}}^2 = {{eval:(lo)^2}} + '
     '{{eval:(la)^2}} = {{eval:(dg)^2}}$$',
     '$$AC = \\sqrt{ {{eval:(dg)^2}} } = ' + c1('{{dg}}~\\unit{cm}') + '$$'],
    'La diagonale coupe le rectangle en deux triangles rectangles : dans lequel $[AC]$ est-elle '
    'l\'hypoténuse ?',
    conditions=['(k)*(hy) <= 30'],
)
V16_H_A = {'t': '1', 'k': '1', 'r': '0'}   # AB = 12, BC = 5 → AC = 13

# (i) triangle équilatéral de côté c, hauteur AH
MSG_V16_BH = 'Tu as donné BH, la moitié du côté : la hauteur cherchée est [AH].'
MSG_V16_ADD = ('Tu as additionné les carrés : dans le triangle ABH rectangle en H, l\'hypoténuse est [AB], '
               'on soustrait.')
MSG_V16_RACINE_I = 'Tu as oublié la racine carrée : le théorème de Pythagore donne AH², pas AH.'
V16_I = variation(
    '$ABC$ est un triangle **équilatéral** de côté ${{c}}~\\unit{cm}$ ; $H$ est le milieu de $[BC]$. Calcule '
    'la hauteur $AH$, arrondie au dixième.\n\n'
    + bloc('figure',
           'fenetre: -1 ; 7 ; -1 ; 6.2',
           'description: Triangle équilatéral ABC et sa hauteur [AH], H milieu de [BC].',
           '---',
           'B = point(0, 0, etiquette="bas-gauche")',
           'C = point(6, 0, etiquette="bas-droite")',
           'A = point(3, 5.2, etiquette="haut")',
           'H = point(3, 0, etiquette="bas")',
           'polygone(A, B, C)',
           'segment(A, H)',
           'angle(A, H, C, marque="carre")',
           'marque_segment(B, H)',
           'marque_segment(H, C)')
    + '\n\n$AH \\approx ?~\\unit{cm}$',
    [var('c', '3..14')],
    [case('{{eval:round(10*(c)*sqrt(3)/2)/10;d}}',
          [erreur('{{eval:(c)/2;d}}', MSG_V16_BH, 'Moitié du côté'),
           erreur('{{eval:round(10*sqrt(5*(c)^2/4))/10;d}}', MSG_V16_ADD, 'Carrés additionnés'),
           erreur('{{eval:3*(c)^2/4;d}}', MSG_V16_RACINE_I, 'Racine carrée oubliée')])],
    ['$H$ est le milieu de $[BC]$ : $BH = {{c}} \\div 2 = {{eval:(c)/2;d}}~\\unit{cm}$. Dans un triangle '
     'équilatéral, la hauteur $[AH]$ est perpendiculaire à $[BC]$ : le triangle $ABH$ est rectangle en $H$, '
     'd\'hypoténuse $[AB]$.',
     'D\'après le **théorème de Pythagore** : $$AH^2 = AB^2 - BH^2 = {{c}}^2 - {{eval:(c)/2;d}}^2 = '
     '{{eval:(c)^2}} - {{eval:(c)^2/4;d}} = {{eval:3*(c)^2/4;d}}$$',
     '$$AH = \\sqrt{ {{eval:3*(c)^2/4;d}} } \\approx ' + c1('{{eval:round(10*(c)*sqrt(3)/2)/10;d}}~\\unit{cm}')
     + '$$ (à la calculatrice, arrondi au dixième).'],
    'Dans le triangle $ABH$, rectangle en $H$, l\'hypoténuse est $[AB]$ et $BH$ vaut la moitié du côté.',
    conditions=['abs(10*(c)*sqrt(3)/2 - round(10*(c)*sqrt(3)/2)) < 0.4'],
)
SPECS_V16 = [
    spec('Losange OA = 3, AB = 5 : OB = 4, BD = 8', 6, V16_G_A, 'correct', ['8']),
    spec('Erreur : OB = 4 au lieu de BD', 6, V16_G_A, 'incorrect', ['4'], MSG_V16_MOITIE),
    spec('Erreur : AC = 6, l\'autre diagonale', 6, V16_G_A, 'incorrect', ['6'], MSG_V16_AUTRE),
    spec('Erreur : racine oubliée, 16', 6, V16_G_A, 'incorrect', ['16'], MSG_V16_RACINE),
    spec('Losange OA = 12, AB = 13 (k = 2, r = 1 : OA = 24, OB = 10, AB = 26) : BD = 20', 6,
         {'t': '1', 'k': '2', 'r': '1'}, 'correct', ['20']),
    spec('Rectangle 12 × 5 : AC = 13', 7, V16_H_A, 'correct', ['13']),
    spec('Erreur : AB + BC = 17', 7, V16_H_A, 'incorrect', ['17'], MSG_V16_SOMME),
    spec('Erreur : racine oubliée, 169', 7, V16_H_A, 'incorrect', ['169'], MSG_V16_RACINE_H),
    spec('Équilatéral de côté 6 : AH ≈ 5,2', 8, {'c': '6'}, 'correct', ['5{,}2']),
    spec('Valeur non arrondie 5,196', 8, {'c': '6'}, 'incorrect', ['5{,}196']),
    spec('Erreur : BH = 3', 8, {'c': '6'}, 'incorrect', ['3'], MSG_V16_BH),
    spec('Erreur : carrés additionnés, 6,7', 8, {'c': '6'}, 'incorrect', ['6{,}7'], MSG_V16_ADD),
    spec('Erreur : racine oubliée, 27', 8, {'c': '6'}, 'incorrect', ['27'], MSG_V16_RACINE_I),
    spec('Équilatéral de côté 5 : AH ≈ 4,3', 8, {'c': '5'}, 'correct', ['4{,}3']),
]

# =============================================================================================
# V17 — 6a770d04 : base triangulaire quelconque (indice 7)
# =============================================================================================

MSG_V17_DEMI = ('Tu as oublié de diviser par 2 l\'aire du triangle : son aire est côté × hauteur relative '
                '÷ 2.')
MSG_V17_TIERS = ('Tu as oublié de diviser par 3 : c\'est le volume du prisme de même base et de même '
                 'hauteur, la pyramide en est le tiers.')
MSG_V17_DEUX = 'Tu as oublié les deux divisions : l\'aire du triangle ÷ 2, puis le volume ÷ 3.'
V17 = variation(
    'Une pyramide a pour base un triangle : un côté de ce triangle mesure ${{b}}~\\unit{cm}$ et la hauteur '
    'relative à ce côté mesure ${{t}}~\\unit{cm}$. La hauteur de la pyramide mesure ${{h}}~\\unit{cm}$. '
    'Calcule son volume.\n\n$\\mathcal{V} = ?~\\unit{cm^3}$',
    [var('b', '3..12'), var('t', '2..10'), var('h', '3..15')],
    [case('{{eval:(b)*(t)*(h)/6}}', [erreur('{{eval:(b)*(t)*(h)/3}}', MSG_V17_DEMI, 'Aire du triangle sans ÷ 2'),
                                     erreur('{{eval:(b)*(t)*(h)/2}}', MSG_V17_TIERS, '÷ 3 oublié'),
                                     erreur('{{eval:(b)*(t)*(h)}}', MSG_V17_DEUX, '÷ 2 et ÷ 3 oubliés')])],
    ['Volume d\'une pyramide : $$\\mathcal{V} = \\dfrac{\\text{aire de la base} \\times \\text{hauteur}}{3}$$',
     'Aire de la base (triangle) : $\\dfrac{ {{b}} \\times {{t}} }{2} = {{eval:(b)*(t)/2;d}}~\\unit{cm^2}$.',
     '$$\\mathcal{V} = \\dfrac{ {{eval:(b)*(t)/2;d}} \\times {{h}} }{3} = '
     + c1('{{eval:(b)*(t)*(h)/6}}~\\unit{cm^3}') + '$$'],
    'Calcule d\'abord l\'aire du triangle de base (côté × hauteur relative ÷ 2), puis applique la formule du '
    'volume d\'une pyramide.',
    conditions=['((b)*(t)*(h)) % 6 == 0', 'b != t', 'h != 3'],
)
SPECS_V17 = [
    spec('Côté 6, hauteur relative 4, hauteur 5 : 20', 7, {'b': '6', 't': '4', 'h': '5'}, 'correct', ['20']),
    spec('Erreur : aire sans ÷ 2, 40', 7, {'b': '6', 't': '4', 'h': '5'}, 'incorrect', ['40'], MSG_V17_DEMI),
    spec('Erreur : ÷ 3 oublié, 60', 7, {'b': '6', 't': '4', 'h': '5'}, 'incorrect', ['60'], MSG_V17_TIERS),
    spec('Erreur : rien divisé, 120', 7, {'b': '6', 't': '4', 'h': '5'}, 'incorrect', ['120'], MSG_V17_DEUX),
    spec('Côté 5, hauteur relative 3, hauteur 8 : 20', 7, {'b': '5', 't': '3', 'h': '8'}, 'correct', ['20']),
]

# =============================================================================================
# Q1 — f5585668 : droite verticale x = a (indice 2)
# =============================================================================================

MSG_Q1_HORIZ = ('Tu as donné une droite horizontale : $d$ est verticale, tous ses points ont la même '
                'abscisse.')
MSG_Q1_ORD = ('Tu as écrit l\'ordonnée d\'un point : l\'équation d\'une droite verticale donne l\'abscisse '
              'commune à tous ses points.')
Q1 = variation(
    'La droite $d$ est tracée en pointillés dans le repère ci-dessous ; elle passe par les points $A$ et $B$.'
    '\n\n'
    + bloc('courbe', *REPERE_6,
           'asymptotes: x={{a}}',
           'points: A({{a}} ; {{ya}}), B({{a}} ; {{yb}})',
           'taille: moyenne',
           'description: Droite verticale d tracée dans un repère gradué de 1 en 1, passant par les points A '
           'et B, qui ont la même abscisse.')
    + '\n\nDonne l\'**équation réduite** de la droite $d$.\n\n$?$',
    [var('a', '1..5;±'), var('ya', '-5..5'), var('yb', '-5..5')],
    [case('x={{a}}', [erreur('y={{a}}', MSG_Q1_HORIZ, 'Horizontale au lieu de verticale'),
                      erreur('x={{ya}}', MSG_Q1_ORD, 'Ordonnée de A au lieu de l\'abscisse')],
          answerKind='equation', requiredForm='reduite')],
    ['$A$ et $B$ ont la même abscisse, ${{a}}$ : la droite $d$ est **verticale**. Elle n\'a pas de pente, '
     'son équation réduite n\'est pas de la forme $y=mx+p$.',
     'Tous les points de $d$, et eux seuls, ont pour abscisse ${{a}}$ : $d$ a pour équation réduite $'
     + c1('x={{a}}') + '$.'],
    'Compare les coordonnées de $A$ et de $B$ : laquelle ne change pas quand on se déplace sur la droite ?',
    conditions=['yb - ya >= 3', 'ya != a', 'ya != -(a)', 'yb != a', 'yb != -(a)'],
)
Q1_A = {'a': '3', 'ya': '-2', 'yb': '4'}
SPECS_Q1 = [
    spec('Verticale par A(3 ; −2) et B(3 ; 4) : x = 3', 2, Q1_A, 'correct', ['x=3']),
    spec('Erreur : horizontale y = 3', 2, Q1_A, 'incorrect', ['y=3'], MSG_Q1_HORIZ),
    spec('Erreur : ordonnée de A, x = −2', 2, Q1_A, 'incorrect', ['x=-2'], MSG_Q1_ORD),
    spec('Verticale par (−3 ; −2) et (−3 ; 4) : x = −3', 2, {'a': '-3', 'ya': '-2', 'yb': '4'}, 'correct', ['x=-3']),
    spec('Erreur : x = 3 sur la droite x = −3', 2, {'a': '-3', 'ya': '-2', 'yb': '4'}, 'incorrect', ['x=3']),
]

# =============================================================================================
# Écriture
# =============================================================================================

ajouter('7d605742', [V9], SPECS_V9)
ajouter('2cfae58d', [V10_C, V10_D], SPECS_V10)
ajouter('7c0f1c1a', [V11], SPECS_V11)
ajouter('f381c646', [V12], SPECS_V12)
ajouter('d4f38d30', [LIRE_D, LIRE_E], SPECS_LIRE)
ajouter('d4d56c1b', [PLACER_D, PLACER_E], SPECS_PLACER)
ajouter('a69eb7f7', [V14], SPECS_V14)
ajouter('bd4bc904', [V15], SPECS_V15)
ajouter('22d947f4', [V16_G, V16_H, V16_I], SPECS_V16)
ajouter('6a770d04', [V17], SPECS_V17)
ajouter('f5585668', [Q1], SPECS_Q1)

mettre_en_forme()

print('Variations ajoutées : 7d605742 +1, 2cfae58d +2, 7c0f1c1a +1, f381c646 +1, d4f38d30 +2, '
      'd4d56c1b +2, a69eb7f7 +1, bd4bc904 +1, 22d947f4 +3, 6a770d04 +1, f5585668 +1')
