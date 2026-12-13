"""Écrit les modèles neufs du chantier series-1spe-trigonometrie dans scripts/questions/1spe-series-trigonometrie/.

Phase 0 : docs/archive/wip/series-1spe-trigonometrie-progress.md, section « Lot des modèles : phase 0 (validation 3) »,
validée par David le 2026-12-13 (« je valide ») : 21 modèles (A à J).

- Marqueur « question de cours » (`options.courseQuestion`) sur les Cours et les Méthodes ; les cartes
  portent en plus `options.courseCard` (non évaluables, modèles à part).
- Case choix mélangée : la bonne proposition écrite en premier (index 0). Étapes à ranger : ```ranger,
  `signe: aucun`, étapes écrites dans le bon ordre ; réponses des specs = places dans l'ordre AFFICHÉ
  (ranger-attendus.ts).
- Valeurs numériques seulement, aucune simplification littérale (l1s-3). Aucune variable `e` (Euler).
- Un coup de pouce par variation, qui ne donne jamais la réponse.

Usage : python3 docs/wip/questions/series-1spe-trigonometrie.py scripts/questions/1spe-series-trigonometrie
"""
import json
import math
import os
import re
import sys

DOSSIER = sys.argv[1]

FT = 'Fonctions > Fonctions trigonométriques'


def R(sous_notion, code):
    return {'noeud': FT + ' > ' + sous_notion, 'point': code}


R_303 = R('cercle et radians', '1SPE-303')
R_304 = R('cercle et radians', '1SPE-304')
R_306 = R('cercle et radians', '1SPE-306')
R_408 = R('cercle et radians', '1SPE-408')
R_409 = R('cercle et radians', '1SPE-409')
R_305 = R('cosinus et sinus d\'un réel', '1SPE-305')
R_410 = R('cosinus et sinus d\'un réel', '1SPE-410')
R_307 = R('angles associés', '1SPE-307')

PI6, PI4, PI3, PI2 = '\\dfrac{\\pi}{6}', '\\dfrac{\\pi}{4}', '\\dfrac{\\pi}{3}', '\\dfrac{\\pi}{2}'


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
ORDRES = json.loads('{"B2-0":["3","0","1","2"],"D1-0":["3","0","1","2"],"D1-1":["3","0","1","2"],"H2-0":["3","0","1","2"],"H2-1":["3","0","1","2"]}')


def ordre(cle, n=4):
    return ORDRES.get(cle, [str(k) for k in range(n)])


# =============================================================================================
# A. Radians et longueur d'arc · Cours
# =============================================================================================

a1 = [
    choix('Un angle de $1$ radian est un angle au centre d\'un cercle qui intercepte un arc de '
          'longueur :',
          'égale au rayon du cercle',
          ['égale au diamètre du cercle', '$1~\\unit{cm}$',
           'égale à la longueur du cercle divisée par $360$'],
          ['Par définition, un angle au centre de $1$ radian intercepte un arc **de même longueur '
           'que le rayon**.',
           'Sur un cercle de rayon $r$, un angle de $\\theta$ radians intercepte donc un arc de '
           'longueur $\\ell=r\\times\\theta$.'],
          'Le radian est défini à partir d\'une seule longueur du cercle : laquelle ?'),
    choix('$\\pi$ radians correspondent à :',
          '$180^\\circ$',
          ['$360^\\circ$', '$90^\\circ$', '$3{,}14^\\circ$'],
          ['Un tour complet mesure $360^\\circ$, et la longueur du cercle trigonométrique est '
           '$2\\pi$ : $2\\pi$ rad $=360^\\circ$, donc $\\pi$ rad $=180^\\circ$ (un demi-tour).'],
          'Un tour complet du cercle trigonométrique mesure $2\\pi$ : combien de degrés ?'),
    choix('Sur le cercle trigonométrique, le point $M$ est associé au réel $x$, avec '
          '$0<x<2\\pi$. L\'arc parcouru de $I$ à $M$ dans le sens direct mesure :',
          '$x$',
          ['$2\\pi x$', '$\\pi x$', '$\\dfrac{x}{2\\pi}$'],
          ['Le cercle trigonométrique a pour rayon $1$ : un angle de $x$ radians y intercepte un '
           'arc de longueur $1\\times x=x$.',
           'Le réel $x$ est **la longueur de l\'arc** parcouru depuis $I$.'],
          'Le rayon du cercle trigonométrique vaut $1$ : que devient $\\ell=r\\times\\theta$ ?'),
]
ecrire('A1-cours-le-radian', modele(
    'Cours : le radian',
    'Choix : 1 rad intercepte un arc de longueur le rayon ; π rad = 180° ; sur le cercle '
    'trigonométrique, l\'arc associé à x mesure x.',
    a1, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R_409))

a2 = [
    carte('Cercle trigonométrique ? Radian ? Longueur d\'un arc ?',
          ['Le **cercle trigonométrique** est le cercle de centre $O$ et de rayon $1$ d\'un repère '
           'orthonormé, orienté dans le sens direct (sens inverse des aiguilles d\'une montre). '
           'Sa longueur est $2\\pi$.',
           'Un angle au centre de **$1$ radian** intercepte un arc de longueur égale au rayon. '
           '$\\pi$ rad $=180^\\circ$.',
           'Sur un cercle de rayon $r$, un angle de $\\theta$ radians intercepte un arc de longueur '
           '$\\ell=r\\times\\theta$. Sur le cercle trigonométrique, $\\ell=\\theta$.'],
          'Un rayon, un sens, une unité d\'angle.'),
]
ecrire('A2-carte-cercle-trigonometrique-et-radian', modele(
    'Carte : cercle trigonométrique, radian, longueur d\'arc',
    'Carte : cercle de rayon 1 orienté, longueur 2π ; radian ; π rad = 180° ; ℓ = r × θ.',
    a2, [], R_303, carte=True))

# =============================================================================================
# B. Radians et longueur d'arc · Méthodes
# =============================================================================================

b1 = [
    choix('Pour convertir en radians un angle de ${{d}}^\\circ$, on :',
          'multiplie ${{d}}$ par $\\dfrac{\\pi}{180}$',
          ['multiplie ${{d}}$ par $\\dfrac{180}{\\pi}$', 'divise ${{d}}$ par $180$',
           'multiplie ${{d}}$ par $\\pi$'],
          ['$180^\\circ$ correspondent à $\\pi$ rad : $1^\\circ$ correspond à '
           '$\\dfrac{\\pi}{180}$ rad.',
           'On multiplie donc la mesure en degrés par $\\dfrac{\\pi}{180}$ : ${{d}}^\\circ='
           '\\dfrac{ {{d}}\\pi}{180}$ rad.'],
          'Combien de radians vaut $1^\\circ$ ?',
          [var('d', '20|36|135|150')]),
    choix('Pour convertir en degrés un angle de $\\dfrac{5\\pi}{9}$ radians, on :',
          'multiplie par $\\dfrac{180}{\\pi}$, c\'est-à-dire qu\'on remplace $\\pi$ par $180$',
          ['multiplie par $\\dfrac{\\pi}{180}$', 'remplace $\\pi$ par $3{,}14$',
           'divise par $\\pi$'],
          ['$\\pi$ rad correspondent à $180^\\circ$ : on multiplie par $\\dfrac{180}{\\pi}$, ce qui '
           'revient à remplacer $\\pi$ par $180$.',
           '$\\dfrac{5\\pi}{9}$ rad $=\\dfrac{5\\times180}{9}=100^\\circ$.'],
          'Combien de degrés vaut $\\pi$ radians ?'),
    choix('Pour convertir un angle des degrés aux radians, quelle correspondance utilise-t-on ?',
          '$180^\\circ$ correspondent à $\\pi$ rad',
          ['$360^\\circ$ correspondent à $\\pi$ rad', '$1^\\circ$ correspond à $1$ rad',
           '$90^\\circ$ correspondent à $\\pi$ rad'],
          ['Les mesures en degrés et en radians sont proportionnelles : un demi-tour mesure '
           '$180^\\circ$, et $\\pi$ rad (la moitié de la longueur $2\\pi$ du cercle '
           'trigonométrique).'],
          'Un demi-tour : combien de degrés, combien de radians ?'),
    choix('Pour convertir $60^\\circ$ en radians, quelle écriture est juste ?',
          '$\\dfrac{60\\times\\pi}{180}$',
          ['$\\dfrac{60\\times180}{\\pi}$', '$\\dfrac{60}{180}$', '$60\\times\\pi$'],
          ['On multiplie par $\\dfrac{\\pi}{180}$ : $60^\\circ=\\dfrac{60\\times\\pi}{180}=$ '
           '$\\dfrac{\\pi}{3}$ rad.'],
          'Le résultat doit contenir $\\pi$, et $180^\\circ$ doit donner $\\pi$.'),
]
ecrire('B1-methode-convertir-degres-et-radians', modele(
    'Méthode : convertir entre degrés et radians',
    'Choix de la démarche, sans calcul : multiplier par π/180 (vers les radians) ou par 180/π '
    '(vers les degrés) ; la correspondance 180° ↔ π rad.',
    b1, specs_choix(0, 4, {'d': 135}) + specs_choix(1, 4) + specs_choix(2, 4) + specs_choix(3, 4),
    R_409, level=2))

b2 = [
    ranger('On veut la longueur de l\'arc intercepté par un angle au centre de $72^\\circ$ sur un '
           'cercle de rayon $5~\\unit{cm}$. Range les étapes dans l\'ordre.',
           ['Convertir l\'angle en radians : $72^\\circ=\\dfrac{72\\pi}{180}=\\dfrac{2\\pi}{5}$ rad',
            'Écrire la formule $\\ell=r\\times\\theta$, avec $\\theta$ en radians',
            'Remplacer : $\\ell=5\\times\\dfrac{2\\pi}{5}$',
            'Conclure : $\\ell=2\\pi\\approx6{,}28~\\unit{cm}$'],
          ['La formule $\\ell=r\\times\\theta$ ne vaut que pour un angle **en radians** : on '
           'convertit d\'abord.',
           'Puis on écrit la formule, on remplace, on calcule.'],
          'Par quoi faut-il commencer, puisque l\'angle est donné en degrés ?'),
]
ecrire('B2-methode-longueur-d-un-arc', modele(
    'Méthode : longueur d\'un arc dont l\'angle est en degrés',
    'Étapes à ranger : convertir en radians, écrire ℓ = r × θ, remplacer, conclure.',
    b2, specs_ranger(0, ordre('B2-0')), R_408, level=2))

# =============================================================================================
# C. Image d'un réel sur le cercle · Cours
# =============================================================================================

c1 = [
    choix('Les réels $x$ et $x+2\\pi$ sont associés :',
          'au même point du cercle trigonométrique',
          ['à deux points symétriques par rapport à l\'axe des abscisses',
           'à deux points diamétralement opposés',
           'à deux points symétriques par rapport à l\'axe des ordonnées'],
          ['$2\\pi$ est la longueur du cercle trigonométrique : ajouter $2\\pi$, c\'est faire un '
           'tour complet, qui ramène au même point.',
           'Plus généralement, $x$ et $x+2k\\pi$ ($k$ entier) ont la même image.'],
          'Quelle est la longueur du cercle trigonométrique ?'),
    choix('Le réel $\\pi$ est associé au point du cercle trigonométrique de coordonnées :',
          '$(-1\\,;0)$',
          ['$(0\\,;1)$', '$(1\\,;0)$', '$(0\\,;-1)$'],
          ['$\\pi$ est la moitié de la longueur $2\\pi$ du cercle : en partant de $I(1\\,;0)$, on '
           'fait un demi-tour et on arrive au point $(-1\\,;0)$.'],
          'Le réel $\\pi$ correspond à quelle fraction de tour ?'),
    choix('La mesure principale d\'un réel est le réel associé au même point qui appartient à :',
          '$\\left]-\\pi\\,;\\pi\\right]$',
          ['$\\left[0\\,;\\pi\\right]$', '$\\left[-2\\pi\\,;2\\pi\\right]$',
           '$\\left]-\\dfrac{\\pi}{2}\\,;\\dfrac{\\pi}{2}\\right]$'],
          ['Chaque point du cercle est associé à un seul réel de $\\left]-\\pi\\,;\\pi\\right]$ : '
           'c\'est la mesure principale.',
           'L\'intervalle a pour longueur $2\\pi$, un tour : il contient un réel de chaque point, '
           'et un seul.'],
          'L\'intervalle doit contenir un réel pour chaque point du cercle, et un seul.'),
]
ecrire('C1-cours-image-d-un-reel', modele(
    'Cours : image d\'un réel sur le cercle',
    'Choix : x et x + 2π ont la même image ; image de π ; la mesure principale est dans ]−π ; π].',
    c1, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R_304))

c2 = [
    carte('Enrouler la droite des réels sur le cercle trigonométrique : comment ? Image d\'un réel ?',
          ['On enroule la droite des réels sur le cercle trigonométrique en plaçant $0$ sur le '
           'point $I(1\\,;0)$ : les réels positifs dans le sens direct, les négatifs dans le sens '
           'indirect.',
           'Chaque réel $x$ vient sur un point $M$ du cercle : l\'**image** de $x$.',
           '$x$ et $x+2k\\pi$ ($k$ entier) ont la même image. La **mesure principale** est celui '
           'de ces réels qui est dans $\\left]-\\pi\\,;\\pi\\right]$.'],
          'Un point de départ, deux sens, un tour de $2\\pi$.'),
]
ecrire('C2-carte-enroulement-et-image-d-un-reel', modele(
    'Carte : enroulement et image d\'un réel',
    'Carte : enroulement de la droite sur le cercle, image d\'un réel, même image à 2π près, '
    'mesure principale.',
    c2, [], R_304, carte=True))

# =============================================================================================
# D. Image d'un réel sur le cercle · Méthodes
# =============================================================================================

d1 = [
    ranger('On veut placer sur le cercle trigonométrique le point $M$ associé au réel '
           '$\\dfrac{17\\pi}{6}$. Range les étapes dans l\'ordre.',
           ['Écrire $\\dfrac{17\\pi}{6}=\\dfrac{12\\pi}{6}+\\dfrac{5\\pi}{6}=2\\pi+'
            '\\dfrac{5\\pi}{6}$',
            'Retirer le tour complet : $\\dfrac{17\\pi}{6}$ et $\\dfrac{5\\pi}{6}$ ont la même image',
            'Repérer $\\dfrac{5\\pi}{6}=\\pi-\\dfrac{\\pi}{6}$ : un sixième de demi-tour avant le '
            'point associé à $\\pi$',
            'Partir de $I$ dans le sens direct et placer $M$'],
           ['On se ramène d\'abord à un réel d\'un seul tour, puis on le repère à partir des points '
            'connus ($\\pi$, $\\dfrac{\\pi}{2}$…), et on place enfin le point.'],
           'Combien de tours complets ($2\\pi=\\dfrac{12\\pi}{6}$) contient $\\dfrac{17\\pi}{6}$ ?'),
    ranger('On veut placer sur le cercle trigonométrique le point $M$ associé au réel '
           '$-\\dfrac{11\\pi}{4}$. Range les étapes dans l\'ordre.',
           ['Écrire $-\\dfrac{11\\pi}{4}=-\\dfrac{8\\pi}{4}-\\dfrac{3\\pi}{4}=-2\\pi-'
            '\\dfrac{3\\pi}{4}$',
            'Retirer le tour complet : $-\\dfrac{11\\pi}{4}$ et $-\\dfrac{3\\pi}{4}$ ont la même '
            'image',
            'Repérer $-\\dfrac{3\\pi}{4}=-\\pi+\\dfrac{\\pi}{4}$ : un quart de demi-tour avant le '
            'point associé à $-\\pi$',
            'Partir de $I$ dans le sens indirect et placer $M$'],
           ['On se ramène d\'abord à un réel d\'un seul tour, puis on le repère à partir des points '
            'connus, et on place enfin le point, dans le sens indirect pour un réel négatif.'],
           'Combien de tours complets ($2\\pi=\\dfrac{8\\pi}{4}$) contient $\\dfrac{11\\pi}{4}$ ?'),
]
ecrire('D1-methode-placer-l-image-d-un-reel', modele(
    'Méthode : placer l\'image d\'un réel sur le cercle',
    'Étapes à ranger : retirer les tours, repérer le reste à partir de π, partir de I dans le bon '
    'sens, placer (17π/6, −11π/4).',
    d1, specs_ranger(0, ordre('D1-0')) + specs_ranger(1, ordre('D1-1')), R_306, level=2))

d2 = [
    choix('Pour savoir si les réels $\\dfrac{29\\pi}{6}$ et $\\dfrac{5\\pi}{6}$ sont associés au '
          'même point du cercle trigonométrique, on :',
          'calcule leur différence et on regarde si c\'est un multiple de $2\\pi$',
          ['compare leurs numérateurs', 'regarde si leur différence est un multiple de $\\pi$',
           'compare leurs dénominateurs'],
          ['Deux réels ont la même image quand ils diffèrent d\'un nombre entier de tours, '
           'c\'est-à-dire d\'un multiple de $2\\pi$.',
           'Ici, $\\dfrac{29\\pi}{6}-\\dfrac{5\\pi}{6}=\\dfrac{24\\pi}{6}=4\\pi=2\\times2\\pi$ : '
           'même image.'],
          'Qu\'est-ce qui ramène au même point du cercle ?'),
    choix('$\\dfrac{29\\pi}{6}-\\dfrac{5\\pi}{6}=4\\pi$. On en déduit que ces deux réels :',
          'sont associés au même point, car $4\\pi=2\\times2\\pi$',
          ['sont associés à deux points diamétralement opposés',
           'ne sont pas associés au même point, car $4\\pi\\neq2\\pi$',
           'sont associés à deux points symétriques par rapport à l\'axe des abscisses'],
          ['$4\\pi$ fait deux tours complets : les deux réels ont la même image.'],
          'Combien de tours complets représente $4\\pi$ ?'),
    choix('$\\dfrac{19\\pi}{4}-\\dfrac{7\\pi}{4}=3\\pi$. On en déduit que ces deux réels :',
          'ne sont pas associés au même point, car $3\\pi$ n\'est pas un multiple de $2\\pi$',
          ['sont associés au même point, car $3\\pi$ est un multiple de $\\pi$',
           'sont associés au même point, car leurs dénominateurs sont égaux',
           'sont associés au même point, car leur différence est positive'],
          ['$3\\pi=2\\pi+\\pi$ : un tour et un demi-tour. Les deux points sont diamétralement '
           'opposés, pas confondus.'],
          '$3\\pi$, est-ce un nombre entier de tours ?'),
]
ecrire('D2-methode-meme-image-sur-le-cercle', modele(
    'Méthode : deux réels ont-ils la même image ?',
    'Choix de la démarche : la différence est-elle un multiple de 2π ? Pièges : numérateurs, '
    'multiple de π.',
    d2, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R_304, level=2))

# =============================================================================================
# E. Cosinus et sinus d'un réel · Cours
# =============================================================================================

e1 = [
    choix('Le point $M$ du cercle trigonométrique associé au réel $x$ a pour coordonnées :',
          '$(\\cos x\\,;\\sin x)$',
          ['$(\\sin x\\,;\\cos x)$', '$(x\\,;\\cos x)$', '$(\\cos x\\,;x)$'],
          ['Par définition, $\\cos x$ est l\'**abscisse** et $\\sin x$ l\'**ordonnée** du point '
           '$M$ associé à $x$.'],
          'Lequel des deux, cosinus ou sinus, se lit sur l\'axe des abscisses ?'),
    choix('Pour tout réel $x$ :',
          '$-1\\leqslant\\cos x\\leqslant1$',
          ['$0\\leqslant\\cos x\\leqslant1$', '$-\\pi\\leqslant\\cos x\\leqslant\\pi$',
           '$\\cos x\\geqslant0$'],
          ['$\\cos x$ est l\'abscisse d\'un point d\'un cercle de rayon $1$ centré en $O$ : elle '
           'est comprise entre $-1$ et $1$. De même, $-1\\leqslant\\sin x\\leqslant1$.'],
          'Le point est sur un cercle de rayon $1$ : entre quelles valeurs varie son abscisse ?'),
    choix('Pour tout réel $x$, $\\cos^{2}x+\\sin^{2}x=$',
          '$1$',
          ['$0$', '$2$', '$x^{2}$'],
          ['$M(\\cos x\\,;\\sin x)$ est sur le cercle de centre $O$ et de rayon $1$ : '
           '$OM^{2}=\\cos^{2}x+\\sin^{2}x=1$ (théorème de Pythagore).'],
          'Que vaut la distance $OM$ ?'),
]
ecrire('E1-cours-cosinus-et-sinus-d-un-reel', modele(
    'Cours : cosinus et sinus d\'un réel',
    'Choix : M(cos x ; sin x) ; −1 ⩽ cos x ⩽ 1 ; cos²x + sin²x = 1.',
    e1, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R_305))

CTX_E2 = ('Soit $x\\in\\left]0\\,;\\dfrac{\\pi}{2}\\right[$, $M$ le point du cercle trigonométrique '
          'associé à $x$ et $H$ son projeté orthogonal sur l\'axe des abscisses. Dans le triangle '
          '$OHM$ rectangle en $H$ :\n\n')
e2 = [
    choix(CTX_E2 + '$\\cos x=$',
          '$\\dfrac{OH}{OM}$, c\'est-à-dire $OH$',
          ['$\\dfrac{HM}{OM}$', '$\\dfrac{OH}{HM}$', '$\\dfrac{OM}{OH}$'],
          ['L\'angle $\\widehat{HOM}$ mesure $x$ radians. Dans le triangle rectangle $OHM$, '
           '$\\cos x=\\dfrac{\\text{côté adjacent}}{\\text{hypoténuse}}=\\dfrac{OH}{OM}$.',
           'Comme $OM=1$, $\\cos x=OH$ : on retrouve l\'abscisse de $M$.'],
          'Quel est le côté adjacent à l\'angle $\\widehat{HOM}$ ? Quelle est l\'hypoténuse ?'),
    choix(CTX_E2 + '$\\sin x=$',
          '$\\dfrac{HM}{OM}$, c\'est-à-dire $HM$',
          ['$\\dfrac{OH}{OM}$', '$\\dfrac{HM}{OH}$', '$\\dfrac{OM}{HM}$'],
          ['L\'angle $\\widehat{HOM}$ mesure $x$ radians. Dans le triangle rectangle $OHM$, '
           '$\\sin x=\\dfrac{\\text{côté opposé}}{\\text{hypoténuse}}=\\dfrac{HM}{OM}$.',
           'Comme $OM=1$, $\\sin x=HM$ : on retrouve l\'ordonnée de $M$.'],
          'Quel est le côté opposé à l\'angle $\\widehat{HOM}$ ? Quelle est l\'hypoténuse ?'),
]
ecrire('E2-cours-lien-avec-le-triangle-rectangle', modele(
    'Cours : cosinus, sinus et triangle rectangle',
    'Choix : pour x dans ]0 ; π/2[, dans le triangle OHM, cos x = OH/OM et sin x = HM/OM.',
    e2, specs_choix(0, 4) + specs_choix(1, 4), R_305))

SIGNES = ['$\\cos x>0$ et $\\sin x>0$', '$\\cos x<0$ et $\\sin x>0$',
          '$\\cos x<0$ et $\\sin x<0$', '$\\cos x>0$ et $\\sin x<0$']


def e3_var(intervalle, k, ou):
    return choix('Le réel $x$ appartient à $' + intervalle + '$. Alors :',
                 SIGNES[k], [s for i, s in enumerate(SIGNES) if i != k],
                 ['Le point associé à $x$ est dans le quart de cercle ' + ou + '.',
                  'Son abscisse $\\cos x$ et son ordonnée $\\sin x$ ont les signes de ce quart : '
                  + SIGNES[k] + '.'],
                 'Place le point sur le cercle : dans quel quart est-il ?')


e3 = [
    e3_var('\\left]\\dfrac{\\pi}{2}\\,;\\pi\\right[', 1, 'en haut à gauche'),
    e3_var('\\left]-\\dfrac{\\pi}{2}\\,;0\\right[', 3, 'en bas à droite'),
    e3_var('\\left]-\\pi\\,;-\\dfrac{\\pi}{2}\\right[', 2, 'en bas à gauche'),
    e3_var('\\left]0\\,;\\dfrac{\\pi}{2}\\right[', 0, 'en haut à droite'),
]
ecrire('E3-cours-signes-du-cosinus-et-du-sinus', modele(
    'Cours : signes du cosinus et du sinus',
    'Choix : signes de cos x et sin x selon le quart de cercle où se trouve le point associé à x.',
    e3, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4) + specs_choix(3, 4), R_305))

e4 = [
    carte('Cosinus et sinus d\'un réel ? Valeurs remarquables ?',
          ['$\\cos x$ et $\\sin x$ sont l\'abscisse et l\'ordonnée du point du cercle '
           'trigonométrique associé à $x$ : $-1\\leqslant\\cos x\\leqslant1$, '
           '$-1\\leqslant\\sin x\\leqslant1$, $\\cos^{2}x+\\sin^{2}x=1$.',
           '| $x$ | $0$ | $' + PI6 + '$ | $' + PI4 + '$ | $' + PI3 + '$ | $' + PI2 + '$ |\n'
           '|---|---|---|---|---|---|\n'
           '| $\\cos x$ | $1$ | $\\dfrac{\\sqrt{3}}{2}$ | $\\dfrac{\\sqrt{2}}{2}$ | $\\dfrac{1}{2}$ | '
           '$0$ |\n'
           '| $\\sin x$ | $0$ | $\\dfrac{1}{2}$ | $\\dfrac{\\sqrt{2}}{2}$ | $\\dfrac{\\sqrt{3}}{2}$ | '
           '$1$ |'],
          'Abscisse, ordonnée ; cinq réels de $0$ à $\\dfrac{\\pi}{2}$.'),
]
ecrire('E4-carte-cosinus-sinus-valeurs-remarquables', modele(
    'Carte : cosinus, sinus et valeurs remarquables',
    'Carte : définition de cos x et sin x, encadrement, cos² + sin² = 1, tableau des valeurs '
    'remarquables.',
    e4, [], R_410, carte=True))

# =============================================================================================
# F. Cosinus et sinus d'un réel · Applications
# =============================================================================================

M_F1_COS = 'Tu as échangé : le cosinus est l\'abscisse du point, le sinus son ordonnée.'


def f1_var(liste, hint):
    return variation(
        'Donne les valeurs exactes.\n\n$\\cos\\left({{r}}\\right)=?$ et '
        '$\\sin\\left({{r}}\\right)=?$',
        [var('r', liste), var('p', 'eval:2*r/\\pi'), var('c', 'eval:round(cos(p*\\pi/2))'),
         var('s', 'eval:round(sin(p*\\pi/2))')],
        [case('{{c}}', [erreur('{{s}}', M_F1_COS, 'Cosinus et sinus échangés')]),
         case('{{s}}', [erreur('{{c}}', M_F1_COS, 'Cosinus et sinus échangés')])],
        ['{{if:mod(p,4)==0|${{r}}$ représente ${{eval:abs(p)/4}}$ tour{{if:abs(p)>4|s|}} '
         'complet{{if:abs(p)>4|s|}} : on revient au point de départ $I$.|${{r}}={{p}}\\times'
         '\\dfrac{\\pi}{2}$ : on fait ${{eval:abs(p)}}$ quarts de tour dans le sens '
         '{{if:p<0|indirect|direct}} en partant de $I$.}}',
         'On arrive au point de coordonnées $({{c}}\\,;{{s}})$ : $\\cos\\left({{r}}\\right)='
         '\\mathbf{ {{c}} }$ et $\\sin\\left({{r}}\\right)=\\mathbf{ {{s}} }$.'],
        hint)


f1 = [
    f1_var('\\pi|-\\pi|3\\pi|-3\\pi|5\\pi',
           'Combien de demi-tours fait-on ? Sur quel point de l\'axe des abscisses arrive-t-on ?'),
    f1_var('\\frac{3\\pi}{2}|-\\frac{3\\pi}{2}|\\frac{5\\pi}{2}|\\frac{7\\pi}{2}',
           'Compte les quarts de tour ($\\dfrac{\\pi}{2}$ chacun) depuis $I$, dans le bon sens.'),
    f1_var('2\\pi|-2\\pi|4\\pi|6\\pi',
           'Un tour complet ($2\\pi$) ramène au point de départ.'),
    f1_var('-\\frac{\\pi}{2}|-\\frac{5\\pi}{2}|\\frac{9\\pi}{2}|-\\frac{7\\pi}{2}',
           'Compte les quarts de tour ($\\dfrac{\\pi}{2}$ chacun) depuis $I$, dans le bon sens.'),
]
f1s = [
    spec('π : (−1 ; 0)', 0, ['-1', '0'], 'correct', {'r': '\\pi'}),
    spec('Échangés', 0, ['0', '-1'], 'incorrect', {'r': '\\pi'}, M_F1_COS),
    spec('3π/2 : (0 ; −1)', 1, ['0', '-1'], 'correct', {'r': '\\frac{3\\pi}{2}'}),
    spec('Échangés', 1, ['-1', '0'], 'incorrect', {'r': '\\frac{3\\pi}{2}'}, M_F1_COS),
    spec('4π : (1 ; 0)', 2, ['1', '0'], 'correct', {'r': '4\\pi'}),
    spec('Échangés', 2, ['0', '1'], 'incorrect', {'r': '4\\pi'}, M_F1_COS),
    spec('−5π/2 : (0 ; −1)', 3, ['0', '-1'], 'correct', {'r': '-\\frac{5\\pi}{2}'}),
    spec('Sinus de signe faux', 3, ['0', '1'], 'incorrect', {'r': '-\\frac{5\\pi}{2}'}),
]
ecrire('F1-cosinus-et-sinus-des-reels-sur-les-axes', modele(
    'Cosinus et sinus des multiples de π/2',
    'Deux cases : cos et sin de π, −π/2, 3π/2, 5π, −3π… (images sur les axes), lus sur le cercle.',
    f1, f1s, R_410, level=2, delay=60, cours=False))

# =============================================================================================
# G. Angles associés · Cours
# =============================================================================================

SYMS = ['à l\'axe des abscisses', 'à l\'axe des ordonnées', 'à l\'origine $O$',
        'à la droite d\'équation $y=x$']


def g1_var(reel, k, explication, hint):
    return choix('Sur le cercle trigonométrique, les points associés à $x$ et à $' + reel
                 + '$ sont symétriques par rapport :',
                 SYMS[k], [s for i, s in enumerate(SYMS) if i != k], [explication], hint)


g1 = [
    g1_var('-x', 0, 'Pour aller à $-x$, on parcourt la même longueur que pour $x$, dans l\'autre '
           'sens : les deux points ont la même abscisse et des ordonnées opposées. Ils sont '
           'symétriques par rapport à l\'axe des abscisses.',
           'Place $x=\\dfrac{\\pi}{6}$ et $-\\dfrac{\\pi}{6}$ : qu\'ont en commun les deux points ?'),
    g1_var('\\pi-x', 1, 'Le point associé à $\\pi-x$ s\'arrête à $x$ avant le point associé à '
           '$\\pi$ : il a la même ordonnée que celui de $x$ et une abscisse opposée. Ils sont '
           'symétriques par rapport à l\'axe des ordonnées.',
           'Place $x=\\dfrac{\\pi}{6}$ et $\\dfrac{5\\pi}{6}$ : qu\'ont en commun les deux points ?'),
    g1_var('\\pi+x', 2, 'Ajouter $\\pi$, c\'est faire un demi-tour : on arrive au point '
           'diamétralement opposé, aux deux coordonnées opposées. Les points sont symétriques par '
           'rapport à l\'origine $O$.',
           'Ajouter $\\pi$, c\'est faire quelle fraction de tour ?'),
]
ecrire('G1-cours-symetries-et-angles-associes', modele(
    'Cours : angles associés et symétries du cercle',
    'Choix : −x, π − x et π + x sont associés aux symétriques du point de x par rapport à l\'axe '
    'des abscisses, à l\'axe des ordonnées, à O.',
    g1, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4), R_307))

g2 = [
    carte('Angles associés : où sont les points associés à $-x$, $\\pi-x$, $\\pi+x$ ? '
          'Exemple avec $x=\\dfrac{\\pi}{6}$.',
          ['$-x$ : symétrique par rapport à l\'axe des abscisses (même cosinus, sinus opposé) ; '
           '$\\pi-x$ : symétrique par rapport à l\'axe des ordonnées (cosinus opposé, même sinus) ; '
           '$\\pi+x$ : symétrique par rapport à $O$ (cosinus et sinus opposés).',
           '```trig\npreset: custom\npoints: A = pi/6, B = -pi/6, C = 5*pi/6, D = 7*pi/6\n```',
           'Avec $x=\\dfrac{\\pi}{6}$ : $A\\left(\\dfrac{\\sqrt{3}}{2}\\,;\\dfrac{1}{2}\\right)$, '
           '$B\\left(\\dfrac{\\sqrt{3}}{2}\\,;-\\dfrac{1}{2}\\right)$ pour $-\\dfrac{\\pi}{6}$, '
           '$C\\left(-\\dfrac{\\sqrt{3}}{2}\\,;\\dfrac{1}{2}\\right)$ pour $\\dfrac{5\\pi}{6}$, '
           '$D\\left(-\\dfrac{\\sqrt{3}}{2}\\,;-\\dfrac{1}{2}\\right)$ pour $\\dfrac{7\\pi}{6}$.'],
          'Trois symétries : un axe, l\'autre axe, le centre.'),
]
ecrire('G2-carte-angles-associes', modele(
    'Carte : angles associés sur le cercle',
    'Carte : −x, π − x, π + x et les trois symétries du cercle, illustrés sur x = π/6.',
    g2, [], R_307, carte=True))

# =============================================================================================
# H. Angles associés · Méthodes
# =============================================================================================

SYM_COURT = {'abs': 'par rapport à l\'axe des abscisses', 'ord': 'par rapport à l\'axe des ordonnées',
             'O': 'par rapport à $O$'}


def h1_var(fonction, reel, ref, autre_ref, sym, ecriture):
    vrai = 'le symétrique du point associé à $' + ref + '$ ' + SYM_COURT[sym]
    autres = ['le symétrique du point associé à $' + ref + '$ ' + SYM_COURT[s]
              for s in ('abs', 'ord', 'O') if s != sym]
    autres.append('le symétrique du point associé à $' + autre_ref + '$ ' + SYM_COURT[sym])
    return choix('Pour calculer $\\' + fonction + '\\left(' + reel + '\\right)$ en lisant le '
                 'cercle trigonométrique, on utilise :',
                 vrai, autres,
                 ['$' + reel + '=' + ecriture + '$ : le point associé à $' + reel + '$ est ' + vrai
                  + '.',
                  'On lit alors la valeur sur ce point remarquable, avec le signe du quart de cercle '
                  'où il se trouve.'],
                 'Écris $' + reel + '$ à l\'aide d\'un réel remarquable de '
                 '$\\left]0\\,;\\dfrac{\\pi}{2}\\right[$.')


h1 = [
    h1_var('cos', '\\dfrac{5\\pi}{6}', PI6, PI3, 'ord', '\\pi-' + PI6),
    h1_var('sin', '\\dfrac{7\\pi}{6}', PI6, PI3, 'O', '\\pi+' + PI6),
    h1_var('cos', '-' + PI3, PI3, PI6, 'abs', '-' + PI3),
    h1_var('sin', '\\dfrac{2\\pi}{3}', PI3, PI6, 'ord', '\\pi-' + PI3),
]
ecrire('H1-methode-quel-angle-associe', modele(
    'Méthode : quel réel remarquable, quelle symétrie ?',
    'Choix de la démarche : pour cos(5π/6), sin(7π/6), cos(−π/3), sin(2π/3), le réel remarquable '
    'et la symétrie du cercle à utiliser.',
    h1, specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4) + specs_choix(3, 4), R_307,
    level=2))

h2 = [
    ranger('On veut calculer $\\cos\\left(-\\dfrac{2\\pi}{3}\\right)$ et '
           '$\\sin\\left(-\\dfrac{2\\pi}{3}\\right)$. Range les étapes dans l\'ordre.',
           ['Placer le point $M$ associé à $-\\dfrac{2\\pi}{3}$ : un tiers de tour dans le sens '
            'indirect',
            'Repérer $-\\dfrac{2\\pi}{3}=-\\pi+\\dfrac{\\pi}{3}$ : $M$ est le symétrique par '
            'rapport à $O$ du point associé à $\\dfrac{\\pi}{3}$',
            'Lire les signes : $M$ est en bas à gauche, cosinus et sinus sont négatifs',
            'Conclure : $\\cos\\left(-\\dfrac{2\\pi}{3}\\right)=-\\dfrac{1}{2}$ et '
            '$\\sin\\left(-\\dfrac{2\\pi}{3}\\right)=-\\dfrac{\\sqrt{3}}{2}$'],
           ['On place le point, on le relie à un point remarquable par une symétrie, on lit les '
            'signes, puis on conclut avec les valeurs de $\\dfrac{\\pi}{3}$.'],
           'Commence par situer le point sur le cercle.'),
    ranger('On veut calculer $\\cos\\left(\\dfrac{3\\pi}{4}\\right)$ et '
           '$\\sin\\left(\\dfrac{3\\pi}{4}\\right)$. Range les étapes dans l\'ordre.',
           ['Placer le point $M$ associé à $\\dfrac{3\\pi}{4}$ : trois quarts de demi-tour dans le '
            'sens direct',
            'Repérer $\\dfrac{3\\pi}{4}=\\pi-\\dfrac{\\pi}{4}$ : $M$ est le symétrique par rapport '
            'à l\'axe des ordonnées du point associé à $\\dfrac{\\pi}{4}$',
            'Lire les signes : $M$ est en haut à gauche, le cosinus est négatif, le sinus positif',
            'Conclure : $\\cos\\left(\\dfrac{3\\pi}{4}\\right)=-\\dfrac{\\sqrt{2}}{2}$ et '
            '$\\sin\\left(\\dfrac{3\\pi}{4}\\right)=\\dfrac{\\sqrt{2}}{2}$'],
           ['On place le point, on le relie à un point remarquable par une symétrie, on lit les '
            'signes, puis on conclut avec les valeurs de $\\dfrac{\\pi}{4}$.'],
           'Commence par situer le point sur le cercle.'),
]
ecrire('H2-methode-cosinus-et-sinus-d-un-angle-associe', modele(
    'Méthode : cosinus et sinus d\'un angle associé',
    'Étapes à ranger : placer le point, repérer le réel remarquable et la symétrie, lire les '
    'signes, conclure (−2π/3, 3π/4).',
    h2, specs_ranger(0, ordre('H2-0')) + specs_ranger(1, ordre('H2-1')), R_307, level=2))

# =============================================================================================
# J. Trigonométrie en situation · Problèmes
# =============================================================================================

# --- J1. Roue de vélo -----------------------------------------------------------------------

M_J1_DIAM = 'Le rayon n\'est pas le diamètre : la longueur d\'un tour est $2 \\pi r$.'
M_J1_CM = 'La réponse est demandée en mètres : divise les centimètres par $100$.'
M_J1_PI = 'L\'angle est en radians : la longueur de l\'arc est $r\\times\\theta$, sans $\\pi$ de plus.'
M_J1_DEG = 'L\'angle est déjà en radians : pas de conversion.'
M_J1_TOUR = 'Un tour fait $2 \\pi r$, pas $\\pi r$.'

CTX_J1 = 'Une roue de vélo a un rayon de ${{r}}~\\unit{cm}$ et roule sans glisser.\n\n'
j1 = [
    variation(CTX_J1 + 'Quelle distance parcourt le vélo quand la roue fait ${{n}}$ tours ? Arrondis '
              'au centième de mètre.\n\n$?~\\unit{m}$',
              [var('r', '30..35'), var('n', '10|20|50|100')],
              [case('{{eval:2*\\pi*r*n/100;a2}}', [
                  erreur('{{eval:\\pi*r*n/100;a2}}', M_J1_DIAM, 'Rayon pris pour le diamètre'),
                  erreur('{{eval:2*\\pi*r*n;a2}}', M_J1_CM, 'Centimètres')])],
              ['Un tour de roue fait avancer le vélo de la longueur du cercle : $2\\pi\\times{{r}}='
               '{{eval:2*r}}\\pi~\\unit{cm}$.',
               'En ${{n}}$ tours : ${{n}}\\times{{eval:2*r}}\\pi={{eval:2*r*n}}\\pi~\\unit{cm}\\approx'
               '\\mathbf{ {{eval:2*\\pi*r*n/100;a2}} }~\\unit{m}$.'],
              'Quelle distance le vélo parcourt-il en un seul tour de roue ?'),
    variation(CTX_J1 + 'La roue tourne d\'un angle de ${{t}}$ radians. Quelle distance parcourt le '
              'vélo ?\n\n$?~\\unit{cm}$',
              [var('r', '30..35'), var('t', '1.5|2|2.5|3')],
              [case('{{eval:r*t}}', [
                  erreur('{{eval:r*t*\\pi;a2}}', M_J1_PI, 'π en trop'),
                  erreur('{{eval:r*t*\\pi/180;a2}}', M_J1_DEG, 'Angle pris en degrés')])],
              ['La distance parcourue est la longueur de l\'arc intercepté par l\'angle de '
               '${{t}}$ rad sur un cercle de rayon ${{r}}~\\unit{cm}$ :',
               '$\\ell=r\\times\\theta={{r}}\\times{{t}}=\\mathbf{ {{eval:r*t}} }~\\unit{cm}$.'],
              'Longueur d\'un arc : quelle formule, avec un angle en radians ?'),
    variation(CTX_J1 + 'Le vélo a parcouru ${{d}}~\\unit{m}$. Combien de tours complets la roue '
              'a-t-elle faits ?\n\n$?$ tours',
              [var('r', '30..35'), var('d', '100|200|500')],
              [case('{{eval:floor(100*d/(2*\\pi*r))}}', [
                  erreur('{{eval:floor(100*d/(\\pi*r))}}', M_J1_TOUR, 'Un tour = πr')])],
              ['Un tour fait $2\\pi\\times{{r}}\\approx{{eval:2*\\pi*r;a2}}~\\unit{cm}$, et '
               '${{d}}~\\unit{m}={{eval:100*d}}~\\unit{cm}$.',
               '$\\dfrac{ {{eval:100*d}} }{2\\pi\\times{{r}}}\\approx'
               '{{eval:100*d/(2*\\pi*r);a2}}$ : la roue a fait $\\mathbf{ {{eval:floor(100*d/(2*\\pi*r))}} }$ '
               'tours complets.'],
              'Combien de centimètres fait un tour ? Combien de fois cette longueur tient-elle dans '
              'la distance ?'),
]
j1s = [
    spec('r 32, n 50', 0, ar(2 * math.pi * 32 * 50 / 100, 2), 'correct', {'r': 32, 'n': 50}),
    spec('Rayon pris pour le diamètre', 0, ar(math.pi * 32 * 50 / 100, 2), 'incorrect',
         {'r': 32, 'n': 50}, M_J1_DIAM),
    spec('Centimètres', 0, ar(2 * math.pi * 32 * 50, 2), 'incorrect', {'r': 32, 'n': 50},
         M_J1_CM),
    spec('r 34, t 2.5', 1, '85', 'correct', {'r': 34, 't': 2.5}),
    spec('π en trop', 1, ar(85 * math.pi, 2), 'incorrect', {'r': 34, 't': 2.5}, M_J1_PI),
    spec('r 30, d 200', 2, str(math.floor(20000 / (2 * math.pi * 30))), 'correct',
         {'r': 30, 'd': 200}),
    spec('Un tour = πr', 2, str(math.floor(20000 / (math.pi * 30))), 'incorrect',
         {'r': 30, 'd': 200}, M_J1_TOUR),
]
ecrire('J1-probleme-roue-de-velo', modele(
    'Problème : la roue de vélo',
    'Roue de rayon r : distance en n tours (m), distance pour un angle en radians (ℓ = rθ), nombre '
    'de tours pour une distance.',
    j1, j1s, R_408, level=3, delay=180, cours=False))

# --- J2. Le long d'un méridien --------------------------------------------------------------

M_J2_DEG = 'La formule $\\ell=R\\times\\theta$ demande un angle en radians : convertis les degrés.'
M_J2_INV = 'Tu as multiplié au lieu de diviser : l\'angle est $\\theta=\\dfrac{\\ell}{R}$ en radians.'

CTX_J2 = ('On assimile la Terre à une boule de rayon $R=6\\,400~\\unit{km}$. Deux points d\'un '
          'même méridien sont sur un cercle de centre le centre de la Terre et de rayon $R$ ; '
          'l\'écart de leurs latitudes est l\'angle au centre qui les sépare.\n\n')
j2 = [
    variation(CTX_J2 + 'La ville $A$ est à la latitude ${{a}}^\\circ$ Nord, la ville $B$, sur le même '
              'méridien, à ${{b}}^\\circ$ Nord. Quelle distance les sépare le long du méridien ? '
              'Arrondis au kilomètre.\n\n$?~\\unit{km}$',
              [var('a', '43..50'), var('b', '30..38')],
              [case('{{eval:6400*(a-b)*\\pi/180;a0}}', [
                  erreur('{{eval:6400*(a-b)}}', M_J2_DEG, 'Angle en degrés')])],
              ['L\'angle au centre mesure ${{a}}-{{b}}={{eval:a-b}}^\\circ$, soit '
               '$\\dfrac{ {{eval:a-b}}\\pi}{180}$ rad.',
               '$\\ell=R\\times\\theta=6\\,400\\times\\dfrac{ {{eval:a-b}}\\pi}{180}\\approx'
               '\\mathbf{ {{eval:6400*(a-b)*\\pi/180;a0}} }~\\unit{km}$.'],
              'Quel est l\'angle au centre, en degrés, puis en radians ?'),
    variation(CTX_J2 + 'Un avion vole vers le Nord le long d\'un méridien et parcourt '
              '${{d}}~\\unit{km}$. De combien de degrés sa latitude augmente-t-elle ? Arrondis au '
              'dixième.\n\n$?~^\\circ$',
              [var('d', '500|800|1200|1500|2000')],
              [case('{{eval:d*180/(6400*\\pi);a1}}', [
                  erreur('{{eval:d/6400;a1}}', 'C\'est l\'angle en radians : convertis-le en '
                         'degrés.', 'Angle en radians'),
                  erreur('{{eval:d*6400*180/\\pi;a1}}', M_J2_INV, 'Multiplié par R')])],
              ['$\\ell=R\\times\\theta$ donne $\\theta=\\dfrac{ {{d}} }{6\\,400}$ rad.',
               'En degrés : $\\dfrac{ {{d}} }{6\\,400}\\times\\dfrac{180}{\\pi}\\approx'
               '\\mathbf{ {{eval:d*180/(6400*\\pi);a1}} }^\\circ$.'],
              'Trouve d\'abord l\'angle au centre en radians.'),
]
j2s = [
    spec('a 48, b 33', 0, ar(6400 * 15 * math.pi / 180, 0), 'correct', {'a': 48, 'b': 33}),
    spec('Angle en degrés', 0, '96000', 'incorrect', {'a': 48, 'b': 33}, M_J2_DEG),
    spec('d 1200', 1, ar(1200 * 180 / (6400 * math.pi), 1), 'correct', {'d': 1200}),
    spec('Angle en radians', 1, ar(1200 / 6400, 1), 'incorrect', {'d': 1200}),
]
ecrire('J2-probleme-le-long-d-un-meridien', modele(
    'Problème : distance le long d\'un méridien',
    'Terre de rayon 6 400 km : distance entre deux latitudes d\'un même méridien (degrés → radians, '
    'ℓ = Rθ) ; écart de latitude pour une distance donnée.',
    j2, j2s, R_409, level=3, delay=180, cours=False))

# --- J3. Aiguilles d'une horloge ------------------------------------------------------------

M_J3_DEG = 'C\'est l\'angle en degrés : la réponse est demandée en radians.'
M_J3_MIN = 'C\'est l\'aiguille des heures : elle fait un tour en $12$ heures, pas en une heure.'
M_J3_ANGLE = 'C\'est l\'angle : la longueur parcourue est $\\ell\\times\\theta$.'

j3 = [
    variation('L\'aiguille des minutes d\'une horloge fait un tour complet en une heure. De quel '
              'angle tourne-t-elle en ${{m}}$ minutes ? Donne la valeur exacte en radians.\n\n'
              '$?~\\unit{rad}$',
              [var('r', '\\frac{\\pi}{3}|\\frac{\\pi}{2}|\\frac{2\\pi}{3}|\\frac{4\\pi}{3}|'
                        '\\frac{3\\pi}{2}'),
               var('m', 'eval:30*r/\\pi')],
              [case('{{r}}', [erreur('{{eval:6*m}}', M_J3_DEG, 'Degrés')])],
              ['En $60$ minutes, l\'aiguille tourne de $2\\pi$ rad ; en ${{m}}$ minutes, de '
               '$\\dfrac{ {{m}} }{60}\\times2\\pi=\\mathbf{ {{r}} }$ rad.'],
              'Quelle fraction d\'heure représentent ${{m}}$ minutes ?'),
    variation('L\'aiguille des minutes d\'une horloge mesure ${{l}}~\\unit{cm}$. Quelle longueur '
              'parcourt sa pointe en ${{m}}$ minutes ? Arrondis au dixième.\n\n$?~\\unit{cm}$',
              [var('l', '8..15'), var('m', '10|15|20|40|45')],
              [case('{{eval:l*m*\\pi/30;a1}}', [
                  erreur('{{eval:m*\\pi/30;a1}}', M_J3_ANGLE, 'Angle seul'),
                  erreur('{{eval:l*6*m}}', 'L\'angle doit être en radians dans $\\ell=r\\times'
                         '\\theta$.', 'Angle en degrés')])],
              ['En ${{m}}$ minutes, l\'aiguille tourne de $\\dfrac{ {{m}} }{60}\\times2\\pi='
               '\\dfrac{ {{m}}\\pi}{30}$ rad.',
               'La pointe parcourt $\\ell=r\\times\\theta={{l}}\\times\\dfrac{ {{m}}\\pi}{30}\\approx'
               '\\mathbf{ {{eval:l*m*\\pi/30;a1}} }~\\unit{cm}$.'],
              'Trouve d\'abord l\'angle en radians, puis la longueur de l\'arc.'),
    variation('L\'aiguille des heures d\'une horloge mesure ${{l}}~\\unit{cm}$ et fait un tour en '
              '$12$ heures. Quelle longueur parcourt sa pointe en ${{h}}$ heures ? Arrondis au '
              'dixième.\n\n$?~\\unit{cm}$',
              [var('l', '5..9'), var('h', '2|3|4|6|8')],
              [case('{{eval:l*h*\\pi/6;a1}}', [
                  erreur('{{eval:l*2*\\pi*h;a1}}', M_J3_MIN, 'Un tour par heure'),
                  erreur('{{eval:h*\\pi/6;a1}}', M_J3_ANGLE, 'Angle seul')])],
              ['En ${{h}}$ heures, l\'aiguille tourne de $\\dfrac{ {{h}} }{12}\\times2\\pi='
               '\\dfrac{ {{h}}\\pi}{6}$ rad.',
               'La pointe parcourt $\\ell={{l}}\\times\\dfrac{ {{h}}\\pi}{6}\\approx'
               '\\mathbf{ {{eval:l*h*\\pi/6;a1}} }~\\unit{cm}$.'],
              'Quelle fraction de tour l\'aiguille fait-elle en ${{h}}$ heures ?'),
]
j3s = [
    spec('20 min : 2π/3', 0, '\\frac{2\\pi}{3}', 'correct', {'r': '\\frac{2\\pi}{3}'}),
    spec('Degrés', 0, '120', 'incorrect', {'r': '\\frac{2\\pi}{3}'}, M_J3_DEG),
    spec('l 12, m 20', 1, ar(12 * 20 * math.pi / 30, 1), 'correct', {'l': 12, 'm': 20}),
    spec('Angle seul', 1, ar(20 * math.pi / 30, 1), 'incorrect', {'l': 12, 'm': 20}, M_J3_ANGLE),
    spec('l 6, h 4', 2, ar(6 * 4 * math.pi / 6, 1), 'correct', {'l': 6, 'h': 4}),
    spec('Un tour par heure', 2, ar(6 * 2 * math.pi * 4, 1), 'incorrect', {'l': 6, 'h': 4},
         M_J3_MIN),
]
ecrire('J3-probleme-aiguilles-d-une-horloge', modele(
    'Problème : les aiguilles d\'une horloge',
    'Angle balayé en radians par l\'aiguille des minutes ; longueur parcourue par la pointe des '
    'minutes, puis des heures.',
    j3, j3s, R_409, level=3, delay=180, cours=False))

# --- J4. Grande roue ------------------------------------------------------------------------

M_J4_COS = 'La hauteur dépend de l\'ordonnée du point : c\'est le sinus, pas le cosinus.'
M_J4_AXE = 'Tu as la hauteur au-dessus de l\'axe : l\'axe est lui-même à ${{R}}$ m du sol.'

CTX_J4 = ('Une grande roue a un rayon de ${{R}}~\\unit{m}$ et son axe est à ${{R}}~\\unit{m}$ du sol. '
          'On repère ses nacelles comme les points d\'un cercle trigonométrique centré sur l\'axe, '
          'de rayon ${{R}}$ : le réel $0$ correspond à la nacelle à droite, à hauteur de l\'axe, et '
          'le sens direct est celui de la rotation.\n\n')
HINT_J4 = ('La hauteur de la nacelle au-dessus de l\'axe est ${{R}}$ fois l\'ordonnée du point du '
           'cercle trigonométrique associé au même réel.')


def j4_var(reel, sin_txt, rep, err_cos, err_axe):
    return variation(
        CTX_J4 + 'Une nacelle est au point associé au réel $' + reel + '$. À quelle hauteur du sol '
        'est-elle ? Donne la valeur exacte.\n\n$?~\\unit{m}$',
        [var('R', '20|30|40|50')],
        [case(rep, [erreur(err_cos, M_J4_COS, 'Cosinus'), erreur(err_axe, M_J4_AXE, 'Axe oublié')])],
        ['Au-dessus de l\'axe, la nacelle est à ${{R}}\\times\\sin\\left(' + reel + '\\right)='
         '{{R}}\\times' + sin_txt + '$ m.',
         'Hauteur du sol : $h={{R}}+{{R}}\\times' + sin_txt + '=\\mathbf{' + rep + '}$ m.'],
        HINT_J4)


j4 = [
    j4_var('\\dfrac{\\pi}{6}', '\\dfrac{1}{2}', '{{eval:3*R/2}}',
           '{{R}}+{{eval:R/2}}\\sqrt{3}', '{{eval:R/2}}'),
    j4_var('\\dfrac{3\\pi}{4}', '\\dfrac{\\sqrt{2}}{2}', '{{R}}+{{eval:R/2}}\\sqrt{2}',
           '{{R}}-{{eval:R/2}}\\sqrt{2}', '{{eval:R/2}}\\sqrt{2}'),
    j4_var('-\\dfrac{\\pi}{3}', '\\left(-\\dfrac{\\sqrt{3}}{2}\\right)', '{{R}}-{{eval:R/2}}\\sqrt{3}',
           '{{eval:3*R/2}}', '-{{eval:R/2}}\\sqrt{3}'),
]
j4s = [
    spec('R 40, π/6 : 60', 0, '60', 'correct', {'R': 40}),
    spec('Cosinus', 0, '40+20\\sqrt{3}', 'incorrect', {'R': 40}, M_J4_COS),
    spec('Axe oublié', 0, '20', 'incorrect', {'R': 40}),
    spec('R 30, 3π/4', 1, '30+15\\sqrt{2}', 'correct', {'R': 30}),
    spec('Cosinus', 1, '30-15\\sqrt{2}', 'incorrect', {'R': 30}, M_J4_COS),
    spec('R 50, −π/3', 2, '50-25\\sqrt{3}', 'correct', {'R': 50}),
    spec('Cosinus', 2, '75', 'incorrect', {'R': 50}, M_J4_COS),
]
ecrire('J4-probleme-grande-roue', modele(
    'Problème : la hauteur d\'une nacelle de grande roue',
    'Grande roue de rayon R, axe à R m du sol : hauteur exacte d\'une nacelle repérée par un réel '
    'remarquable (π/6, 3π/4, −π/3), h = R + R sin θ.',
    j4, j4s, R_305, level=3, delay=180, cours=False))
