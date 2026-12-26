"""Écrit les 11 modèles neufs du chantier series-seconde-calcul (2de, « Choisir la bonne écriture :
le calcul algébrique ») dans scripts/questions/2-series-calcul/.

Phase 0 validée par David le 2026-12-13 : docs/archive/wip/series-seconde-calcul-progress.md, section
« Lot des modèles : phase 0 », groupes A à G.

Formes (comme le lot series-seconde-arithmetique) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple de la démarche (bonne proposition écrite en premier, index 0), sans calcul.
Aucune case d'écriture : les erreurs prévues sont les pièges des choix. Un coup de pouce par
variation, qui ne donne jamais la réponse.

Rangement = nœud du point (arbre en prod, 2026-12-13).

Usage : python3 docs/wip/questions/series-seconde-calcul.py scripts/questions/2-series-calcul
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

N_PUIS = 'Nombres et calculs > Puissances : calculs'
N_RAC_P = 'Nombres et calculs > Racines carrées : calculs > propriétés'
N_RAC_T = 'Nombres et calculs > Racines carrées : calculs > techniques de calcul'
N_LIT = 'Algèbre > Calcul littéral'
N_IDR = 'Algèbre > Calcul littéral > identités remarquables'
N_FRAC = 'Algèbre > Calcul littéral > expressions fractionnaires'
N_ISOL = 'Algèbre > Calcul littéral > isoler une variable'
PRIM = r'\textcolor{{{color:primary.0}}}'


def p(x):
    """Formule mise en couleur, entre dollars."""
    return '$' + PRIM + '{' + x + '}$'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status):
    return {'description': desc, 'variationIndex': vi, 'variables': {},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': status}}


def modele(title, noeud, point, level, variations, specs, description, carte=False, delay=30):
    options = {'courseQuestion': True}
    if carte:
        options['courseCard'] = True
    return {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
            'description': description, 'grades': ['2'], 'level': level, 'delay': delay,
            'status': 'draft', 'options': options, 'shared': {}, 'variations': variations,
            'testSpecs': specs}


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


def specs_choix(vi, juste, erreurs):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect'))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


def serie_vf(items, hint):
    """items = [(affirmation, vrai, steps)] → (variations, specs)."""
    variations, specs = [], []
    for k, (aff, vrai, steps) in enumerate(items):
        variations.append(vrai_faux(aff, vrai, steps, hint))
        specs += specs_vf(k, vrai)
    return variations, specs


def serie_choix(items, hint):
    """items = [(enonce, bonne, autres, steps, (juste, erreurs))] → (variations, specs)."""
    variations, specs = [], []
    for k, (enonce, bonne, autres, steps, (juste, erreurs)) in enumerate(items):
        variations.append(choix(enonce, bonne, autres, steps, hint))
        specs += specs_choix(k, juste, erreurs)
    return variations, specs


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# =============================================================================================
# A. Règles de calcul sur les puissances · Méthodes, 2-270
# =============================================================================================

V_M1, S_M1 = serie_choix([
    (r'Pour tout entier $n$, on veut écrire $8^n\times4^{n+1}$ sous la forme d\'une puissance de'
     r' $2$. Par quoi commencer ?',
     r'écrire $8=2^3$ et $4=2^2$, puis appliquer les règles de calcul',
     [r'multiplier les bases : $8\times4=32$',
      r'ajouter les exposants : $n+(n+1)=2n+1$',
      r'calculer $8^n$ et $4^{n+1}$ à la calculatrice'],
     [r'Les règles ne s\'appliquent qu\'à des puissances **d\'un même nombre** : on écrit d\'abord'
      r' tout en puissances de $2$.',
      r'$8^n\times4^{n+1}=\left(2^3\right)^n\times\left(2^2\right)^{n+1}=2^{3n}\times2^{2n+2}='
      + PRIM + r'{2^{5n+2}}$.'],
     ('changer de base', ['multiplier les bases', 'ajouter les exposants', 'calculatrice'])),
    (r'On veut comparer $2^{30}$ et $3^{20}$ sans calculatrice. Par quoi commencer ?',
     r'les écrire avec le même exposant : $2^{30}=\left(2^3\right)^{10}$ et'
     r' $3^{20}=\left(3^2\right)^{10}$',
     [r'comparer les exposants : $30>20$, donc $2^{30}>3^{20}$',
      r'comparer les bases : $2<3$, donc $2^{30}<3^{20}$',
      r'calculer $30\times2$ et $20\times3$'],
     [r'Ni les bases ni les exposants seuls ne suffisent : on se ramène au même exposant.',
      r'$2^{30}=8^{10}$ et $3^{20}=9^{10}$ ; comme $8<9$, ' + p(r'2^{30}<3^{20}') + '.'],
     ('même exposant', ['exposants seuls', 'bases seules', 'produits'])),
    (r'Pour tout entier $n$, on veut écrire $3^{n+2}-3^n$ sous la forme $k\times3^n$. Par quoi'
     r' commencer ?',
     r'écrire $3^{n+2}=3^2\times3^n$, puis factoriser par $3^n$',
     [r'soustraire les exposants : $3^{(n+2)-n}=3^2$',
      r'soustraire les bases : $(3-3)^n=0$',
      r'remplacer $n$ par $1$ et calculer'],
     [r'Il n\'y a pas de règle pour une **différence** de puissances : on fait apparaître un facteur'
      r' commun.',
      r'$3^{n+2}-3^n=9\times3^n-1\times3^n=' + PRIM + r'{8\times3^n}$.'],
     ('factoriser par 3ⁿ', ['soustraire les exposants', 'soustraire les bases', 'une valeur de n'])),
    (r'Pour tout entier $p$, on veut écrire $2^p+2^p$ sous la forme d\'une seule puissance de $2$.'
     r' Par quoi commencer ?',
     r'remarquer que $2^p+2^p=2\times2^p$',
     [r'ajouter les exposants : $2^{p+p}=2^{2p}$',
      r'ajouter les bases : $4^p$',
      r'dire que c\'est impossible : il n\'y a pas de règle pour une somme'],
     [r'Ajouter deux fois le même nombre, c\'est le multiplier par $2$.',
      r'$2^p+2^p=2^1\times2^p=' + PRIM + r'{2^{p+1}}$.'],
     ('2 × 2ᵖ', ['ajouter les exposants', 'ajouter les bases', 'impossible']))],
    'Les règles de calcul ne valent que pour des produits et des quotients de puissances d\'un même'
    ' nombre. Que faut-il faire apparaître d\'abord ?')
ajouter('M1-methode-puissances-changer-de-base', modele(
    'Méthode : changer de base, factoriser une puissance', N_PUIS, '2-270', 2, V_M1, S_M1,
    'Choisir la démarche : écrire 8 et 4 en puissances de 2, même exposant pour comparer,'
    ' factoriser par 3ⁿ, 2ᵖ + 2ᵖ = 2 × 2ᵖ (pièges : multiplier les bases, ajouter les exposants'
    ' d\'une somme, calculatrice)', delay=45))


# =============================================================================================
# B. Racines carrées · Cours (2-261) et Méthodes (2-271)
# =============================================================================================

ajouter('C1-cours-carte-racines-carrees', modele(
    'Cours : racines carrées, les règles de calcul', N_RAC_P, '2-261', 1,
    [carte_v(r'Que vaut $\left(\sqrt{a}\right)^2$ ? Et $\sqrt{a^2}$ ? Que valent $\sqrt{ab}$,'
             r' $\sqrt{\dfrac{a}{b}}$ et $\sqrt{a+b}$ ?',
             [r'Pour $a\geqslant0$, $\sqrt{a}$ est le nombre **positif** dont le carré vaut $a$ :'
              r' $\left(\sqrt{a}\right)^2=a$.',
              r'Pour tout réel $a$ : $\sqrt{a^2}=|a|$. Par exemple $\sqrt{(-5)^2}=\sqrt{25}=5$.',
              r'Pour $a\geqslant0$ et $b\geqslant0$ : $\sqrt{ab}=\sqrt{a}\times\sqrt{b}$ ; pour'
              r' $b>0$ : $\sqrt{\dfrac{a}{b}}=\dfrac{\sqrt{a}}{\sqrt{b}}$.',
              r'Pas de règle pour une somme : $\sqrt{9+16}=\sqrt{25}=5$, mais'
              r' $\sqrt{9}+\sqrt{16}=3+4=7$. En général, $\sqrt{a+b}\neq\sqrt{a}+\sqrt{b}$.'],
             'Pense à la définition : le nombre positif dont le carré vaut …')],
    [], 'Carte de cours : (√a)² = a, √(a²) = |a|, √(ab) = √a√b, √(a/b) = √a/√b, √(a + b) ≠'
    ' √a + √b', carte=True))

V_M2, S_M2 = serie_choix([
    (r'On veut écrire $\sqrt{72}$ sous la forme $a\sqrt{b}$, avec $b$ le plus petit possible. Par'
     r' quoi commencer ?',
     r'chercher le plus grand carré parfait qui divise $72$ : $72=36\times2$',
     [r'écrire $72=70+2$ et $\sqrt{72}=\sqrt{70}+\sqrt{2}$',
      r'diviser $72$ par $2$ : $\sqrt{72}=2\sqrt{36}$',
      r'écrire $72=4\times18$ et s\'arrêter à $2\sqrt{18}$'],
     [r'$\sqrt{ab}=\sqrt{a}\sqrt{b}$ : un carré parfait sort de la racine.',
      r'$\sqrt{72}=\sqrt{36\times2}=' + PRIM + r'{6\sqrt{2}}$. Avec $4\times18$, il resterait à'
      r' réduire $\sqrt{18}=3\sqrt{2}$.'],
     ('plus grand carré parfait', ['somme sous la racine', 'diviser par 2', 'carré non maximal'])),
    (r'On veut écrire $\dfrac{5}{\sqrt{3}}$ sans racine carrée au dénominateur. Par quoi commencer ?',
     r'multiplier le numérateur et le dénominateur par $\sqrt{3}$',
     [r'multiplier seulement le dénominateur par $\sqrt{3}$',
      r'élever le numérateur et le dénominateur au carré',
      r'multiplier le numérateur et le dénominateur par $3$'],
     [r'On ne change pas une fraction en multipliant son numérateur **et** son dénominateur par'
      r' le même nombre non nul, et $\sqrt{3}\times\sqrt{3}=3$.',
      r'$\dfrac{5}{\sqrt{3}}=\dfrac{5\sqrt{3}}{\sqrt{3}\times\sqrt{3}}=' + PRIM
      + r'{\dfrac{5\sqrt{3}}{3}}$.'],
     ('multiplier haut et bas par √3', ['dénominateur seul', 'au carré', 'par 3'])),
    (r'On veut écrire $\dfrac{1}{\sqrt{5}-2}$ sans racine carrée au dénominateur. Par quoi'
     r' commencer ?',
     r'multiplier le numérateur et le dénominateur par $\sqrt{5}+2$',
     [r'multiplier le numérateur et le dénominateur par $\sqrt{5}-2$',
      r'multiplier le numérateur et le dénominateur par $\sqrt{5}$',
      r'écrire $\dfrac{1}{\sqrt{5}}-\dfrac{1}{2}$'],
     [r'$(\sqrt{5}-2)(\sqrt{5}+2)=\left(\sqrt{5}\right)^2-2^2=5-4=1$ : l\'identité'
      r' $(a-b)(a+b)=a^2-b^2$ fait disparaître la racine.',
      r'$\dfrac{1}{\sqrt{5}-2}=\dfrac{\sqrt{5}+2}{1}=' + PRIM + r'{\sqrt{5}+2}$.'],
     ('par √5 + 2', ['par √5 − 2', 'par √5', 'couper la fraction'])),
    (r'On sait que $x<3$. On veut écrire $\sqrt{(x-3)^2}$ sans racine carrée. Par quoi commencer ?',
     r'écrire $\sqrt{(x-3)^2}=|x-3|$, puis regarder le signe de $x-3$',
     [r'simplifier la racine et le carré : $\sqrt{(x-3)^2}=x-3$',
      r'développer : $\sqrt{x^2-6x+9}=x-3$',
      r'écrire $\sqrt{(x-3)^2}=\sqrt{x^2}-\sqrt{9}=x-3$'],
     [r'Pour tout réel $a$, $\sqrt{a^2}=|a|$ : la racine carrée est positive.',
      r'Comme $x<3$, $x-3<0$, donc $\sqrt{(x-3)^2}=|x-3|=' + PRIM + r'{3-x}$.'],
     ('valeur absolue', ['simplifier', 'développer', 'racine d\'une différence']))],
    'Que dit la règle $\\sqrt{ab}=\\sqrt{a}\\sqrt{b}$, ou $\\sqrt{a^2}=|a|$ ? Quel nombre, multiplié'
    ' par lui-même ou par un autre, fait disparaître la racine ?')
ajouter('M2-methode-racines-carrees', modele(
    'Méthode : réduire une racine, l\'ôter du dénominateur', N_RAC_T, '2-271', 2, V_M2, S_M2,
    'Choisir la démarche : plus grand carré parfait, multiplier haut et bas par √3 ou par √5 + 2,'
    ' √((x − 3)²) = |x − 3| (pièges : √(a + b) = √a + √b, dénominateur seul, x − 3 toujours)',
    delay=45))


# =============================================================================================
# C. Développer et réduire · Cours
# =============================================================================================

ajouter('C2-cours-carte-identites-remarquables', modele(
    'Cours : les identités remarquables, (a + b + c)² et (a + b)³', N_IDR, '2-284', 1,
    [carte_v(r'Développe $(a+b)^2$, $(a-b)^2$, $(a+b)(a-b)$. Et $(a+b+c)^2$, $(a+b)^3$ ?',
             [r'$(a+b)^2=a^2+2ab+b^2$ ; $(a-b)^2=a^2-2ab+b^2$ ; $(a+b)(a-b)=a^2-b^2$. Lues de'
              r' droite à gauche, elles servent à **factoriser**.',
              r'$(a+b+c)^2=a^2+b^2+c^2+2ab+2ac+2bc$ : les trois carrés et les trois doubles'
              r' produits.',
              r'$(a+b)^3=(a+b)(a+b)^2=a^3+3a^2b+3ab^2+b^3$.',
              r'Un carré ne change pas quand on change le signe : $(-a-b)^2=(a+b)^2$ et'
              r' $(b-a)^2=(a-b)^2$.'],
             'Pense au carré de côté $a+b$ découpé en quatre morceaux.')],
    [], 'Carte de cours : (a ± b)², (a + b)(a − b) dans les deux sens, (a + b + c)², (a + b)³,'
    ' (−a − b)² = (a + b)²', carte=True))

V_C3, S_C3 = serie_vf([
    (r'Pour tous réels $a$ et $b$ : $(a+b)^2=a^2+b^2$.', False,
     [r'$(a+b)^2=a^2+2ab+b^2$ : il manque le double produit $2ab$.',
      r'Contre-exemple : $(1+1)^2=4$, mais $1^2+1^2=2$.']),
    (r'Pour tous réels $a$ et $b$ : $(a-b)^2=(b-a)^2$.', True,
     [r'$b-a=-(a-b)$, et un nombre et son opposé ont le même carré.',
      r'Les deux valent $a^2-2ab+b^2$.']),
    (r'Pour tout réel $x$ : $-(x+2)^2=-x^2-4x-4$.', True,
     [r'$(x+2)^2=x^2+4x+4$, puis le signe $-$ change le signe de chaque terme.',
      r'$-(x+2)^2=-\left(x^2+4x+4\right)=-x^2-4x-4$.']),
    (r'Pour tout réel $x$ : $(2x)^3=6x^3$.', False,
     [r'$(2x)^3=2^3\times x^3=8x^3$ : on élève **chaque facteur** au cube.',
      r'Contre-exemple : $x=1$ donne $(2\times1)^3=8$, et non $6$.']),
    (r'Une fois développé et réduit, $(a+b+c)^2$ a six termes.', True,
     [r'$(a+b+c)^2=a^2+b^2+c^2+2ab+2ac+2bc$.',
      r'Trois carrés et trois doubles produits : six termes.'])],
    'Développe, ou essaie avec des nombres simples ($a=1$, $b=1$, $x=1$).')
ajouter('C3-cours-vrai-faux-developper', modele(
    'Cours : vrai ou faux sur les identités et les puissances d\'une expression', N_LIT, '2-262', 1,
    V_C3, S_C3,
    'Vrai ou faux : (a + b)² ≠ a² + b², (a − b)² = (b − a)², −(x + 2)², (2x)³ = 8x³, six termes'
    ' dans (a + b + c)²'))


# =============================================================================================
# D. Factoriser · Méthodes, 2-262
# =============================================================================================

F_DIFF = r'reconnaître une différence de deux carrés $a^2-b^2=(a-b)(a+b)$'
F_COMM = r'mettre en facteur un facteur commun'
F_CARRE = r'reconnaître $a^2-2ab+b^2=(a-b)^2$'
F_DEV = r'développer d\'abord'
F_NON = r'aucune : elle ne se factorise pas avec ces outils'


def m3(expr, bonne, steps, juste, autres, erreurs):
    return (r'On veut factoriser $' + expr + r'$. Quelle démarche choisir ?', bonne, autres, steps,
            (juste, erreurs))


V_M3, S_M3 = serie_choix([
    m3(r'x^2-49', F_DIFF,
       [r'$49=7^2$ : c\'est une différence de deux carrés.',
        r'$x^2-49=x^2-7^2=' + PRIM + r'{(x-7)(x+7)}$.'],
       'différence de carrés', [F_COMM + r' : $x$', F_CARRE, F_DEV],
       ['facteur x', '(a − b)²', 'développer']),
    m3(r'(2x+1)^2-9', F_DIFF + r', avec $a=2x+1$ et $b=3$',
       [r'$9=3^2$ et $(2x+1)^2$ est un carré : c\'est $a^2-b^2$ avec $a=2x+1$, $b=3$.',
        r'$(2x+1)^2-9=(2x+1-3)(2x+1+3)=' + PRIM + r'{(2x-2)(2x+4)}$.'],
       'différence de carrés', [F_DEV, F_COMM + r' : $(2x+1)$', F_CARRE],
       ['développer', 'facteur (2x + 1)', '(a − b)²']),
    m3(r'3x^2+6x', F_COMM + r' : $3x$',
       [r'$3x^2=3x\times x$ et $6x=3x\times2$ : $3x$ est un facteur commun.',
        r'$3x^2+6x=' + PRIM + r'{3x(x+2)}$.'],
       'facteur commun 3x', [F_COMM + r' : $x$ seulement', F_DIFF, F_NON],
       ['facteur x seul', 'différence de carrés', 'pas factorisable']),
    m3(r'(x+1)(x-2)+3x(x+1)', F_COMM + r' : $(x+1)$',
       [r'$(x+1)$ apparaît dans les deux termes : c\'est le facteur commun.',
        r'$(x+1)(x-2)+3x(x+1)=(x+1)\left[(x-2)+3x\right]=' + PRIM + r'{(x+1)(4x-2)}$.'],
       'facteur commun (x + 1)', [F_DEV, F_COMM + r' : $x$', F_DIFF],
       ['développer', 'facteur x', 'différence de carrés']),
    m3(r'x^2+1', F_NON,
       [r'Pas de facteur commun ; une **somme** de deux carrés n\'est pas une identité remarquable.',
        r'$x^2+1$ ne se factorise pas avec ces outils.'],
       'pas factorisable', [F_DIFF, F_COMM + r' : $x$', r'reconnaître $(x+1)^2$'],
       ['différence de carrés', 'facteur x', '(x + 1)²'])],
    'Y a-t-il un facteur dans chaque terme ? Sinon, reconnais-tu une identité remarquable ?')
ajouter('M3-methode-choisir-comment-factoriser', modele(
    'Méthode : facteur commun ou identité remarquable pour factoriser', N_LIT, '2-262', 2, V_M3,
    S_M3,
    'Choisir la démarche : a² − b² (x² − 49, (2x + 1)² − 9), facteur commun (3x, (x + 1)), pas'
    ' factorisable (x² + 1) (pièges : facteur x seul, développer, (a − b)²)', delay=45))


# =============================================================================================
# E. Expressions fractionnaires · Cours et Méthodes, 2-272
# =============================================================================================

ajouter('C4-cours-carte-calculer-avec-des-quotients', modele(
    'Cours : calculer avec des quotients', N_FRAC, '2-272', 1,
    [carte_v(r'Comment écrire en un seul quotient $\dfrac{a}{b}+\dfrac{c}{d}$,'
             r' $\dfrac{a}{b}\times\dfrac{c}{d}$, $\dfrac{a}{b}\div\dfrac{c}{d}$ ? Que peut-on'
             r' simplifier ?',
             [r'Somme : même dénominateur, $\dfrac{a}{b}+\dfrac{c}{d}=\dfrac{ad+bc}{bd}$ ; et'
              r' $\dfrac{a}{b}+\dfrac{c}{b}=\dfrac{a+c}{b}$.',
              r'Produit : $\dfrac{a}{b}\times\dfrac{c}{d}=\dfrac{ac}{bd}$. Quotient : diviser, c\'est'
              r' multiplier par l\'inverse, $\dfrac{a}{b}\div\dfrac{c}{d}=\dfrac{a}{b}\times\dfrac{d}{c}$.',
              r'Un nombre devient un quotient : $1+\dfrac{k}{x}=\dfrac{x}{x}+\dfrac{k}{x}='
              r'\dfrac{x+k}{x}$.',
              r'On simplifie des **facteurs**, jamais des termes : $\dfrac{2x}{2y}=\dfrac{x}{y}$, mais'
              r' $\dfrac{x+3}{x+5}\neq\dfrac{3}{5}$.'],
             'Pense aux règles des fractions de nombres : elles valent pour les lettres.')],
    [], 'Carte de cours : somme (même dénominateur), produit, quotient (inverse), 1 + k/x, simplifier'
    ' des facteurs et non des termes', carte=True))

V_C5, S_C5 = serie_vf([
    (r'Pour tout réel $x\neq-5$ : $\dfrac{x+3}{x+5}=\dfrac{3}{5}$.', False,
     [r'On ne simplifie pas des **termes** : $x$ n\'est pas un facteur du numérateur et du'
      r' dénominateur.',
      r'Contre-exemple : $x=1$ donne $\dfrac{4}{6}=\dfrac{2}{3}\neq\dfrac{3}{5}$.']),
    (r'Pour tous réels $a$ et $b$ non nuls avec $a+b\neq0$ :'
     r' $\dfrac{1}{a}+\dfrac{1}{b}=\dfrac{1}{a+b}$.', False,
     [r'$\dfrac{1}{a}+\dfrac{1}{b}=\dfrac{b+a}{ab}$ : on met au même dénominateur.',
      r'Contre-exemple : $a=b=1$ donne $1+1=2$, mais $\dfrac{1}{2}$.']),
    (r'Pour tous réels $x$ et $y$ non nuls : $\dfrac{2x}{2y}=\dfrac{x}{y}$.', True,
     [r'$2$ est un **facteur** du numérateur et du dénominateur : on peut le simplifier.',
      r'$\dfrac{2x}{2y}=\dfrac{2\times x}{2\times y}=\dfrac{x}{y}$.']),
    (r'Pour tous réels $a$, $b$, $c$ non nuls : $\dfrac{\dfrac{a}{b}}{c}=\dfrac{a}{bc}$.', True,
     [r'Diviser par $c$, c\'est multiplier par $\dfrac{1}{c}$.',
      r'$\dfrac{a}{b}\times\dfrac{1}{c}=\dfrac{a}{bc}$.']),
    (r'Pour tous réels $a$, $c$ et tout réel $b$ non nul : $\dfrac{a}{b}+\dfrac{c}{b}=\dfrac{a+c}{b}$.',
     True,
     [r'Les deux quotients ont le même dénominateur $b$.',
      r'On ajoute les numérateurs et on garde le dénominateur : $\dfrac{a+c}{b}$.'])],
    'Essaie avec des nombres simples ($x=1$, $a=b=1$) ; on ne simplifie que des facteurs.')
ajouter('C5-cours-vrai-faux-quotients', modele(
    'Cours : vrai ou faux sur les calculs avec des quotients', N_FRAC, '2-272', 1, V_C5, S_C5,
    'Vrai ou faux : (x + 3)/(x + 5) ≠ 3/5, 1/a + 1/b ≠ 1/(a + b), 2x/(2y) = x/y, (a/b)/c = a/(bc),'
    ' a/b + c/b = (a + c)/b'))

V_M4, S_M4 = serie_choix([
    (r'Pour $x\neq0$, on veut écrire $\dfrac{3}{x}+\dfrac{1}{2x}$ en un seul quotient. Par quoi'
     r' commencer ?',
     r'mettre au même dénominateur $2x$ : $\dfrac{3}{x}=\dfrac{6}{2x}$',
     [r'ajouter les numérateurs et les dénominateurs : $\dfrac{4}{3x}$',
      r'mettre au même dénominateur $2x^2$',
      r'ajouter les numérateurs et garder $2x$ : $\dfrac{4}{2x}$'],
     [r'On ajoute deux quotients de **même dénominateur** ; $2x$ est un multiple de $x$.',
      r'$\dfrac{6}{2x}+\dfrac{1}{2x}=' + PRIM + r'{\dfrac{7}{2x}}$.'],
     ('dénominateur 2x', ['tout additionner', 'dénominateur 2x²', 'numérateurs seuls'])),
    (r'Pour $x\neq0$, on veut écrire $\dfrac{2}{x}\div\dfrac{4}{x^2}$ en un seul quotient. Par'
     r' quoi commencer ?',
     r'multiplier $\dfrac{2}{x}$ par l\'inverse de $\dfrac{4}{x^2}$, c\'est-à-dire $\dfrac{x^2}{4}$',
     [r'diviser les numérateurs et les dénominateurs : $\dfrac{2\div4}{x\div x^2}$',
      r'mettre au même dénominateur $x^2$',
      r'multiplier par l\'inverse de $\dfrac{2}{x}$'],
     [r'Diviser par un quotient, c\'est multiplier par son **inverse**.',
      r'$\dfrac{2}{x}\times\dfrac{x^2}{4}=\dfrac{2x^2}{4x}=' + PRIM + r'{\dfrac{x}{2}}$.'],
     ('multiplier par l\'inverse', ['diviser terme à terme', 'même dénominateur',
                                    'inverse de la première'])),
    (r'Pour $x\neq0$, on veut écrire $1+\dfrac{3}{x}$ en un seul quotient. Par quoi commencer ?',
     r'écrire $1=\dfrac{x}{x}$',
     [r'ajouter $1$ au numérateur : $\dfrac{4}{x}$',
      r'écrire $1=\dfrac{1}{1}$ et ajouter : $\dfrac{4}{x+1}$',
      r'multiplier : $1\times\dfrac{3}{x}=\dfrac{3}{x}$'],
     [r'Pour ajouter un nombre et un quotient, on écrit le nombre avec le même dénominateur.',
      r'$1+\dfrac{3}{x}=\dfrac{x}{x}+\dfrac{3}{x}=' + PRIM + r'{\dfrac{x+3}{x}}$.'],
     ('1 = x/x', ['1 au numérateur', 'tout additionner', 'multiplier'])),
    (r'Pour $x\neq0$ et $x\neq1$, on veut écrire $\dfrac{2}{x-1}-\dfrac{1}{x}$ en un seul quotient.'
     r' Par quoi commencer ?',
     r'mettre au même dénominateur $x(x-1)$',
     [r'soustraire les numérateurs et les dénominateurs : $\dfrac{1}{-1}$',
      r'simplifier les $x$ : $\dfrac{2}{-1}-\dfrac{1}{1}$',
      r'mettre au même dénominateur $x^2$'],
     [r'Les dénominateurs $x-1$ et $x$ n\'ont pas de facteur commun : le dénominateur commun est'
      r' leur produit.',
      r'$\dfrac{2x}{x(x-1)}-\dfrac{x-1}{x(x-1)}=' + PRIM + r'{\dfrac{x+1}{x(x-1)}}$.'],
     ('dénominateur x(x − 1)', ['tout soustraire', 'simplifier des termes', 'dénominateur x²']))],
    'Somme : quel dénominateur commun ? Quotient : par quoi multiplier ? Un nombre seul : comment'
    ' l\'écrire en quotient ?')
ajouter('M4-methode-ecrire-en-un-seul-quotient', modele(
    'Méthode : écrire une expression en un seul quotient, par quoi commencer', N_FRAC, '2-272', 2,
    V_M4, S_M4,
    'Choisir la démarche : dénominateur commun 2x ou x(x − 1), multiplier par l\'inverse, 1 = x/x'
    ' (pièges : additionner numérateurs et dénominateurs, simplifier des termes, x²)', delay=45))


# =============================================================================================
# F. Formules : isoler une variable · Méthodes, 2-273
# =============================================================================================

V_M5, S_M5 = serie_choix([
    (r'Dans la loi d\'Ohm $U=RI$, on veut exprimer $I$ en fonction de $U$ et de $R$. Quelle'
     r' démarche ?',
     r'diviser les deux membres par $R$',
     [r'soustraire $R$ aux deux membres',
      r'multiplier les deux membres par $R$',
      r'diviser les deux membres par $U$'],
     [r'$I$ est multiplié par $R$ : on fait l\'opération inverse, diviser par $R$ ($R\neq0$).',
      r'$U=RI$ donne ' + p(r'I=\dfrac{U}{R}') + '.'],
     ('diviser par R', ['soustraire R', 'multiplier par R', 'diviser par U'])),
    (r'Le volume d\'un cylindre est $V=\pi r^2h$. On veut exprimer $h$ en fonction de $V$ et de'
     r' $r$. Quelle démarche ?',
     r'diviser les deux membres par $\pi r^2$',
     [r'soustraire $\pi r^2$ aux deux membres',
      r'diviser les deux membres par $\pi$, puis prendre la racine carrée',
      r'diviser les deux membres par $2\pi r$'],
     [r'$h$ est multiplié par $\pi r^2$ : on divise par $\pi r^2$ (non nul).',
      r'$V=\pi r^2h$ donne ' + p(r'h=\dfrac{V}{\pi r^2}') + '.'],
     ('diviser par πr²', ['soustraire πr²', 'racine carrée', 'diviser par 2πr'])),
    (r'On passe des degrés Celsius aux degrés Fahrenheit par $F=1{,}8C+32$. On veut exprimer $C$'
     r' en fonction de $F$. Quelle démarche ?',
     r'soustraire $32$ aux deux membres, puis diviser par $1{,}8$',
     [r'diviser les deux membres par $1{,}8$, puis soustraire $32$',
      r'soustraire $32$, puis multiplier par $1{,}8$',
      r'soustraire $1{,}8$, puis soustraire $32$'],
     [r'On défait les opérations dans l\'ordre inverse : la dernière faite sur $C$ est « $+32$ ».',
      r'$F-32=1{,}8C$, donc ' + p(r'C=\dfrac{F-32}{1{,}8}') + '.'],
     ('soustraire puis diviser', ['diviser puis soustraire', 'multiplier par 1,8',
                                  'soustraire 1,8'])),
    (r'L\'aire d\'un disque de rayon $r$ est $S=\pi r^2$. On veut exprimer $r$ en fonction de $S$.'
     r' Quelle démarche ?',
     r'diviser les deux membres par $\pi$, puis prendre la racine carrée ($r>0$)',
     [r'diviser les deux membres par $\pi$, et s\'arrêter là',
      r'diviser les deux membres par $2\pi$',
      r'prendre la racine carrée, puis soustraire $\pi$'],
     [r'$r^2=\dfrac{S}{\pi}$ ; un rayon est positif, donc $r$ est la racine carrée de ce nombre.',
      r'$S=\pi r^2$ donne ' + p(r'r=\sqrt{\dfrac{S}{\pi}}') + '.'],
     ('diviser par π puis racine', ['racine oubliée', 'diviser par 2π', 'soustraire π']))],
    'Quelles opérations subit la lettre cherchée, et dans quel ordre ? On les défait dans l\'ordre'
    ' inverse.')
ajouter('M5-methode-isoler-une-grandeur', modele(
    'Méthode : isoler une grandeur dans une formule, quelles opérations', N_ISOL, '2-273', 2,
    V_M5, S_M5,
    'Choisir la démarche : diviser par R, par πr², soustraire 32 puis diviser par 1,8, diviser par'
    ' π puis racine (pièges : ordre inversé, soustraire, racine oubliée)', delay=45))


# =============================================================================================
# G. Choisir la forme adaptée · Méthodes, 2-275
# =============================================================================================

F_INTRO = (r'Pour tout réel $x$, $f(x)=(x-2)(x+3)$ (forme factorisée)'
           r' $=x^2+x-6$ (forme développée réduite). ')
FORMES = [r'la forme développée réduite', r'la forme factorisée']
PIEGE_F = r'il faut toujours développer d\'abord'


def m6(but, bonne, steps, juste, erreurs):
    autre = FORMES[1] if bonne == FORMES[0] else FORMES[0]
    return (F_INTRO + 'Pour ' + but + r', quelle forme utiliser ?', bonne,
            [autre, PIEGE_F, r'les deux sont aussi commodes'], steps, (juste, erreurs))


V_M6, S_M6 = serie_choix([
    m6(r'calculer $f(0)$', FORMES[0],
       [r'Dans la forme développée, $x=0$ annule $x^2$ et $x$ : il reste le terme constant.',
        r'$f(0)=' + PRIM + r'{-6}$.'],
       'développée', ['factorisée', 'développer d\'abord', 'les deux']),
    m6(r'résoudre $f(x)=0$', FORMES[1],
       [r'Un produit est nul si et seulement si l\'un de ses facteurs est nul.',
        r'$(x-2)(x+3)=0$ donne $x=2$ ou $x=-3$ : ' + p(r'S=\{-3;2\}') + '.'],
       'factorisée', ['développée', 'développer d\'abord', 'les deux']),
    m6(r'résoudre $f(x)=-6$', FORMES[0],
       [r'Avec la forme développée, $x^2+x-6=-6$ devient $x^2+x=0$.',
        r'$x(x+1)=0$ donne ' + p(r'S=\{-1;0\}') + r'. La forme factorisée ne sert pas : le'
        r' second membre n\'est pas $0$.'],
       'développée', ['factorisée', 'développer d\'abord', 'les deux']),
    m6(r'calculer $f(-3)$', FORMES[1],
       [r'Dans la forme factorisée, $x=-3$ annule le facteur $x+3$.',
        r'$f(-3)=(-3-2)\times0=' + PRIM + r'{0}$, sans autre calcul.'],
       'factorisée', ['développée', 'développer d\'abord', 'les deux'])],
    'Quelle forme rend le calcul immédiat : un terme qui reste seul, ou un facteur qui s\'annule ?')
ajouter('M6-methode-choisir-la-forme', modele(
    'Méthode : forme développée ou factorisée, laquelle choisir', N_LIT, '2-275', 2, V_M6, S_M6,
    'Choisir la forme : f(0) et f(x) = −6 → développée, f(x) = 0 et f(−3) → factorisée (pièges :'
    ' toujours développer, les deux aussi commodes)', delay=45))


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
