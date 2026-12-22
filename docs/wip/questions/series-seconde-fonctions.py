"""Écrit les 16 modèles neufs du chantier series-seconde-fonctions (Seconde, « Décrire une
dépendance : la notion de fonction ») dans scripts/questions/2-series-fonctions/.

Phase 0 validée par David le 2026-12-13 : docs/wip/series-seconde-fonctions-progress.md, section
« Lot des modèles : phase 0 », groupes A à I.

Formes (comme le lot series-seconde-reels) :
- Cours (A, C, D, F) : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en
  `melanger: non` (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes (B, E, G) : choix simple de la démarche, jamais de calcul ; case choix mélangée, la
  bonne proposition écrite en premier (index 0).
- Applications (H) : tableau de valeurs vertical (petit téléphone) ; valeurs tirées dans une table
  (m = 0..4).
- Problèmes (I) : trois cases, courbe donnée, valeurs lues sur la grille.
Un coup de pouce par variation, qui ne donne jamais la réponse.

Pièges : pas de variable `e` (Euler) ; messages d'erreurs prévues sans formule (réécriture à la
résolution) ; `\\'` retiré à l'écriture (`sans_barre`).

Usage : python3 docs/wip/questions/series-seconde-fonctions.py scripts/questions/2-series-fonctions
"""
import json
import math
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques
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


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, shared=None, delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['2'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, kind=None):
    c = {'expectedAnswer': attendue}
    if kind:
        c['answerKind'] = kind
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(enonce, blanks, steps, hint, variables=None, conditions=None):
    return {'statement': enonce, 'variables': variables or [], 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


def chaine(valeurs, v='m'):
    """{{if:m==0|a|{{if:m==1|b|…}}}} : une valeur par tirage de m."""
    valeurs = [str(x) for x in valeurs]
    s = valeurs[-1]
    for k in range(len(valeurs) - 2, -1, -1):
        s = '{{if:' + v + '==' + str(k) + '|' + valeurs[k] + '|' + s + '}}'
    return s


def num(x, n=2):
    """Écriture courte d'un nombre (point décimal) : 2.50 → 2.5, 3.0 → 3."""
    s = f'{x:.{n}f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def fr(s):
    """Écriture française d'un décimal pour l'énoncé : 2.5 → 2{,}5."""
    return str(s).replace('.', '{,}')


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


N_GEN = 'Fonctions > Généralités sur les fonctions'
N_IMG = N_GEN + ' > images et antécédents'
N_DEF = N_GEN + ' > ensemble de définition'
N_APP = N_GEN + ' > appartenance à une courbe'
N_EQ = N_GEN + ' > équations et inéquations f(x) = k'

DEC = {'blankDefaults': {'acceptDecimal': True}}
P = '{{color:primary.0}}'


# =============================================================================================
# A. Images et antécédents · Cours
# =============================================================================================

# A1 — carte, 2-325
VERSO_A1 = [
    r'Une **fonction** $f$ associe à chaque nombre $x$ de son ensemble de définition **un seul**'
    r' nombre, noté $f(x)$. On écrit $f : x\mapsto f(x)$.',
    r'$f(x)$ est l\'**image** de $x$ par $f$ ; $x$ est **un antécédent** de $f(x)$.',
    r'Exemple : $f(x)=x^2$. $f(3)=9$ : l\'image de $3$ est $9$ ; $3$ et $-3$ sont deux antécédents'
    r' de $9$ ; $-1$ n\'a aucun antécédent.',
    'Un nombre a **une seule** image ; il peut avoir **aucun**, **un** ou **plusieurs**'
    ' antécédents.']
ajouter('A1-cours-carte-fonction-image-antecedent', modele(
    'Cours : fonction, image et antécédent', N_GEN, '2-325', 1,
    [carte_v('Qu\'est-ce qu\'une fonction ? Que sont l\'image et un antécédent d\'un nombre ?',
             VERSO_A1, 'Une fonction associe des nombres à des nombres. Dans quel sens va'
             ' l\'image, dans quel sens l\'antécédent ?'),
     carte_v(r'$f(x)=x^2$. Quelle est l\'image de $3$ ? Quels sont les antécédents de $9$ ? Et'
             r' ceux de $-1$ ?', VERSO_A1,
             'L\'image se calcule ; les antécédents se cherchent. Un carré peut-il être négatif ?')],
    [], 'Carte de cours : fonction, image (une seule), antécédents (aucun, un ou plusieurs)',
    cours=True, carte=True))

# A2 — vrai ou faux, 2-325
H_A2 = 'Une fonction donne à chaque nombre une seule image. Pour les antécédents, rien n\'est imposé.'
ajouter('A2-cours-vrai-faux-image-antecedent', modele(
    'Cours : vrai ou faux sur les images et les antécédents', N_GEN, '2-325', 1,
    [vrai_faux('Par une fonction, un nombre de l\'ensemble de définition a une seule image.', True,
               [' : c\'est la définition d\'une fonction ; à chaque $x$ correspond **un seul**'
                ' nombre $f(x)$.'], H_A2),
     vrai_faux('Par une fonction, un nombre peut avoir plusieurs antécédents.', True,
               [r' : avec $f(x)=x^2$, $9$ a deux antécédents, $3$ et $-3$.'], H_A2),
     vrai_faux('Par une fonction, tout nombre a au moins un antécédent.', False,
               [r' : avec $f(x)=x^2$, $-1$ n\'a aucun antécédent, car un carré n\'est jamais'
                r' négatif.'], H_A2),
     vrai_faux('Voici un tableau.\n\n| $x$ | $y$ |\n|---|---|\n| $1$ | $4$ |\n| $2$ | $5$ |\n'
               '| $2$ | $7$ |\n| $3$ | $9$ |\n\nCe tableau peut être le tableau de valeurs d\'une'
               ' fonction qui associe $y$ à $x$.', False,
               [r' : le nombre $2$ y a **deux** valeurs, $5$ et $7$ ; une fonction lui en'
                r' associerait une seule.'], 'Regarde la colonne des $x$ : un même nombre'
               ' apparaît-il deux fois ?')],
    specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, False),
    'Vrai ou faux : une seule image, plusieurs antécédents possibles, aucun antécédent possible,'
    ' tableau qui n\'est pas celui d\'une fonction', cours=True, delay=30))


# =============================================================================================
# B. Images et antécédents · Méthodes
# =============================================================================================

# B3 — sur un graphique, 2-492
ajouter('B3-methode-image-ou-antecedent-graphique', modele(
    'Méthode : lire une image ou des antécédents sur une courbe', N_IMG, '2-492', 1,
    [choix(r'On dispose de la courbe d\'une fonction $f$. Pour lire l\'**image** de $2$ par $f$,'
           r' que fait-on ?',
           r'On part de $2$ sur l\'axe des abscisses, on va jusqu\'à la courbe, puis on lit'
           r' l\'ordonnée du point obtenu.',
           [r'On part de $2$ sur l\'axe des ordonnées, on va jusqu\'à la courbe, puis on lit'
            r' l\'abscisse du point obtenu.',
            r'On part de $2$ sur l\'axe des abscisses, on va jusqu\'à la courbe, puis on lit'
            r' l\'abscisse du point obtenu.',
            r'On trace la droite d\'équation $y=2$ et on lit où elle coupe l\'axe des abscisses.'],
           [r'L\'image de $2$ est $f(2)$ : c\'est l\'**ordonnée** du point de la courbe'
            r' d\'**abscisse** $2$.',
            r'Partir de $2$ sur l\'axe des ordonnées, c\'est chercher les antécédents de $2$.'],
           'Les $x$ sont en abscisse, les $f(x)$ en ordonnée. L\'image, c\'est $f(2)$.'),
     choix(r'On dispose de la courbe d\'une fonction $f$. Pour lire les **antécédents** de $3$ par'
           r' $f$, que fait-on ?',
           r'On trace la droite d\'équation $y=3$ et on lit les abscisses de **tous** ses points'
           r' d\'intersection avec la courbe.',
           [r'On part de $3$ sur l\'axe des abscisses et on lit l\'ordonnée du point de la courbe.',
            r'On trace la droite d\'équation $y=3$ et on lit l\'abscisse du premier point'
            r' d\'intersection avec la courbe.',
            r'On trace la droite d\'équation $x=3$ et on lit les ordonnées de ses points'
            r' d\'intersection avec la courbe.'],
           [r'Un antécédent $x$ de $3$ vérifie $f(x)=3$ : c\'est l\'**abscisse** d\'un point de la'
            r' courbe d\'**ordonnée** $3$, donc d\'un point de la droite $y=3$.',
            'Il peut y en avoir plusieurs : on les prend **tous**.'],
           'Un antécédent de $3$ est un $x$ tel que $f(x)=3$. Où lit-on $f(x)$ ?'),
     choix(r'On dispose de la courbe d\'une fonction $f$. Pour résoudre graphiquement'
           r' l\'équation $f(x)=-1$, que fait-on ?',
           r'On lit les abscisses de tous les points de la courbe d\'ordonnée $-1$.',
           [r'On lit l\'ordonnée du point de la courbe d\'abscisse $-1$.',
            r'On lit les abscisses des points où la courbe coupe l\'axe des abscisses.',
            r'On lit l\'ordonnée du point où la courbe coupe l\'axe des ordonnées.'],
           [r'Résoudre $f(x)=-1$, c\'est chercher les antécédents de $-1$ : les abscisses des points'
            r' de la courbe d\'ordonnée $-1$.',
            r'Lire l\'ordonnée du point d\'abscisse $-1$, c\'est calculer $f(-1)$, l\'image de'
            r' $-1$ ; l\'axe des abscisses correspond à $f(x)=0$.'],
           'Les solutions sont des valeurs de $x$. Quelle est l\'ordonnée des points cherchés ?')],
    specs_choix(0, 'abscisse puis ordonnée', ['part de l\'axe des ordonnées', 'lit l\'abscisse',
                                             'droite y = 2'])
    + specs_choix(1, 'droite y = 3, tous les points', ['part de l\'axe des abscisses',
                                                       'premier point seulement', 'droite x = 3'])
    + specs_choix(2, 'points d\'ordonnée −1', ['image de −1', 'f(x) = 0', 'f(0)']),
    'Image ou antécédents sur une courbe : par quel axe entrer, et prendre tous les points',
    cours=False, delay=45))

# B4 — avec une formule, 2-325
ajouter('B4-methode-image-ou-antecedent-formule', modele(
    'Méthode : image ou antécédents d\'un nombre par une formule', N_GEN, '2-325', 1,
    [choix(r'$f$ est la fonction définie par $f(x)=2x^2-5$. Pour trouver l\'**image** de $3$ par'
           r' $f$, que fait-on ?',
           r'On calcule $f(3)$.',
           [r'On résout l\'équation $f(x)=3$.', r'On résout l\'équation $f(x)=0$.',
            r'On calcule $f(3)$, puis on résout $f(x)=f(3)$.'],
           [r'L\'image de $3$ est $f(3)$ : on remplace $x$ par $3$ dans la formule.',
            r'Résoudre $f(x)=3$ donnerait les antécédents de $3$.'],
           'L\'image de $3$ s\'écrit $f(3)$.'),
     choix(r'$f$ est la fonction définie par $f(x)=2x^2-5$. Pour trouver les **antécédents** de'
           r' $3$ par $f$, que fait-on ?',
           r'On résout l\'équation $f(x)=3$.',
           [r'On calcule $f(3)$.', r'On résout l\'équation $f(x)=0$.',
            r'On résout l\'équation $f(3)=x$.'],
           [r'Un antécédent de $3$ est un nombre $x$ tel que $f(x)=3$ : on résout'
            r' $2x^2-5=3$.',
            r'Calculer $f(3)$ donnerait l\'image de $3$.'],
           'Un antécédent de $3$ est un nombre $x$ dont l\'image vaut $3$.'),
     choix(r'$f$ est la fonction définie par $f(x)=x^2+8$. Pour savoir si $7$ a un antécédent par'
           r' $f$, que fait-on ?',
           r'On résout l\'équation $f(x)=7$ : s\'il n\'y a pas de solution, $7$ n\'a pas'
           r' d\'antécédent.',
           [r'On calcule $f(7)$.',
            r'On calcule $f(7)$ et on regarde si le résultat est positif.',
            'Rien : tout nombre a un antécédent.'],
           [r'Avoir un antécédent, c\'est être l\'image d\'au moins un nombre : on cherche les $x$'
            r' tels que $f(x)=7$.',
            r'Ici $x^2+8=7$ donne $x^2=-1$, sans solution : $7$ n\'a pas d\'antécédent.'],
           'Un antécédent de $7$ est un $x$ tel que $f(x)=7$. En existe-t-il toujours un ?')],
    specs_choix(0, 'calculer f(3)', ['résoudre f(x) = 3', 'résoudre f(x) = 0', 'les deux'])
    + specs_choix(1, 'résoudre f(x) = 3', ['calculer f(3)', 'résoudre f(x) = 0',
                                           'f(3) = x'])
    + specs_choix(2, 'résoudre f(x) = 7', ['calculer f(7)', 'signe de f(7)', 'rien à faire']),
    'Avec une formule : l\'image se calcule, les antécédents se trouvent en résolvant f(x) = k',
    delay=45))


# =============================================================================================
# C. Ensemble de définition · Cours
# =============================================================================================

# C5 — carte, 2-326
VERSO_C5 = [
    r'L\'**ensemble de définition** $\mathcal{D}_f$ d\'une fonction $f$ est l\'ensemble des'
    r' nombres qui ont une image : un intervalle ou une réunion d\'intervalles.',
    'Sur une courbe : un disque **plein** est un point de la courbe, un disque **vide** est un'
    ' point exclu.',
    r'Un quotient n\'est pas défini là où son **dénominateur s\'annule** :'
    r' $f(x)=\dfrac{1}{x-2}$ a pour ensemble de définition $\mathbb{R}\setminus\{2\}$.',
    r'Une expression sans quotient ni racine, comme $x^2-5x+1$, est définie sur $\mathbb{R}$.']
ajouter('C5-cours-carte-ensemble-de-definition', modele(
    'Cours : l\'ensemble de définition d\'une fonction', N_DEF, '2-326', 1,
    [carte_v('Qu\'est-ce que l\'ensemble de définition d\'une fonction ? Comment le lit-on sur'
             ' une courbe ?', VERSO_C5, 'Quels nombres ont une image ? Pense aux bouts de la'
             ' courbe.'),
     carte_v(r'Quel est l\'ensemble de définition de $f(x)=\dfrac{1}{x-2}$ ? Et celui de'
             r' $g(x)=x^2-5x+1$ ?', VERSO_C5, 'Peut-on diviser par $0$ ?')],
    [], 'Carte de cours : ensemble de définition, lecture sur une courbe, valeur interdite d\'un'
    ' quotient', cours=True, carte=True))

# C6 — vrai ou faux, 2-326
H_C6 = 'Un nombre est dans l\'ensemble de définition quand il a une image.'
ajouter('C6-cours-vrai-faux-ensemble-de-definition', modele(
    'Cours : vrai ou faux sur l\'ensemble de définition', N_DEF, '2-326', 1,
    [vrai_faux(r'La fonction $f$ définie par $f(x)=\dfrac{1}{x-3}$ est définie en $3$.', False,
               [r' : en $x=3$, le dénominateur $x-3$ vaut $0$ ; on ne divise pas par $0$.'],
               'Que vaut le dénominateur quand $x=3$ ?'),
     vrai_faux(r'La courbe d\'une fonction $f$ se termine, à droite, par un **disque vide** au'
               r' point d\'abscisse $2$. Alors $2$ appartient à l\'ensemble de définition de $f$.',
               False,
               [r' : un disque vide est un point exclu de la courbe ; $2$ n\'a pas d\'image, le'
                r' crochet est ouvert en $2$.'], 'Que signifie un disque vide ?'),
     vrai_faux(r'La fonction $f$ définie par $f(x)=x^2-5x$ est définie sur $\mathbb{R}$.', True,
               [r' : on peut calculer $x^2-5x$ pour tout réel $x$ ; il n\'y a ni quotient ni'
                r' racine.'], H_C6),
     vrai_faux(r'La fonction $f$ définie par $f(x)=\dfrac{1}{x^2-1}$ a pour ensemble de'
               r' définition $\mathbb{R}\setminus\{-1\,;1\}$.', True,
               [r' : $x^2-1=0$ pour $x=1$ et pour $x=-1$ ; ce sont les deux seules valeurs'
                r' interdites.'], 'Pour quelles valeurs le dénominateur s\'annule-t-il ?')],
    specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, True),
    'Vrai ou faux : valeur interdite d\'un quotient, disque vide, expression définie sur ℝ, deux'
    ' valeurs interdites', cours=True, delay=30))


# =============================================================================================
# D. Courbe représentative · Cours
# =============================================================================================

# D7 — carte, 2-327
VERSO_D7 = [
    r'La **courbe représentative** $\mathcal{C}_f$ de $f$ est l\'ensemble des points $M(x\,;y)$'
    r' du plan tels que $y=f(x)$, avec $x$ dans l\'ensemble de définition : $y=f(x)$ est'
    r' l\'**équation** de la courbe.',
    r'Un point est repéré par un **couple** $(x\,;y)$ : l\'ordre compte, $(2\,;5)\neq(5\,;2)$.',
    r'$A(a\,;b)\in\mathcal{C}_f \iff f(a)=b$.',
    'L\'ordonnée d\'un point de la courbe est l\'**image** de son abscisse.']
ajouter('D7-cours-carte-courbe-representative', modele(
    'Cours : la courbe représentative d\'une fonction', N_APP, '2-327', 1,
    [carte_v(r'Qu\'est-ce que la courbe représentative $\mathcal{C}_f$ d\'une fonction $f$ ?',
             VERSO_D7, 'Un point de la courbe a deux coordonnées : comment sont-elles liées ?'),
     carte_v(r'Quand le point $A(a\,;b)$ appartient-il à la courbe $\mathcal{C}_f$ ?', VERSO_D7,
             'L\'ordonnée d\'un point de la courbe est l\'image de son abscisse.')],
    [], 'Carte de cours : courbe d\'équation y = f(x), couple, appartenance d\'un point',
    cours=True, carte=True))


# =============================================================================================
# E. Courbe représentative · Méthodes
# =============================================================================================

# E8 — quel calcul faire, 2-331
ajouter('E8-methode-point-de-la-courbe', modele(
    'Méthode : quel calcul pour un point de la courbe ?', N_APP, '2-331', 1,
    [choix(r'$f$ est la fonction définie par $f(x)=x^3-2x$. Pour savoir si le point $A(2\,;4)$'
           r' appartient à sa courbe $\mathcal{C}_f$, que fait-on ?',
           r'On calcule $f(2)$ et on compare le résultat à $4$.',
           [r'On calcule $f(4)$ et on compare le résultat à $2$.',
            r'On résout l\'équation $f(x)=2$.',
            r'On vérifie que $4=2\times2$.'],
           [r'$A(2\,;4)\in\mathcal{C}_f$ si et seulement si $f(2)=4$ : on calcule l\'image de'
            r' l\'**abscisse** et on la compare à l\'**ordonnée**.'],
           'Sur la courbe, l\'ordonnée est l\'image de l\'abscisse.'),
     choix(r'$f$ est la fonction définie par $f(x)=x^3-2x$. Pour trouver l\'ordonnée du point de'
           r' $\mathcal{C}_f$ d\'abscisse $-3$, que fait-on ?',
           r'On calcule $f(-3)$.',
           [r'On résout l\'équation $f(x)=-3$.', r'On calcule $f(3)$.',
            r'On résout l\'équation $f(x)=0$.'],
           [r'L\'ordonnée d\'un point de la courbe est l\'image de son abscisse : $y=f(-3)$.',
            r'Résoudre $f(x)=-3$ donnerait les abscisses des points d\'**ordonnée** $-3$.'],
           'On connaît l\'abscisse : que donne la formule ?'),
     choix(r'$f$ est la fonction définie par $f(x)=x^3-2x$. Pour trouver les abscisses des points'
           r' de $\mathcal{C}_f$ d\'ordonnée $5$, que fait-on ?',
           r'On résout l\'équation $f(x)=5$.',
           [r'On calcule $f(5)$.', r'On résout l\'équation $f(x)=0$.',
            r'On calcule $f(5)$ et $f(-5)$.'],
           [r'Un point $M(x\,;5)$ est sur la courbe quand $f(x)=5$ : on cherche les $x$, donc on'
            r' résout une équation.'],
           'On connaît l\'ordonnée et on cherche l\'abscisse : on cherche des antécédents.'),
     choix(r'$f$ est la fonction définie par $f(x)=x^3-2x$. Pour savoir si le point $A(1\,;3)$ est'
           r' au-dessus ou en dessous de $\mathcal{C}_f$, que fait-on ?',
           r'On calcule $f(1)$ : si $3>f(1)$, $A$ est au-dessus de la courbe ; si $3<f(1)$, il'
           r' est en dessous.',
           [r'On calcule $f(1)$ : si $f(1)>3$, $A$ est au-dessus de la courbe.',
            r'On calcule $f(3)$ et on le compare à $1$.',
            r'On compare $1$ et $3$.'],
           [r'Le point de la courbe d\'abscisse $1$ est $(1\,;f(1))$ ; $A$ a la même abscisse.'
            r' On compare les **ordonnées** : $3$ et $f(1)$.'],
           'Compare $A$ au point de la courbe qui a la même abscisse.')],
    specs_choix(0, 'f(2) comparé à 4', ['f(4) comparé à 2', 'f(x) = 2', '4 = 2 × 2'])
    + specs_choix(1, 'f(−3)', ['f(x) = −3', 'f(3)', 'f(x) = 0'])
    + specs_choix(2, 'f(x) = 5', ['f(5)', 'f(x) = 0', 'f(5) et f(−5)'])
    + specs_choix(3, 'comparer 3 à f(1)', ['sens inversé', 'f(3) comparé à 1', '1 et 3']),
    'Selon ce qu\'on connaît d\'un point : appartenance, ordonnée, abscisses, au-dessus ou en'
    ' dessous', delay=45))


# =============================================================================================
# F. Équations et inéquations · Cours
# =============================================================================================

# F9 — carte, 2-336
VERSO_F9 = [
    r'$f(x)=k$ : les solutions sont les **abscisses** des points de $\mathcal{C}_f$ d\'ordonnée'
    r' $k$ (sur la droite d\'équation $y=k$).',
    r'$f(x)<k$ : les abscisses des points de $\mathcal{C}_f$ situés **au-dessous** de la droite'
    r' $y=k$ ($f(x)\leqslant k$ : au-dessous ou sur).',
    r'$f(x)=g(x)$ : les abscisses des points d\'**intersection** de $\mathcal{C}_f$ et'
    r' $\mathcal{C}_g$. $f(x)<g(x)$ : les abscisses des points où $\mathcal{C}_f$ est'
    r' **au-dessous** de $\mathcal{C}_g$.',
    'Une lecture graphique donne en général des **valeurs approchées**.']
ajouter('F9-cours-carte-resoudre-graphiquement', modele(
    'Cours : résoudre graphiquement une équation ou une inéquation', N_EQ, '2-336', 1,
    [carte_v(r'Comment résout-on graphiquement $f(x)=k$ et $f(x)<k$ ?', VERSO_F9,
             'Les solutions sont des valeurs de $x$ : sur quel axe se lisent-elles ?'),
     carte_v(r'Comment résout-on graphiquement $f(x)=g(x)$ et $f(x)<g(x)$ ?', VERSO_F9,
             'Deux courbes : où sont-elles égales, où l\'une est-elle sous l\'autre ?')],
    [], 'Carte de cours : f(x) = k, f(x) < k, f(x) = g(x), f(x) < g(x) lus sur les courbes',
    cours=True, carte=True))

# F10 — vrai ou faux, 2-453
H_F10 = 'Les solutions d\'une équation ou d\'une inéquation en $x$ sont des valeurs de $x$.'
ajouter('F10-cours-vrai-faux-lecture-graphique', modele(
    'Cours : vrai ou faux sur la résolution graphique', N_EQ, '2-453', 1,
    [vrai_faux(r'Les solutions de l\'équation $f(x)=3$ se lisent sur l\'axe des ordonnées.', False,
               [r' : ce sont des valeurs de $x$, les **abscisses** des points de la courbe'
                r' d\'ordonnée $3$ ; elles se lisent sur l\'axe des abscisses.'], H_F10),
     vrai_faux(r'Les solutions de $f(x)<g(x)$ sont les abscisses des points où $\mathcal{C}_f$ est'
               r' au-dessous de $\mathcal{C}_g$.', True,
               [r' : $f(x)<g(x)$ veut dire que le point de $\mathcal{C}_f$ d\'abscisse $x$ est'
                r' plus bas que celui de $\mathcal{C}_g$.'], H_F10),
     vrai_faux(r'Pour l\'inéquation $f(x)\leqslant k$, les abscisses des points où $\mathcal{C}_f$'
               r' coupe la droite $y=k$ sont des solutions.', True,
               [r' : en ces points $f(x)=k$, et l\'inégalité large $\leqslant$ accepte'
                r' l\'égalité ; les bornes sont comprises.'],
               'Que vaut $f(x)$ en un point de la droite $y=k$ ?'),
     vrai_faux('Une solution lue sur un graphique est toujours une valeur exacte.', False,
               [' : une lecture graphique dépend de la précision du dessin ; elle donne en général'
                ' une valeur **approchée**.'], 'Le dessin est-il parfaitement précis ?')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : solutions lues en abscisse, f(x) < g(x) sous la courbe de g, bornes d\'une'
    ' inégalité large, valeurs approchées', cours=True, delay=30))


# =============================================================================================
# G. Équations et inéquations · Méthodes
# =============================================================================================

# G11 — graphique, algébrique ou outil numérique, 2-336
ajouter('G11-methode-graphique-algebrique-numerique', modele(
    'Méthode : résoudre graphiquement, par le calcul ou avec un outil numérique ?', N_EQ, '2-336',
    1,
    [choix(r'On connaît seulement la courbe d\'une fonction $f$, pas sa formule. Pour résoudre'
           r' $f(x)=2$, quelle méthode choisir ?',
           'La méthode graphique : on lit les abscisses des points de la courbe d\'ordonnée $2$.',
           ['La méthode algébrique : on isole $x$.',
            'Un outil numérique : un tableau de valeurs du tableur.',
            'Aucune : sans formule, on ne peut pas résoudre.'],
           ['Sans formule, on ne peut ni calculer ni remplir un tableau de valeurs : il reste la'
            ' courbe, qui donne des valeurs approchées.'],
           'Avec quoi le tableur calculerait-il ? Que reste-t-il ?'),
     choix(r'$f$ est la fonction définie par $f(x)=3x-5$. On veut la valeur exacte de la solution'
           r' de $f(x)=7$. Quelle méthode choisir ?',
           'La méthode algébrique : on résout $3x-5=7$ en isolant $x$.',
           ['La méthode graphique : on trace la droite et on lit la solution.',
            'Un outil numérique : un tableau de valeurs du tableur.',
            'On essaie des valeurs de $x$ jusqu\'à tomber sur $7$.'],
           ['$3x-5=7$ est une équation du premier degré : le calcul donne la valeur **exacte**.'
            ' La lecture graphique et le tableau ne donnent en général qu\'une valeur approchée.'],
           'On veut une valeur exacte, et on sait résoudre ce type d\'équation.'),
     choix(r'On veut une valeur approchée à $0{,}01$ près de la solution de $x^3+x=5$, une équation'
           r' qu\'on ne sait pas résoudre par le calcul. Quelle méthode choisir ?',
           'Un outil numérique : un tableau de valeurs du tableur ou de la calculatrice, avec un pas'
           ' de plus en plus petit.',
           ['La méthode algébrique : on isole $x$.',
            'La lecture d\'une courbe tracée à la main, au centième près.',
            'On calcule l\'image de $5$.'],
           ['On ne sait pas isoler $x$ ; un dessin ne donne pas le centième. Un tableau de valeurs'
            ' de plus en plus fin encadre la solution aussi précisément qu\'on veut.'],
           'Quelle méthode donne une précision de $0{,}01$ sans savoir résoudre l\'équation ?')],
    specs_choix(0, 'graphique', ['algébrique', 'tableur sans formule', 'impossible'])
    + specs_choix(1, 'algébrique', ['graphique', 'tableur', 'essais'])
    + specs_choix(2, 'outil numérique', ['algébrique', 'dessin au centième', 'image de 5']),
    'Choisir la méthode : graphique (courbe seule), algébrique (valeur exacte), outil numérique'
    ' (valeur approchée précise)', delay=45))

# G12 — quelle partie lire, 2-453
ajouter('G12-methode-lire-une-inequation', modele(
    'Méthode : quelle partie du graphique lire pour une inéquation ?', N_EQ, '2-453', 1,
    [choix(r'Pour résoudre graphiquement l\'inéquation $f(x)<g(x)$, que lit-on ?',
           r'Les abscisses des points de $\mathcal{C}_f$ situés au-dessous de $\mathcal{C}_g$.',
           [r'Les abscisses des points de $\mathcal{C}_g$ situés au-dessous de $\mathcal{C}_f$.',
            r'Les ordonnées des points de $\mathcal{C}_f$ situés au-dessous de $\mathcal{C}_g$.',
            r'Les abscisses des points d\'intersection de $\mathcal{C}_f$ et $\mathcal{C}_g$'
            r' seulement.'],
           [r'$f(x)<g(x)$ : pour une même abscisse $x$, le point de $\mathcal{C}_f$ est plus bas'
            r' que celui de $\mathcal{C}_g$. Les solutions sont des valeurs de $x$, des'
            r' **abscisses**.'],
           'Quelle courbe doit être en dessous ? Et sur quel axe lit-on des $x$ ?'),
     choix(r'Pour résoudre graphiquement l\'inéquation $f(x)\geqslant2$, que lit-on ?',
           r'Les abscisses des points de $\mathcal{C}_f$ situés sur ou au-dessus de la droite'
           r' d\'équation $y=2$.',
           [r'Les abscisses des points de $\mathcal{C}_f$ situés au-dessous de la droite'
            r' d\'équation $y=2$.',
            r'Les ordonnées supérieures à $2$, sur l\'axe des ordonnées.',
            r'Les abscisses des points de $\mathcal{C}_f$ situés à droite de la droite'
            r' d\'équation $x=2$.'],
           [r'$f(x)\geqslant2$ : le point de la courbe d\'abscisse $x$ a une ordonnée au moins'
            r' égale à $2$, donc il est sur ou au-dessus de la droite $y=2$.'],
           'Où sont les points de la courbe dont l\'ordonnée dépasse $2$ ?'),
     choix(r'Pour l\'inéquation **stricte** $f(x)>g(x)$, les abscisses des points d\'intersection'
           r' de $\mathcal{C}_f$ et $\mathcal{C}_g$ sont-elles des solutions ?',
           r'Non : en ces points $f(x)=g(x)$, donc $f(x)>g(x)$ est fausse.',
           ['Oui, toujours.',
            'Oui, quand elles sont positives.',
            'Seulement la plus petite des deux.'],
           [r'En un point d\'intersection, $f(x)=g(x)$ : l\'inégalité stricte n\'y est pas'
            r' vérifiée, les bornes sont **exclues**. Avec $\geqslant$, elles seraient comprises.'],
           'Que vaut $f(x)-g(x)$ en un point d\'intersection ?')],
    specs_choix(0, 'C_f sous C_g', ['C_g sous C_f', 'ordonnées', 'intersections seulement'])
    + specs_choix(1, 'sur ou au-dessus de y = 2', ['au-dessous', 'ordonnées', 'droite x = 2'])
    + specs_choix(2, 'non, bornes exclues', ['toujours', 'si positives', 'la plus petite']),
    'f(x) < g(x) et f(x) ⩾ k sur un graphique : quelle partie lire, bornes d\'une inégalité stricte',
    delay=45))


# =============================================================================================
# H. Équations et inéquations · Applications : outil numérique
# =============================================================================================

def racine(h, a, b):
    """Racine de h sur [a ; b] par dichotomie (h change de signe)."""
    for _ in range(80):
        c = (a + b) / 2
        if (h(a) < 0) == (h(c) < 0):
            a = c
        else:
            b = c
    return (a + b) / 2


# Trois familles ; cinq tirages chacune (m = 0..4)
FAMILLES = [
    dict(  # x² et x + c
        f=lambda x, c: x * x, g=lambda x, c: x + c, nf=2, ng=1, cs=[1, 3, 4, 5, 7],
        fx=r'f(x)=x^2', gx=lambda c: r'g(x)=x+' + str(c), dom=r'[0\,;+\infty[',
        bas=0, haut=10, avant='<', arrondi=False),
    dict(  # c/x et x
        f=lambda x, c: c / x, g=lambda x, c: x, nf=2, ng=1, cs=[2, 3, 5, 6, 7],
        fx=None, gx=lambda c: r'g(x)=x', dom=r']0\,;+\infty[', bas=0.01, haut=10, avant='>',
        arrondi=True),
    dict(  # x³ et c − x
        f=lambda x, c: x ** 3, g=lambda x, c: c - x, nf=3, ng=1, cs=[3, 4, 5, 7, 9],
        fx=r'f(x)=x^3', gx=lambda c: r'g(x)=' + str(c) + '-x', dom=r'\mathbb{R}', bas=0,
        haut=10, avant='<', arrondi=False),
]


def tableau(fam):
    """Pour chaque c : α, borne basse au dixième, six lignes (x, f(x), g(x))."""
    out = []
    for c in fam['cs']:
        h = lambda x: fam['f'](x, c) - fam['g'](x, c)
        al = racine(h, fam['bas'], fam['haut'])
        lo = math.floor(al * 10) / 10
        assert abs(al * 10 - round(al * 10)) > 1e-6, (c, al)
        xs = [round(lo + k / 10 - 0.2, 1) for k in range(6)]
        lignes = [(x, fam['f'](x, c), fam['g'](x, c)) for x in xs]
        out.append(dict(c=c, al=al, lo=round(lo, 1), hi=round(lo + 0.1, 1), lignes=lignes))
    return out


def enonce_tableau(fam, rows):
    """Tableau vertical : chaque cellule est une chaîne sur m."""
    t = '| $x$ | $f(x)$ | $g(x)$ |\n|---|---|---|\n'
    for k in range(6):
        cx = chaine([fr(num(r['lignes'][k][0], 1)) for r in rows])
        cf = chaine([fr(num(r['lignes'][k][1], fam['nf'])) for r in rows])
        cg = chaine([fr(num(r['lignes'][k][2], fam['ng'])) for r in rows])
        t += f'| ${cx}$ | ${cf}$ | ${cg}$ |\n'
    return t


def definitions(fam, rows):
    c = chaine([r['c'] for r in rows])
    if fam['fx'] is None:
        fx = r'f(x)=\dfrac{ ' + c + ' }{x}'
    else:
        fx = fam['fx']
    gx = fam['gx']('{{C}}').replace('{{C}}', c)
    return f'${fx}$ et ${gx}$'


TABLES = [tableau(f) for f in FAMILLES]

M_ORD = ('C\'est une valeur de f(x), pas de x : la solution se lit dans la colonne des x.')
M_PREC = 'L\'encadrement demandé est à 0,1 près : les deux bornes sont deux valeurs du tableau qui se suivent.'


def var_h13(i):
    fam, rows = FAMILLES[i], TABLES[i]
    lo = chaine([num(r['lo'], 1) for r in rows])
    hi = chaine([num(r['hi'], 1) for r in rows])
    lo_fr = chaine([fr(num(r['lo'], 1)) for r in rows])
    hi_fr = chaine([fr(num(r['hi'], 1)) for r in rows])
    fval = chaine([num(r['lignes'][2][1], fam['nf']) for r in rows])
    arr = ' (valeurs arrondies au centième)' if fam['arrondi'] else ''
    return variation(
        f'On considère les fonctions {definitions(fam, rows)}, définies sur ${fam["dom"]}$.'
        ' L\'équation $f(x)=g(x)$ y a une seule solution, notée $\\alpha$.\n\nUn tableur donne'
        f' ce tableau de valeurs{arr} :\n\n' + enonce_tableau(fam, rows)
        + '\nEncadre $\\alpha$ à $0{,}1$ près.\n\n$$?<\\alpha<?$$',
        [case(lo, [erreur(fval, M_ORD, 'Valeur de f(x)')]), case(hi)],
        ['On cherche où $f(x)-g(x)$ **change de signe** : entre deux lignes, $f(x)$ passe'
         ' d\'un côté à l\'autre de $g(x)$.',
         f'C\'est entre $x={lo_fr}$ et $x={hi_fr}$ : $\\textcolor{{{P}}}{{ {lo_fr}<\\alpha<{hi_fr} }}$.'],
        'Compare $f(x)$ et $g(x)$ ligne par ligne : entre quelles lignes l\'ordre change-t-il ?',
        [var('m', '0..4')])


SPECS_H13 = []
for i in range(3):
    r0, r3 = TABLES[i][0], TABLES[i][3]
    SPECS_H13 += [
        spec(f'v{i} : c = {r0["c"]}', i, [num(r0['lo'], 1), num(r0['hi'], 1)], 'correct', {'m': 0}),
        spec(f'v{i} : c = {r3["c"]}, virgule', i, [num(r3['lo'], 1).replace('.', ','),
                                                    num(r3['hi'], 1).replace('.', ',')],
             'correct', {'m': 3}),
        spec('Erreur : valeur de f(x)', i, [num(r0['lignes'][2][1], FAMILLES[i]['nf']),
                                            num(r0['hi'], 1)], 'incorrect', {'m': 0}, M_ORD),
        spec('Erreur : encadrement décalé', i, [num(r0['hi'], 1), num(r0['hi'] + 0.1, 1)],
             'incorrect', {'m': 0}),
    ]

ajouter('H13-encadrer-une-solution-avec-un-tableur', modele(
    'Encadrer la solution de f(x) = g(x) avec un tableau de valeurs', N_EQ, '2-452', 2,
    [var_h13(0), var_h13(1), var_h13(2)], SPECS_H13,
    'Tableau de valeurs du tableur (pas 0,1) : encadrer à 0,1 près la solution de f(x) = g(x),'
    ' par le changement de signe de f(x) − g(x)', shared=DEC, delay=90))


def var_h14(i):
    fam, rows = FAMILLES[i], TABLES[i]
    lo_fr = chaine([fr(num(r['lo'], 1)) for r in rows])
    hi_fr = chaine([fr(num(r['hi'], 1)) for r in rows])
    x0 = chaine([fr(num(r['lignes'][0][0], 1)) for r in rows])
    x5 = chaine([fr(num(r['lignes'][5][0], 1)) for r in rows])
    arr = ' (valeurs arrondies au centième)' if fam['arrondi'] else ''
    gauche = f'$\\left[{x0}\\,;\\alpha\\right[$'
    droite = f'$\\left]\\alpha\\,;{x5}\\right]$'
    # s = 0 : f(x) < g(x) ; s = 1 : f(x) > g(x). « avant » = signe de f − g à gauche de α.
    gauche_si = '0' if fam['avant'] == '<' else '1'
    bonne = '{{if:s==' + gauche_si + '|' + gauche + '|' + droite + '}}'
    autre = '{{if:s==' + gauche_si + '|' + droite + '|' + gauche + '}}'
    return choix(
        f'On considère les fonctions {definitions(fam, rows)}, définies sur ${fam["dom"]}$. On'
        ' note $\\alpha$ la solution de $f(x)=g(x)$.\n\nUn tableur donne ce tableau de valeurs'
        f'{arr} :\n\n' + enonce_tableau(fam, rows)
        + f'\nSur $\\left[{x0}\\,;{x5}\\right]$, quel est l\'ensemble des solutions de'
        ' l\'inéquation $f(x){{if:s==0|<|>}}g(x)$ ?',
        bonne,
        [autre, f'$\\left]{lo_fr}\\,;{hi_fr}\\right[$', f'$\\left[{x0}\\,;{x5}\\right]$'],
        ['Dans le tableau, on regarde de quel côté de $\\alpha$ on a $f(x){{if:s==0|<|>}}g(x)$ :'
         f' $\\alpha$ est entre ${lo_fr}$ et ${hi_fr}$, là où l\'ordre de $f(x)$ et $g(x)$ change.',
         'L\'inégalité est stricte : $\\alpha$, où $f(x)=g(x)$, est exclu.'],
        'Compare $f(x)$ et $g(x)$ sur les premières lignes, puis sur les dernières.',
        [var('m', '0..4'), var('s', '0..1')])


SPECS_H14 = []
for i in range(3):
    for s in (0, 1):
        SPECS_H14 += specs_choix(i, f's = {s} : bon côté de α', ['autre côté', 'encadrement',
                                                                'tout l\'intervalle'],
                                 {'m': 0, 's': s})

ajouter('H14-inequation-avec-un-tableur', modele(
    'Résoudre f(x) < g(x) avec un tableau de valeurs', N_EQ, '2-454', 2,
    [var_h14(0), var_h14(1), var_h14(2)], SPECS_H14,
    'Tableau de valeurs du tableur : ensemble approché des solutions de f(x) < g(x) ou f(x) > g(x),'
    ' de part et d\'autre de la solution α de f(x) = g(x)', delay=90))


# =============================================================================================
# I. Modéliser par une fonction · Problèmes
# =============================================================================================

M_DEUX = ('C\'est la deuxième fois : la grandeur atteint cette valeur une première fois plus'
          ' tôt.')
M_INSTANT = 'C\'est un instant, pas une durée : la durée est l\'écart entre deux instants.'
M_AUTRE = ('C\'est la durée pendant laquelle la grandeur est en dessous de la valeur, pas'
           ' au-dessus.')


def courbe(xs, ys, grille, axes, fonction, dom, desc):
    return ('```courbe\nx: ' + xs + '\ny: ' + ys + '\ngrille: ' + grille + '\naxes: ' + axes
            + '\nf(x) = ' + fonction + ' sur ' + dom + '   bleu\ntaille: grande\ndescription: '
            + desc + '\n```')


# I15 — grandeur en fonction du temps
H_T = [(4, 8), (2, 12), (8, 12), (6, 8)]          # bassin : (t0, k)
ht = lambda t: t * (10 - t) / 2
N_T = [(4, 4), (2, 10), (6, 10)]                   # bactéries
nt = lambda t: 0.5 * t * t + 2
M_T = [(2, 2), (4, 8), (0, 8)]                     # glace
mt = lambda t: (6 - t) ** 2 / 2

# Instants : bassin t1 < t2 avec h = k ; bactéries t avec N = k ; glace t avec M = k
B_T1 = {8: 2, 12: 4}
B_T2 = {8: 8, 12: 6}
BA_T = {4: 2, 10: 4}
G_T = {2: 4, 8: 2}

ajouter('I15-probleme-grandeur-en-fonction-du-temps', modele(
    'Problème : une grandeur qui dépend du temps, lue sur sa courbe', N_GEN, '2-495', 2,
    [variation(
        'On remplit un bassin, puis on le vide. La courbe ci-dessous donne la hauteur d\'eau $h(t)$,'
        ' en cm, $t$ heures après le début du remplissage.\n\n'
        + courbe('-1 ; 11', '-1 ; 14', '1 ; 1', 'x = Temps (h) ; y = Hauteur (cm)', 'x*(10-x)/2',
                 '[0 ; 10]', 'Courbe en cloche : la hauteur part de 0, monte jusqu\'à 12,5 cm à'
                 ' t = 5 h, puis redescend à 0 à t = 10 h.')
        + '\n\n1. Quelle est la hauteur d\'eau au bout de $' + chaine([a for a, _ in H_T])
        + '$ heures ?\n\n$h(' + chaine([a for a, _ in H_T]) + ')=?$ cm\n\n2. À quel instant la'
        ' hauteur atteint-elle $' + chaine([k for _, k in H_T]) + '$ cm pour la première fois ?'
        '\n\n$t=?$ h\n\n3. Pendant combien de temps la hauteur est-elle supérieure ou égale à $'
        + chaine([k for _, k in H_T]) + '$ cm ?\n\n$?$ h',
        [case(chaine([num(ht(a)) for a, _ in H_T])),
         case(chaine([B_T1[k] for _, k in H_T]),
              [erreur(chaine([B_T2[k] for _, k in H_T]), M_DEUX, 'Deuxième instant')]),
         case(chaine([B_T2[k] - B_T1[k] for _, k in H_T]),
              [erreur(chaine([B_T2[k] for _, k in H_T]), M_INSTANT, 'Un instant')])],
        ['On part de $t=' + chaine([a for a, _ in H_T]) + '$ sur l\'axe du temps et on lit'
         ' l\'ordonnée du point de la courbe : $h=\\textcolor{' + P + '}{'
         + chaine([fr(num(ht(a))) for a, _ in H_T]) + '}$ cm.',
         'La droite $y=' + chaine([k for _, k in H_T]) + '$ coupe la courbe en $t='
         + chaine([B_T1[k] for _, k in H_T]) + '$ et $t=' + chaine([B_T2[k] for _, k in H_T])
         + '$ : la première fois, c\'est à $t=\\textcolor{' + P + '}{'
         + chaine([B_T1[k] for _, k in H_T]) + '}$ h.',
         'La courbe est sur ou au-dessus de cette droite entre ces deux instants : $'
         + chaine([B_T2[k] for _, k in H_T]) + '-' + chaine([B_T1[k] for _, k in H_T])
         + '=\\textcolor{' + P + '}{' + chaine([B_T2[k] - B_T1[k] for _, k in H_T]) + '}$ h.'],
        'Le temps est en abscisse, la hauteur en ordonnée. Pour la question 3, trace la droite'
        ' horizontale de la hauteur donnée.', [var('m', '0..3')]),
     variation(
        'Dans un laboratoire, on observe une population de bactéries. La courbe ci-dessous donne'
        ' le nombre $N(t)$ de bactéries, en milliers, $t$ heures après le début de'
        ' l\'observation, qui dure $6$ heures.\n\n'
        + courbe('-1 ; 7', '-1 ; 21', '1 ; 2', 'x = Temps (h) ; y = Bactéries (milliers)',
                 '0.5*x^2+2', '[0 ; 6]', 'Courbe croissante : 2 milliers à t = 0, 4 à t = 2,'
                 ' 10 à t = 4, 20 à t = 6.')
        + '\n\n1. Combien y a-t-il de bactéries, en milliers, au bout de $'
        + chaine([a for a, _ in N_T]) + '$ heures ?\n\n$N(' + chaine([a for a, _ in N_T])
        + ')=?$\n\n2. À quel instant la population atteint-elle $' + chaine([k for _, k in N_T])
        + '$ milliers ?\n\n$t=?$ h\n\n3. Pendant combien de temps, jusqu\'à la fin de'
        ' l\'observation, la population est-elle supérieure ou égale à $'
        + chaine([k for _, k in N_T]) + '$ milliers ?\n\n$?$ h',
        [case(chaine([num(nt(a)) for a, _ in N_T])),
         case(chaine([BA_T[k] for _, k in N_T])),
         case(chaine([6 - BA_T[k] for _, k in N_T]),
              [erreur(chaine([BA_T[k] for _, k in N_T]), M_INSTANT, 'Un instant')])],
        ['Le point de la courbe d\'abscisse $' + chaine([a for a, _ in N_T]) + '$ a pour'
         ' ordonnée $\\textcolor{' + P + '}{' + chaine([num(nt(a)) for a, _ in N_T]) + '}$.',
         'La droite $y=' + chaine([k for _, k in N_T]) + '$ coupe la courbe en $t=\\textcolor{'
         + P + '}{' + chaine([BA_T[k] for _, k in N_T]) + '}$ h.',
         'La population est au moins de ' + chaine([k for _, k in N_T]) + ' milliers de $t='
         + chaine([BA_T[k] for _, k in N_T]) + '$ à $t=6$ : $6-' + chaine([BA_T[k] for _, k in N_T])
         + '=\\textcolor{' + P + '}{' + chaine([6 - BA_T[k] for _, k in N_T]) + '}$ h.'],
        'Le temps est en abscisse. La population ne fait qu\'augmenter : une fois la valeur'
        ' atteinte, elle reste au-dessus.', [var('m', '0..2')]),
     variation(
        'Un bloc de glace fond. La courbe ci-dessous donne sa masse $M(t)$, en kg, $t$ heures après'
        ' sa sortie du congélateur.\n\n'
        + courbe('-1 ; 7', '-1 ; 19', '1 ; 2', 'x = Temps (h) ; y = Masse (kg)', '(6-x)^2/2',
                 '[0 ; 6]', 'Courbe décroissante : 18 kg à t = 0, 8 kg à t = 2, 2 kg à t = 4,'
                 ' 0 kg à t = 6.')
        + '\n\n1. Quelle est la masse du bloc au bout de $' + chaine([a for a, _ in M_T])
        + '$ heures ?\n\n$M(' + chaine([a for a, _ in M_T]) + ')=?$ kg\n\n2. À quel instant la'
        ' masse vaut-elle $' + chaine([k for _, k in M_T]) + '$ kg ?\n\n$t=?$ h\n\n3. Pendant'
        ' combien de temps la masse est-elle supérieure ou égale à $' + chaine([k for _, k in M_T])
        + '$ kg ?\n\n$?$ h',
        [case(chaine([num(mt(a)) for a, _ in M_T])),
         case(chaine([G_T[k] for _, k in M_T])),
         case(chaine([G_T[k] for _, k in M_T]),
              [erreur(chaine([6 - G_T[k] for _, k in M_T]), M_AUTRE, 'Au-dessous')])],
        ['Le point de la courbe d\'abscisse $' + chaine([a for a, _ in M_T]) + '$ a pour'
         ' ordonnée $\\textcolor{' + P + '}{' + chaine([num(mt(a)) for a, _ in M_T]) + '}$ kg.',
         'La droite $y=' + chaine([k for _, k in M_T]) + '$ coupe la courbe en $t=\\textcolor{'
         + P + '}{' + chaine([G_T[k] for _, k in M_T]) + '}$ h.',
         'La masse ne fait que diminuer : elle est au moins de ' + chaine([k for _, k in M_T])
         + ' kg de $t=0$ à $t=' + chaine([G_T[k] for _, k in M_T]) + '$, pendant $\\textcolor{'
         + P + '}{' + chaine([G_T[k] for _, k in M_T]) + '}$ h.'],
        'La masse ne fait que diminuer : jusqu\'à quand reste-t-elle au-dessus de la valeur'
        ' donnée ?', [var('m', '0..2')])],
    [spec('Bassin : t0 = 4, k = 8', 0, ['12', '2', '6'], 'correct', {'m': 0}),
     spec('Erreur : deuxième instant', 0, ['12', '8', '6'], 'incorrect', {'m': 0}, M_DEUX),
     spec('Erreur : un instant au lieu d\'une durée', 0, ['12', '2', '8'], 'incorrect', {'m': 0},
          M_INSTANT),
     spec('Bassin : t0 = 2, k = 12', 0, ['8', '4', '2'], 'correct', {'m': 1}),
     spec('Bactéries : t0 = 4, k = 4', 1, ['10', '2', '4'], 'correct', {'m': 0}),
     spec('Erreur : un instant au lieu d\'une durée', 1, ['10', '2', '2'], 'incorrect', {'m': 0},
          M_INSTANT),
     spec('Bactéries : t0 = 6, k = 10', 1, ['20', '4', '2'], 'correct', {'m': 2}),
     spec('Glace : t0 = 2, k = 2', 2, ['8', '4', '4'], 'correct', {'m': 0}),
     spec('Erreur : durée au-dessous', 2, ['8', '4', '2'], 'incorrect', {'m': 0}, M_AUTRE),
     spec('Glace : t0 = 0, k = 8', 2, ['18', '2', '2'], 'correct', {'m': 2})],
    'Hauteur d\'eau, population de bactéries, masse de glace en fonction du temps : lire une'
    ' image, un instant, une durée sur la courbe', shared=DEC, delay=120))


# I16 — une aire en fonction d'une longueur
M_PERI = ('La longueur et la largeur ensemble font la moitié du périmètre, pas le périmètre'
          ' entier.')
M_BORNES = 'Aux bornes, la figure disparaît : elles sont exclues.'
M_UNE = 'Il y a deux valeurs de x qui conviennent : relis la courbe des deux côtés.'
M_QUATRE = 'On découpe un carré à chacun des quatre coins.'
M_COINS = 'On découpe un carré à chaque bout d\'un côté : il faut 2x plus petit que 6.'
M_DEMI = 'L\'aire d\'un triangle rectangle est la moitié du produit des côtés de l\'angle droit.'

R_K = [(16, 2, 8), (24, 4, 6)]
C_K = [(32, 1), (20, 2)]
T_K = [(20, 3), (12, 5), (24, 2)]

ajouter('I16-probleme-aire-en-fonction-d-une-longueur', modele(
    'Problème : une aire en fonction d\'une longueur', N_GEN, '2-495', 2,
    [variation(
        'Un rectangle a un périmètre de $20$ cm. On note $x$ sa largeur, en cm, et $A(x)$ son aire,'
        ' en cm².\n\n1. Exprime $A(x)$ en fonction de $x$.\n\n$A(x)=?$\n\n2. Quelles valeurs $x$'
        ' peut-il prendre ? Donne un intervalle.\n\n$x\\in ?$\n\n3. Voici la courbe de la fonction'
        ' $A$.\n\n'
        + courbe('-1 ; 11', '-1 ; 28', '1 ; 4', 'x = Largeur (cm) ; y = Aire (cm²)', 'x*(10-x)',
                 ']0 ; 10[', 'Courbe en cloche : aire nulle en 0 et en 10, maximale (25 cm²)'
                 ' pour x = 5.')
        + '\n\nPour quelles valeurs de $x$ l\'aire vaut-elle $' + chaine([k for k, _, _ in R_K])
        + '$ cm² ?\n\n$S=?$',
        [case('x(10-x)', [erreur('x(20-x)', M_PERI, 'Périmètre entier')]),
         case(']0;10[', [erreur('[0;10]', M_BORNES, 'Bornes comprises')], kind='intervalles'),
         case('\\{ ' + chaine([a for _, a, _ in R_K]) + ' ; ' + chaine([b for _, _, b in R_K])
              + ' \\}', [erreur('\\{ ' + chaine([a for _, a, _ in R_K]) + ' \\}', M_UNE,
                                'Une seule valeur')], kind='intervalles')],
        ['La largeur et la longueur font ensemble la moitié du périmètre, $10$ cm : la longueur'
         ' vaut $10-x$ et $A(x)=\\textcolor{' + P + '}{x(10-x)}$.',
         'La largeur est positive et plus petite que $10$ (sinon la longueur serait nulle ou'
         ' négative) : $x\\in\\textcolor{' + P + '}{\\left]0\\,;10\\right[}$.',
         'La droite $y=' + chaine([k for k, _, _ in R_K]) + '$ coupe la courbe en deux points :'
         ' $S=\\textcolor{' + P + '}{\\left\\{' + chaine([a for _, a, _ in R_K]) + '\\,;'
         + chaine([b for _, _, b in R_K]) + '\\right\\}}$.'],
        'Si la largeur vaut $x$, que vaut la longueur ? Pense à la moitié du périmètre.',
        [var('m', '0..1')]),
     variation(
        'Dans une plaque carrée de $6$ cm de côté, on découpe un carré de côté $x$ cm à chacun des'
        ' quatre coins. On note $A(x)$ l\'aire de la plaque restante, en cm².\n\n1. Exprime $A(x)$'
        ' en fonction de $x$.\n\n$A(x)=?$\n\n2. Quelles valeurs $x$ peut-il prendre ? Donne un'
        ' intervalle.\n\n$x\\in ?$\n\n3. Voici la courbe de la fonction $A$.\n\n'
        + courbe('-1 ; 4', '-1 ; 38', '1 ; 4', 'x = Côté découpé (cm) ; y = Aire (cm²)',
                 '36-4*x^2', ']0 ; 3[', 'Courbe décroissante : 36 cm² pour x = 0, 32 pour x = 1,'
                 ' 20 pour x = 2, 0 pour x = 3.')
        + '\n\nPour quelles valeurs de $x$ l\'aire restante vaut-elle $'
        + chaine([k for k, _ in C_K]) + '$ cm² ?\n\n$S=?$',
        [case('36-4x^2', [erreur('36-x^2', M_QUATRE, 'Un seul carré')]),
         case(']0;3[', [erreur(']0;6[', M_COINS, 'Jusqu\'à 6')], kind='intervalles'),
         case('\\{ ' + chaine([a for _, a in C_K]) + ' \\}', kind='intervalles')],
        ['La plaque a pour aire $36$ cm² ; on retire quatre carrés d\'aire $x^2$ :'
         ' $A(x)=\\textcolor{' + P + '}{36-4x^2}$.',
         'Sur un côté, on découpe deux carrés : $2x<6$, donc $x\\in\\textcolor{' + P
         + '}{\\left]0\\,;3\\right[}$.',
         'La droite $y=' + chaine([k for k, _ in C_K]) + '$ coupe la courbe en un seul point :'
         ' $S=\\textcolor{' + P + '}{\\left\\{' + chaine([a for _, a in C_K]) + '\\right\\}}$.'],
        'Aire de la plaque, moins l\'aire des morceaux découpés : combien y en a-t-il ?',
        [var('m', '0..1')]),
     variation(
        '$ABCD$ est un carré de côté $8$ cm. $M$ est un point du segment $[AB]$, distinct de $A$ et'
        ' de $B$, et on note $x=AM$, en cm. On note $A(x)$ l\'aire du triangle $MBC$, en cm².'
        '\n\n1. Exprime $A(x)$ en fonction de $x$.\n\n$A(x)=?$\n\n2. Quelles valeurs $x$ peut-il'
        ' prendre ? Donne un intervalle.\n\n$x\\in ?$\n\n3. Voici la courbe de la fonction $A$.'
        '\n\n'
        + courbe('-1 ; 9', '-1 ; 34', '1 ; 4', 'x = AM (cm) ; y = Aire (cm²)', '4*(8-x)',
                 ']0 ; 8[', 'Segment de droite décroissant : 32 cm² pour x = 0, 0 pour x = 8.')
        + '\n\nPour quelles valeurs de $x$ l\'aire du triangle vaut-elle $'
        + chaine([k for k, _ in T_K]) + '$ cm² ?\n\n$S=?$',
        [case('4(8-x)', [erreur('8(8-x)', M_DEMI, 'Moitié oubliée')]),
         case(']0;8[', [erreur('[0;8]', M_BORNES, 'Bornes comprises')], kind='intervalles'),
         case('\\{ ' + chaine([a for _, a in T_K]) + ' \\}', kind='intervalles')],
        ['Le triangle $MBC$ est rectangle en $B$, avec $MB=8-x$ et $BC=8$ :'
         ' $A(x)=\\dfrac{(8-x)\\times8}{2}=\\textcolor{' + P + '}{4(8-x)}$.',
         '$M$ est entre $A$ et $B$, sans être en $A$ ni en $B$ : $x\\in\\textcolor{' + P
         + '}{\\left]0\\,;8\\right[}$.',
         'La droite $y=' + chaine([k for k, _ in T_K]) + '$ coupe la courbe en un seul point :'
         ' $S=\\textcolor{' + P + '}{\\left\\{' + chaine([a for _, a in T_K]) + '\\right\\}}$.'],
        'Le triangle $MBC$ est rectangle en $B$ : quelles sont les longueurs de ses côtés de'
        ' l\'angle droit ?', [var('m', '0..2')])],
    [spec('Rectangle : k = 16', 0, ['x(10-x)', ']0;10[', '\\{2;8\\}'], 'correct', {'m': 0}),
     spec('Rectangle : forme développée', 0, ['10x-x^2', ']0;10[', '\\{2;8\\}'], 'correct',
          {'m': 0}),
     spec('Erreur : périmètre entier', 0, ['x(20-x)', ']0;10[', '\\{2;8\\}'], 'incorrect',
          {'m': 0}, M_PERI),
     spec('Erreur : bornes comprises', 0, ['x(10-x)', '[0;10]', '\\{2;8\\}'], 'incorrect',
          {'m': 0}, M_BORNES),
     spec('Erreur : une seule valeur', 0, ['x(10-x)', ']0;10[', '\\{2\\}'], 'incorrect',
          {'m': 0}, M_UNE),
     spec('Rectangle : k = 24', 0, ['x(10-x)', ']0;10[', '\\{4;6\\}'], 'correct', {'m': 1}),
     spec('Plaque : k = 32', 1, ['36-4x^2', ']0;3[', '\\{1\\}'], 'correct', {'m': 0}),
     spec('Erreur : un seul carré', 1, ['36-x^2', ']0;3[', '\\{1\\}'], 'incorrect', {'m': 0},
          M_QUATRE),
     spec('Erreur : jusqu\'à 6', 1, ['36-4x^2', ']0;6[', '\\{1\\}'], 'incorrect', {'m': 0},
          M_COINS),
     spec('Triangle : k = 20', 2, ['4(8-x)', ']0;8[', '\\{3\\}'], 'correct', {'m': 0}),
     spec('Triangle : forme développée', 2, ['32-4x', ']0;8[', '\\{3\\}'], 'correct', {'m': 0}),
     spec('Erreur : moitié oubliée', 2, ['8(8-x)', ']0;8[', '\\{3\\}'], 'incorrect', {'m': 0},
          M_DEMI)],
    'Aire d\'un rectangle de périmètre fixé, d\'une plaque découpée aux coins, d\'un triangle dans'
    ' un carré : expression, valeurs possibles de x, x lu sur la courbe', shared=DEC, delay=120))


# I16 : l'expression de A(x) se donne sous n'importe quelle forme (factorisée ou développée)
MODELES[-1][1].setdefault('options', {})['constraints'] = {'form': 'off'}


def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple."""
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
