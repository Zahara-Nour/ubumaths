"""Écrit six modèles neufs du chantier series-seconde-reference (2de, « Se faire un répertoire de
courbes : les fonctions de référence ») dans scripts/questions/2-series-reference/ : M1, M2, M3
(Méthodes), A2, A3 (Applications), P1 (Problèmes). Les cartes et vrai/faux C1 à C11 sont écrits
par series-seconde-reference-cours.py, dans le même dossier.

Phase 0 : docs/wip/series-seconde-reference-progress.md, section « Lot des modèles : phase 0 » ;
contenu : la composition validée, docs/wip/questions/series-seconde-reference-composition.py
(champ `ecrire` de chaque série).

Formes (comme le lot series-seconde-statistiques) :
- Méthodes : choix simple (bonne proposition écrite en premier, index 0), sans calcul ; aucune
  erreur prévue sur ces cases (outil n° 124) : le piège de chaque option va dans la correction.
- A2, A3, P1 : cases d'écriture, trois erreurs prévues par case. `verifier_tirages()` parcourt
  TOUS les tirages de chaque variation (mêmes formules, recopiées en Python) : aucune erreur
  n'égale la bonne réponse, ni une autre erreur. Les ensembles de solutions s'écrivent comme les
  modèles publiés du même nœud (`\\{ … \\}`, `\\varnothing`, intervalles sans `\\left`).
Un coup de pouce par variation, qui ne donne jamais la réponse. Aucune variable `e` (Euler).

Usage : python3 docs/wip/questions/series-seconde-reference.py scripts/questions/2-series-reference
"""
import itertools
import json
import math
import os
import re
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

N_CARRE = 'Fonctions > Fonction carré > x² = k, x² < k'
N_INV = 'Fonctions > Fonction inverse > 1/x = k, 1/x < k'
N_ABS = 'Fonctions > Fonction valeur absolue > équations et inéquations'
N_VAR = 'Fonctions > Généralités sur les fonctions > variations'
N_FK = 'Fonctions > Généralités sur les fonctions > équations et inéquations f(x) = k'
PRIM = r'\textcolor{{{color:primary.0}}}'
INTERVALLES = {'answerKind': 'intervalles'}


def p(x):
    """Formule mise en couleur, entre dollars."""
    return '$' + PRIM + '{' + x + '}$'


def PRIM_T(mots):
    """Mots mis en couleur : \\textcolor toujours entre dollars."""
    return '$' + PRIM + r'{\text{' + mots + '}}$'


# ---------------------------------------------------------------------------------------------
# Briques (celles de series-seconde-statistiques.py)
# ---------------------------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, level, variations, specs, description, delay=30, cours=True,
           shared=None):
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['2'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if cours:
        m['options'] = {'courseQuestion': True}
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
    return m


def choix(enonce, bonne, autres, steps, hint):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None, **extra):
    c = {'expectedAnswer': attendue}
    c.update(extra)
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def specs_choix(vi, juste, erreurs):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect'))
    return out


def serie_choix(items, hint):
    """items = [(enonce, bonne, autres, steps, (juste, erreurs))] → (variations, specs)."""
    variations, specs = [], []
    for k, (enonce, bonne, autres, steps, (juste, erreurs)) in enumerate(items):
        variations.append(choix(enonce, bonne, autres, steps, hint))
        specs += specs_choix(k, juste, erreurs)
    return variations, specs


def sauts(x):
    """Les chaînes brutes r"…" gardent « \\n\\n » littéral : on le change en saut de ligne
    (jamais un « \\n » seul, qui commence \\neq)."""
    if isinstance(x, str):
        x = x.replace('\\n\\n', '\n\n')
        return re.sub(r'\\n(?=- |```|$)', '\n', x)
    if isinstance(x, list):
        return [sauts(y) for y in x]
    if isinstance(x, dict):
        return {k: sauts(v) for k, v in x.items()}
    return x


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# ---------------------------------------------------------------------------------------------
# Vérification des tirages (A2, A3, P1)
# ---------------------------------------------------------------------------------------------
# Valeurs comparées : nombre (Fraction, ou float arrondi pour une racine), ensemble fini
# ('E', frozenset), réunion d'intervalles ('I', ((a, a fermé, b, b fermé), …)), None = infini.

INF = None


def E(*xs):
    return ('E', frozenset(Fr(x) for x in xs))


def I(*morceaux):
    return ('I', tuple((None if a is None else Fr(a), fa, None if b is None else Fr(b), fb)
                       for a, fa, b, fb in morceaux))


R = I((INF, False, INF, False))
R_ETOILE = I((INF, False, 0, False), (0, False, INF, False))


def racine(x):
    """Racine irrationnelle : comparée par sa valeur arrondie."""
    r = math.isqrt(int(x)) if Fr(x).denominator == 1 else None
    if r is not None and r * r == x:
        return Fr(r)
    return round(math.sqrt(x), 9)


VERIFS = []


def verifier(nom, domaines, calcul):
    """domaines = {variable: valeurs} ; calcul(v) → [(réponse, {label: erreur}), …] par case
    d'écriture. Enregistré, puis joué par verifier_tirages()."""
    VERIFS.append((nom, domaines, calcul))


def verifier_tirages():
    problemes, total = [], 0
    for nom, domaines, calcul in VERIFS:
        noms = list(domaines)
        n = 0
        for valeurs in itertools.product(*(domaines[k] for k in noms)):
            v = dict(zip(noms, valeurs))
            n += 1
            for k, (rep, erreurs) in enumerate(calcul(v)):
                ou = f'{nom} case {k + 1} {v}'
                if isinstance(rep, Fr) and abs(rep) >= 10000:
                    problemes.append(f'{ou} : réponse {rep}')
                vals = list(erreurs.values())
                for lab, x in erreurs.items():
                    if x == rep:
                        problemes.append(f'{ou} : « {lab} » vaut la bonne réponse {rep}')
                if len(set(vals)) != len(vals):
                    problemes.append(f'{ou} : deux erreurs égales {erreurs}')
        total += n
        print(f'  {nom} : {n} tirages')
    for pb in problemes[:30]:
        print('PROBLÈME', pb)
    if problemes:
        sys.exit(f'{len(problemes)} problème(s) de tirages')
    print(total, 'tirages vérifiés,', len(VERIFS), 'variations, 0 collision')


# =============================================================================================
# M1 · x² = k, x² < k · Méthodes (2-463)
# =============================================================================================

H_M1 = "Un carré n'est jamais négatif, et deux nombres opposés ont le même carré."
V_M1, S_M1 = serie_choix([
    (r"Pour résoudre l'équation $x^2=7$, que faire ?",
     r"chercher les deux nombres opposés de carré $7$ : $S=\{-\sqrt{7}\,;\sqrt{7}\}$",
     [r"prendre la racine carrée de $7$ : $S=\{\sqrt{7}\}$",
      r"diviser $7$ par $2$ : $S=\{3{,}5\}$",
      r"conclure qu'il n'y a pas de solution, car $7$ n'est pas un carré parfait"],
     [r"Deux nombres opposés ont le même carré : $(-\sqrt{7})^2=(\sqrt{7})^2=7$. L'équation a "
      + PRIM_T('deux solutions opposées') + r".",
      r"Garder $\sqrt{7}$ seul oublie la solution négative ; $x^2$ n'est pas $2x$ ; et"
      r" $\sqrt{7}$ est un nombre réel, même s'il n'est pas entier."],
     ('deux solutions opposées', ['√7 seul', 'divisé par 2', 'pas de solution'])),
    (r"Pour résoudre l'équation $x^2=-9$, que faire ?",
     r"conclure qu'il n'y a aucune solution : un carré n'est jamais négatif",
     [r"chercher les nombres de carré $9$ : $S=\{-3\,;3\}$",
      r"$S=\{-3\}$, car $(-3)^2=-9$",
      r"diviser $-9$ par $2$ : $S=\{-4{,}5\}$"],
     [r"Pour tout réel $x$, $x^2\geqslant 0$ : il ne peut pas valoir $-9$. " + p(r"S=\varnothing")
      + r".",
      r"$-3$ et $3$ ont pour carré $9$, pas $-9$ : $(-3)^2=(-3)\times(-3)=9$. Et $x^2$ n'est pas"
      r" $2x$."],
     ('aucune solution', ['{−3 ; 3}', '(−3)² = −9', 'divisé par 2'])),
    (r"Pour résoudre l'inéquation $x^2<16$, que faire ?",
     r"garder les nombres situés strictement entre $-4$ et $4$ : $S=\left]-4\,;4\right[$",
     [r"garder les nombres plus petits que $4$ : $S=\left]-\infty\,;4\right[$",
      r"garder les nombres en dehors de $-4$ et $4$ :"
      r" $S=\left]-\infty\,;-4\right[\cup\left]4\,;+\infty\right[$",
      r"garder les nombres positifs plus petits que $4$ : $S=\left[0\,;4\right[$"],
     [r"Sur la parabole, $x^2<16$ quand le point est sous la droite $y=16$ : " + PRIM_T('entre')
      + r" les abscisses $-4$ et $4$, qui ont pour carré $16$.",
      r"$\left]-\infty\,;4\right[$ garde $-5$, dont le carré $25$ dépasse $16$ ;"
      r" $\left[0\,;4\right[$ oublie $-1$, dont le carré $1$ est plus petit que $16$ ; en dehors"
      r" de $-4$ et $4$, c'est $x^2>16$."],
     ('entre −4 et 4', [']−∞ ; 4[', 'en dehors', '[0 ; 4['])),
    (r"Pour résoudre l'inéquation $x^2\geqslant 25$, que faire ?",
     r"garder les nombres situés avant $-5$ ou après $5$, bornes comprises :"
     r" $S=\left]-\infty\,;-5\right]\cup\left[5\,;+\infty\right[$",
     [r"garder les nombres plus grands que $5$ : $S=\left[5\,;+\infty\right[$",
      r"garder les nombres entre $-5$ et $5$ : $S=\left[-5\,;5\right]$",
      r"diviser $25$ par $2$ : $S=\left[12{,}5\,;+\infty\right[$"],
     [r"Sur la parabole, $x^2\geqslant 25$ quand le point est sur ou au-dessus de la droite"
      r" $y=25$ : " + PRIM_T('en dehors') + r" des abscisses $-5$ et $5$, bornes comprises.",
      r"$\left[5\,;+\infty\right[$ oublie $-6$, dont le carré $36$ dépasse $25$ ; entre $-5$ et"
      r" $5$, c'est $x^2\leqslant 25$ ; et $x^2$ n'est pas $2x$."],
     ('en dehors de −5 et 5', ['[5 ; +∞[', 'entre −5 et 5', 'divisé par 2'])),
    (r"Pour résoudre graphiquement l'équation $x^2=k$ avec la parabole de la fonction carré, que"
     r" faire ?",
     r"tracer la droite horizontale $y=k$ et lire les abscisses des points où elle coupe la"
     r" parabole",
     [r"tracer la droite verticale $x=k$ et lire l'ordonnée du point où elle coupe la parabole",
      r"tracer la droite horizontale $y=k$ et lire les ordonnées des points où elle coupe la"
      r" parabole",
      r"lire les abscisses des points où la parabole coupe l'axe des abscisses"],
     [r"Les solutions sont les nombres $x$ dont l'image vaut $k$ : les points de la parabole"
      r" d'ordonnée $k$, sur la droite $y=k$. On lit leurs " + PRIM_T('abscisses') + r".",
      r"La droite $x=k$ donne l'image de $k$, c'est-à-dire $k^2$ ; les ordonnées des points"
      r" d'intersection valent toutes $k$ ; l'axe des abscisses donne les solutions de $x^2=0$."],
     ('droite y = k, abscisses', ['droite x = k', 'ordonnées lues', 'axe des abscisses']))],
    H_M1)
ajouter('M1-methode-carre-egal-k-que-faire', modele(
    'Méthode : x² = k ou x² < k, que faire ?', N_CARRE, '2-463', 2, V_M1, S_M1,
    'Choisir la démarche, sans calculer : x² = k (k > 0, deux solutions opposées ; k < 0, aucune),'
    ' x² < k (entre −√k et √k), x² ⩾ k (en dehors), résolution graphique (droite y = k,'
    ' abscisses) (pièges : √k seul, ]−∞ ; √k[ pour x² < k, x² = 2x)', delay=45))

# =============================================================================================
# M2 · 1/x = k, 1/x < k · Méthodes (2-466)
# =============================================================================================

H_M2 = r"Le nombre $0$ n'a pas d'inverse, et $\dfrac{1}{x}$ a toujours le même signe que $x$."
V_M2, S_M2 = serie_choix([
    (r"Pour résoudre l'équation $\dfrac{1}{x}=4$, que faire ?",
     r"prendre l'inverse de $4$ : une seule solution, $S=\left\{\dfrac{1}{4}\right\}$",
     [r"chercher deux solutions opposées, comme pour $x^2=4$ :"
      r" $S=\left\{-\dfrac{1}{4}\,;\dfrac{1}{4}\right\}$",
      r"prendre l'opposé de $4$ : $S=\{-4\}$",
      r"recopier le nombre de droite : $S=\{4\}$"],
     [r"Pour $x\neq 0$, $\dfrac{1}{x}=4\iff 1=4x\iff x=\dfrac{1}{4}$ : "
      + PRIM_T('une seule solution') + r", l'inverse de $4$.",
      r"$\dfrac{1}{-1/4}=-4$, pas $4$ : la fonction inverse ne prend chaque valeur qu'une fois."
      r" L'inverse n'est pas l'opposé, et $\dfrac{1}{4}=0{,}25$, pas $4$."],
     ('inverse de 4', ['deux solutions opposées', 'opposé de 4', '4 recopié'])),
    (r"Pour résoudre l'équation $\dfrac{1}{x}=0$, que faire ?",
     r"conclure qu'il n'y a aucune solution : l'inverse d'un nombre n'est jamais nul",
     [r"$S=\{0\}$, car l'inverse de $0$ est $0$",
      r"$S=\mathbb{R}\setminus\{0\}$ : ce sont les nombres qui ont un inverse",
      r"$S=\mathbb{R}$, car l'équation n'a pas de solution"],
     [r"Un quotient est nul seulement si son numérateur est nul ; celui de $\dfrac{1}{x}$ est $1$."
      r" " + p(r"S=\varnothing") + r".",
      r"$0$ n'a pas d'inverse : il n'est jamais solution. $\mathbb{R}\setminus\{0\}$ est"
      r" l'ensemble de définition, et une équation sans solution a pour ensemble $\varnothing$,"
      r" pas $\mathbb{R}$."],
     ('aucune solution', ['{0}', 'ℝ \\ {0}', 'ℝ'])),
    (r"Pour résoudre l'inéquation $\dfrac{1}{x}<2$, que faire ?",
     r"garder tous les nombres négatifs, et les positifs plus grands que $\dfrac{1}{2}$ :"
     r" $S=\left]-\infty\,;0\right[\cup\left]\dfrac{1}{2}\,;+\infty\right[$",
     [r"garder les nombres plus grands que $\dfrac{1}{2}$ :"
      r" $S=\left]\dfrac{1}{2}\,;+\infty\right[$",
      r"inverser sans changer le sens : $S=\left]-\infty\,;\dfrac{1}{2}\right[$",
      r"garder les nombres entre $0$ et $\dfrac{1}{2}$ : $S=\left]0\,;\dfrac{1}{2}\right[$"],
     [r"Pour $x<0$, $\dfrac{1}{x}<0<2$ : " + PRIM_T('tous les négatifs') + r" sont solutions.",
      r"Pour $x>0$, la fonction inverse est décroissante : $\dfrac{1}{x}<2\iff x>\dfrac{1}{2}$,"
      r" le sens change.",
      r"Oublier la branche négative perd $-1$ ; garder le sens garde $0$, qui n'a pas d'inverse,"
      r" et $0{,}25$, dont l'inverse $4$ dépasse $2$."],
     ('négatifs et x > 1/2', ['branche négative oubliée', 'sens gardé', 'entre 0 et 1/2'])),
    (r"Pour résoudre l'inéquation $\dfrac{1}{x}<-2$, que faire ?",
     r"garder seulement les nombres situés strictement entre $-\dfrac{1}{2}$ et $0$ :"
     r" $S=\left]-\dfrac{1}{2}\,;0\right[$",
     [r"garder les nombres plus petits que $-\dfrac{1}{2}$ :"
      r" $S=\left]-\infty\,;-\dfrac{1}{2}\right[$",
      r"garder tous les nombres négatifs : $S=\left]-\infty\,;0\right[$",
      r"garder les nombres entre $-\dfrac{1}{2}$ et $0$, $0$ compris :"
      r" $S=\left]-\dfrac{1}{2}\,;0\right]$"],
     [r"Pour $x>0$, $\dfrac{1}{x}>0$ : aucun positif n'est solution.",
      r"Pour $x<0$, la fonction inverse est décroissante : $\dfrac{1}{x}<-2\iff x>-\dfrac{1}{2}$."
      r" Les solutions sont " + PRIM_T('entre') + r" $-\dfrac{1}{2}$ et $0$.",
      r"$-1$ a pour inverse $-1$, plus grand que $-2$ : ni « plus petits que $-\dfrac{1}{2}$ », ni"
      r" « tous les négatifs ». Et $0$ n'est jamais solution."],
     ('entre −1/2 et 0', ['x < −1/2', 'tous les négatifs', '0 compris'])),
    (r"Pour résoudre l'inéquation $\dfrac{1}{x}\geqslant 3$, que faire du nombre $0$ ?",
     r"l'exclure : $0$ n'a pas d'image par la fonction inverse",
     [r"l'inclure : près de $0$, $\dfrac{1}{x}$ devient très grand",
      r"l'inclure, car l'inégalité est large ($\geqslant$)",
      r"l'inclure, car $0$ est plus petit que $\dfrac{1}{3}$"],
     [r"$\dfrac{1}{0}$ n'existe pas : $0$ n'est " + PRIM_T('jamais solution') + r", quelle que"
      r" soit l'inégalité. Ici $S=\left]0\,;\dfrac{1}{3}\right]$.",
      r"Près de $0$, côté positif, les inverses sont grands, mais en $0$ il n'y a pas d'image ;"
      r" l'inégalité large ne concerne que la borne $\dfrac{1}{3}$."],
     ('0 exclu', ['grand près de 0', 'inégalité large', '0 < 1/3']))],
    H_M2)
ajouter('M2-methode-inverse-egal-k-que-faire', modele(
    'Méthode : 1/x = k ou 1/x < k, que faire ?', N_INV, '2-466', 2, V_M2, S_M2,
    'Choisir la démarche, sans calculer : 1/x = k (une seule solution, 1/k), 1/x = 0 (aucune),'
    ' 1/x < k avec k > 0 (branche négative et x > 1/k), avec k < 0 (entre 1/k et 0), 0 jamais'
    ' solution (pièges : branche négative oubliée, 0 gardé, sens non changé)', delay=45))

# =============================================================================================
# M3 · Comparer f(a) et f(b) · Méthodes (2-356)
# =============================================================================================

H_M3 = ("Regarde d'abord le signe des deux nombres, puis les variations de la fonction sur un"
        " intervalle qui les contient tous les deux.")
V_M3, S_M3 = serie_choix([
    (r"Sans calculer, comment comparer $1{,}3^2$ et $1{,}7^2$ ?",
     r"les deux nombres sont positifs, et la fonction carré est croissante sur"
     r" $\left[0\,;+\infty\right[$ : l'ordre est conservé, $1{,}3^2<1{,}7^2$",
     [r"la fonction carré est décroissante : l'ordre est renversé, $1{,}3^2>1{,}7^2$",
      r"on ne peut pas : la fonction carré n'est pas monotone sur $\mathbb{R}$",
      r"on ne peut pas : il faut calculer les deux carrés"],
     [r"$1{,}3$ et $1{,}7$ sont dans $\left[0\,;+\infty\right[$, où la fonction carré est "
      + PRIM_T('croissante') + r" : $1{,}3<1{,}7$ donne $1{,}3^2<1{,}7^2$.",
      r"La fonction carré n'est décroissante que sur $\left]-\infty\,;0\right]$. Elle n'est pas"
      r" monotone sur $\mathbb{R}$, mais elle l'est sur un intervalle qui contient les deux"
      r" nombres : cela suffit."],
     ('positifs, croissante', ['décroissante', 'pas monotone sur ℝ', 'il faut calculer'])),
    (r"Sans calculer, comment comparer $(-3{,}1)^2$ et $(-2{,}4)^2$ ?",
     r"les deux nombres sont négatifs, et la fonction carré est décroissante sur"
     r" $\left]-\infty\,;0\right]$ : l'ordre est renversé, $(-3{,}1)^2>(-2{,}4)^2$",
     [r"$-3{,}1<-2{,}4$ et la fonction carré conserve l'ordre : $(-3{,}1)^2<(-2{,}4)^2$",
      r"le carré d'un nombre négatif est négatif : $(-3{,}1)^2<(-2{,}4)^2$",
      r"on ne peut pas : la fonction carré n'est pas monotone sur $\mathbb{R}$"],
     [r"$-3{,}1$ et $-2{,}4$ sont dans $\left]-\infty\,;0\right]$, où la fonction carré est "
      + PRIM_T('décroissante') + r" : $-3{,}1<-2{,}4$ donne $(-3{,}1)^2>(-2{,}4)^2$.",
      r"La fonction carré ne conserve l'ordre que pour des positifs ; un carré n'est jamais"
      r" négatif ; elle est monotone sur $\left]-\infty\,;0\right]$, qui contient les deux"
      r" nombres."],
     ('négatifs, décroissante', ['ordre conservé', 'carré négatif', 'pas monotone sur ℝ'])),
    (r"Sans calculer, comment comparer $(-1{,}7)^2$ et $1{,}2^2$ ?",
     r"les nombres sont de signes contraires : comparer leurs distances à $0$ ; $1{,}7>1{,}2$,"
     r" donc $(-1{,}7)^2>1{,}2^2$",
     [r"$-1{,}7<1{,}2$ et la fonction carré est croissante : $(-1{,}7)^2<1{,}2^2$",
      r"un nombre négatif a un carré plus petit qu'un nombre positif : $(-1{,}7)^2<1{,}2^2$",
      r"$-1{,}7<1{,}2$ et la fonction carré est décroissante : $(-1{,}7)^2>1{,}2^2$"],
     [r"Deux nombres opposés ont le même carré : $(-1{,}7)^2=1{,}7^2$. On compare donc "
      + PRIM_T('les distances à 0') + r" : $1{,}7>1{,}2$, et sur $\left[0\,;+\infty\right[$ la"
      r" fonction carré est croissante.",
      r"Aucun intervalle où la fonction carré est monotone ne contient $-1{,}7$ et $1{,}2$ : ni"
      r" « croissante », ni « décroissante » ne s'applique. Et $(-1{,}7)^2$ est positif."],
     ('distances à 0', ['croissante', 'négatif plus petit', 'décroissante'])),
    (r"Sans calculer, comment comparer $\dfrac{1}{-5}$ et $\dfrac{1}{-2}$ ?",
     r"les deux nombres sont négatifs, et la fonction inverse est décroissante sur"
     r" $\left]-\infty\,;0\right[$ : l'ordre est renversé, $\dfrac{1}{-5}>\dfrac{1}{-2}$",
     [r"la fonction inverse est croissante sur $\left]-\infty\,;0\right[$ :"
      r" $\dfrac{1}{-5}<\dfrac{1}{-2}$",
      r"$\dfrac{1}{5}<\dfrac{1}{2}$, et le signe moins ne change rien :"
      r" $\dfrac{1}{-5}<\dfrac{1}{-2}$",
      r"on ne peut pas : les deux inverses sont négatifs"],
     [r"$-5$ et $-2$ sont dans $\left]-\infty\,;0\right[$, où la fonction inverse est "
      + PRIM_T('décroissante') + r" : $-5<-2$ donne $\dfrac{1}{-5}>\dfrac{1}{-2}$, soit"
      r" $-0{,}2>-0{,}5$.",
      r"Le signe moins renverse l'ordre : $\dfrac{1}{5}<\dfrac{1}{2}$ donne"
      r" $-\dfrac{1}{5}>-\dfrac{1}{2}$. Deux nombres négatifs se comparent comme les autres."],
     ('négatifs, décroissante', ['croissante', 'signe ignoré', 'impossible']))
    ,
    (r"Sans calculer, comment comparer $\dfrac{1}{-3}$ et $\dfrac{1}{2}$ ?",
     r"regarder les signes : $\dfrac{1}{-3}<0<\dfrac{1}{2}$",
     [r"$-3<2$ et la fonction inverse est décroissante : $\dfrac{1}{-3}>\dfrac{1}{2}$",
      r"comparer $3$ et $2$ : $3>2$, donc $\dfrac{1}{-3}<\dfrac{1}{2}$ car l'inverse renverse"
      r" l'ordre",
      r"on ne peut pas : la fonction inverse n'est pas définie en $0$, entre les deux nombres"],
     [r"Un inverse a le signe de son nombre : $\dfrac{1}{-3}$ est négatif, $\dfrac{1}{2}$ est"
      r" positif. " + PRIM_T('Le signe suffit') + r".",
      r"La fonction inverse est décroissante sur chaque branche, pas sur"
      r" $\mathbb{R}\setminus\{0\}$ : « décroissante » ne s'applique pas à deux nombres de signes"
      r" contraires. Comparer $3$ et $2$ oublie le signe de $-3$."],
     ('le signe suffit', ['décroissante', '3 et 2 comparés', 'impossible']))],
    H_M3)
ajouter('M3-methode-comparer-des-images-que-regarder', modele(
    'Méthode : comparer f(a) et f(b), que regarder ?', N_VAR, '2-356', 2, V_M3, S_M3,
    'Choisir la démarche, sans calculer : carré de deux positifs (ordre conservé), de deux'
    ' négatifs (ordre renversé), de signes contraires (distances à 0), inverse de deux négatifs'
    ' (décroissante sur la branche), de signes contraires (le signe suffit) (pièges :'
    ' « décroissante » pour des signes contraires, ordre gardé pour le carré de négatifs)',
    delay=45))

# =============================================================================================
# A2 · Résoudre 1/x = k par le calcul (2-464)
# =============================================================================================

E_A2 = r"\dfrac{1}{x}"
FIN = r"\n\nL'ensemble des solutions est $S=?$."
M_A2_REC = (r"Tu as recopié le nombre : on cherche $x$, dont l'inverse vaut ce nombre. Remplace $x$"
            r" par ta réponse pour vérifier.")
M_A2_OPP = (r"Tu as pris l'opposé : l'inverse de $a$ est $\dfrac{1}{a}$, pas $-a$. Remplace $x$ par"
            r" ta réponse pour vérifier.")
M_A2_SIG = r"L'inverse garde le signe : $\dfrac{1}{x}$ et $x$ sont toujours de même signe."
H_A2 = (r"Pour $x\neq 0$, multiplie les deux membres par $x$, puis isole $x$ ; vérifie ta"
        r" réponse en la remplaçant dans l'équation.")

V_A2_0 = variation(
    r"Résous dans $\mathbb{R}$ l'équation $" + E_A2 + r"={{k}}$." + FIN,
    [var('k', '2..9;±')],
    [case(r'\{ {{eval:1/(k)}} \}', [
        erreur(r'\{ {{k}} \}', M_A2_REC, 'k recopié'),
        erreur(r'\{ {{eval:-(k)}} \}', M_A2_OPP, 'Opposé de k'),
        erreur(r'\{ {{eval:-1/(k)}} \}', M_A2_SIG, 'Signe changé (−1/k)')])],
    [r"$0$ n'a pas d'image par la fonction inverse : on cherche $x\neq 0$.",
     r"Pour $x\neq 0$ : $" + E_A2 + r"={{k}}\iff 1={{k}}x\iff x=\dfrac{1}{ {{k}} }$.",
     r"L'équation a une seule solution, l'inverse de ${{k}}$ : $S=" + PRIM
     + r"{\{ {{eval:1/(k)}} \}}$."],
    H_A2)
verifier('A2 v0', {'k': [s * k for k in range(2, 10) for s in (1, -1)]},
         lambda v: [(E(Fr(1, v['k'])), {'rec': E(v['k']), 'opp': E(-v['k']),
                                          'sig': E(Fr(-1, v['k']))})])

V_A2_1 = variation(
    r"Résous dans $\mathbb{R}$ l'équation $" + E_A2
    + r"={{if:n==1|-| }}\dfrac{ {{p}} }{ {{q}} }$." + FIN,
    [var('n', '0|1'), var('p', '2|4|5|8'), var('q', '3|7|9'), var('sg', 'eval:1-2*n')],
    [case(r'\{ {{eval:sg*q/p}} \}', [
        erreur(r'\{ {{eval:sg*p/q}} \}', M_A2_REC, 'k recopié'),
        erreur(r'\{ {{eval:-sg*p/q}} \}', M_A2_OPP, 'Opposé de k'),
        erreur(r'\{ {{eval:-sg*q/p}} \}', M_A2_SIG, 'Signe changé (−1/k)')])],
    [r"$0$ n'a pas d'image par la fonction inverse : on cherche $x\neq 0$.",
     r"L'inverse d'une fraction s'obtient en échangeant numérateur et dénominateur ; son signe ne"
     r" change pas : $" + E_A2 + r"={{if:n==1|-| }}\dfrac{ {{p}} }{ {{q}} }\iff"
     r" x={{if:n==1|-| }}\dfrac{ {{q}} }{ {{p}} }$.",
     r"$S=" + PRIM + r"{\{ {{eval:sg*q/p}} \}}$."],
    r"Quel nombre a pour inverse cette fraction ? Pense à échanger numérateur et dénominateur.")
verifier('A2 v1', {'n': [0, 1], 'p': [2, 4, 5, 8], 'q': [3, 7, 9]},
         lambda v: (lambda sg, p_, q_: [(E(sg * Fr(q_, p_)), {
             'rec': E(sg * Fr(p_, q_)), 'opp': E(-sg * Fr(p_, q_)),
             'sig': E(-sg * Fr(q_, p_))})])(1 - 2 * v['n'], v['p'], v['q']))

M_A2_0 = (r"{{if:t==0|$0$ n'a pas d'image par la fonction inverse : il n'est jamais solution."
          r" Remplace $x$ par $0$ pour vérifier.|" + M_A2_REC + r"}}")
M_A2_R0 = (r"{{if:t==0|$\mathbb{R}\setminus\{0\}$ est l'ensemble de définition de la fonction"
           r" inverse ; on cherche les $x$ dont l'inverse vaut $0$.|" + M_A2_OPP + r"}}")
M_A2_R = (r"{{if:t==0|Une équation sans solution a pour ensemble $\varnothing$, pas $\mathbb{R}$ :"
          r" $\mathbb{R}$ dirait que tout nombre est solution.|" + M_A2_SIG + r"}}")
V_A2_2 = variation(
    r"Résous dans $\mathbb{R}$ l'équation $" + E_A2 + r"={{k;d}}$." + FIN,
    [var('t', '0|1'), var('d', '0.2|0.25|0.4|0.5|0.8|1.25|2.5'), var('k', 'eval:0-(t)*(d)')],
    [case(r'{{if:t==0|\varnothing|\{ {{eval:-1/(d)}} \}}}', [
        erreur(r'{{if:t==0|\{ 0 \}|\{ {{k}} \}}}', M_A2_0, 'k recopié, ou {0} pour k = 0'),
        erreur(r'{{if:t==0|\mathbb{R}\setminus\{0\}|\{ {{d}} \}}}', M_A2_R0,
               'Opposé de k, ou ℝ \\ {0} pour k = 0'),
        erreur(r'{{if:t==0|\mathbb{R}|\{ {{eval:1/(d)}} \}}}', M_A2_R,
               'Signe changé, ou ℝ pour k = 0')])],
    [r"$0$ n'a pas d'image par la fonction inverse : on cherche $x\neq 0$.",
     r"{{if:t==0|Un quotient est nul seulement si son numérateur est nul ; le numérateur de $"
     + E_A2 + r"$ est $1$ : $" + E_A2 + r"$ n'est jamais nul. $S=" + PRIM
     + r"{\varnothing}$.|Pour $x\neq 0$ : $" + E_A2 + r"={{k;d}}\iff x=\dfrac{1}{ {{k;d}} }"
     r"={{eval:-1/(d);d}}$. $S=" + PRIM + r"{\{ {{eval:-1/(d);d}} \}}$.}}"],
    r"Un quotient est nul seulement si son numérateur est nul. Sinon, pour $x\neq 0$, multiplie"
    r" les deux membres par $x$.")
verifier('A2 v2', {'t': [0, 1], 'd': ['0.2', '0.25', '0.4', '0.5', '0.8', '1.25', '2.5']},
         lambda v: (lambda d: [(E(-1 / d), {'rec': E(-d), 'opp': E(d), 'sig': E(1 / d)})]
                    if v['t'] == 1 else
                    [(E(), {'rec': E(0), 'opp': R_ETOILE, 'sig': R})])(Fr(v['d'])))

VA2_0 = {'k': '-4'}
VA2_1 = {'n': '1', 'p': '4', 'q': '3', 'sg': '-1'}
VA2_2 = {'t': '1', 'd': '0.2', 'k': '-0.2'}
VA2_2Z = {'t': '0', 'd': '0.5', 'k': '0'}
S_A2 = [
    spec('1/x = −4 : S = {−1/4}', 0, r'\{-\frac{1}{4}\}', 'correct', VA2_0),
    spec('1/x = −4 : S = {−0,25}', 0, r'\{-0{,}25\}', 'correct', VA2_0),
    spec('k recopié', 0, r'\{-4\}', 'incorrect', VA2_0, M_A2_REC),
    spec('Opposé de k', 0, r'\{4\}', 'incorrect', VA2_0, M_A2_OPP),
    spec('Signe changé', 0, r'\{\frac{1}{4}\}', 'incorrect', VA2_0, M_A2_SIG),
    spec('Sans accolades', 0, r'-\frac{1}{4}', 'incorrect', VA2_0),
    spec('1/x = 7 : S = {1/7}', 0, r'\{\frac{1}{7}\}', 'correct', {'k': '7'}),
    spec('1/x = −4/3 : S = {−3/4}', 1, r'\{-\frac{3}{4}\}', 'correct', VA2_1),
    spec('k recopié', 1, r'\{-\frac{4}{3}\}', 'incorrect', VA2_1, M_A2_REC),
    spec('Opposé de k', 1, r'\{\frac{4}{3}\}', 'incorrect', VA2_1, M_A2_OPP),
    spec('Signe changé', 1, r'\{\frac{3}{4}\}', 'incorrect', VA2_1, M_A2_SIG),
    spec('1/x = 2/9 : S = {9/2}', 1, r'\{\frac{9}{2}\}', 'correct',
         {'n': '0', 'p': '2', 'q': '9', 'sg': '1'}),
    spec('1/x = −0,2 : S = {−5}', 2, r'\{-5\}', 'correct', VA2_2),
    spec('k recopié', 2, r'\{-0{,}2\}', 'incorrect', VA2_2, M_A2_REC),
    spec('Opposé de k', 2, r'\{0{,}2\}', 'incorrect', VA2_2, M_A2_OPP),
    spec('Signe changé', 2, r'\{5\}', 'incorrect', VA2_2, M_A2_SIG),
    spec('1/x = 0 : S = ∅', 2, r'\varnothing', 'correct', VA2_2Z),
    spec('{0} pour k = 0', 2, r'\{0\}', 'incorrect', VA2_2Z),
    spec('ℝ \\ {0} pour k = 0', 2, r'\mathbb{R}\setminus\{0\}', 'incorrect', VA2_2Z),
    spec('ℝ pour k = 0', 2, r'\mathbb{R}', 'incorrect', VA2_2Z),
]
ajouter('A2-resoudre-inverse-egal-k-par-le-calcul', modele(
    'Résoudre 1/x = k par le calcul', N_INV, '2-464', 1, [V_A2_0, V_A2_1, V_A2_2], S_A2,
    'Équation 1/x = k par le calcul : k entier (±2 à ±9), fraction (±p/q), décimal négatif ou'
    ' k = 0 (∅) (pièges : k au lieu de 1/k, opposé, −1/k, {0} pour k = 0)', delay=60, cours=False,
    shared={'blankDefaults': {'answerKind': 'intervalles', 'acceptDecimal': True}}))

# =============================================================================================
# A3 · Résoudre |x| = k par le calcul (2-458)
# =============================================================================================

E_A3 = r"\lvert x\rvert"
M_A3_SEUL = (r"Il y a une autre solution : $\lvert x\rvert$ est la distance de $x$ à $0$, et deux"
             r" nombres opposés sont à la même distance de $0$.")
M_A3_ENTRE = (r"On résout une équation : les solutions sont deux nombres, pas un intervalle. Les"
              r" nombres entre les deux sont à une distance de $0$ plus petite.")
M_A3_DEHORS = (r"On résout une équation : les solutions sont deux nombres, pas des intervalles. Les"
               r" nombres au-delà sont à une distance de $0$ plus grande.")
H_A3 = r"$\lvert x\rvert$ est la distance entre $x$ et $0$ : quels nombres sont à cette distance de $0$ ?"

V_A3_0 = variation(
    r"Résous dans $\mathbb{R}$ l'équation $" + E_A3 + r"={{k}}$." + FIN,
    [var('k', '1..12')],
    [case(r'\{ -{{k}} ; {{k}} \}', [
        erreur(r'\{ {{k}} \}', M_A3_SEUL, 'Solution négative oubliée'),
        erreur(r'[-{{k}};{{k}}]', M_A3_ENTRE, 'Intervalle [−k ; k]'),
        erreur(r']-\infty;-{{k}}]\cup[{{k}};+\infty[', M_A3_DEHORS, 'En dehors de −k et k')])],
    [r"$" + E_A3 + r"$ est la distance entre $x$ et $0$ : on cherche les nombres à la distance"
     r" ${{k}}$ de $0$.",
     r"Il y en a deux, de part et d'autre de $0$ : ${{k}}$ et $-{{k}}$. $S=" + PRIM
     + r"{\{ -{{k}} ; {{k}} \}}$."],
    H_A3)
verifier('A3 v0', {'k': list(range(1, 13))},
         lambda v: [(E(-v['k'], v['k']), {
             'seul': E(v['k']), 'entre': I((-v['k'], True, v['k'], True)),
             'dehors': I((INF, False, -v['k'], True), (v['k'], True, INF, False))})])

FR_A3 = r"\frac{ {{p}} }{ {{q}} }"
V_A3_1 = variation(
    r"Résous dans $\mathbb{R}$ l'équation $" + E_A3 + r"=\dfrac{ {{p}} }{ {{q}} }$." + FIN,
    [var('p', '1|2|4|5|8'), var('q', '3|7|9')],
    [case(r'\{ -' + FR_A3 + ' ; ' + FR_A3 + r' \}', [
        erreur(r'\{ ' + FR_A3 + r' \}', M_A3_SEUL, 'Solution négative oubliée'),
        erreur(r'[-' + FR_A3 + ';' + FR_A3 + ']', M_A3_ENTRE, 'Intervalle [−k ; k]'),
        erreur(r']-\infty;-' + FR_A3 + r']\cup[' + FR_A3 + r';+\infty[', M_A3_DEHORS,
               'En dehors de −k et k')])],
    [r"$" + E_A3 + r"$ est la distance entre $x$ et $0$ : on cherche les nombres à la distance"
     r" $\dfrac{ {{p}} }{ {{q}} }$ de $0$.",
     r"Il y en a deux, opposés : $S=" + PRIM + r"{\left\{ -\dfrac{ {{p}} }{ {{q}} }\,;"
     r"\dfrac{ {{p}} }{ {{q}} } \right\}}$."],
    H_A3)
verifier('A3 v1', {'p': [1, 2, 4, 5, 8], 'q': [3, 7, 9]},
         lambda v: (lambda f: [(E(-f, f), {
             'seul': E(f), 'entre': I((-f, True, f, True)),
             'dehors': I((INF, False, -f, True), (f, True, INF, False))})])(Fr(v['p'], v['q'])))

M_A3_V = (r"{{if:t==0|$\lvert x\rvert=0$ a une solution : le seul nombre à la distance $0$ de $0$,"
          r" c'est $0$ lui-même.|Une valeur absolue est une distance : elle n'est jamais"
          r" négative. Regarde le signe du nombre de droite.}}")
M_A3_R = (r"{{if:t==0|Seul $0$ a une valeur absolue nulle : $\lvert 3\rvert=3$, pas $0$.|Tu as"
          r" changé le signe du nombre de droite : une valeur absolue ne vaut jamais un nombre"
          r" négatif, il n'y a rien à trouver.}}")
M_A3_P = (r"{{if:t==0|Seul $0$ a une valeur absolue nulle : les nombres positifs ont pour valeur"
          r" absolue eux-mêmes, pas $0$.|Remplace $x$ par ta réponse : $\lvert x\rvert$ est"
          r" positif, il ne peut pas valoir un nombre négatif.}}")
V_A3_2 = variation(
    r"Résous dans $\mathbb{R}$ l'équation $" + E_A3 + r"={{k}}$." + FIN,
    [var('t', '0|1'), var('u', '1..9'), var('k', 'eval:0-(t)*(u)')],
    [case(r'{{if:t==0|\{ 0 \}|\varnothing}}', [
        erreur(r'{{if:t==0|\varnothing|\{ -{{u}} ; {{u}} \}}}', M_A3_V,
               '∅ pour k = 0, ou {−k ; k} pour k < 0'),
        erreur(r'{{if:t==0|\mathbb{R}|\{ {{u}} \}}}', M_A3_R, 'ℝ pour k = 0, ou {−k} pour k < 0'),
        erreur(r'{{if:t==0|[0;+\infty[|\{ {{k}} \}}}', M_A3_P,
               '[0 ; +∞[ pour k = 0, ou {k} pour k < 0')])],
    [r"$" + E_A3 + r"$ est la distance entre $x$ et $0$ : elle n'est jamais négative.",
     r"{{if:t==0|Seul $0$ est à la distance $0$ de $0$. $S=" + PRIM + r"{\{ 0 \}}$.|Une"
     r" distance ne peut pas valoir ${{k}}$ : aucun nombre n'est solution. $S=" + PRIM
     + r"{\varnothing}$.}}"],
    H_A3)
verifier('A3 v2', {'t': [0, 1], 'u': list(range(1, 10))},
         lambda v: [(E(0), {'v': E(), 'r': R, 'p': I((0, True, INF, False))})]
         if v['t'] == 0 else
         [(E(), {'v': E(-v['u'], v['u']), 'r': E(v['u']), 'p': E(-v['u'])})])

VA3_0 = {'k': '5'}
VA3_1 = {'p': '2', 'q': '3'}
VA3_2 = {'t': '1', 'u': '4', 'k': '-4'}
VA3_2Z = {'t': '0', 'u': '4', 'k': '0'}
S_A3 = [
    spec('|x| = 5 : S = {−5 ; 5}', 0, r'\{-5;5\}', 'correct', VA3_0),
    spec('Solution négative oubliée', 0, r'\{5\}', 'incorrect', VA3_0, M_A3_SEUL),
    spec('Intervalle [−5 ; 5]', 0, r'[-5;5]', 'incorrect', VA3_0, M_A3_ENTRE),
    spec('En dehors de −5 et 5', 0, r']-\infty;-5]\cup[5;+\infty[', 'incorrect', VA3_0,
         M_A3_DEHORS),
    spec('Sans accolades', 0, r'-5;5', 'incorrect', VA3_0),
    spec('|x| = 2/3 : S = {−2/3 ; 2/3}', 1, r'\{-\frac{2}{3};\frac{2}{3}\}', 'correct', VA3_1),
    spec('Solution négative oubliée', 1, r'\{\frac{2}{3}\}', 'incorrect', VA3_1, M_A3_SEUL),
    spec('Intervalle', 1, r'[-\frac{2}{3};\frac{2}{3}]', 'incorrect', VA3_1, M_A3_ENTRE),
    spec('En dehors', 1, r']-\infty;-\frac{2}{3}]\cup[\frac{2}{3};+\infty[', 'incorrect',
         VA3_1, M_A3_DEHORS),
    spec('|x| = −4 : S = ∅', 2, r'\varnothing', 'correct', VA3_2),
    spec('{−4 ; 4} pour k < 0', 2, r'\{-4;4\}', 'incorrect', VA3_2),
    spec('{4} pour k < 0', 2, r'\{4\}', 'incorrect', VA3_2),
    spec('{−4} pour k < 0', 2, r'\{-4\}', 'incorrect', VA3_2),
    spec('|x| = 0 : S = {0}', 2, r'\{0\}', 'correct', VA3_2Z),
    spec('∅ pour k = 0', 2, r'\varnothing', 'incorrect', VA3_2Z),
    spec('ℝ pour k = 0', 2, r'\mathbb{R}', 'incorrect', VA3_2Z),
    spec('[0 ; +∞[ pour k = 0', 2, r'[0;+\infty[', 'incorrect', VA3_2Z),
]
ajouter('A3-resoudre-valeur-absolue-egal-k-par-le-calcul', modele(
    'Résoudre |x| = k par le calcul', N_ABS, '2-458', 1, [V_A3_0, V_A3_1, V_A3_2], S_A3,
    'Équation |x| = k par la distance à 0 : k entier, k fraction ({−k ; k}), k = 0 ({0}), k < 0'
    ' (∅) (pièges : {k} seul, intervalle au lieu de deux nombres, {−k ; k} pour k < 0, ∅ pour'
    ' k = 0)', delay=60, cours=False,
    shared={'blankDefaults': {'answerKind': 'intervalles', 'acceptDecimal': True}}))

# =============================================================================================
# P1 · Problème : modéliser avec une fonction de référence (2-495)
# =============================================================================================

# v0 : aire d'un carré, x² ⩽ k avec x ⩾ 0.
M_P1_NEG = (r"Une longueur n'est pas négative : on résout sur $\left[0\,;+\infty\right[$, comme"
            r" l'énoncé le précise.")
M_P1_DEMI = r"$x^2$ n'est pas $2 x$ : pour retrouver $x$ à partir de $x^2$, on prend une racine carrée."
M_P1_AIRE = (r"Tu as gardé l'aire comme borne : c'est $x^2$ qui ne dépasse pas ce nombre ; pour"
             r" revenir à $x$, on prend une racine carrée.")
V_P1_0 = variation(
    r"Un jardinier veut une parcelle carrée de côté $x$ mètres ($x\geqslant 0$), d'aire au plus"
    r" ${{k}}$ m².\n\nQuelles longueurs $x$ peut-il choisir ?\n\nL'ensemble des longueurs"
    r" possibles est $S=?$.",
    [var('r', '3..12'), var('k', 'eval:r^2')],
    [case(r'[0;{{r}}]', [
        erreur(r'[-{{r}};{{r}}]', M_P1_NEG, 'Condition x ⩾ 0 oubliée'),
        erreur(r'[0;{{eval:k/2}}]', M_P1_DEMI, 'Divisé par 2'),
        erreur(r'[0;{{k}}]', M_P1_AIRE, 'Racine oubliée')], **INTERVALLES)],
    [r"L'aire de la parcelle est $x^2$ : on résout $x^2\leqslant {{k}}$, avec $x\geqslant 0$.",
     r"Sur $\left[0\,;+\infty\right[$, la fonction carré est croissante et ${{r}}^2={{k}}$ :"
     r" $x^2\leqslant {{r}}^2\iff x\leqslant {{r}}$.",
     r"$S=" + PRIM + r"{\left[0\,;{{r}}\right]}$ : le côté mesure au plus ${{r}}$ m."],
    r"Écris l'aire en fonction de $x$, puis cherche le nombre positif dont le carré vaut l'aire"
    r" maximale.")
verifier('P1 v0', {'r': list(range(3, 13))},
         lambda v: (lambda r: [(I((0, True, r, True)), {
             'neg': I((-r, True, r, True)), 'demi': I((0, True, Fr(r * r, 2), True)),
             'aire': I((0, True, r * r, True))})])(v['r']))

# v1 : temps de trajet, d/v ⩽ T (inverse).
M_P1_SENS = (r"La fonction inverse est décroissante sur $\left]0\,;+\infty\right[$ : en passant de"
             r" $\dfrac{1}{v}$ à $v$, le sens de l'inégalité change. Plus on roule vite, moins le"
             r" trajet dure.")
M_P1_MULT = (r"Tu as multiplié la distance par la durée : de $\dfrac{d}{v}\leqslant T$, on tire"
             r" $v\geqslant \dfrac{d}{T}$.")
M_P1_MIN = r"La durée $t$ est en heures : convertis les minutes en heures avant de calculer."
V_P1_1 = variation(
    r"Pour parcourir ${{d}}$ km à la vitesse constante $v$ (en km/h, $v>0$), il faut une durée,"
    r" en heures, de $t=\dfrac{ {{d}} }{v}$.\n\nOn veut faire ce trajet en ${{m}}$ minutes au"
    r" plus. À quelles vitesses $v$ faut-il rouler ?\n\nL'ensemble des vitesses possibles est"
    r" $S=?$.",
    [var('w', '60|80|100|120'), var('m', '30|45|90'), var('d', 'eval:w*m/60')],
    [case(r'[{{w}};+\infty[', [
        erreur(r']0;{{w}}]', M_P1_SENS, 'Sens non changé'),
        erreur(r'[{{eval:d*m/60}};+\infty[', M_P1_MULT, 'd × T'),
        erreur(r'[{{eval:d/m}};+\infty[', M_P1_MIN, 'Minutes non converties')], **INTERVALLES)],
    [r"${{m}}$ minutes font ${{eval:m/60;d}}$ h : on résout $\dfrac{ {{d}} }{v}\leqslant"
     r" {{eval:m/60;d}}$, avec $v>0$.",
     r"La fonction inverse est décroissante sur $\left]0\,;+\infty\right[$ : le sens change."
     r" $\dfrac{ {{d}} }{v}\leqslant {{eval:m/60;d}}\iff v\geqslant \dfrac{ {{d}} }"
     r"{ {{eval:m/60;d}} }={{w}}$.",
     r"$S=" + PRIM + r"{\left[{{w}}\,;+\infty\right[}$ : il faut rouler à ${{w}}$ km/h au"
     r" moins."],
    r"Convertis la durée en heures, puis écris l'inéquation sur $\dfrac{ {{d}} }{v}$ : plus on"
    r" roule vite, plus le trajet est court.")


def calc_p1v1(v):
    w, m = v['w'], v['m']
    d = Fr(w * m, 60)
    return [(I((w, True, INF, False)), {
        'sens': I((0, False, w, True)), 'mult': I((d * m / 60, True, INF, False)),
        'min': I((d / m, True, INF, False))})]


verifier('P1 v1', {'w': [60, 80, 100, 120], 'm': [30, 45, 90]}, calc_p1v1)

# v2 : arête d'un cube de volume donné, x³ = V.
M_P1_TIERS = r"$x^3$ n'est pas $3 x$ : pour retrouver $x$ à partir de $x^3$, on cherche le nombre dont le cube vaut le volume."
M_P1_CARRE = (r"Le volume d'un cube est $x^3$, pas $x^2$ : cherche le nombre dont le " r"cube vaut"
              r" le volume.")
M_P1_FACES = (r"Tu as utilisé l'aire des six faces, $6 x^2$ : le volume d'un cube d'arête $x$ est"
              r" $x^3$.")
V_P1_2 = variation(
    r"Une boîte cubique d'arête $x$ cm doit avoir un volume de ${{V}}$ cm³.\n\nQuelle doit être la"
    r" longueur de son arête ?\n\n$x=?$ cm",
    [var('r', '2|3|4|5|7|8|9|10'), var('V', 'eval:r^3')],
    [case(r'{{r}}', [
        erreur(r'{{eval:V/3}}', M_P1_TIERS, 'Divisé par 3'),
        erreur(r'\sqrt{ {{V}} }', M_P1_CARRE, 'Racine carrée'),
        erreur(r'\sqrt{\frac{ {{V}} }{6}}', M_P1_FACES, 'Aire des six faces')])],
    [r"Le volume du cube est $x^3$ : on résout $x^3={{V}}$.",
     r"La fonction cube est strictement croissante sur $\mathbb{R}$ : l'équation a une seule"
     r" solution. Or ${{r}}^3={{V}}$.",
     r"L'arête mesure " + p(r"{{r}}") + r" cm."],
    r"Écris le volume en fonction de $x$ ; essaie quelques entiers : $2^3$, $3^3$, $4^3$…")
# r = 6 exclu : √(216/6) = 6, l'erreur « aire des six faces » y vaut la bonne réponse.
verifier('P1 v2', {'r': [2, 3, 4, 5, 7, 8, 9, 10]},
         lambda v: (lambda r: [(Fr(r), {'tiers': Fr(r ** 3, 3), 'carre': racine(r ** 3),
                                         'faces': round(math.sqrt(r ** 3 / 6), 9)})])(v['r']))

# v3 : chute libre, d = 5t² avec t ⩾ 0.
M_P1_RAC = (r"Tu as trouvé $t^2$ : pour revenir à $t$, on prend la racine carrée.")
M_P1_DIX = (r"$5 t^2$ n'est pas $10 t$ : on divise par $5$, puis on prend la racine carrée de"
            r" $t^2$.")
M_P1_CINQ = (r"Divise d'abord par $5$ : c'est $t^2$ qui vaut la hauteur divisée par $5$, pas"
             r" $5 t^2$.")
V_P1_3 = variation(
    r"Un objet lâché sans vitesse tombe de $d=5t^2$ mètres en $t$ secondes ($t\geqslant 0$).\n\n"
    r"Combien de temps met-il pour tomber de ${{h}}$ m ?\n\n$t=?$ s",
    [var('n', '3..7'), var('h', 'eval:5*n^2')],
    [case(r'{{n}}', [
        erreur(r'{{eval:h/5}}', M_P1_RAC, 'Racine oubliée'),
        erreur(r'{{eval:h/10}}', M_P1_DIX, 'Divisé par 10'),
        erreur(r'\sqrt{ {{h}} }', M_P1_CINQ, 'Facteur 5 oublié')])],
    [r"On résout $5t^2={{h}}$ : $t^2=\dfrac{ {{h}} }{5}={{eval:n^2}}$.",
     r"$t\geqslant 0$, et sur $\left[0\,;+\infty\right[$ la fonction carré est croissante : la"
     r" seule solution positive est $t=\sqrt{ {{eval:n^2}} }={{n}}$ (l'autre, $-{{n}}$, est"
     r" négative).",
     r"L'objet met " + p(r"{{n}}") + r" s pour tomber."],
    r"Isole $t^2$, puis cherche le nombre positif dont le carré convient.")
verifier('P1 v3', {'n': list(range(3, 8))},
         lambda v: (lambda n: [(Fr(n), {'rac': Fr(n * n), 'dix': Fr(n * n, 2),
                                         'cinq': racine(5 * n * n)})])(v['n']))

VP0 = {'r': '6', 'k': '36'}
VP1 = {'w': '80', 'm': '45', 'd': '60'}
VP2 = {'r': '4', 'V': '64'}
VP3 = {'n': '4', 'h': '80'}
S_P1 = [
    spec('Aire au plus 36 : S = [0 ; 6]', 0, r'[0;6]', 'correct', VP0),
    spec('Condition x ⩾ 0 oubliée', 0, r'[-6;6]', 'incorrect', VP0, M_P1_NEG),
    spec('Divisé par 2', 0, r'[0;18]', 'incorrect', VP0, M_P1_DEMI),
    spec('Racine oubliée', 0, r'[0;36]', 'incorrect', VP0, M_P1_AIRE),
    spec('60 km en 45 min : S = [80 ; +∞[', 1, r'[80;+\infty[', 'correct', VP1),
    spec('Sens non changé', 1, r']0;80]', 'incorrect', VP1, M_P1_SENS),
    spec('d × T', 1, r'[45;+\infty[', 'incorrect', VP1, M_P1_MULT),
    spec('Minutes non converties', 1, r'[\frac{4}{3};+\infty[', 'incorrect', VP1, M_P1_MIN),
    spec('Cube de 64 cm³ : arête 4', 2, '4', 'correct', VP2),
    spec('Divisé par 3', 2, r'\frac{64}{3}', 'incorrect', VP2, M_P1_TIERS),
    spec('Racine carrée', 2, '8', 'incorrect', VP2, M_P1_CARRE),
    spec('Aire des six faces', 2, r'\sqrt{\frac{64}{6}}', 'incorrect', VP2, M_P1_FACES),
    spec('Chute de 80 m : 4 s', 3, '4', 'correct', VP3),
    spec('Racine oubliée', 3, '16', 'incorrect', VP3, M_P1_RAC),
    spec('Divisé par 10', 3, '8', 'incorrect', VP3, M_P1_DIX),
    spec('Facteur 5 oublié', 3, r'\sqrt{80}', 'incorrect', VP3, M_P1_CINQ),
    spec('Solution négative gardée', 3, '-4', 'incorrect', VP3),
]
ajouter('P1-probleme-modeliser-avec-une-fonction-de-reference', modele(
    'Problème : modéliser avec une fonction de référence', N_FK, '2-495', 3,
    [V_P1_0, V_P1_1, V_P1_2, V_P1_3], S_P1,
    'Aire d\'un carré au plus k (x² ⩽ k, x ⩾ 0), durée d\'un trajet au plus T (inverse, sens'
    ' changé), arête d\'un cube de volume donné (x³ = V), chute libre d = 5t² (t ⩾ 0)',
    delay=180, cours=False, shared={'blankDefaults': {'acceptDecimal': True}}))


def ecrire(nom, m):
    m = sauts(m)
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


verifier_tirages()
for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
