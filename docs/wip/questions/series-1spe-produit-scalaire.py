"""Écrit les modèles neufs du chantier series-1spe-produit-scalaire dans scripts/questions/1spe-series-produit-scalaire/.

Phase 0 : docs/wip/series-1spe-produit-scalaire-progress.md, section « Lot des modèles : phase 0 (validation 3) »,
validée par David le 2026-12-13 (« je valide ») : 18 modèles (A à J).

- Marqueur « question de cours » (`options.courseQuestion`) sur les Cours et les Méthodes ; les cartes
  portent en plus `options.courseCard` (non évaluables, modèles à part).
- Case choix mélangée : la bonne proposition écrite en premier (index 0). Étapes à ranger : ```ranger,
  `signe: aucun`, étapes écrites dans le bon ordre ; réponses des specs = places dans l'ordre AFFICHÉ
  (ranger-attendus.ts).
- Angles en degrés, comme les modèles publiés du chapitre. Aucune variable `e` (Euler).
- Un coup de pouce par variation, qui ne donne jamais la réponse.

Usage : python3 docs/wip/questions/series-1spe-produit-scalaire.py scripts/questions/1spe-series-produit-scalaire
"""
import json
import math
import os
import re
import sys

DOSSIER = sys.argv[1]

PS = 'Géométrie > Produit scalaire'


def R(sous_notion, code):
    return {'noeud': PS + (' > ' + sous_notion if sous_notion else ''), 'point': code}


R_310 = R('expressions du produit scalaire', '1SPE-310')
R_412 = R('expressions du produit scalaire', '1SPE-412')
R_313 = R('expressions du produit scalaire', '1SPE-313')
R_321 = R('expressions du produit scalaire', '1SPE-321')
R_311 = R('propriétés', '1SPE-311')
R_312 = R('propriétés', '1SPE-312')
R_413 = R('propriétés', '1SPE-413')
R_318 = R('propriétés', '1SPE-318')
R_315 = R('angles et longueurs', '1SPE-315')
R_416 = R('angles et longueurs', '1SPE-416')
R_316 = R('angles et longueurs', '1SPE-316')
R_319 = R('angles et longueurs', '1SPE-319')
R_317 = R('lieux de points', '1SPE-317')
R_436 = R(None, '1SPE-436')

U, V, W = '\\vec{u}', '\\vec{v}', '\\vec{w}'


def VA(p):
    return '\\overrightarrow{' + p + '}'


def N(x):
    return '\\lVert ' + x + '\\rVert'


# ---------------------------------------------------------------------------------------------
# Briques (comme series-1spe-exponentielle.py)
# ---------------------------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if status == 'bad_form':
        expected['constraintViolations'] = ['form']
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, description, variations, specs, rangement, level=1, delay=60, cours=True,
           carte=False):
    m = {'rangement': rangement, 'title': title, 'description': description,
         'grades': ['1_SPE'], 'level': level, 'delay': delay, 'status': 'draft', 'shared': {},
         'variations': variations, 'testSpecs': specs}
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    if options:
        m['options'] = options
    return m


def carte(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def variation(statement, variables, blanks, steps, hint):
    return {'statement': statement, 'variables': variables, 'conditions': [], 'blanks': blanks,
            'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    arrondi = re.search(r';a(\d)}}$', attendue)
    if arrondi:
        c['precision'] = {'type': 'decimal', 'digits': int(arrondi.group(1))}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def specs_choix(vi, n, variables=None):
    out = [spec('Bonne réponse', vi, '0', 'correct', variables)]
    for k in range(1, n):
        out.append(spec('Erreur : proposition ' + str(k), vi, str(k), 'incorrect', variables))
    return out


def specs_ranger(vi, juste):
    """`juste` = places dans l'ordre affiché sous le tirage fixe (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct'),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect')]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect'))
    return out


def ar(x, n):
    """Arrondi décimal écrit comme l'attend la case (point décimal)."""
    s = ('{:.' + str(n) + 'f}').format(round(x + 1e-12, n))
    return s.rstrip('0').rstrip('.') if '.' in s else s


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    # Garder l'id écrit en tête par create-questions --publier, s'il existe
    if os.path.exists(chemin):
        with open(chemin, encoding='utf-8') as f:
            ancien = json.load(f)
        if 'id' in ancien:
            m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')



# Places des étapes à ranger dans l'ordre AFFICHÉ, sous le tirage fixe des specs, relevées par
# scripts/questions/ranger-attendus.ts.
ORDRES = json.loads('{"D3-0":["3","0","1","2"],"G3-0":["3","0","1","2"]}')


def ordre(cle, n=4):
    return ORDRES.get(cle, [str(k) for k in range(n)])


AB, AC, AH, CD = VA('AB'), VA('AC'), VA('AH'), VA('CD')

# =============================================================================================
# A. Projection et cosinus · Cours
# =============================================================================================

a1 = [
    carte('Calculer $' + AB + '\\cdot' + AC + '$ par la projection orthogonale ? $' + U + '\\cdot' + V
          + '$ par le cosinus ?',
          ['**Projection** : si $H$ est le projeté orthogonal de $C$ sur la droite $(AB)$, alors $' + AB
           + '\\cdot' + AC + '=' + AB + '\\cdot' + AH + '$.',
           'Donc $' + AB + '\\cdot' + AC + '=AB\\times AH$ si $' + AB + '$ et $' + AH + '$ sont de même '
           'sens, et $' + AB + '\\cdot' + AC + '=-AB\\times AH$ s\'ils sont de sens contraires.',
           '**Cosinus** : pour deux vecteurs non nuls, $' + U + '\\cdot' + V + '=' + N(U) + '\\times' + N(V)
           + '\\times\\cos\\left(' + U + ',' + V + '\\right)$.'],
          'Une projection sur une droite, ou deux longueurs et un angle.'),
]
ecrire('A1-carte-projection-et-cosinus', modele(
    'Carte : produit scalaire par la projection et par le cosinus',
    'Carte : AB·AC = AB·AH (H projeté de C sur (AB)), ± AB × AH selon le sens ; u·v = ‖u‖ × ‖v‖ × '
    'cos(u, v).',
    a1, [], R_310, carte=True))

a2 = [
    choix('Soit $' + U + '$ et $' + V + '$ deux vecteurs non nuls dont l\'angle $\\left(' + U + ',' + V
          + '\\right)$ est **obtus** (entre $90^\\circ$ et $180^\\circ$). Le produit scalaire $' + U
          + '\\cdot' + V + '$ est :',
          'strictement négatif',
          ['strictement positif', 'nul', 'positif ou négatif selon les normes'],
          ['$' + U + '\\cdot' + V + '=' + N(U) + '\\times' + N(V) + '\\times\\cos\\left(' + U + ',' + V
           + '\\right)$ : les normes sont positives, le signe est celui du cosinus.',
           'Pour un angle obtus, le cosinus est négatif : le produit scalaire est **strictement négatif**.'],
          'Les normes sont positives : quel facteur donne le signe ?'),
    choix('Soit $A$, $B$, $C$ trois points distincts et $H$ le projeté orthogonal de $C$ sur la droite '
          '$(AB)$. Le point $A$ est **entre** $H$ et $B$. Le produit scalaire $' + AB + '\\cdot' + AC
          + '$ est :',
          'strictement négatif',
          ['strictement positif', 'nul', 'égal à $AB\\times AH$'],
          ['$' + AB + '\\cdot' + AC + '=' + AB + '\\cdot' + AH + '$.',
           'Comme $A$ est entre $H$ et $B$, les vecteurs $' + AB + '$ et $' + AH + '$ sont de sens '
           'contraires : $' + AB + '\\cdot' + AC + '=-AB\\times AH<0$.'],
          'Les vecteurs $' + AB + '$ et $' + AH + '$ sont-ils de même sens ?'),
    choix('Soit $A$, $B$, $C$ trois points distincts. Le projeté orthogonal de $C$ sur la droite $(AB)$ '
          'est le point $A$ lui-même. Le produit scalaire $' + AB + '\\cdot' + AC + '$ est :',
          'nul',
          ['strictement positif', 'strictement négatif', 'égal à $AB\\times AC$'],
          ['Le projeté de $C$ est $A$ : $' + AB + '\\cdot' + AC + '=' + AB + '\\cdot' + VA('AA')
           + '=0$.',
           'L\'angle $\\widehat{BAC}$ est droit : $' + AB + '$ et $' + AC + '$ sont orthogonaux.'],
          'Remplace $C$ par son projeté : que devient le second vecteur ?'),
]
ecrire('A2-cours-signe-du-produit-scalaire', modele(
    'Cours : le signe du produit scalaire',
    'Choix : angle obtus → produit scalaire négatif ; projeté du côté opposé à B → négatif ; projeté en '
    'A → nul.',
    a2, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R_412))

# =============================================================================================
# B. Coordonnées en base orthonormée · Cours
# =============================================================================================

b1 = [
    carte('En base orthonormée $(\\vec{i},\\vec{j})$, avec $' + U + '\\begin{pmatrix}x\\\\y\\end{pmatrix}$ '
          'et $' + V + '\\begin{pmatrix}x\'\\\\y\'\\end{pmatrix}$ : produit scalaire ? norme ? coordonnées ?',
          ['$' + U + '\\cdot' + V + '=xx\'+yy\'$.',
           '$' + N(U) + '=\\sqrt{x^2+y^2}$, car $' + N(U) + '^2=' + U + '\\cdot' + U + '$.',
           '$x=' + U + '\\cdot\\vec{i}$ et $y=' + U + '\\cdot\\vec{j}$.',
           'Ces formules ne valent que dans une base **orthonormée**.'],
          'Abscisses ensemble, ordonnées ensemble.'),
]
ecrire('B1-carte-produit-scalaire-en-base-orthonormee', modele(
    'Carte : produit scalaire en base orthonormée',
    'Carte : u·v = xx\' + yy\', ‖u‖ = √(x² + y²), x = u·i et y = u·j, en base orthonormée seulement.',
    b1, [], R_313, carte=True))

# =============================================================================================
# C. Bilinéarité et symétrie · Cours
# =============================================================================================

c1 = [
    choix('Soit $' + U + '$, $' + V + '$ deux vecteurs et $k$ un réel. Le produit scalaire $\\left(k' + U
          + '\\right)\\cdot' + V + '$ est égal à :',
          '$k\\left(' + U + '\\cdot' + V + '\\right)$',
          ['$k^2\\left(' + U + '\\cdot' + V + '\\right)$', '$k+' + U + '\\cdot' + V + '$',
           '$\\left(k' + U + '\\right)\\cdot\\left(k' + V + '\\right)$'],
          ['Le produit scalaire est **bilinéaire** : un facteur réel sort du produit.',
           '$\\left(k' + U + '\\right)\\cdot' + V + '=k\\left(' + U + '\\cdot' + V + '\\right)$. '
           'En revanche $\\left(k' + U + '\\right)\\cdot\\left(k' + V + '\\right)=k^2\\left(' + U + '\\cdot'
           + V + '\\right)$.'],
          'Le réel $k$ ne multiplie qu\'un seul des deux vecteurs.'),
    choix('Soit $' + U + '$, $' + V + '$ et $' + W + '$ trois vecteurs. Le produit scalaire $' + U
          + '\\cdot\\left(' + V + '+' + W + '\\right)$ est égal à :',
          '$' + U + '\\cdot' + V + '+' + U + '\\cdot' + W + '$',
          ['$\\left(' + U + '\\cdot' + V + '\\right)\\times\\left(' + U + '\\cdot' + W + '\\right)$',
           '$' + U + '\\cdot' + V + '+' + V + '\\cdot' + W + '$',
           '$' + U + '+' + V + '\\cdot' + W + '$'],
          ['On développe comme un produit de nombres : $' + U + '\\cdot\\left(' + V + '+' + W
           + '\\right)=' + U + '\\cdot' + V + '+' + U + '\\cdot' + W + '$ (bilinéarité).'],
          'On développe comme $a(b+c)$.'),
    choix('Soit $' + U + '$ un vecteur. Le produit scalaire $' + U + '\\cdot' + U + '$ est égal à :',
          '$' + N(U) + '^2$',
          ['$2' + N(U) + '$', '$' + N(U) + '$', '$0$'],
          ['L\'angle de $' + U + '$ avec lui-même est nul et $\\cos0=1$ : $' + U + '\\cdot' + U + '='
           + N(U) + '\\times' + N(U) + '=' + N(U) + '^2$.',
           'On l\'appelle le **carré scalaire** de $' + U + '$.'],
          'Utilise $' + U + '\\cdot' + V + '=' + N(U) + '\\times' + N(V) + '\\times\\cos\\left(' + U
          + ',' + V + '\\right)$ avec $' + V + '=' + U + '$.'),
]
ecrire('C1-cours-regles-de-calcul', modele(
    'Cours : règles de calcul du produit scalaire',
    'Choix : (ku)·v = k(u·v) ; u·(v + w) = u·v + u·w ; u·u = ‖u‖² (carré scalaire).',
    c1, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R_312))

c2 = [
    carte('Propriétés de calcul du produit scalaire ?',
          ['**Symétrie** : $' + U + '\\cdot' + V + '=' + V + '\\cdot' + U + '$.',
           '**Bilinéarité** : $\\left(k' + U + '\\right)\\cdot' + V + '=k\\left(' + U + '\\cdot' + V
           + '\\right)$ et $' + U + '\\cdot\\left(' + V + '+' + W + '\\right)=' + U + '\\cdot' + V + '+'
           + U + '\\cdot' + W + '$ (de même à gauche).',
           '**Carré scalaire** : $' + U + '\\cdot' + U + '=' + N(U) + '^2$.'],
          'On calcule comme avec des nombres, ou presque.'),
]
ecrire('C2-carte-symetrie-et-bilinearite', modele(
    'Carte : symétrie et bilinéarité du produit scalaire',
    'Carte : symétrie, bilinéarité (facteur réel, distributivité), carré scalaire.',
    c2, [], R_413, carte=True))

# =============================================================================================
# D. Orthogonalité · Cours et Méthodes
# =============================================================================================

d1 = [
    carte('Vecteurs orthogonaux : comment le reconnaître par le produit scalaire ?',
          ['$' + U + '$ et $' + V + '$ sont **orthogonaux** si et seulement si $' + U + '\\cdot' + V
           + '=0$.',
           'En base orthonormée : $xx\'+yy\'=0$.',
           'Le vecteur nul est orthogonal à tout vecteur.',
           'Les droites $(AB)$ et $(CD)$ sont perpendiculaires si et seulement si $' + AB + '\\cdot' + CD
           + '=0$.'],
          'Un produit scalaire qui s\'annule.'),
]
ecrire('D1-carte-orthogonalite', modele(
    'Carte : orthogonalité et produit scalaire',
    'Carte : u ⊥ v ⇔ u·v = 0 ; xx\' + yy\' = 0 en base orthonormée ; vecteur nul ; (AB) ⊥ (CD) ⇔ '
    'AB·CD = 0.',
    d1, [], R_311, carte=True))

d2 = [
    choix('Dans un repère orthonormé, on connaît les coordonnées de $A$, $B$, $C$ et $D$. Pour démontrer '
          'que les droites $(AB)$ et $(CD)$ sont **perpendiculaires**, on montre que :',
          '$' + AB + '\\cdot' + CD + '=0$',
          ['le déterminant de $' + AB + '$ et $' + CD + '$ est nul', '$AB=CD$',
           '$' + AB + '$ et $' + CD + '$ ont la même norme'],
          ['Deux droites sont perpendiculaires quand leurs vecteurs directeurs sont orthogonaux, '
           'c\'est-à-dire quand leur produit scalaire est nul.',
           'Un déterminant nul dirait au contraire que les droites sont **parallèles**.'],
          'Quel calcul dit que deux vecteurs sont orthogonaux ?'),
    choix('Dans un repère orthonormé, on connaît les coordonnées de $A$, $B$ et $C$. Pour démontrer que '
          'le triangle $ABC$ est **rectangle en $A$**, on calcule :',
          '$' + AB + '\\cdot' + AC + '$, et on montre qu\'il est nul',
          ['$' + VA('BA') + '\\cdot' + VA('BC') + '$, et on montre qu\'il est nul',
           'le déterminant de $' + AB + '$ et $' + AC + '$, et on montre qu\'il est nul',
           '$AB$ et $AC$, et on montre qu\'ils sont égaux'],
          ['Le triangle est rectangle en $A$ quand les côtés issus de $A$ sont perpendiculaires : '
           '$' + AB + '\\cdot' + AC + '=0$.',
           'Un produit nul en $B$ dirait que le triangle est rectangle en $B$.'],
          'L\'angle droit est en $A$ : quels côtés sont perpendiculaires ?'),
    choix('$ABCD$ est un quadrilatère dont on connaît les coordonnées des sommets dans un repère '
          'orthonormé. Pour démontrer que ses **diagonales sont perpendiculaires**, on calcule :',
          '$' + AC + '\\cdot' + VA('BD') + '$, et on montre qu\'il est nul',
          ['$' + AB + '\\cdot' + VA('BC') + '$, et on montre qu\'il est nul',
           'les coefficients directeurs de $(AC)$ et $(BD)$, et on montre qu\'ils sont égaux',
           '$AC$ et $BD$, et on montre qu\'elles sont égales'],
          ['Les diagonales sont $[AC]$ et $[BD]$ : elles sont perpendiculaires si et seulement si $'
           + AC + '\\cdot' + VA('BD') + '=0$.',
           '$' + AB + '\\cdot' + VA('BC') + '=0$ dirait que l\'angle $\\widehat{ABC}$ est droit ; des '
           'coefficients directeurs égaux, que les droites sont parallèles.'],
          'Quelles sont les diagonales de $ABCD$ ?'),
]
ecrire('D2-methode-demontrer-une-perpendicularite', modele(
    'Méthode : démontrer une perpendicularité',
    'Choix de la démarche, sans calcul : droites perpendiculaires, triangle rectangle en A, diagonales '
    'perpendiculaires → un produit scalaire nul ; pièges : déterminant, longueurs.',
    d2, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R_318, level=2))

d3 = [
    ranger('Dans un repère orthonormé, $A(1\\,;2)$, $B(4\\,;3)$ et $C(0\\,;5)$. On veut démontrer que '
           'le triangle $ABC$ est rectangle en $A$. Range les étapes dans l\'ordre.',
           ['Calculer les coordonnées : $' + AB + '\\begin{pmatrix}3\\\\1\\end{pmatrix}$ et $' + AC
            + '\\begin{pmatrix}-1\\\\3\\end{pmatrix}$',
            'Calculer le produit scalaire : $' + AB + '\\cdot' + AC + '=3\\times(-1)+1\\times3$',
            'Constater qu\'il est nul : $' + AB + '\\cdot' + AC + '=0$',
            'Conclure : $' + AB + '$ et $' + AC + '$ sont orthogonaux, donc $ABC$ est rectangle en $A$'],
           ['Pour un produit scalaire en coordonnées, il faut d\'abord les coordonnées des deux vecteurs.',
            'Puis on calcule $xx\'+yy\'$, on constate qu\'il est nul et on conclut.'],
           'Que faut-il connaître pour calculer $xx\'+yy\'$ ?'),
]
ecrire('D3-methode-triangle-rectangle-par-les-coordonnees', modele(
    'Méthode : triangle rectangle par les coordonnées',
    'Étapes à ranger : coordonnées de AB et AC, produit scalaire, il est nul, conclure.',
    d3, specs_ranger(0, ordre('D3-0')), R_318, level=2))

# =============================================================================================
# E. Carré scalaire et normes · Cours
# =============================================================================================

e1 = [
    choix('Soit $' + U + '$ et $' + V + '$ deux vecteurs. Le produit scalaire $' + U + '\\cdot' + V
          + '$ est égal à :',
          '$\\dfrac{1}{2}\\left(' + N(U + '+' + V) + '^2-' + N(U) + '^2-' + N(V) + '^2\\right)$',
          ['$' + N(U + '+' + V) + '^2-' + N(U) + '^2-' + N(V) + '^2$',
           '$\\dfrac{1}{2}\\left(' + N(U) + '^2+' + N(V) + '^2-' + N(U + '+' + V) + '^2\\right)$',
           '$\\dfrac{1}{2}\\left(' + N(U + '+' + V) + '^2+' + N(U) + '^2+' + N(V) + '^2\\right)$'],
          ['$' + N(U + '+' + V) + '^2=' + N(U) + '^2+2' + U + '\\cdot' + V + '+' + N(V) + '^2$.',
           'On isole $2' + U + '\\cdot' + V + '$, puis on divise par $2$.'],
          'Développe $' + N(U + '+' + V) + '^2$ et isole le produit scalaire.'),
    choix('Soit $' + U + '$ et $' + V + '$ deux vecteurs. Le produit scalaire $' + U + '\\cdot' + V
          + '$ est égal à :',
          '$\\dfrac{1}{2}\\left(' + N(U) + '^2+' + N(V) + '^2-' + N(U + '-' + V) + '^2\\right)$',
          ['$\\dfrac{1}{2}\\left(' + N(U + '-' + V) + '^2-' + N(U) + '^2-' + N(V) + '^2\\right)$',
           '$' + N(U) + '^2+' + N(V) + '^2-' + N(U + '-' + V) + '^2$',
           '$\\dfrac{1}{2}\\left(' + N(U) + '^2-' + N(V) + '^2-' + N(U + '-' + V) + '^2\\right)$'],
          ['$' + N(U + '-' + V) + '^2=' + N(U) + '^2-2' + U + '\\cdot' + V + '+' + N(V) + '^2$.',
           'Donc $2' + U + '\\cdot' + V + '=' + N(U) + '^2+' + N(V) + '^2-' + N(U + '-' + V)
           + '^2$, puis on divise par $2$.'],
          'Développe $' + N(U + '-' + V) + '^2$ et isole le produit scalaire.'),
    choix('Dans un triangle $ABC$, le produit scalaire $' + AB + '\\cdot' + AC + '$ est égal à :',
          '$\\dfrac{1}{2}\\left(AB^2+AC^2-BC^2\\right)$',
          ['$\\dfrac{1}{2}\\left(BC^2-AB^2-AC^2\\right)$', '$AB^2+AC^2-BC^2$',
           '$\\dfrac{1}{2}\\left(AB^2+BC^2-AC^2\\right)$'],
          ['$' + VA('BC') + '=' + AC + '-' + AB + '$, donc $BC^2=' + N(AC + '-' + AB) + '^2=AC^2-2'
           + AB + '\\cdot' + AC + '+AB^2$.',
           'D\'où $' + AB + '\\cdot' + AC + '=\\dfrac{1}{2}\\left(AB^2+AC^2-BC^2\\right)$.'],
          'Écris $' + VA('BC') + '$ à l\'aide de $' + AB + '$ et $' + AC + '$.'),
]
ecrire('E1-cours-produit-scalaire-a-partir-des-normes', modele(
    'Cours : produit scalaire à partir des normes',
    'Choix : u·v = ½(‖u + v‖² − ‖u‖² − ‖v‖²) = ½(‖u‖² + ‖v‖² − ‖u − v‖²) ; dans un triangle, '
    'AB·AC = ½(AB² + AC² − BC²).',
    e1, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R_416))

e2 = [
    carte('Développer $' + N(U + '+' + V) + '^2$ et $' + N(U + '-' + V) + '^2$ ? En déduire $' + U
          + '\\cdot' + V + '$ ?',
          ['$' + N(U + '+' + V) + '^2=' + N(U) + '^2+2' + U + '\\cdot' + V + '+' + N(V) + '^2$.',
           '$' + N(U + '-' + V) + '^2=' + N(U) + '^2-2' + U + '\\cdot' + V + '+' + N(V) + '^2$.',
           'Donc $' + U + '\\cdot' + V + '=\\dfrac{1}{2}\\left(' + N(U + '+' + V) + '^2-' + N(U) + '^2-'
           + N(V) + '^2\\right)=\\dfrac{1}{2}\\left(' + N(U) + '^2+' + N(V) + '^2-' + N(U + '-' + V)
           + '^2\\right)$.'],
          'Comme les identités remarquables.'),
]
ecrire('E2-carte-carre-scalaire-et-normes', modele(
    'Carte : carré d\'une somme de vecteurs, produit scalaire et normes',
    'Carte : ‖u + v‖² et ‖u − v‖² développés ; produit scalaire à partir des normes.',
    e2, [], R_315, carte=True))

# =============================================================================================
# F. Choisir la méthode de calcul · Méthodes
# =============================================================================================

INTRO_F = 'Quelle expression du produit scalaire est la plus directe ?'
LES4 = ['la projection orthogonale', 'les coordonnées : $xx\'+yy\'$',
        'les normes et l\'angle : $' + N(U) + '\\times' + N(V) + '\\times\\cos\\left(' + U + ',' + V
        + '\\right)$',
        'les normes seules : $\\dfrac{1}{2}\\left(AB^2+AC^2-BC^2\\right)$']


def f_var(enonce, k, raison, hint):
    autres = [x for i, x in enumerate(LES4) if i != k]
    return choix(enonce + ' ' + INTRO_F, LES4[k], autres, [raison], hint)


f1 = [
    f_var('Dans le triangle $ABC$, $H$ est le pied de la hauteur issue de $C$ ; on connaît $AB$ et $AH$. '
          'On veut $' + AB + '\\cdot' + AC + '$.', 0,
          'Le projeté de $C$ sur $(AB)$ est connu : $' + AB + '\\cdot' + AC + '=' + AB + '\\cdot' + AH
          + '$, donc $\\pm AB\\times AH$.',
          'Un pied de hauteur est un projeté orthogonal.'),
    f_var('Dans un repère orthonormé, on connaît $A(2\\,;-1)$, $B(5\\,;3)$ et $C(-1\\,;4)$. On veut $' + AB
          + '\\cdot' + AC + '$.', 1,
          'Les coordonnées des points donnent celles de $' + AB + '$ et $' + AC + '$ : on calcule $xx\'+yy\'$.',
          'Quelles données a-t-on : des longueurs, un angle, des coordonnées ?'),
    f_var('On sait que $' + N(U) + '=4$, $' + N(V) + '=3$ et que l\'angle $\\left(' + U + ',' + V
          + '\\right)$ mesure $60^\\circ$. On veut $' + U + '\\cdot' + V + '$.', 2,
          'Deux normes et l\'angle qu\'ils forment : $' + U + '\\cdot' + V + '=4\\times3\\times\\cos60^\\circ$.',
          'On connaît un angle : quelle formule l\'utilise ?'),
    f_var('Dans le triangle $ABC$, on connaît seulement $AB=5$, $AC=7$ et $BC=6$. On veut $' + AB + '\\cdot'
          + AC + '$.', 3,
          'On ne connaît que les longueurs des trois côtés : $' + AB + '\\cdot' + AC
          + '=\\dfrac{1}{2}\\left(AB^2+AC^2-BC^2\\right)$.',
          'On n\'a ni angle, ni projeté, ni coordonnées.'),
]
ecrire('F1-methode-choisir-l-expression-du-produit-scalaire', modele(
    'Méthode : choisir l\'expression du produit scalaire',
    'Choix de la démarche, sans calcul : pied de hauteur → projection ; coordonnées → xx\' + yy\' ; deux '
    'normes et l\'angle → cosinus ; trois côtés → normes.',
    f1, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4) + specs_choix(3, 4), R_321, level=2))

# =============================================================================================
# G. Al-Kashi et calcul d'angles · Cours et Méthodes
# =============================================================================================

g1 = [
    carte('Formule d\'Al-Kashi ? Cosinus de l\'angle de deux vecteurs ?',
          ['Dans tout triangle $ABC$ : $BC^2=AB^2+AC^2-2\\times AB\\times AC\\times\\cos\\widehat{BAC}$.',
           'Si l\'angle $\\widehat{BAC}$ est droit, $\\cos\\widehat{BAC}=0$ : c\'est le théorème de '
           'Pythagore.',
           'Pour deux vecteurs non nuls : $\\cos\\left(' + U + ',' + V + '\\right)=\\dfrac{' + U + '\\cdot'
           + V + '}{' + N(U) + '\\times' + N(V) + '}$.'],
          'Pythagore, avec un terme en plus.'),
]
ecrire('G1-carte-al-kashi-et-angle-de-deux-vecteurs', modele(
    'Carte : formule d\'Al-Kashi et angle de deux vecteurs',
    'Carte : BC² = AB² + AC² − 2 AB × AC × cos BAC (Pythagore si l\'angle est droit) ; cos(u, v) = '
    'u·v / (‖u‖ × ‖v‖).',
    g1, [], R_316, carte=True))

LES3 = ['le troisième côté, par la formule d\'Al-Kashi',
        'un angle, par la formule d\'Al-Kashi',
        'un angle, par le produit scalaire puis le cosinus']
g2 = [
    choix('Dans le triangle $ABC$, on connaît $AB=6$, $AC=4$ et $\\widehat{BAC}=50^\\circ$. Que peut-on '
          'calculer directement, et avec quoi ?',
          'la longueur $BC$, par la formule d\'Al-Kashi',
          ['la longueur $BC$, par le théorème de Pythagore',
           'l\'angle $\\widehat{ABC}$, par la formule d\'Al-Kashi',
           'la longueur $BC$, par $BC=AB\\times\\cos\\widehat{BAC}$'],
          ['Deux côtés et l\'angle qu\'ils forment : Al-Kashi donne le troisième côté, $BC^2=AB^2+AC^2'
           '-2\\times AB\\times AC\\times\\cos\\widehat{BAC}$.',
           'Pythagore et le cosinus du triangle rectangle demandent un angle droit.'],
          'Le triangle n\'est pas rectangle : quelle formule relie trois côtés et un angle ?'),
    choix('Dans le triangle $ABC$, on connaît $AB=5$, $AC=7$ et $BC=8$. Que peut-on calculer '
          'directement, et avec quoi ?',
          'l\'angle $\\widehat{BAC}$, par la formule d\'Al-Kashi',
          ['l\'angle $\\widehat{BAC}$, par $\\cos\\widehat{BAC}=\\dfrac{AB}{AC}$',
           'rien : il manque un angle',
           'l\'angle $\\widehat{BAC}$, par le théorème de Pythagore'],
          ['Les trois côtés sont connus : dans Al-Kashi, la seule inconnue est $\\cos\\widehat{BAC}$.',
           '$\\cos\\widehat{BAC}=\\dfrac{AB^2+AC^2-BC^2}{2\\times AB\\times AC}$, puis la calculatrice '
           'donne l\'angle.'],
          'Dans la formule d\'Al-Kashi, combien reste-t-il d\'inconnues ?'),
    choix('Dans un repère orthonormé, on connaît les coordonnées de $A$, $B$ et $C$. Pour mesurer l\'angle '
          '$\\widehat{BAC}$, on utilise :',
          'le produit scalaire $' + AB + '\\cdot' + AC + '$, les longueurs $AB$, $AC$, puis le cosinus',
          ['le déterminant de $' + AB + '$ et $' + AC + '$',
           'les coefficients directeurs de $(AB)$ et $(AC)$',
           'le théorème de Pythagore dans $ABC$'],
          ['$\\cos\\widehat{BAC}=\\dfrac{' + AB + '\\cdot' + AC + '}{AB\\times AC}$ : le produit scalaire '
           'et les longueurs se calculent avec les coordonnées.'],
          'Quelle formule donne le cosinus d\'un angle à partir de deux vecteurs ?'),
]
ecrire('G2-methode-que-calculer-dans-un-triangle', modele(
    'Méthode : que calculer dans un triangle, et avec quoi ?',
    'Choix de la démarche, sans calcul : deux côtés et l\'angle compris → troisième côté (Al-Kashi) ; '
    'trois côtés → un angle (Al-Kashi) ; coordonnées → angle par le produit scalaire.',
    g2, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R_319, level=2))

g3 = [
    ranger('Dans un repère orthonormé, $A(1\\,;1)$, $B(4\\,;1)$ et $C(2\\,;3)$. On veut mesurer l\'angle '
           '$\\widehat{BAC}$. Range les étapes dans l\'ordre.',
           ['Coordonnées : $' + AB + '\\begin{pmatrix}3\\\\0\\end{pmatrix}$ et $' + AC
            + '\\begin{pmatrix}1\\\\2\\end{pmatrix}$, puis $' + AB + '\\cdot' + AC + '=3\\times1+0\\times2=3$',
            'Longueurs : $AB=3$ et $AC=\\sqrt{1^2+2^2}=\\sqrt{5}$',
            'Cosinus : $\\cos\\widehat{BAC}=\\dfrac{' + AB + '\\cdot' + AC + '}{AB\\times AC}=\\dfrac{3}{3'
            '\\sqrt{5}}=\\dfrac{1}{\\sqrt{5}}$',
            'Angle, à la calculatrice : $\\widehat{BAC}\\approx63{,}4^\\circ$'],
           ['La formule $\\cos\\widehat{BAC}=\\dfrac{' + AB + '\\cdot' + AC + '}{AB\\times AC}$ demande le '
            'produit scalaire et les deux longueurs : on les calcule d\'abord.',
            'On en déduit le cosinus, puis l\'angle.'],
           'Quelle formule donne $\\cos\\widehat{BAC}$ ? Que faut-il calculer avant ?'),
]
ecrire('G3-methode-mesurer-un-angle-par-les-coordonnees', modele(
    'Méthode : mesurer un angle à partir des coordonnées',
    'Étapes à ranger : produit scalaire AB·AC, longueurs AB et AC, cosinus, angle à la calculatrice.',
    g3, specs_ranger(0, ordre('G3-0')), R_319, level=2))

# =============================================================================================
# H. Lieux de points · Cours
# =============================================================================================

MA, MB = VA('MA'), VA('MB')
h1 = [
    choix('Soit $A$ et $B$ deux points, $I$ le milieu de $[AB]$ et $M$ un point du plan. Le produit '
          'scalaire $' + MA + '\\cdot' + MB + '$ est égal à :',
          '$MI^2-IA^2$',
          ['$MI^2+IA^2$', '$MI^2-AB^2$', '$MA\\times MB$'],
          ['$' + MA + '=' + VA('MI') + '+' + VA('IA') + '$ et $' + MB + '=' + VA('MI') + '+' + VA('IB')
           + '=' + VA('MI') + '-' + VA('IA') + '$.',
           'Donc $' + MA + '\\cdot' + MB + '=MI^2-IA^2$ (comme $(a+b)(a-b)=a^2-b^2$).'],
          'Fais apparaître $I$ dans $' + MA + '$ et $' + MB + '$ par la relation de Chasles.'),
    choix('Soit $A$ et $B$ deux points distincts. L\'ensemble des points $M$ tels que $' + MA + '\\cdot'
          + MB + '=0$ est :',
          'le cercle de diamètre $[AB]$',
          ['la médiatrice de $[AB]$', 'le cercle de centre $A$ passant par $B$',
           'la droite perpendiculaire à $(AB)$ en $A$'],
          ['$' + MA + '\\cdot' + MB + '=MI^2-IA^2$, avec $I$ milieu de $[AB]$ : il est nul si et seulement '
           'si $MI=IA$.',
           'C\'est le cercle de centre $I$ et de rayon $\\dfrac{AB}{2}$ : le cercle de diamètre $[AB]$.'],
          'Pour $M$ différent de $A$ et de $B$, l\'angle $\\widehat{AMB}$ est droit.'),
    choix('Soit $A$ et $B$ deux points distincts et $M$ un point du cercle de diamètre $[AB]$, différent de '
          '$A$ et de $B$. Alors :',
          'le triangle $AMB$ est rectangle en $M$',
          ['le triangle $AMB$ est rectangle en $A$', 'le triangle $AMB$ est équilatéral',
           '$MA=MB$'],
          ['$M$ est sur le cercle de diamètre $[AB]$, donc $' + MA + '\\cdot' + MB + '=0$ : les vecteurs '
           '$' + MA + '$ et $' + MB + '$ sont orthogonaux.',
           'L\'angle $\\widehat{AMB}$ est droit : le triangle est rectangle en $M$.'],
          'Que vaut $' + MA + '\\cdot' + MB + '$ pour un point de ce cercle ?'),
]
ecrire('H1-cours-transformation-de-ma-mb', modele(
    'Cours : transformation de MA·MB et cercle de diamètre [AB]',
    'Choix : MA·MB = MI² − IA² (I milieu de [AB]) ; MA·MB = 0 ⇔ M sur le cercle de diamètre [AB] ; '
    'triangle rectangle inscrit.',
    h1, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R_317))

h2 = [
    carte('Transformer $' + MA + '\\cdot' + MB + '$ ? Ensemble des points $M$ tels que $' + MA + '\\cdot'
          + MB + '=0$ ?',
          ['Avec $I$ milieu de $[AB]$ : $' + MA + '\\cdot' + MB + '=MI^2-IA^2=MI^2-\\dfrac{AB^2}{4}$.',
           'Donc $' + MA + '\\cdot' + MB + '=0$ si et seulement si $MI=\\dfrac{AB}{2}$ : l\'ensemble '
           'cherché est le **cercle de diamètre $[AB]$**.',
           'Pour $M$ sur ce cercle, différent de $A$ et de $B$, le triangle $AMB$ est rectangle en $M$.'],
          'Faire apparaître le milieu de $[AB]$.'),
]
ecrire('H2-carte-cercle-de-diametre-ab', modele(
    'Carte : MA·MB et cercle de diamètre [AB]',
    'Carte : MA·MB = MI² − IA² ; MA·MB = 0 ⇔ M sur le cercle de diamètre [AB].',
    h2, [], R_317, carte=True))

# =============================================================================================
# J. Problèmes géométriques · Problèmes
# =============================================================================================

M_J1_SANS_COS = 'Tu as oublié le cosinus : seule la part de la force dans le sens du déplacement travaille.'
M_J1_SIN = 'Tu as pris le sinus de l\'angle : le travail utilise son cosinus.'
M_J1_COORD = 'On multiplie abscisse par abscisse et ordonnée par ordonnée, puis on ajoute.'

CTX_J1 = ('Le travail d\'une force constante $\\vec{F}$ le long d\'un déplacement rectiligne de $A$ à $B$ '
          'est le produit scalaire $W=\\vec{F}\\cdot' + AB + '$ (en joules, avec la force en newtons et '
          'le déplacement en mètres).\n\n')
j1 = [
    variation(CTX_J1 + 'On tire un chariot sur ${{d}}~\\unit{m}$ en ligne droite avec une corde qui fait un '
              'angle de $60^\\circ$ avec le sol ; la force exercée vaut ${{F}}~\\unit{N}$. Calcule le '
              'travail de cette force.\n\n$W=?~\\unit{J}$',
              [var('F', '40|50|80|100|120'), var('d', '10|15|20|25|30')],
              [case('{{eval:F*d/2}}', [
                  erreur('{{eval:F*d}}', M_J1_SANS_COS, 'Sans le cosinus'),
                  erreur('{{eval:F*d/2}}\\sqrt{3}', M_J1_SIN, 'Sinus')])],
              ['$W=F\\times AB\\times\\cos60^\\circ={{F}}\\times{{d}}\\times\\dfrac{1}{2}='
               '\\mathbf{ {{eval:F*d/2}} }~\\unit{J}$.'],
              'Utilise $\\vec{F}\\cdot' + AB + '=F\\times AB\\times\\cos\\theta$.'),
    variation(CTX_J1 + 'Une péniche est halée sur ${{d}}~\\unit{m}$ le long d\'un canal rectiligne par '
              'une corde qui fait un angle de $30^\\circ$ avec le canal ; la force exercée vaut '
              '${{F}}~\\unit{N}$. Calcule le travail de cette force, en valeur exacte.\n\n'
              '$W=?~\\unit{J}$',
              [var('F', '100|150|200'), var('d', '20|30|40')],
              [case('{{eval:F*d/2}}\\sqrt{3}', [
                  erreur('{{eval:F*d}}', M_J1_SANS_COS, 'Sans le cosinus'),
                  erreur('{{eval:F*d/2}}', M_J1_SIN, 'Sinus')])],
              ['$W=F\\times AB\\times\\cos30^\\circ={{F}}\\times{{d}}\\times\\dfrac{\\sqrt{3}}{2}='
               '\\mathbf{ {{eval:F*d/2}}\\sqrt{3} }~\\unit{J}$.'],
              'Quelle est la valeur exacte de $\\cos30^\\circ$ ?'),
    variation(CTX_J1 + 'Dans un repère orthonormé (unité : le mètre), un objet se déplace de $A$ à $B$ '
              'avec $' + AB + '\\begin{pmatrix}{{a}}\\\\{{b}}\\end{pmatrix}$, sous l\'action d\'une force '
              '$\\vec{F}\\begin{pmatrix}{{p}}\\\\{{q}}\\end{pmatrix}$ (en newtons). Calcule le travail de '
              'cette force.\n\n$W=?~\\unit{J}$',
              [var('a', '3..9'), var('b', '-6..-2'), var('p', '10|20|30|40'), var('q', '5|10|15')],
              [case('{{eval:p*a+q*b}}', [
                  erreur('{{eval:p*b+q*a}}', M_J1_COORD, 'Coordonnées croisées'),
                  erreur('{{eval:p*a-q*b}}', 'Attention au signe de l\'ordonnée du déplacement.',
                         'Signe')])],
              ['$W=\\vec{F}\\cdot' + AB + '={{p}}\\times{{a}}+{{q}}\\times\\left({{b}}\\right)='
               '\\mathbf{ {{eval:p*a+q*b}} }~\\unit{J}$.'],
              'En base orthonormée, $\\vec{F}\\cdot' + AB + '=xx\'+yy\'$.'),
]
j1s = [
    spec('F 80, d 20', 0, '800', 'correct', {'F': 80, 'd': 20}),
    spec('Sans le cosinus', 0, '1600', 'incorrect', {'F': 80, 'd': 20}, M_J1_SANS_COS),
    spec('Sinus', 0, '800\\sqrt{3}', 'incorrect', {'F': 80, 'd': 20}, M_J1_SIN),
    spec('F 200, d 40', 1, '4000\\sqrt{3}', 'correct', {'F': 200, 'd': 40}),
    spec('Sinus', 1, '4000', 'incorrect', {'F': 200, 'd': 40}, M_J1_SIN),
    spec('a 5, b −3, p 20, q 10', 2, '70', 'correct', {'a': 5, 'b': -3, 'p': 20, 'q': 10}),
    spec('Croisées', 2, '-10', 'incorrect', {'a': 5, 'b': -3, 'p': 20, 'q': 10}, M_J1_COORD),
]
ecrire('J1-probleme-travail-d-une-force', modele(
    'Problème : le travail d\'une force',
    'W = F·AB : chariot tiré à 60° (W = F × AB × cos 60°), péniche halée à 30° (valeur exacte), force '
    'et déplacement en coordonnées.',
    j1, j1s, R_436, level=3, delay=180, cours=False))

M_J2_SIGNE = 'Vérifie le signe : cos = (a² + b² − c²) / (2ab), où c est le côté opposé à l\'angle.'

j2 = [
    variation('La coupe d\'un toit est un triangle isocèle : les deux pans mesurent chacun ${{a}}~\\unit{m}$ '
              'et la largeur de la maison est ${{c}}~\\unit{m}$. Quel angle les deux pans forment-ils au '
              'faîtage ? Arrondis au degré.\n\n$?~^\\circ$',
              [var('a', '5|6|7|8'), var('c', '{{eval:a+2}}..{{eval:2*a-2}}'),
               var('q', '{{eval:(2*a^2-c^2)/(2*a^2)}}'), var('T', '{{eval:round(arccos(q)*180/\\pi)}}')],
              [case('{{T}}', [
                  erreur('{{eval:round(arccos(-q)*180/\\pi)}}', M_J2_SIGNE, 'Signe')])],
              ['Al-Kashi, avec $\\theta$ l\'angle au faîtage : ${{c}}^2={{a}}^2+{{a}}^2-2\\times{{a}}'
               '\\times{{a}}\\times\\cos\\theta$.',
               '$\\cos\\theta=\\dfrac{2\\times{{a}}^2-{{c}}^2}{2\\times{{a}}^2}$, puis la calculatrice donne '
               '$\\theta\\approx\\mathbf{ {{T}} }^\\circ$.'],
              'La largeur de la maison est le côté opposé à l\'angle cherché.'),
    variation('La coupe d\'un toit est un triangle : un pan mesure ${{a}}~\\unit{m}$, l\'autre '
              '${{b}}~\\unit{m}$, et la largeur de la maison est ${{c}}~\\unit{m}$. Quel angle les deux '
              'pans forment-ils au faîtage ? Arrondis au degré.\n\n$?~^\\circ$',
              [var('a', '4|5|6'), var('b', '{{eval:a+2}}|{{eval:a+3}}'), var('c', '{{eval:b+2}}..{{eval:a+b-2}}'),
               var('q', '{{eval:(a^2+b^2-c^2)/(2*a*b)}}'), var('T', '{{eval:round(arccos(q)*180/\\pi)}}')],
              [case('{{T}}', [
                  erreur('{{eval:round(arccos(-q)*180/\\pi)}}', M_J2_SIGNE, 'Signe')])],
              ['Al-Kashi : ${{c}}^2={{a}}^2+{{b}}^2-2\\times{{a}}\\times{{b}}\\times\\cos\\theta$.',
               '$\\cos\\theta=\\dfrac{ {{a}}^2+{{b}}^2-{{c}}^2}{2\\times{{a}}\\times{{b}}}$, puis la '
               'calculatrice donne $\\theta\\approx\\mathbf{ {{T}} }^\\circ$.'],
              'Quel côté est opposé à l\'angle au faîtage ?'),
]


def deg(x):
    return str(round(math.degrees(math.acos(x))))


j2s = [
    spec('a 6, c 10', 0, deg((72 - 100) / 72), 'correct', {'a': 6, 'c': 10}),
    spec('Signe', 0, deg(-(72 - 100) / 72), 'incorrect', {'a': 6, 'c': 10}),
    spec('a 5, b 7, c 10', 1, deg((25 + 49 - 100) / 70), 'correct', {'a': 5, 'b': 7, 'c': 10}),
    spec('Signe', 1, deg(-(25 + 49 - 100) / 70), 'incorrect', {'a': 5, 'b': 7, 'c': 10}),
]
ecrire('J2-probleme-angle-d-une-charpente', modele(
    'Problème : l\'angle d\'une charpente',
    'Coupe d\'un toit triangulaire (pans et largeur donnés) : angle au faîtage par la formule '
    'd\'Al-Kashi, arrondi au degré.',
    j2, j2s, R_436, level=3, delay=180, cours=False))
