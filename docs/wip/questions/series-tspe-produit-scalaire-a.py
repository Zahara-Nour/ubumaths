"""Écrit les modèles neufs N1 à N15 du chantier series-tspe-produit-scalaire (Terminale spécialité,
« Mesurer l'espace : le produit scalaire ») dans scripts/questions/tspe-series-produit-scalaire/.
N16 à N23 : autre générateur (series-tspe-produit-scalaire-b.py), mêmes dossier et briques.

Phase 0 validée par David : docs/archive/wip/series-tspe-produit-scalaire-progress.md, section
« Lot des modèles : phase 0 », parties 1 et 2 ; détail des variations dans
docs/wip/questions/series-tspe-produit-scalaire-composition.py.

Formes (comme series-tspe-vecteurs.py) :
- Cartes (N1, N3, N5, N8, N12) : modèles à part (`courseCard`), deux recto pour un verso.
- Cours (N2, N4, N6, N9, N13) : `courseQuestion` ; choix mélangé, la bonne proposition écrite en
  premier (index 0) ; vrai/faux en `melanger: non` (Vrai = 0, Faux = 1).
- Méthodes (N7, N10) : choix simple de la démarche, jamais de calcul.
- Applications : N11 choix sur la figure du cube (bloc ```solide) ; N14, N15 cases d'écriture
  (trois erreurs prévues au moins par case, jamais égales à la bonne réponse : conditions) puis choix.
Règle du chapitre : ni équation cartésienne de plan, ni représentation paramétrique, ni équation de
sphère (chapitre 10). Un plan est donné par un point et un vecteur normal, ou par trois points.

Cube ABCDEFGH du bloc solide : ABCD en bas, E au-dessus de A. Dans le repère orthonormé
(A ; AB, AD, AE) : A(0;0;0) B(1;0;0) C(1;1;0) D(0;1;0) E(0;0;1) F(1;0;1) G(1;1;1) H(0;1;1).

Usage : python3 docs/wip/questions/series-tspe-produit-scalaire-a.py scripts/questions/tspe-series-produit-scalaire
"""
import itertools
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (celles de series-tspe-vecteurs.py)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None, message=None, violations=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    if violations:
        expected['constraintViolations'] = violations
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_SPE'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, figure=''):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': figure + enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, decimal=False):
    c = {'expectedAnswer': attendue}
    if decimal:
        c['acceptDecimal'] = True
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(enonce, variables, conditions, blanks, steps, hint):
    return {'statement': enonce, 'variables': variables, 'conditions': conditions,
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def specs_choix(vi, juste, erreurs):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect'))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


N_OD = "Géométrie > Orthogonalité et distances dans l'espace"
N_PS = N_OD + " > produit scalaire dans l'espace"
N_ORT = N_OD + ' > orthogonalité de droites et plans'
N_NOR = N_OD + ' > vecteur normal et équation cartésienne'

PRIM = r'\textcolor{{{color:primary.0}}}'
U, VE, W, N = r'\vec{u}', r'\vec{v}', r'\vec{w}', r'\vec{n}'


def V(xy):
    """Vecteur nommé par deux points : V('AB') → \\overrightarrow{AB}."""
    return r'\overrightarrow{' + xy + '}'


def VV(xy):
    return '$' + V(xy) + '$'


def NO(x):
    return r'\|' + x + r'\|'


CUBE = '$ABCDEFGH$ est un cube (face $ABCD$ en bas, $E$ au-dessus de $A$).\n\n'


def cube(*lignes):
    return ('```solide\nforme: cube 4\nsommets: A B C D E F G H\n' + ''.join(l + '\n' for l in lignes)
            + '```\n\n')


def coord(*xs):
    return r'\left(' + r'\,;\,'.join(xs) + r'\right)'


def ev(expr, fmt=''):
    return '{{eval:' + expr + (';' + fmt if fmt else '') + '}}'


# =============================================================================================
# Partie 1 — Le produit scalaire dans l'espace (nœud « produit scalaire dans l'espace »)
# =============================================================================================

# N1 — carte, TSPE-342
VERSO_N1 = [
    r"Deux vecteurs $\vec{u}$ et $\vec{v}$ de l'espace ont des représentants de même origine :"
    r" $\vec{u}=" + V('AB') + r"$, $\vec{v}=" + V('AC') + r"$, et les points $A$, $B$, $C$ sont"
    r" toujours dans **un même plan**.",
    r"Le **produit scalaire** $\vec{u}\cdot\vec{v}$ est celui calculé dans ce plan : mêmes"
    r" expressions que dans le plan, par exemple $\vec{u}\cdot\vec{v}=" + NO(U) + r"\times" + NO(VE)
    + r"\times\cos\widehat{BAC}$ pour des vecteurs non nuls.",
    r"$\vec{u}\cdot\vec{u}=" + NO(U) + r"^2$ ; **symétrie** : $\vec{u}\cdot\vec{v}=\vec{v}\cdot\vec{u}$.",
    r"**Bilinéarité** : $\vec{u}\cdot\left(\vec{v}+\vec{w}\right)=\vec{u}\cdot\vec{v}+\vec{u}\cdot"
    r"\vec{w}$ et $\left(k\,\vec{u}\right)\cdot\vec{v}=k\left(\vec{u}\cdot\vec{v}\right)$.",
    r"$\vec{u}$ et $\vec{v}$ sont **orthogonaux** si et seulement si $\vec{u}\cdot\vec{v}=0$ (le"
    r" vecteur nul est orthogonal à tout vecteur)."]
ajouter('N01-cours-carte-produit-scalaire-dans-l-espace', modele(
    "Cours : produit scalaire de deux vecteurs de l'espace et règles de calcul", N_PS, 'TSPE-342', 1,
    [carte_v("Comment définit-on le produit scalaire de deux vecteurs de l'espace ?", VERSO_N1,
             'Deux vecteurs de l\'espace sont toujours dans un même plan.'),
     carte_v("Quelles sont les règles de calcul du produit scalaire dans l'espace ? Quand deux"
             " vecteurs sont-ils orthogonaux ?", VERSO_N1,
             'Ce sont les règles du plan : symétrie, bilinéarité, carré scalaire.')],
    [], "Carte de cours : produit scalaire calculé dans un plan qui contient les deux vecteurs,"
    " carré scalaire, symétrie, bilinéarité, orthogonalité", cours=True, carte=True))

# N2 — vrai ou faux, TSPE-555
H_N2 = 'Le produit scalaire se calcule comme un produit, mais son résultat est un nombre.'
ajouter('N02-cours-vrai-faux-regles-de-calcul', modele(
    "Cours : vrai ou faux sur les règles de calcul du produit scalaire dans l'espace", N_PS,
    'TSPE-555', 1,
    [vrai_faux(r"Pour tous vecteurs $\vec{u}$ et $\vec{v}$ de l'espace,"
               r" $\vec{u}\cdot\vec{v}=\vec{v}\cdot\vec{u}$.", True,
               [r"C'est la **symétrie** du produit scalaire, vraie dans l'espace comme dans le plan."],
               H_N2),
     vrai_faux(r"Pour tous vecteurs $\vec{u}$ et $\vec{v}$ de l'espace,"
               r" $\left(2\vec{u}\right)\cdot\left(3\vec{v}\right)=6\,\vec{u}\cdot\vec{v}$.", True,
               [r"Par **bilinéarité**, les nombres sortent du produit scalaire :"
                r" $\left(2\vec{u}\right)\cdot\left(3\vec{v}\right)=2\times3\times\vec{u}\cdot\vec{v}"
                r"=6\,\vec{u}\cdot\vec{v}$."], H_N2),
     vrai_faux(r"Si $\vec{u}\cdot\vec{v}=0$, alors $\vec{u}=\vec{0}$ ou $\vec{v}=\vec{0}$.", False,
               [r"Dans un cube $ABCDEFGH$, $" + V('AB') + r"\cdot" + V('AE') + r"=0$ alors que ni"
                r" $" + V('AB') + r"$ ni $" + V('AE') + r"$ n'est nul : ils sont **orthogonaux**.",
                r"La règle « produit nul » des réels ne vaut pas pour le produit scalaire."], H_N2),
     vrai_faux(r"Pour tous vecteurs $\vec{u}$, $\vec{v}$, $\vec{w}$ de l'espace,"
               r" $\vec{u}\cdot\left(\vec{v}+\vec{w}\right)=\vec{u}\cdot\vec{v}+\vec{w}$.", False,
               [r"$\vec{u}\cdot\vec{v}$ est un nombre : on ne peut pas lui ajouter le vecteur $\vec{w}$.",
                r"La distributivité donne $\vec{u}\cdot\left(\vec{v}+\vec{w}\right)=\vec{u}\cdot\vec{v}"
                r"+\vec{u}\cdot\vec{w}$."], H_N2)],
    specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, False),
    'Vrai ou faux : symétrie, nombres qui sortent, produit nul sans vecteur nul, distributivité'
    ' mal faite', cours=True, delay=45))

# N3 — carte, TSPE-344
VERSO_N3 = [
    r"Une **base orthonormée** $\left(\vec{i},\vec{j},\vec{k}\right)$ de l'espace : trois vecteurs"
    r" **de norme 1** et **deux à deux orthogonaux**. Avec une origine $O$, on a un **repère"
    r" orthonormé** $\left(O\,;\,\vec{i},\vec{j},\vec{k}\right)$.",
    r"Dans une base orthonormée, si $\vec{u}" + coord('x', 'y', 'z') + r"$ et $\vec{v}"
    + coord("x'", "y'", "z'") + r"$, alors $\vec{u}\cdot\vec{v}=xx'+yy'+zz'$.",
    r"$" + NO(U) + r"=\sqrt{x^2+y^2+z^2}$ et, dans un repère orthonormé,"
    r" $AB=\sqrt{\left(x_B-x_A\right)^2+\left(y_B-y_A\right)^2+\left(z_B-z_A\right)^2}$.",
    r"Pour $\vec{u}$ et $\vec{v}$ non nuls, d'angle $\theta$ :"
    r" $\cos\theta=\dfrac{\vec{u}\cdot\vec{v}}{" + NO(U) + r"\times" + NO(VE) + r"}$."]
ajouter('N03-cours-carte-coordonnees-en-base-orthonormee', modele(
    "Cours : produit scalaire, norme et distance en base orthonormée de l'espace", N_PS, 'TSPE-344',
    1,
    [carte_v("Qu'est-ce qu'une base orthonormée de l'espace ? Comment y calcule-t-on le produit"
             " scalaire de deux vecteurs ?", VERSO_N3,
             'Comme dans le plan, avec une troisième coordonnée.'),
     carte_v("Dans un repère orthonormé de l'espace, comment calcule-t-on la norme d'un vecteur, la"
             " distance $AB$, le cosinus d'un angle ?", VERSO_N3,
             'Tout vient du carré scalaire : $\\vec{u}\\cdot\\vec{u}=\\|\\vec{u}\\|^2$.')],
    [], "Carte de cours : base et repère orthonormés, xx' + yy' + zz', norme, distance, cosinus"
    " de l'angle de deux vecteurs", cours=True, carte=True))

# N4 — choix, TSPE-345
H_N4 = "Dans une base orthonormée, on multiplie coordonnée par coordonnée, puis on ajoute."
DONNEES_N4 = (r"Dans une base orthonormée de l'espace, $\vec{u}" + coord('x', 'y', 'z') + "$")
ajouter('N04-cours-formules-en-base-orthonormee', modele(
    "Cours : formules du produit scalaire en base orthonormée de l'espace", N_PS, 'TSPE-345', 1,
    [choix(DONNEES_N4 + r" et $\vec{v}" + coord("x'", "y'", "z'") + r"$. Que vaut"
           r" $\vec{u}\cdot\vec{v}$ ?", "$xx'+yy'+zz'$",
           ["$xy'+yx'+zz'$", "$xx'\\times yy'\\times zz'$", "$x+x'+y+y'+z+z'$"],
           [r"On multiplie les coordonnées **de même rang** (abscisses, ordonnées, cotes), puis on"
            r" ajoute les trois produits :",
            r"$\vec{u}\cdot\vec{v}=" + PRIM + r"{xx'+yy'+zz'}$. Cette formule n'est vraie que dans"
            r" une base **orthonormée**."], H_N4),
     choix(DONNEES_N4 + r". Que vaut $" + NO(U) + "$ ?", r'$\sqrt{x^2+y^2+z^2}$',
           ['$x^2+y^2+z^2$', '$x+y+z$', r'$\sqrt{x+y+z}$'],
           [r"$" + NO(U) + r"^2=\vec{u}\cdot\vec{u}=x^2+y^2+z^2$.",
            r"La norme est positive : $" + NO(U) + "=" + PRIM + r"{\sqrt{x^2+y^2+z^2}}$. Sans la"
            r" racine, on a le **carré** de la norme."], H_N4),
     choix(r"Dans un repère orthonormé de l'espace, on donne $A\left(x_A\,;\,y_A\,;\,z_A\right)$ et"
           r" $B\left(x_B\,;\,y_B\,;\,z_B\right)$. Que vaut la distance $AB$ ?",
           r'$\sqrt{\left(x_B-x_A\right)^2+\left(y_B-y_A\right)^2+\left(z_B-z_A\right)^2}$',
           [r'$\left(x_B-x_A\right)+\left(y_B-y_A\right)+\left(z_B-z_A\right)$',
            r'$\left(x_B-x_A\right)^2+\left(y_B-y_A\right)^2+\left(z_B-z_A\right)^2$',
            r'$\sqrt{\left(x_A+x_B\right)^2+\left(y_A+y_B\right)^2+\left(z_A+z_B\right)^2}$'],
           [r"$AB=" + NO(V('AB')) + r"$, et $" + V('AB') + r"$ a pour coordonnées"
            r" $\left(x_B-x_A\,;\,y_B-y_A\,;\,z_B-z_A\right)$.",
            r"Donc $AB=" + PRIM + r"{\sqrt{\left(x_B-x_A\right)^2+\left(y_B-y_A\right)^2+\left(z_B-z_A"
            r"\right)^2}}$ : des carrés sous une racine, jamais la somme des écarts."], H_N4),
     choix(r"Une base $\left(\vec{i},\vec{j},\vec{k}\right)$ de l'espace est orthonormée quand…",
           'ses trois vecteurs sont de norme 1 et deux à deux orthogonaux.',
           ['ses trois vecteurs sont deux à deux orthogonaux.',
            'ses trois vecteurs sont de norme 1.',
            'ses trois vecteurs ne sont pas coplanaires.'],
           [r"**Ortho** : deux à deux orthogonaux ; **normée** : chaque vecteur est de norme 1.",
            r"Il faut les deux : une base orthogonale dont un vecteur a pour norme 2 n'est pas"
            r" orthonormée, et la formule $xx'+yy'+zz'$ y est fausse."],
           'Le mot « orthonormée » dit deux conditions.')],
    specs_choix(0, "xx' + yy' + zz'", ["xy' + yx'", 'produit des produits', 'somme des coordonnées'])
    + specs_choix(1, 'racine', ['sans racine', 'x + y + z', 'racine de la somme'])
    + specs_choix(2, 'racine des carrés', ['somme des écarts', 'sans racine', 'sommes au lieu de'
                                                                            ' différences'])
    + specs_choix(3, 'norme 1 et orthogonaux', ['orthogonaux seulement', 'norme 1 seulement',
                                                'non coplanaires']),
    "Choix : expression de u·v, norme, distance AB, base orthonormée (pièges : xy' + yx', racine"
    " oubliée, somme des écarts, base orthogonale non normée)", cours=True, delay=45))

# N5 — carte, TSPE-347
VERSO_N5 = [
    r"$" + NO(U + '+' + VE) + r"^2=" + NO(U) + r"^2+2\,\vec{u}\cdot\vec{v}+" + NO(VE) + r"^2$ et $"
    + NO(U + '-' + VE) + r"^2=" + NO(U) + r"^2-2\,\vec{u}\cdot\vec{v}+" + NO(VE) + r"^2$.",
    r"$\left(\vec{u}+\vec{v}\right)\cdot\left(\vec{u}-\vec{v}\right)=" + NO(U) + "^2-" + NO(VE)
    + "^2$.",
    r"**Formules de polarisation** : $\vec{u}\cdot\vec{v}=\dfrac{1}{2}\left(" + NO(U + '+' + VE)
    + "^2-" + NO(U) + "^2-" + NO(VE) + r"^2\right)=\dfrac{1}{2}\left(" + NO(U) + "^2+" + NO(VE)
    + "^2-" + NO(U + '-' + VE) + r"^2\right)$.",
    r"Elles donnent un produit scalaire à partir de **normes seules**, sans angle ni coordonnées."]
ajouter('N05-cours-carte-normes-et-polarisation', modele(
    "Cours : norme d'une somme et formules de polarisation dans l'espace", N_PS, 'TSPE-347', 1,
    [carte_v(r"Comment développe-t-on $" + NO(U + '+' + VE) + "^2$ et $" + NO(U + '-' + VE)
             + "^2$ ?", VERSO_N5, 'Développe comme une identité remarquable, avec le produit scalaire.'),
     carte_v(r"Comment calcule-t-on $\vec{u}\cdot\vec{v}$ quand on ne connaît que des normes ?",
             VERSO_N5, "Isole $\\vec{u}\\cdot\\vec{v}$ dans le développement de"
             " $\\|\\vec{u}+\\vec{v}\\|^2$.")],
    [], 'Carte de cours : carré de la norme d\'une somme, d\'une différence, (u + v)·(u − v),'
    ' formules de polarisation', cours=True, carte=True))

# N6 — vrai ou faux, TSPE-558
H_N6 = 'Développe le carré de la norme comme un carré scalaire.'
ajouter('N06-cours-vrai-faux-normes-et-polarisation', modele(
    "Cours : vrai ou faux sur les normes et la polarisation dans l'espace", N_PS, 'TSPE-558', 1,
    [vrai_faux(r"Pour tous vecteurs $\vec{u}$ et $\vec{v}$ de l'espace, $" + NO(U + '+' + VE)
               + "^2=" + NO(U) + "^2+" + NO(VE) + "^2$.", False,
               [r"$" + NO(U + '+' + VE) + "^2=" + NO(U) + r"^2+2\,\vec{u}\cdot\vec{v}+" + NO(VE)
                + r"^2$ : il manque le terme $2\,\vec{u}\cdot\vec{v}$.",
                r"L'égalité n'est vraie que si $\vec{u}$ et $\vec{v}$ sont **orthogonaux** :"
                r" c'est le théorème de Pythagore."], H_N6),
     vrai_faux(r"Pour tous vecteurs $\vec{u}$ et $\vec{v}$ de l'espace, $" + NO(U + '+' + VE) + "="
               + NO(U) + "+" + NO(VE) + "$.", False,
               [r"Dans un cube d'arête 1, $" + NO(V('AB') + '+' + V('AD')) + "=" + NO(V('AC'))
                + r"=\sqrt{2}$, alors que $" + NO(V('AB')) + "+" + NO(V('AD')) + "=2$.",
                r"En général $" + NO(U + '+' + VE) + r"\leqslant" + NO(U) + "+" + NO(VE)
                + r"$ (inégalité triangulaire), avec égalité seulement pour des vecteurs de même"
                r" sens."], H_N6),
     vrai_faux(r"Pour tous vecteurs $\vec{u}$ et $\vec{v}$ de l'espace,"
               r" $\left(\vec{u}+\vec{v}\right)\cdot\left(\vec{u}-\vec{v}\right)=" + NO(U) + "^2-"
               + NO(VE) + "^2$.", True,
               [r"On développe : $\vec{u}\cdot\vec{u}-\vec{u}\cdot\vec{v}+\vec{v}\cdot\vec{u}-\vec{v}"
                r"\cdot\vec{v}=" + NO(U) + "^2-" + NO(VE) + r"^2$, car $\vec{u}\cdot\vec{v}=\vec{v}"
                r"\cdot\vec{u}$."], H_N6),
     vrai_faux(r"Pour tous vecteurs $\vec{u}$ et $\vec{v}$ de l'espace, $\vec{u}\cdot\vec{v}"
               r"=\dfrac{1}{2}\left(" + NO(U + '+' + VE) + "^2-" + NO(U) + "^2-" + NO(VE)
               + r"^2\right)$.", True,
               [r"$" + NO(U + '+' + VE) + "^2=" + NO(U) + r"^2+2\,\vec{u}\cdot\vec{v}+" + NO(VE)
                + r"^2$ : on isole $\vec{u}\cdot\vec{v}$. C'est une **formule de polarisation**."],
               H_N6)],
    specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, True),
    'Vrai ou faux : Pythagore pris pour une règle générale, norme d\'une somme, (u + v)·(u − v),'
    ' polarisation', cours=True, delay=45))

# N7 — quelle expression ?, TSPE-342 (Méthodes)
O_COO = "la formule $xx'+yy'+zz'$ avec les coordonnées."
O_POL = (r"une formule de polarisation, avec des normes : $\dfrac{1}{2}\left(" + NO(U + '+' + VE)
         + "^2-" + NO(U) + "^2-" + NO(VE) + r"^2\right)$.")
O_CHA = "la relation de Chasles, pour se ramener à des arêtes orthogonales ou parallèles."
O_COS = r"la formule $" + NO(U) + r"\times" + NO(VE) + r"\times\cos\theta$, avec l'angle."
H_N7 = "Regarde ce que l'énoncé donne : des coordonnées, des normes, un angle, une figure ?"
FIN_N7 = ' Quelle expression du produit scalaire choisir ? (On ne fait pas le calcul.)'
ajouter('N07-methode-quelle-expression-du-produit-scalaire', modele(
    "Méthode : quelle expression du produit scalaire dans l'espace ?", N_PS, 'TSPE-342', 2,
    [choix(r"Dans un repère orthonormé de l'espace, on connaît les coordonnées de $\vec{u}$ et de"
           r" $\vec{v}$." + FIN_N7, O_COO, [O_POL, O_COS, O_CHA],
           [r"Les coordonnées dans un repère orthonormé donnent directement"
            r" $\vec{u}\cdot\vec{v}=xx'+yy'+zz'$.",
            r"Les autres demandent des normes ou un angle que l'énoncé ne donne pas : il faudrait"
            r" d'abord les calculer."], H_N7),
     choix(r"On connaît seulement $" + NO(U) + "$, $" + NO(VE) + "$ et $" + NO(U + '+' + VE)
           + "$." + FIN_N7, O_POL, [O_COO, O_COS, O_CHA],
           [r"Trois normes, dont celle de la somme : la polarisation"
            r" $\vec{u}\cdot\vec{v}=\dfrac{1}{2}\left(" + NO(U + '+' + VE) + "^2-" + NO(U) + "^2-"
            + NO(VE) + r"^2\right)$ s'applique telle quelle.",
            r"Il manque les coordonnées pour $xx'+yy'+zz'$, et l'angle pour le cosinus."], H_N7),
     choix(r"$ABCDEFGH$ est un cube d'arête $a$, sans repère. On veut calculer $" + V('AB')
           + r"\cdot" + V('AG') + "$." + FIN_N7, O_CHA, [O_COO, O_POL, O_COS],
           [r"On écrit $" + V('AG') + "=" + V('AB') + "+" + V('BC') + "+" + V('CG') + r"$ : $" + V('AB')
            + r"$ est orthogonal à $" + V('BC') + r"$ et à $" + V('CG') + r"$, il ne reste que $"
            + V('AB') + r"\cdot" + V('AB') + "=a^2$.",
            r"Sans repère, pas de coordonnées ; l'angle $\widehat{BAG}$ n'est pas connu."], H_N7),
     choix(r"On connaît $" + NO(U) + "$, $" + NO(VE) + r"$ et une mesure $\theta$ de l'angle entre"
           r" $\vec{u}$ et $\vec{v}$." + FIN_N7, O_COS, [O_COO, O_POL, O_CHA],
           [r"Deux normes et l'angle : $\vec{u}\cdot\vec{v}=" + NO(U) + r"\times" + NO(VE)
            + r"\times\cos\theta$.",
            r"Il manque les coordonnées pour $xx'+yy'+zz'$, et la norme d'une somme pour la"
            r" polarisation."], H_N7)],
    specs_choix(0, 'coordonnées', ['polarisation', 'cosinus', 'Chasles'])
    + specs_choix(1, 'polarisation', ['coordonnées', 'cosinus', 'Chasles'])
    + specs_choix(2, 'Chasles', ['coordonnées', 'polarisation', 'cosinus'])
    + specs_choix(3, 'cosinus', ['coordonnées', 'polarisation', 'Chasles']),
    "Choisir l'expression du produit scalaire selon les données : coordonnées, normes (polarisation),"
    " cube (Chasles), normes et angle (cosinus)", delay=45))


# =============================================================================================
# Partie 2 — Orthogonalité dans l'espace
# =============================================================================================

# N8 — carte, TSPE-348
VERSO_N8 = [
    r"Deux droites sont **orthogonales** si leurs vecteurs directeurs sont orthogonaux. Elles ne"
    r" sont pas forcément coplanaires : dans un cube, $(AB)$ et $(CG)$ sont orthogonales sans se"
    r" couper.",
    r"Deux droites sont **perpendiculaires** si elles sont orthogonales **et sécantes**.",
    r"Une droite est **orthogonale à un plan** si elle est orthogonale à **deux droites sécantes**"
    r" de ce plan ; elle est alors orthogonale à **toutes** les droites du plan.",
    r"Avec les vecteurs : un vecteur directeur de la droite est orthogonal à deux vecteurs non"
    r" colinéaires du plan."]
ajouter('N08-cours-carte-droites-et-plans-orthogonaux', modele(
    "Cours : droites orthogonales, droite orthogonale à un plan", N_ORT, 'TSPE-348', 1,
    [carte_v("Quand deux droites de l'espace sont-elles orthogonales ? perpendiculaires ?", VERSO_N8,
             "Dans l'espace, deux droites orthogonales peuvent ne pas se couper."),
     carte_v("Quand une droite est-elle orthogonale à un plan ?", VERSO_N8,
             'Une seule droite du plan ne suffit pas.')],
    [], 'Carte de cours : droites orthogonales, perpendiculaires, droite orthogonale à un plan'
    ' (deux droites sécantes du plan)', cours=True, carte=True))

# N9 — vrai ou faux, TSPE-559
H_N9 = 'Pense à un cube : ses arêtes, ses faces.'
ajouter('N09-cours-vrai-faux-droites-et-plans-orthogonaux', modele(
    "Cours : vrai ou faux sur les droites et plans orthogonaux", N_ORT, 'TSPE-559', 1,
    [vrai_faux("Deux droites orthogonales de l'espace sont sécantes.", False,
               [r"Dans un cube, $(AB)$ et $(CG)$ sont orthogonales mais n'ont aucun point commun.",
                r"Orthogonales **et** sécantes : on dit **perpendiculaires**."], H_N9),
     vrai_faux("Une droite orthogonale à deux droites sécantes d'un plan est orthogonale à ce plan.",
               True,
               [r"C'est la caractérisation d'une droite orthogonale à un plan : deux droites"
                r" **sécantes** du plan suffisent."], H_N9),
     vrai_faux("Une droite orthogonale à une droite d'un plan est orthogonale à ce plan.", False,
               [r"Dans un cube, $(AF)$ est orthogonale à $(BC)$, droite du plan $(BCG)$, mais elle"
                r" n'est pas orthogonale à $(BF)$, autre droite de ce plan.",
                r"Il faut **deux droites sécantes** du plan."], H_N9),
     vrai_faux("Une droite orthogonale à un plan est orthogonale à toutes les droites de ce plan.",
               True,
               [r"Son vecteur directeur est orthogonal à deux vecteurs non colinéaires du plan, donc"
                r" à toutes leurs combinaisons linéaires : à tout vecteur du plan."], H_N9)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : orthogonales sans être sécantes, deux droites sécantes du plan, une seule'
    ' droite ne suffit pas, orthogonale à toutes les droites du plan', cours=True, delay=45))

# N10 — quelle démarche ?, TSPE-352 (Méthodes)
H_N10 = "Traduis l'orthogonalité par des produits scalaires nuls entre des vecteurs."
FIN_N10 = ' (On ne fait pas le calcul.)'
ajouter('N10-methode-montrer-une-orthogonalite-quelle-demarche', modele(
    "Méthode : montrer une orthogonalité dans l'espace : quelle démarche ?", N_ORT, 'TSPE-352', 2,
    [choix(r"Pour montrer que les droites $(AB)$ et $(CD)$ sont orthogonales, on peut…" + FIN_N10,
           r"montrer que $" + V('AB') + r"\cdot" + V('CD') + "=0$.",
           [r"montrer que $(AB)$ et $(CD)$ sont sécantes.",
            r"montrer que $" + V('AB') + r"\cdot" + V('OC') + "=0$, avec les coordonnées du point $C$.",
            r"montrer que $" + V('AB') + r"\cdot" + V('CD') + "=1$."],
           [r"Deux droites sont orthogonales quand leurs vecteurs directeurs le sont : $" + V('AB')
            + r"\cdot" + V('CD') + "=0$.",
            r"Pas besoin qu'elles se coupent ; et il faut un **vecteur** de $(CD)$, pas les"
            r" coordonnées d'un point."], H_N10),
     choix(r"Pour montrer qu'une droite $(d)$ de vecteur directeur $\vec{u}$ est orthogonale au plan"
           r" $(ABC)$, on peut…" + FIN_N10,
           r"montrer que $\vec{u}\cdot" + V('AB') + r"=0$ et $\vec{u}\cdot" + V('AC') + "=0$.",
           [r"montrer que $\vec{u}\cdot" + V('AB') + "=0$.",
            r"montrer que $\vec{u}\cdot" + V('AB') + r"=0$ et $\vec{u}\cdot" + V('BA') + "=0$.",
            r"montrer que $\vec{u}\cdot" + V('OA') + "=0$, avec les coordonnées du point $A$."],
           [r"$" + V('AB') + "$ et $" + V('AC') + r"$ ne sont pas colinéaires ($A$, $B$, $C$ ne sont"
            r" pas alignés) : $\vec{u}$ orthogonal aux deux suffit.",
            r"Un seul vecteur du plan ne suffit pas, ni deux vecteurs colinéaires comme $" + V('AB')
            + "$ et $" + V('BA') + "$."], H_N10),
     choix(r"$P$ est un plan, $(\Delta)$ une droite de $P$ dont on ne connaît pas de vecteur"
           r" directeur. Pour montrer qu'une droite $(d)$ est orthogonale à $(\Delta)$, on peut…"
           + FIN_N10,
           r"montrer que $(d)$ est orthogonale au plan $P$.",
           [r"montrer que $(d)$ coupe le plan $P$.",
            r"montrer que $(d)$ est orthogonale à une autre droite de $P$.",
            r"montrer que $(d)$ et $(\Delta)$ sont sécantes."],
           [r"Une droite orthogonale à un plan est orthogonale à **toutes** les droites de ce plan,"
            r" donc à $(\Delta)$.",
            r"On montre donc que $(d)$ est orthogonale à deux droites sécantes de $P$."], H_N10),
     choix(r"Pour montrer que le triangle $ABC$ est rectangle en $A$, on peut…" + FIN_N10,
           r"montrer que $" + V('AB') + r"\cdot" + V('AC') + "=0$.",
           [r"montrer que $" + V('AB') + r"\cdot" + V('BC') + "=0$.",
            r"montrer que $" + V('OB') + r"\cdot" + V('OC') + "=0$, avec les coordonnées des points"
            r" $B$ et $C$.",
            r"montrer que $AB=AC$."],
           [r"Rectangle en $A$ : les côtés **issus de $A$** sont perpendiculaires, donc $" + V('AB')
            + r"\cdot" + V('AC') + "=0$.",
            r"$" + V('AB') + r"\cdot" + V('BC') + r"=0$ dirait « rectangle en $B$ »."], H_N10)],
    specs_choix(0, 'AB·CD = 0', ['sécantes', 'point C', '= 1'])
    + specs_choix(1, 'deux vecteurs non colinéaires', ['un seul vecteur', 'deux colinéaires',
                                                       'point A'])
    + specs_choix(2, 'orthogonale au plan', ['coupe P', 'une autre droite', 'sécantes'])
    + specs_choix(3, 'AB·AC = 0', ['rectangle en B', 'points', 'isocèle']),
    "Choisir la démarche : droites orthogonales, droite orthogonale à un plan, droite orthogonale à"
    " une droite du plan, triangle rectangle (pièges : un seul vecteur, vecteurs colinéaires, point"
    " au lieu d'un vecteur)", delay=45))

# N11 — cube, droite orthogonale à un plan ?, TSPE-563
H_N11 = ("Cherche deux droites sécantes du plan, et regarde si la droite est orthogonale à chacune"
         " (repère $(A\\,;\\," + V('AB') + "," + V('AD') + "," + V('AE') + ")$, orthonormé).")
REP_N11 = ("Dans le repère orthonormé $(A\\,;\\," + V('AB') + "," + V('AD') + "," + V('AE')
           + ")$, ")


def n11(droite, plan, bonne, autres, steps):
    return choix('La droite $' + droite + '$ est-elle orthogonale au plan $' + plan + '$ ?', bonne,
                 autres, steps, H_N11, CUBE + cube('droites: ' + droite, 'plans: ' + plan))


ajouter('N11-espace-droite-orthogonale-a-un-plan-dans-un-cube', modele(
    "Espace : une droite du cube est-elle orthogonale à un plan ?", N_ORT, 'TSPE-563', 2,
    [n11('(AE)', '(ABC)',
         r"Oui : $(AE)$ est orthogonale à $(AB)$ et à $(AD)$, deux droites sécantes du plan $(ABC)$.",
         [r"Oui, car $(AE)$ est orthogonale à $(AB)$, une droite du plan $(ABC)$.",
          r"Non : $(AE)$ et $(BC)$ ne sont pas sécantes.",
          r"Non : $(AE)$ n'est pas dans le plan $(ABC)$."],
         [r"Les faces $ABFE$ et $ADHE$ sont des carrés : $(AE)\perp(AB)$ et $(AE)\perp(AD)$.",
          r"$(AB)$ et $(AD)$ sont sécantes en $A$ dans le plan $(ABC)$ : $(AE)$ est"
          r" **orthogonale au plan** $(ABC)$. Une seule droite du plan n'aurait pas suffi ; et des"
          r" droites orthogonales n'ont pas à se couper."]),
     n11('(AG)', '(BDE)',
         r"Oui : $" + V('AG') + r"\cdot" + V('BD') + "=0$ et $" + V('AG') + r"\cdot" + V('BE')
         + r"=0$, et $(BD)$, $(BE)$ sont sécantes en $B$.",
         [r"Oui, car $" + V('AG') + r"\cdot" + V('BD') + "=0$ suffit.",
          r"Non : $(AG)$ et $(BD)$ ne sont pas sécantes.",
          r"Non : $(AG)$ ne passe par aucun sommet du triangle $BDE$."],
         [REP_N11 + r"$" + V('AG') + coord('1', '1', '1') + "$, $" + V('BD') + coord('-1', '1', '0')
          + "$ et $" + V('BE') + coord('-1', '0', '1') + "$.",
          r"$" + V('AG') + r"\cdot" + V('BD') + r"=-1+1+0=0$ et $" + V('AG') + r"\cdot" + V('BE')
          + r"=-1+0+1=0$.",
          r"$(AG)$ est orthogonale à deux droites sécantes du plan $(BDE)$ : elle est"
          r" **orthogonale au plan** $(BDE)$, même si elle ne coupe pas $(BD)$."]),
     n11('(AF)', '(BCG)',
         r"Non : $" + V('AF') + r"\cdot" + V('BF') + r"\neq0$, alors que $(BF)$ est une droite du"
         r" plan $(BCG)$.",
         [r"Oui, car $(AF)$ est orthogonale à $(BC)$, une droite du plan $(BCG)$.",
          r"Non, car $(AF)$ et $(BC)$ ne sont pas sécantes.",
          r"Oui, car $(AF)$ et le plan $(BCG)$ ont le point $F$ en commun."],
         [REP_N11 + r"$" + V('AF') + coord('1', '0', '1') + "$, $" + V('BC') + coord('0', '1', '0')
          + "$ et $" + V('BF') + coord('0', '0', '1') + "$.",
          r"$" + V('AF') + r"\cdot" + V('BC') + "=0$, mais $" + V('AF') + r"\cdot" + V('BF')
          + r"=1\neq0$ : $(AF)$ n'est pas orthogonale à $(BF)$, droite du plan $(BCG)$.",
          r"Elle n'est donc **pas orthogonale au plan** $(BCG)$. Être orthogonale à $(BC)$ seule ne"
          r" suffisait pas."])],
    specs_choix(0, 'oui, deux droites sécantes', ['une seule droite', 'non sécantes',
                                                  'pas dans le plan'])
    + specs_choix(1, 'oui, deux produits nuls', ['un seul produit', 'non sécantes', 'aucun sommet'])
    + specs_choix(2, 'non, AF·BF ≠ 0', ['une seule droite', 'non sécantes', 'point commun']),
    "Sur un cube, une droite est-elle orthogonale à un plan ? (AE) et (ABC), (AG) et (BDE), (AF) et"
    " (BCG) ; pièges : une seule droite du plan, droites non sécantes", delay=60))

# N12 — carte, TSPE-349
VERSO_N12 = [
    r"Un **vecteur normal** à un plan $P$ est un vecteur non nul qui dirige une droite orthogonale"
    r" à $P$ : il est orthogonal à deux vecteurs non colinéaires de $P$, donc à tous ses vecteurs.",
    r"Le plan passant par $A$ de vecteur normal $\vec{n}$ est l'ensemble des points $M$ tels que"
    r" $" + V('AM') + r"\cdot\vec{n}=0$.",
    r"Deux plans sont **perpendiculaires** si et seulement si leurs vecteurs normaux sont"
    r" orthogonaux ; **parallèles** si et seulement si leurs vecteurs normaux sont colinéaires.",
    r"Le **plan médiateur** de $[AB]$, ensemble des points équidistants de $A$ et de $B$, est le"
    r" plan passant par le milieu de $[AB]$ de vecteur normal $" + V('AB') + "$."]
ajouter('N12-cours-carte-vecteur-normal-a-un-plan', modele(
    "Cours : vecteur normal à un plan, plan défini par un point et un vecteur normal", N_NOR,
    'TSPE-349', 1,
    [carte_v("Qu'est-ce qu'un vecteur normal à un plan ? Quel plan définissent un point $A$ et un"
             " vecteur normal $\\vec{n}$ ?", VERSO_N12, 'Pense à une droite orthogonale au plan.'),
     carte_v("Comment reconnaître deux plans perpendiculaires avec leurs vecteurs normaux ? Qu'est-ce"
             " que le plan médiateur d'un segment ?", VERSO_N12,
             'Tout se lit sur les vecteurs normaux.')],
    [], 'Carte de cours : vecteur normal, plan passant par A de vecteur normal n, plans'
    ' perpendiculaires ou parallèles, plan médiateur', cours=True, carte=True))

# N13 — choix, TSPE-560
H_N13 = 'Un vecteur normal est orthogonal à tout vecteur du plan.'
ajouter('N13-cours-vecteur-normal-caracterisations', modele(
    "Cours : reconnaître un vecteur normal et le plan qu'il définit", N_NOR, 'TSPE-560', 1,
    [choix(r"Un vecteur non nul $\vec{n}$ est normal au plan $P$ si et seulement s'il est…",
           'orthogonal à deux vecteurs non colinéaires de $P$.',
           ['orthogonal à un vecteur non nul de $P$.',
            'orthogonal à deux vecteurs colinéaires de $P$.',
            'colinéaire à un vecteur de $P$.'],
           [r"Deux vecteurs non colinéaires de $P$ en donnent la direction : $\vec{n}$ orthogonal"
            r" aux deux l'est à tout vecteur de $P$.",
            r"Avec un seul vecteur, ou deux colinéaires, on ne contrôle qu'une direction du plan."],
           H_N13),
     choix(r"$A$ est un point et $\vec{n}$ un vecteur non nul. L'ensemble des points $M$ tels que"
           r" $" + V('AM') + r"\cdot\vec{n}=0$ est…",
           r"le plan passant par $A$ de vecteur normal $\vec{n}$.",
           [r"la droite passant par $A$ de vecteur directeur $\vec{n}$.",
            r"la sphère de centre $A$.",
            r"le point $A$ seul."],
           [r"$" + V('AM') + r"\cdot\vec{n}=0$ dit que $" + V('AM') + r"$ est orthogonal à $\vec{n}$ :"
            r" $M$ parcourt toutes les directions orthogonales à $\vec{n}$ depuis $A$.",
            r"C'est le **plan** passant par $A$ de vecteur normal $\vec{n}$. Les points de la droite"
            r" de vecteur directeur $\vec{n}$ sont au contraire ceux où $" + V('AM')
            + r"$ est colinéaire à $\vec{n}$."], H_N13),
     choix(r"Deux plans $P$ et $P'$ ont pour vecteurs normaux $\vec{n}$ et $\vec{n}'$. Ils sont"
           r" parallèles si et seulement si…",
           r"$\vec{n}$ et $\vec{n}'$ sont colinéaires.",
           [r"$\vec{n}$ et $\vec{n}'$ sont orthogonaux.",
            r"$\vec{n}$ et $\vec{n}'$ ont la même norme.",
            r"$\vec{n}\cdot\vec{n}'=1$."],
           [r"Des plans parallèles ont les mêmes droites orthogonales : leurs vecteurs normaux sont"
            r" $" + PRIM + r"{\text{colinéaires}}$.",
            r"Des vecteurs normaux **orthogonaux** donnent au contraire des plans **perpendiculaires**."],
           'Deux plans parallèles ont les mêmes droites orthogonales.')],
    specs_choix(0, 'deux non colinéaires', ['un seul', 'deux colinéaires', 'colinéaire'])
    + specs_choix(1, 'plan', ['droite', 'sphère', 'point'])
    + specs_choix(2, 'colinéaires', ['orthogonaux', 'même norme', 'produit 1']),
    "Choix : caractériser un vecteur normal, ensemble des M tels que AM·n = 0, plans parallèles"
    " (pièges : un seul vecteur, deux colinéaires, droite ou sphère, orthogonaux)", cours=True,
    delay=45))


# ---------------------------------------------------------------------------------------------
# N14 — n est-il normal au plan (ABC) ?, TSPE-349
# ---------------------------------------------------------------------------------------------
# n(a;b;c), AB = (b+c ; −a ; −a) et AC = (−b ; a+c ; −b) sont orthogonaux à n (v0) ;
# v1 : AC = (1−b ; a+c ; −b), n·AC = a ≠ 0. A, B, C non alignés ⇔ a+b+c ≠ 0.
# Erreurs (nA = n·OA) : sans les cotes (n·AB → ac, n·AC → bc ou a+bc), coordonnées de B (nA),
# somme A+B (2nA), AC à l'envers (−a, v1).

NZ = '-3|-2|-1|1|2|3'
VARS_N14 = [var('a', NZ), var('b', NZ), var('c', NZ), var('xA', '-3..3'), var('yA', '-3..3'),
            var('zA', '-3..3')]
NA = 'a*xA+b*yA+c*zA'
M_SANSZ = ("Tu as oublié le produit des troisièmes coordonnées : dans l'espace, on ajoute"
           " trois produits.")
M_POINT = ('Tu as pris les coordonnées du point au lieu de celles du vecteur : arrivée moins'
           ' départ.')
M_SOMME = ('Les coordonnées du vecteur sont des différences (arrivée moins départ), pas des'
           ' sommes.')
M_ENVERS = ("Tu as calculé avec $" + V('CA') + "$, l'opposé de $" + V('AC') + "$ : coordonnées de"
            " $C$ moins celles de $A$.")
H_N14 = ("Calcule d'abord les coordonnées de $" + V('AB') + "$ et de $" + V('AC') + "$, arrivée"
         " moins départ.")


def n14(non):
    ab = ['b+c', '-a', '-a']
    ac = ['1-b', 'a+c', '-b'] if non else ['-b', 'a+c', '-b']
    pa = ['xA', 'yA', 'zA']
    pb = [p + '+(' + d + ')' for p, d in zip(pa, ab)]
    pc = [p + '+(' + d + ')' for p, d in zip(pa, ac)]
    rep_ac = 'a' if non else '0'
    sans_z_ac = 'a+b*c' if non else 'b*c'
    enonce = '\n\n'.join([
        "Dans un repère orthonormé de l'espace, on donne les points $A" + coord('{{xA}}', '{{yA}}',
                                                                               '{{zA}}')
        + '$, $B' + coord(*[ev(x) for x in pb]) + '$, $C' + coord(*[ev(x) for x in pc])
        + r"$ (non alignés) et le vecteur $\vec{n}" + coord('{{a}}', '{{b}}', '{{c}}') + '$.',
        'Calcule les deux produits scalaires.',
        r'$\vec{n}\cdot' + V('AB') + '=?$',
        r'$\vec{n}\cdot' + V('AC') + '=?$',
        r'Le vecteur $\vec{n}$ est-il normal au plan $(ABC)$ ?'])
    if non:
        options = [r"Non : $\vec{n}$ n'est pas orthogonal à $" + V('AC') + "$.",
                   r"Oui : $\vec{n}$ est orthogonal à $" + V('AB') + "$, un vecteur du plan.",
                   r"On ne peut pas conclure sans une équation du plan $(ABC)$."]
    else:
        options = [r"Oui : $\vec{n}$ est orthogonal à $" + V('AB') + "$ et à $" + V('AC')
                   + "$, qui ne sont pas colinéaires.",
                   r"Non : il faudrait que $\vec{n}$ soit colinéaire à $" + V('AB') + "$.",
                   r"On ne peut pas conclure sans une équation du plan $(ABC)$."]
    enonce += '\n\n```choix\n' + ''.join('- ' + o + '\n' for o in options) + '```'
    err_ab = [erreur(ev('a*c'), M_SANSZ, 'Sans les cotes'),
              erreur(ev(NA), M_POINT, 'Coordonnées de B'),
              erreur(ev('2*(' + NA + ')'), M_SOMME, 'Somme A + B')]
    err_ac = [erreur(ev(sans_z_ac), M_SANSZ, 'Sans les cotes'),
              erreur(ev(NA + '+' + rep_ac), M_POINT, 'Coordonnées de C')]
    err_ac.append(erreur(ev('-a'), M_ENVERS, 'CA au lieu de AC') if non
                  else erreur(ev('2*(' + NA + ')'), M_SOMME, 'Somme A + C'))
    # Chaque erreur ≠ bonne réponse et les erreurs d'une case distinctes entre elles
    conditions = ['a+b+c != 0', 'a+c != 0', NA + ' != 0', 'a*c != ' + NA, 'a*c != 2*(' + NA + ')']
    if non:
        conditions += ['b*c != ' + NA, 'a+b*c != -a', NA + ' != -2*a']
    else:
        conditions += ['b*c != ' + NA, 'b*c != 2*(' + NA + ')']

    def produit(vec):
        return ('{{a}}' + r'\times' + ev(vec[0], '()') + '+' + ev('b', '()') + r'\times'
                + ev(vec[1], '()') + '+' + ev('c', '()') + r'\times' + ev(vec[2], '()'))
    steps = [
        r'Arrivée moins départ : $' + V('AB') + coord(*[ev(x) for x in ab]) + '$ et $' + V('AC')
        + coord(*[ev(x) for x in ac]) + '$.',
        r'$\vec{n}\cdot' + V('AB') + '=' + produit(ab) + '=' + PRIM + '{0}$.',
        r'$\vec{n}\cdot' + V('AC') + '=' + produit(ac) + '=' + PRIM + '{' + ev(rep_ac) + '}$.']
    if non:
        steps.append(r"$\vec{n}$ n'est pas orthogonal à $" + V('AC') + r"$, vecteur du plan $(ABC)$ :"
                     r" il n'est $" + PRIM + r"{\text{pas normal}}$ au plan. Un seul produit nul ne"
                     r" suffisait pas.")
    else:
        steps.append(r"$\vec{n}$ est orthogonal à $" + V('AB') + "$ et à $" + V('AC')
                     + r"$, non colinéaires car $A$, $B$, $C$ ne sont pas alignés : $\vec{n}$ est $"
                     + PRIM + r"{\text{normal}}$ au plan $(ABC)$.")
    return variation(enonce, VARS_N14, conditions,
                     [case('0', err_ab), case(ev(rep_ac), err_ac), case('0')], steps, H_N14)


# Valeurs des specs : a=2, b=1, c=3, A(1 ; −1 ; 2) → nA = 7, ac = 6, bc = 3
SV14 = {'a': 2, 'b': 1, 'c': 3, 'xA': 1, 'yA': -1, 'zA': 2}
ajouter('N14-espace-vecteur-normal-a-un-plan-par-les-coordonnees', modele(
    "Espace : un vecteur est-il normal au plan (ABC) ?", N_NOR, 'TSPE-349', 2,
    [n14(False), n14(True)],
    [spec('v0 : produits nuls, normal', 0, ['0', '0', '0'], 'correct', SV14),
     spec('Erreur : n·AB sans les cotes', 0, ['6', '0', '0'], 'incorrect', SV14, M_SANSZ),
     spec('Erreur : n·AB avec les coordonnées de B', 0, ['7', '0', '0'], 'incorrect', SV14, M_POINT),
     spec('Erreur : n·AB avec A + B', 0, ['14', '0', '0'], 'incorrect', SV14, M_SOMME),
     spec('Erreur : n·AC sans les cotes', 0, ['0', '3', '0'], 'incorrect', SV14, M_SANSZ),
     spec('Erreur : n·AC avec les coordonnées de C', 0, ['0', '7', '0'], 'incorrect', SV14, M_POINT),
     spec('Erreur : n·AC avec A + C', 0, ['0', '14', '0'], 'incorrect', SV14, M_SOMME),
     spec('Erreur : « colinéaire à AB »', 0, ['0', '0', '1'], 'incorrect', SV14),
     spec('Erreur : « sans équation »', 0, ['0', '0', '2'], 'incorrect', SV14),
     spec('v1 : un seul produit nul, pas normal', 1, ['0', '2', '0'], 'correct', SV14),
     spec('Erreur : n·AB sans les cotes', 1, ['6', '2', '0'], 'incorrect', SV14, M_SANSZ),
     spec('Erreur : n·AC sans les cotes', 1, ['0', '5', '0'], 'incorrect', SV14, M_SANSZ),
     spec('Erreur : n·AC avec les coordonnées de C', 1, ['0', '9', '0'], 'incorrect', SV14, M_POINT),
     spec('Erreur : CA au lieu de AC', 1, ['0', '-2', '0'], 'incorrect', SV14, M_ENVERS),
     spec('Erreur : « oui » sur un seul produit nul', 1, ['0', '2', '1'], 'incorrect', SV14),
     spec('Erreur : « sans équation »', 1, ['0', '2', '2'], 'incorrect', SV14)],
    "Coordonnées de A, B, C et n : calculer n·AB et n·AC, puis dire si n est normal au plan (ABC)"
    " (oui ; non, un seul produit nul)", delay=150))


# ---------------------------------------------------------------------------------------------
# N15 — M appartient-il au plan passant par A de vecteur normal n ?, TSPE-560
# ---------------------------------------------------------------------------------------------
# AM = p(c ; 0 ; −a) + q(b ; −a ; 0) [+ (r ; 0 ; 0) en v1] : AM·n = 0 (v0), r·a (v1).
# v2 : M(xM ; yM ; z) dans le plan, z = zA − p·a.

NP = '-2|-1|1|2'
VARS_N15 = [var('a', NZ), var('b', NZ), var('c', NZ), var('p', NP), var('q', NP),
            var('xA', '-3..3'), var('yA', '-3..3'), var('zA', '-3..3')]
M_OM = ("Tu as calculé $" + V('OM') + r"\cdot\vec{n}$ : le plan passe par $A$, c'est $" + V('AM')
        + r"\cdot\vec{n}$ qu'il faut calculer.")
M_MA = ("Tu as calculé avec $" + V('MA') + "$, l'opposé de $" + V('AM') + "$ : coordonnées de $M$"
        " moins celles de $A$.")
M_SOMME_M = ('Les coordonnées de $' + V('AM') + '$ sont des différences (celles de $M$ moins'
             ' celles de $A$), pas des sommes.')
M_SIGNE = 'Erreur de signe en isolant $z$ : un terme qui change de membre change de signe.'
M_OUBLI = ("C'est la troisième coordonnée de $" + V('AM') + "$ : ajoute celle de $A$ pour obtenir"
           " celle de $M$.")
M_DIV = "Tu n'as pas divisé par la troisième coordonnée de $\\vec{n}$."
M_OM_Z = ("Tu as écrit $" + V('OM') + r"\cdot\vec{n}=0$ : ce sont les points $M$ tels que $" + V('AM')
          + r"\cdot\vec{n}=0$ qui forment le plan.")
H_N15 = ("Un point $M$ est dans ce plan si et seulement si $" + V('AM') + r"\cdot\vec{n}=0$.")
DEBUT_N15 = ("Dans un repère orthonormé de l'espace, $P$ est le plan passant par $A"
             + coord('{{xA}}', '{{yA}}', '{{zA}}') + r"$ de vecteur normal $\vec{n}"
             + coord('{{a}}', '{{b}}', '{{c}}') + '$.')
OPTIONS_N15 = {'oui': r"Oui : $" + V('AM') + r"\cdot\vec{n}=0$.",
               'non': r"Non : $" + V('AM') + r"\cdot\vec{n}\neq0$.",
               'eq': r"On ne peut pas conclure sans une équation du plan $P$."}
NA15 = 'a*xA+b*yA+c*zA'


def am(r):
    return ['p*c+q*b' + ('+r' if r else ''), '-q*a', '-p*a']


def bornes(m):
    return ['abs(' + x + ') <= 9' for x in m]


def produit15(vec):
    return ('{{a}}' + r'\times' + ev(vec[0], '()') + '+' + ev('b', '()') + r'\times'
            + ev(vec[1], '()') + '+' + ev('c', '()') + r'\times' + ev(vec[2], '()'))


def n15_donne(non):
    w = am(non)
    pm = [p + '+(' + d + ')' for p, d in zip(['xA', 'yA', 'zA'], w)]
    rep = 'r*a' if non else '0'
    ordre = ['non', 'oui', 'eq'] if non else ['oui', 'non', 'eq']
    enonce = '\n\n'.join([
        DEBUT_N15 + ' On donne le point $M' + coord(*[ev(x) for x in pm]) + '$.',
        r'$' + V('AM') + r'\cdot\vec{n}=?$',
        'Le point $M$ appartient-il au plan $P$ ?'])
    enonce += '\n\n```choix\n' + ''.join('- ' + OPTIONS_N15[o] + '\n' for o in ordre) + '```'
    if non:
        errs = [erreur(ev(NA15 + '+r*a'), M_OM, 'OM au lieu de AM'),
                erreur(ev('-r*a'), M_MA, 'MA au lieu de AM'),
                erreur(ev('r*a+p*a*c'), M_SANSZ, 'Sans les cotes')]
        conditions = [NA15 + ' != 0', NA15 + ' != -2*r*a', NA15 + ' != p*a*c', 'p*a*c != -2*r*a']
        variables = VARS_N15 + [var('r', NP)]
        fin = (r"$" + V('AM') + r"\cdot\vec{n}\neq0$ : $M$ $" + PRIM
               + r"{\text{n'appartient pas}}$ au plan $P$.")
    else:
        errs = [erreur(ev(NA15), M_OM, 'OM au lieu de AM'),
                erreur(ev('p*a*c'), M_SANSZ, 'Sans les cotes'),
                erreur(ev('2*(' + NA15 + ')'), M_SOMME_M, 'Somme A + M')]
        conditions = [NA15 + ' != 0', 'p*a*c != ' + NA15, 'p*a*c != 2*(' + NA15 + ')']
        variables = VARS_N15
        fin = (r"$" + V('AM') + r"\cdot\vec{n}=0$ : $M$ $" + PRIM
               + r"{\text{appartient}}$ au plan $P$.")
    steps = [r'Coordonnées de $M$ moins celles de $A$ : $' + V('AM') + coord(*[ev(x) for x in w])
             + '$.',
             r'$' + V('AM') + r'\cdot\vec{n}=' + produit15(w) + '=' + PRIM + '{' + ev(rep) + '}$.',
             fin]
    return variation(enonce, variables, conditions + bornes(pm),
                     [case(ev(rep), errs), case('0')], steps, H_N15)


def n15_cote():
    w = am(False)
    xm, ym = 'xA+(' + w[0] + ')', 'yA+(' + w[1] + ')'
    rep = 'zA-p*a'
    om = '-(a*(' + xm + ')+b*(' + ym + '))/c'
    errs = [erreur(ev('zA+p*a'), M_SIGNE, 'Signe'),
            erreur(ev('-p*a'), M_OUBLI, 'Cote de AM'),
            erreur(ev('zA-p*a*c'), M_DIV, 'Sans diviser'),
            erreur(ev(om), M_OM_Z, 'OM au lieu de AM')]
    # Réponse et quatre erreurs deux à deux distinctes
    vals = [rep, 'zA+p*a', '-p*a', 'zA-p*a*c', om]
    conditions = ['zA != 0', NA15 + ' != 0']
    for i, j in itertools.combinations(range(len(vals)), 2):
        conditions.append(vals[i] + ' != ' + vals[j])
    enonce = '\n\n'.join([
        DEBUT_N15 + ' Le point $M' + coord(ev(xm), ev(ym), 'z') + '$ appartient au plan $P$.',
        'Calcule sa troisième coordonnée $z$.', '$z=?$'])
    steps = [r'$' + V('AM') + coord(ev(w[0]), ev(w[1]), 'z' + ev('-zA', '+')) + '$ et $M\\in P$, donc'
             r' $' + V('AM') + r'\cdot\vec{n}=0$ :',
             '${{a}}' + r'\times' + ev(w[0], '()') + '+' + ev('b', '()') + r'\times' + ev(w[1], '()')
             + ev('c', '+') + r'\left(z' + ev('-zA', '+') + r'\right)=0$, soit $'
             + ev('p*a*c') + ev('c', '+') + r'\left(z' + ev('-zA', '+') + r'\right)=0$.',
             r'Donc $z' + ev('-zA', '+') + '=' + ev('-p*a') + '$ et $z=' + PRIM + '{' + ev(rep)
             + '}$.']
    return variation(enonce, VARS_N15, conditions + bornes([xm, ym]),
                     [case(ev(rep), errs, True)], steps,
                     "Écris les coordonnées de $" + V('AM') + "$ en fonction de $z$, puis traduis"
                     " $" + V('AM') + r"\cdot\vec{n}=0$.")


# Valeurs des specs : a=2, b=1, c=3, p=1, q=1, A(1 ; −1 ; 2) → nA = 7, pac = 6 ; r = 1 en v1.
SV15 = {'a': 2, 'b': 1, 'c': 3, 'p': 1, 'q': 1, 'xA': 1, 'yA': -1, 'zA': 2}
SV15R = dict(SV15, r=1)
# v2 : c=2 (c ≠ ±1), a=1, b=1, p=1, q=1, A(1 ; 1 ; 3) → xM = 4, yM = 0, z = 2 ;
# erreurs : 4 (signe), −1 (cote de AM), 1 (sans diviser), −2 (OM : −(4 + 0)/2).
SV15C = {'a': 1, 'b': 1, 'c': 2, 'p': 1, 'q': 1, 'xA': 1, 'yA': 1, 'zA': 3}


def verifie_specs():
    """Contrôle les valeurs des specs de N15 v2 avec les formules (garde contre une coquille)."""
    v = SV15C
    xm = v['xA'] + v['p'] * v['c'] + v['q'] * v['b']
    ym = v['yA'] - v['q'] * v['a']
    z = v['zA'] - v['p'] * v['a']
    assert v['a'] * (xm - v['xA']) + v['b'] * (ym - v['yA']) + v['c'] * (z - v['zA']) == 0
    assert (z, v['zA'] + v['p'] * v['a'], -v['p'] * v['a'], v['zA'] - v['p'] * v['a'] * v['c'],
            -(v['a'] * xm + v['b'] * ym) / v['c']) == (2, 4, -1, 1, -2)


verifie_specs()
ajouter('N15-espace-point-d-un-plan-defini-par-un-vecteur-normal', modele(
    "Espace : un point appartient-il au plan défini par un point et un vecteur normal ?", N_NOR,
    'TSPE-560', 2,
    [n15_donne(False), n15_donne(True), n15_cote()],
    [spec('v0 : AM·n = 0, appartient', 0, ['0', '0'], 'correct', SV15),
     spec('Erreur : OM au lieu de AM', 0, ['7', '0'], 'incorrect', SV15, M_OM),
     spec('Erreur : sans les cotes', 0, ['6', '0'], 'incorrect', SV15, M_SANSZ),
     spec('Erreur : somme A + M', 0, ['14', '0'], 'incorrect', SV15, M_SOMME_M),
     spec('Erreur : « non »', 0, ['0', '1'], 'incorrect', SV15),
     spec('Erreur : « sans équation »', 0, ['0', '2'], 'incorrect', SV15),
     spec('v1 : AM·n = 2, n\'appartient pas', 1, ['2', '0'], 'correct', SV15R),
     spec('Erreur : OM au lieu de AM', 1, ['9', '0'], 'incorrect', SV15R, M_OM),
     spec('Erreur : MA au lieu de AM', 1, ['-2', '0'], 'incorrect', SV15R, M_MA),
     spec('Erreur : sans les cotes', 1, ['8', '0'], 'incorrect', SV15R, M_SANSZ),
     spec('Erreur : « oui »', 1, ['2', '1'], 'incorrect', SV15R),
     spec('v2 : z = 2', 2, ['2'], 'correct', SV15C),
     spec('Erreur : signe en isolant z', 2, ['4'], 'incorrect', SV15C, M_SIGNE),
     spec('Erreur : cote de AM', 2, ['-1'], 'incorrect', SV15C, M_OUBLI),
     spec('Erreur : sans diviser par c', 2, ['1'], 'incorrect', SV15C, M_DIV),
     spec('Erreur : OM au lieu de AM', 2, ['-2'], 'incorrect', SV15C, M_OM_Z)],
    "Plan passant par A de vecteur normal n : M donné (dans le plan ou non), calculer AM·n puis"
    " conclure ; ou trouver la coordonnée manquante de M", delay=120))


# ---------------------------------------------------------------------------------------------
# Écriture
# ---------------------------------------------------------------------------------------------


def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple (la page de relecture montrait la barre)."""
    if isinstance(x, str):
        return x.replace("\\'", "'")
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = sans_barre(m)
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


for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
