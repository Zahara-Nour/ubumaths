"""Écrit les 11 modèles neufs du chantier series-tcomp-integration (Terminale maths complémentaires,
chapitre Intégration) dans scripts/questions/tcomp-series-integration/.

Phase 0 : docs/wip/series-tcomp-integration-progress.md, section « Lot des modèles : phase 0 », W1 à W11.

Formes : Cours = cartes (`courseCard`, modèle à part) ou choix simple ; Méthodes = choix simple de la démarche,
sans calcul ; Problème (W11) = une case à écriture par variation, trois erreurs prévues par case (valeurs fixes,
calculées et comparées ici : aucune erreur n'égale la bonne réponse ni une autre erreur). Les choix n'ont pas
d'erreur prévue : le piège de chaque option est dit dans la correction. Un coup de pouce par variation.

Usage : python3 docs/wip/questions/series-tcomp-integration.py scripts/questions/tcomp-series-integration
"""
import json
import math
import os
import sys

DOSSIER = sys.argv[1]

# ---------------------------------------------------------------------------------------------
# Briques (comme docs/wip/questions/series-tcomp-equa-diff.py)
# ---------------------------------------------------------------------------------------------

# Messages d'erreur tels que la résolution les réécrit (sortie « obtenu » de question:specs) : les specs
# attendent cette forme.
REECRIT = {
 "Tu as calculé l'aire sous la courbe de Lorenz seule. L'indice mesure l'aire entre la droite d'égalité $y=x$ et la courbe de Lorenz, puis la double.": "Tu as calculé l'aire sous la courbe de Lorenz seule. L'indice mesure l'aire entre la droite d'égalité $y = x$ et la courbe de Lorenz, puis la double.",
 "Le facteur $2$ multiplie toute l'intégrale : il double aussi l'aire sous la courbe de Lorenz, pas seulement celle sous la droite $y=x$.": "Le facteur $2$ multiplie toute l'intégrale : il double aussi l'aire sous la courbe de Lorenz, pas seulement celle sous la droite $y = x$.",
}


def spec(desc, vi, answers, status, variables=None, message=None, violations=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = REECRIT.get(message, message)
    if violations:
        expected['constraintViolations'] = violations
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, shared=None, delay=30, options=None):
    opts = dict(options or {})
    if cours:
        opts['courseQuestion'] = True
    if carte:
        opts['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['T_COMP'], 'level': level, 'delay': delay,
         'status': 'draft'}
    if opts:
        m['options'] = opts
    m.update({'shared': shared or {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(enonce, blanks, steps, hint):
    return {'statement': enonce, 'variables': [], 'conditions': [], 'blanks': blanks,
            'correction': {'steps': steps}, 'hint': hint}


def specs_choix(vi, juste, erreurs):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect'))
    return out


def distinctes(nom, juste, erreurs):
    """Garde : aucune erreur prévue n'égale la bonne réponse, ni une autre erreur."""
    valeurs = [juste] + erreurs
    for i, a in enumerate(valeurs):
        for b in valeurs[i + 1:]:
            assert abs(a - b) > 1e-9, f'{nom} : deux réponses égales ({a})'


def arr(x, n):
    """Arrondi à 10^-n, écrit avec un point (réponse attendue) et avec une virgule (specs)."""
    s = f'{round(x + 1e-12, n):.{n}f}'
    if n > 0:
        s = s.rstrip('0').rstrip('.')
    return s, s.replace('.', '{,}')


N_AIRE_ALG = 'Intégration > Intégrale et aire > aire algébrique'
N_CHASLES = "Intégration > Calcul d'intégrales > relation de Chasles"
N_POSITIV = "Intégration > Calcul d'intégrales > positivité et inégalités"
N_RECT = "Intégration > Calcul d'intégrales > méthode des rectangles"
N_PRIM = "Intégration > Calcul d'intégrales > par une primitive"
N_ENTRE = 'Intégration > Intégrale et aire > aire entre deux courbes'
N_FINT = "Intégration > Fonction intégrale > dérivée d'une fonction intégrale"
N_MOY = 'Intégration > Valeur moyenne'
N_AIRE = 'Intégration > Intégrale et aire'

MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


P0 = r'\textcolor{{{color:primary.0}}}{'
I_AB = r'\displaystyle\int_a^b f(x)\,\mathrm{d}x'

# =============================================================================================
# W1 — Carte : l'intégrale, une aire
# =============================================================================================

VERSO_W1 = [
    r"$f$ est une fonction continue et **positive** sur $[a;b]$. L'intégrale $" + I_AB + r"$ est l'**aire**,"
    r" en unités d'aire (u.a.), du domaine compris entre la courbe de $f$, l'axe des abscisses et les droites"
    r" d'équations $x=a$ et $x=b$.",
    r"L'unité d'aire est l'aire du rectangle construit sur les unités des deux axes : avec $2$ cm en"
    r" abscisse et $1$ cm en ordonnée, $1$ u.a. $=2$ cm².",
    r"La variable est **muette** : $\displaystyle\int_a^b f(x)\,\mathrm{d}x=\int_a^b f(t)\,\mathrm{d}t$."
    r" Le résultat est un **nombre**, il ne dépend pas de $x$.",
    r"Si $f$ est de signe quelconque, $" + I_AB + r"$ est l'**aire algébrique** : les aires au-dessus de"
    r" l'axe des abscisses comptent positivement, celles en dessous **négativement**.",
    r"Exemple : $f(x)=x-1$ sur $[0;3]$. Le triangle sous l'axe ($[0;1]$) a pour aire $0{,}5$, celui au-dessus"
    r" ($[1;3]$) a pour aire $2$ : $\displaystyle\int_0^3(x-1)\,\mathrm{d}x=2-0{,}5=1{,}5$."]
ajouter('W1-cours-carte-l-integrale-une-aire', modele(
    "Cours : l'intégrale, une aire (carte)", N_AIRE_ALG, 'TCOMP-266', 1,
    [carte_v(r"$f$ est continue et positive sur $[a;b]$. Que représente $" + I_AB + r"$ ? En quelle unité ?"
             r" Que devient-elle si $f$ change de signe ?", VERSO_W1,
             "Dessine la courbe et hachure le domaine sous la courbe."),
     carte_v(r"Que vaut $\displaystyle\int_0^3(x-1)\,\mathrm{d}x$, lue comme une aire algébrique ? Pourquoi"
             r" peut-on écrire aussi $\displaystyle\int_0^3(t-1)\,\mathrm{d}t$ ?", VERSO_W1,
             "Trace la droite y = x − 1 : deux triangles, un de chaque côté de l'axe.")],
    [], "Carte de cours : intégrale d'une fonction positive = aire sous la courbe en u.a. ; unité d'aire ;"
    " variable muette ; signe quelconque : aire algébrique, exemple x − 1 sur [0 ; 3]", cours=True, carte=True))

# =============================================================================================
# W2 — Cours : intégrale et aire (choix simple)
# =============================================================================================

H_W2 = r"Pense à l'aire du domaine entre la courbe et l'axe des abscisses, comptée avec un signe."
ajouter('W2-cours-integrale-et-aire-choix', modele(
    'Cours : intégrale et aire (choix)', N_AIRE_ALG, 'TCOMP-271', 1,
    [choix(r"$f$ est une fonction continue et positive sur $[a;b]$. L'intégrale $" + I_AB + r"$ est :",
           r"l'aire, en u.a., du domaine entre la courbe de $f$, l'axe des abscisses et les droites $x=a$"
           r" et $x=b$",
           [r"la longueur de la courbe de $f$ entre $a$ et $b$",
            r"$f(b)-f(a)$",
            r"l'aire du rectangle de largeur $b-a$ et de hauteur $f(b)$"],
           [r"Pour $f$ continue et positive, $" + I_AB + r"$ est l'aire sous la courbe, en unités d'aire.",
            r"$f(b)-f(a)$ est la variation de $f$, pas une aire ; le rectangle de hauteur $f(b)$ n'est qu'une"
            r" approximation, juste seulement si $f$ est constante."], H_W2),
     choix(r"Dans un repère orthogonal, l'unité vaut $2$ cm sur l'axe des abscisses et $1$ cm sur l'axe des"
           r" ordonnées. Une unité d'aire (u.a.) vaut :",
           r"$2$ cm²",
           [r"$3$ cm²", r"$1$ cm²", r"$4$ cm²"],
           [r"L'unité d'aire est l'aire du rectangle de côtés $2$ cm et $1$ cm : $2\times1=2$ cm².",
            r"$3$ cm² additionne les côtés au lieu de les multiplier ; $4$ cm² prend $2$ cm sur les deux"
            r" axes."], r"Dessine le rectangle construit sur les deux unités."),
     choix(r"$f$ est une fonction continue et **négative** sur $[a;b]$, avec $a<b$. L'intégrale $" + I_AB
           + r"$ est :",
           r"négative : c'est l'opposé de l'aire du domaine entre la courbe et l'axe des abscisses",
           [r"positive : c'est l'aire du domaine entre la courbe et l'axe des abscisses",
            r"nulle",
            r"impossible à définir, car une aire est toujours positive"],
           [r"Les aires sous l'axe des abscisses comptent négativement : $" + I_AB + r"=-\mathcal{A}$, où"
            r" $\mathcal{A}$ est l'aire du domaine.",
            r"Le piège : confondre l'intégrale (aire algébrique, avec un signe) et l'aire (toujours"
            r" positive)."], H_W2),
     choix(r"$f$ est une fonction continue sur $[1;3]$. Que peut-on dire de $\displaystyle\int_1^3 f(x)\,"
           r"\mathrm{d}x$ et de $\displaystyle\int_1^3 f(t)\,\mathrm{d}t$ ?",
           r"elles sont égales : la variable d'intégration est muette",
           [r"elles ne sont égales que si $f$ est positive",
            r"la première dépend de $x$, la seconde de $t$",
            r"elles sont opposées"],
           [r"Les deux désignent la même aire algébrique, un **nombre** : le nom de la variable ne change"
            r" rien.",
            r"Le piège : croire que le résultat dépend de $x$. Une intégrale entre deux nombres est un"
            r" nombre."], r"Le résultat d'une intégrale entre $1$ et $3$ est-il un nombre ou une fonction ?")],
    specs_choix(0, 'aire sous la courbe', ['longueur de la courbe', 'f(b) − f(a)', 'rectangle f(b)'])
    + specs_choix(1, '2 cm²', ['3 cm²', '1 cm²', '4 cm²'])
    + specs_choix(2, 'opposé de l\'aire', ['aire positive', 'nulle', 'impossible'])
    + specs_choix(3, 'égales', ['si f positive', 'dépendent de x et t', 'opposées']),
    "Choix : intégrale d'une f positive = aire ; u.a. d'un repère 2 cm × 1 cm = 2 cm² ; f négative →"
    " intégrale négative ; variable muette", cours=True, delay=30))

# =============================================================================================
# W3 — Carte : la relation de Chasles
# =============================================================================================

VERSO_W3 = [
    r"$f$ est continue sur un intervalle qui contient $a$, $b$ et $c$. **Relation de Chasles** :"
    r" $\displaystyle\int_a^c f(x)\,\mathrm{d}x=\int_a^b f(x)\,\mathrm{d}x+\int_b^c f(x)\,\mathrm{d}x$.",
    r"Pour $f$ positive et $a<b<c$ : l'aire sur $[a;c]$ est la somme des deux aires côte à côte, sur $[a;b]$"
    r" et sur $[b;c]$.",
    r"$\displaystyle\int_a^a f(x)\,\mathrm{d}x=0$ : un domaine de largeur nulle a une aire nulle.",
    r"$\displaystyle\int_b^a f(x)\,\mathrm{d}x=-\int_a^b f(x)\,\mathrm{d}x$ : échanger les bornes change le"
    r" signe.",
    r"Exemple : si $\displaystyle\int_0^2 f=3$ et $\displaystyle\int_2^5 f=4$, alors"
    r" $\displaystyle\int_0^5 f=7$ et $\displaystyle\int_5^2 f=-4$."]
ajouter('W3-cours-carte-relation-de-chasles', modele(
    'Cours : la relation de Chasles pour les intégrales (carte)', N_CHASLES, 'TCOMP-267', 1,
    [carte_v(r"Énonce la relation de Chasles pour les intégrales. Que valent $\displaystyle\int_a^a f(x)\,"
             r"\mathrm{d}x$ et $\displaystyle\int_b^a f(x)\,\mathrm{d}x$ ?", VERSO_W3,
             "Pense à deux aires posées côte à côte."),
     carte_v(r"On sait que $\displaystyle\int_0^2 f(x)\,\mathrm{d}x=3$ et $\displaystyle\int_2^5 f(x)\,"
             r"\mathrm{d}x=4$. Que valent $\displaystyle\int_0^5 f(x)\,\mathrm{d}x$ et"
             r" $\displaystyle\int_5^2 f(x)\,\mathrm{d}x$ ?", VERSO_W3,
             "Découpe [0 ; 5] en [0 ; 2] et [2 ; 5].")],
    [], "Carte de cours : relation de Chasles, deux aires côte à côte, intégrale de a à a nulle, bornes"
    " échangées = opposé, exemple", cours=True, carte=True))

# =============================================================================================
# W4 — Méthode : valeur exacte ou estimation ?
# =============================================================================================

D_PRIM = r"chercher une primitive $F$ de $f$ et calculer $F(b)-F(a)$"
D_RECT = r"estimer l'intégrale par la méthode des rectangles"
D_CARR = r"compter les carreaux sous la courbe"
D_ENC = r"encadrer l'intégrale avec les valeurs de $f$ aux bornes"
Q_W4 = "\n\nQuelle démarche choisir ?"
H_W4 = "Demande-toi ce que tu connais de f : une formule dont tu sais la primitive, une formule seule, une courbe ?"
ajouter('W4-methode-valeur-exacte-ou-estimation', modele(
    'Méthode : une intégrale, valeur exacte ou estimation ?', N_POSITIV, 'TCOMP-354', 2,
    [choix(r"On veut la valeur exacte de $\displaystyle\int_0^2\left(3x^2+1\right)\mathrm{d}x$." + Q_W4,
           D_PRIM, [D_RECT, D_CARR, D_ENC],
           [r"$x\mapsto x^3+x$ est une primitive connue de $3x^2+1$ : l'intégrale vaut $F(2)-F(0)=10$, valeur"
            r" exacte.",
            r"Les rectangles, les carreaux et l'encadrement ne donnent qu'une valeur approchée ou un"
            r" encadrement."], H_W4),
     choix(r"On veut une valeur approchée de $\displaystyle\int_0^1 e^{-x^2}\,\mathrm{d}x$. On ne connaît"
           r" aucune primitive de $x\mapsto e^{-x^2}$ qui s'écrive avec les fonctions usuelles." + Q_W4,
           D_RECT, [D_PRIM, D_CARR, D_ENC],
           [r"Sans primitive connue, on approche l'intégrale par une somme d'aires de rectangles, de plus en"
            r" plus précise quand leur nombre augmente.",
            r"Le piège : chercher une primitive « à la main » ; on ne dispose ici que de la formule, pas d'une"
            r" courbe sur quadrillage."], H_W4),
     choix(r"$f$ est positive sur $[0;6]$ et n'est connue que par sa courbe, tracée sur un papier quadrillé."
           r" On veut une valeur approchée de $\displaystyle\int_0^6 f(x)\,\mathrm{d}x$." + Q_W4,
           D_CARR, [D_PRIM, D_RECT, D_ENC],
           [r"Sans formule, on lit l'aire sur le dessin : on compte les carreaux entiers sous la courbe, puis"
            r" on estime les morceaux.",
            r"Le piège : chercher une primitive, alors qu'on ne connaît pas l'expression de $f$."], H_W4),
     choix(r"$f$ est croissante sur $[1;3]$, avec $f(1)=2$ et $f(3)=5$. On veut, sans autre calcul, deux"
           r" nombres entre lesquels se trouve $\displaystyle\int_1^3 f(x)\,\mathrm{d}x$." + Q_W4,
           D_ENC, [D_PRIM, D_RECT, D_CARR],
           [r"$f$ croissante : $2\leqslant f(x)\leqslant5$ sur $[1;3]$, donc, par positivité de l'intégrale,"
            r" $2\times2\leqslant\displaystyle\int_1^3 f(x)\,\mathrm{d}x\leqslant5\times2$.",
            r"Le piège : vouloir une primitive, alors qu'on ne connaît pas l'expression de $f$ ; un"
            r" encadrement suffit à la question."], H_W4)],
    specs_choix(0, 'primitive', ['rectangles', 'carreaux', 'encadrer'])
    + specs_choix(1, 'rectangles', ['primitive', 'carreaux', 'encadrer'])
    + specs_choix(2, 'carreaux', ['primitive', 'rectangles', 'encadrer'])
    + specs_choix(3, 'encadrer', ['primitive', 'rectangles', 'carreaux']),
    "Choisir la démarche : primitive connue → F(b) − F(a) ; e^(−x²) → rectangles ; courbe seule → carreaux ;"
    " f croissante, f(a), f(b) connus → encadrer", delay=45))

# =============================================================================================
# W5 — Carte : la méthode des rectangles
# =============================================================================================

VERSO_W5 = [
    r"On partage $[a;b]$ en $n$ intervalles de même largeur $h=\dfrac{b-a}{n}$ ; les points de partage sont"
    r" $x_k=a+kh$, pour $k$ de $0$ à $n$.",
    r"Rectangles **à gauche** : la hauteur est la valeur de $f$ au bord gauche,"
    r" $S_g=h\left(f(x_0)+f(x_1)+\cdots+f(x_{n-1})\right)$.",
    r"Rectangles **à droite** : la hauteur est la valeur au bord droit,"
    r" $S_d=h\left(f(x_1)+f(x_2)+\cdots+f(x_n)\right)$.",
    r"Si $f$ est croissante et positive sur $[a;b]$ : $S_g\leqslant" + I_AB + r"\leqslant S_d$ (l'inverse si $f$"
    r" est décroissante). Plus $n$ est grand, plus l'encadrement est fin.",
    r"Méthode des trapèzes : on prend la moyenne $\dfrac{S_g+S_d}{2}$, en général plus proche de"
    r" l'intégrale.",
    r"Exemple : $f(x)=x^2$ sur $[0;1]$, $n=2$, $h=0{,}5$ : $S_g=0{,}5\times(0+0{,}25)=0{,}125$ et"
    r" $S_d=0{,}5\times(0{,}25+1)=0{,}625$."]
ajouter('W5-cours-carte-methode-des-rectangles', modele(
    'Cours : la méthode des rectangles (carte)', N_RECT, 'TCOMP-270', 1,
    [carte_v(r"Méthode des rectangles avec $n$ rectangles sur $[a;b]$ : quelle est la largeur $h$ ? Que valent"
             r" les sommes à gauche et à droite ? Que peut-on dire si $f$ est croissante ?", VERSO_W5,
             "Dessine trois rectangles sous une courbe croissante."),
     carte_v(r"Pour $f(x)=x^2$ sur $[0;1]$ et $n=2$, calcule les sommes à gauche et à droite. Que vaut la"
             r" méthode des trapèzes ?", VERSO_W5,
             "Ici h = 0,5 ; les points de partage sont 0 ; 0,5 ; 1.")],
    [], "Carte de cours : h = (b − a)/n, x_k = a + kh ; sommes à gauche et à droite ; f croissante :"
    " gauche ⩽ intégrale ⩽ droite ; trapèzes = moyenne des deux ; exemple x² sur [0 ; 1]",
    cours=True, carte=True))

# =============================================================================================
# W6 — Carte : calculer une intégrale avec une primitive
# =============================================================================================

VERSO_W6 = [
    r"Si $f$ est continue sur $[a;b]$ et si $F$ est **une** primitive de $f$ sur $[a;b]$, alors"
    r" $" + I_AB + r"=\Big[F(x)\Big]_a^b=F(b)-F(a)$.",
    r"Toute primitive convient : avec $F+C$, la constante disparaît dans la différence,"
    r" $(F(b)+C)-(F(a)+C)=F(b)-F(a)$.",
    r"L'ordre compte : c'est $F(b)-F(a)$, la borne du haut moins la borne du bas.",
    r"Exemple : $\displaystyle\int_1^3 2x\,\mathrm{d}x=\Big[x^2\Big]_1^3=9-1=8$.",
    r"Exemple : $\displaystyle\int_0^1 e^{x}\,\mathrm{d}x=\Big[e^{x}\Big]_0^1=e-1$ : on n'oublie pas la valeur"
    r" en $0$, qui vaut $1$."]
ajouter('W6-cours-carte-integrale-par-une-primitive', modele(
    'Cours : calculer une intégrale avec une primitive (carte)', N_PRIM, 'TCOMP-273', 1,
    [carte_v(r"Comment calcule-t-on $" + I_AB + r"$ à l'aide d'une primitive ? Le résultat dépend-il de la"
             r" primitive choisie ?", VERSO_W6, "Pense à la notation entre crochets."),
     carte_v(r"Calcule $\displaystyle\int_1^3 2x\,\mathrm{d}x$ et $\displaystyle\int_0^1 e^{x}\,\mathrm{d}x$"
             r" avec une primitive.", VERSO_W6, "Une primitive de 2x est x² ; celle de l'exponentielle est elle-même.")],
    [], "Carte de cours : intégrale = [F(x)] de a à b = F(b) − F(a), toute primitive convient, ordre des"
    " bornes, exemples 2x et eˣ", cours=True, carte=True))

# =============================================================================================
# W7 — Méthode : une aire, quelle intégrale écrire ?
# =============================================================================================

Q_W7 = "\n\nQuelle expression donne cette aire, en unités d'aire ?"
H_W7 = "Une aire est positive : regarde quelle courbe est au-dessus, et le signe de f."
ajouter('W7-methode-une-aire-quelle-integrale', modele(
    'Méthode : une aire, quelle intégrale écrire ?', N_ENTRE, 'TCOMP-279', 2,
    [choix(r"Sur $[a;b]$, la courbe de $f$ est au-dessus de celle de $g$. On cherche l'aire du domaine compris"
           r" entre les deux courbes et les droites $x=a$ et $x=b$." + Q_W7,
           r"$\displaystyle\int_a^b\left(f(x)-g(x)\right)\mathrm{d}x$",
           [r"$\displaystyle\int_a^b\left(g(x)-f(x)\right)\mathrm{d}x$",
            r"$\displaystyle\int_a^b f(x)\,\mathrm{d}x$",
            r"$\displaystyle\int_a^b\left(f(x)+g(x)\right)\mathrm{d}x$"],
           [r"Sur $[a;b]$, $f(x)-g(x)\geqslant0$ : l'aire entre les courbes est"
            r" $\displaystyle\int_a^b\left(f(x)-g(x)\right)\mathrm{d}x$, la courbe du haut moins celle du bas.",
            r"$\displaystyle\int_a^b\left(g(x)-f(x)\right)\mathrm{d}x$ est l'opposé, négatif ; et"
            r" $\displaystyle\int_a^b f(x)\,\mathrm{d}x$ est l'aire sous la seule courbe de $f$."], H_W7),
     choix(r"$f$ est continue et négative sur $[a;b]$. On cherche l'aire du domaine compris entre la courbe"
           r" de $f$, l'axe des abscisses et les droites $x=a$ et $x=b$." + Q_W7,
           r"$-\displaystyle\int_a^b f(x)\,\mathrm{d}x$",
           [r"$\displaystyle\int_a^b f(x)\,\mathrm{d}x$",
            r"$-\displaystyle\int_b^a f(x)\,\mathrm{d}x$",
            r"$f(b)-f(a)$"],
           [r"$f$ est négative, donc $" + I_AB + r"$ est négative : l'aire en est l'opposé.",
            r"Le piège : $-\displaystyle\int_b^a f(x)\,\mathrm{d}x$ ; échanger les bornes change déjà le"
            r" signe, donc cette expression vaut $" + I_AB + r"$, négative."], H_W7),
     choix(r"$f$ est positive sur $[a;c]$ et négative sur $[c;b]$. On cherche l'aire totale du domaine compris"
           r" entre la courbe de $f$, l'axe des abscisses et les droites $x=a$ et $x=b$." + Q_W7,
           r"$\displaystyle\int_a^c f(x)\,\mathrm{d}x-\int_c^b f(x)\,\mathrm{d}x$",
           [r"$\displaystyle\int_a^b f(x)\,\mathrm{d}x$",
            r"$\displaystyle\int_c^b f(x)\,\mathrm{d}x-\int_a^c f(x)\,\mathrm{d}x$",
            r"$\displaystyle\int_a^c f(x)\,\mathrm{d}x$"],
           [r"On découpe en $c$ : sur $[a;c]$ l'aire est $\displaystyle\int_a^c f(x)\,\mathrm{d}x$, sur $[c;b]$"
            r" elle est $-\displaystyle\int_c^b f(x)\,\mathrm{d}x$, puis on additionne.",
            r"Le piège : $" + I_AB + r"$ est l'aire **algébrique** ; la partie sous l'axe s'y retranche au lieu"
            r" de s'ajouter."], H_W7),
     choix(r"Dans un repère orthogonal, l'unité vaut $2$ cm en abscisse et $1$ cm en ordonnée. On a calculé"
           r" $\displaystyle\int_a^b\left(f(x)-g(x)\right)\mathrm{d}x=3{,}5$, où la courbe de $f$ est au-dessus"
           r" de celle de $g$ sur $[a;b]$. L'aire entre les deux courbes vaut :",
           r"$7$ cm²",
           [r"$3{,}5$ cm²", r"$10{,}5$ cm²", r"$14$ cm²"],
           [r"L'intégrale donne l'aire en unités d'aire : $3{,}5$ u.a. Une u.a. vaut $2\times1=2$ cm², donc"
            r" l'aire vaut $3{,}5\times2=7$ cm².",
            r"$3{,}5$ cm² oublie de convertir ; $10{,}5$ cm² multiplie par $2+1$ au lieu de $2\times1$."],
           r"Combien de cm² mesure une unité d'aire ?")],
    specs_choix(0, '∫(f − g)', ['∫(g − f)', '∫f seule', '∫(f + g)'])
    + specs_choix(1, '−∫f', ['∫f', '−∫ de b à a', 'f(b) − f(a)'])
    + specs_choix(2, '∫ de a à c − ∫ de c à b', ['∫ de a à b', 'signes inversés', 'partie positive seule'])
    + specs_choix(3, '7 cm²', ['3,5 cm²', '10,5 cm²', '14 cm²']),
    "Choisir l'intégrale d'une aire : courbe de f au-dessus de g → ∫(f − g) ; f négative → −∫f ; changement de"
    " signe en c → découper ; repère 2 cm × 1 cm → × 2 cm²", delay=45))

# =============================================================================================
# W8 — Carte : la fonction intégrale
# =============================================================================================

VERSO_W8 = [
    r"$f$ est continue sur $[a;b]$. La fonction $F$ définie sur $[a;b]$ par"
    r" $F(x)=\displaystyle\int_a^x f(t)\,\mathrm{d}t$ est dérivable, et $F'=f$.",
    r"$F$ est donc **la primitive de $f$ qui s'annule en $a$** : $F(a)=\displaystyle\int_a^a f(t)\,"
    r"\mathrm{d}t=0$.",
    r"La variable d'intégration est $t$ ; $x$ est la borne du haut. On dérive par rapport à $x$ : $F'(x)=f(x)$,"
    r" sans dériver $f$.",
    r"Si $f$ est positive sur $[a;b]$, alors $F'=f\geqslant0$ : $F$ est **croissante** (l'aire sous la courbe"
    r" grandit quand $x$ avance).",
    r"Exemple : $F(x)=\displaystyle\int_0^x e^{-t^2}\,\mathrm{d}t$ ; $F'(x)=e^{-x^2}>0$, donc $F$ est"
    r" croissante, et $F(0)=0$."]
ajouter('W8-cours-carte-fonction-integrale', modele(
    'Cours : la fonction intégrale (carte)', N_FINT, 'TCOMP-272', 1,
    [carte_v(r"$f$ est continue sur $[a;b]$ et $F(x)=\displaystyle\int_a^x f(t)\,\mathrm{d}t$. Que vaut $F'$ ?"
             r" Que vaut $F(a)$ ? Que dire de $F$ si $f$ est positive ?", VERSO_W8,
             "F est une primitive de f : laquelle ?"),
     carte_v(r"$F(x)=\displaystyle\int_0^x e^{-t^2}\,\mathrm{d}t$. Que vaut $F'(x)$ ? $F(0)$ ? Quel est le sens"
             r" de variation de $F$ ?", VERSO_W8, "On ne cherche pas à calculer l'intégrale.")],
    [], "Carte de cours : F(x) = ∫ de a à x de f(t) dt, F′ = f, F(a) = 0, la primitive qui s'annule en a ;"
    " f positive → F croissante ; exemple", cours=True, carte=True))

# =============================================================================================
# W9 — Cours : la fonction intégrale (choix simple)
# =============================================================================================

F_INT = r"$f$ est continue sur $[a;b]$ et $F$ est définie sur $[a;b]$ par $F(x)=\displaystyle\int_a^x f(t)\,\mathrm{d}t$."
H_W9 = r"$F$ est une primitive de $f$ : laquelle ?"
ajouter('W9-cours-fonction-integrale-choix', modele(
    'Cours : la fonction intégrale (choix)', N_FINT, 'TCOMP-272', 1,
    [choix(F_INT + r" Pour tout $x$ de $[a;b]$, $F'(x)$ vaut :",
           r"$f(x)$",
           [r"$f'(x)$", r"$f(x)-f(a)$", r"$\displaystyle\int_a^x f'(t)\,\mathrm{d}t$"],
           [r"D'après le théorème, $F$ est une primitive de $f$ : $F'(x)=f(x)$.",
            r"Le piège : dériver $f$, ce qui donne $f'(x)$ ; et la borne $a$ ne fait que fixer la constante,"
            r" elle n'apparaît pas dans $F'(x)$."], H_W9),
     choix(F_INT + r" Que vaut $F(a)$ ?",
           r"$0$",
           [r"$f(a)$", r"$1$", r"$a$"],
           [r"$F(a)=\displaystyle\int_a^a f(t)\,\mathrm{d}t=0$ : $F$ est la primitive de $f$ qui s'annule en $a$.",
            r"Le piège : $f(a)$, la valeur de la fonction intégrée, et non l'aire sur un intervalle de largeur"
            r" nulle."], r"Quelle est l'aire d'un domaine de largeur nulle ?"),
     choix(F_INT + r" On sait que $f$ est positive sur $[a;b]$. Alors :",
           r"$F$ est croissante sur $[a;b]$",
           [r"$F$ est décroissante sur $[a;b]$",
            r"$F$ est constante sur $[a;b]$",
            r"$F$ a le même sens de variation que $f$"],
           [r"$F'=f\geqslant0$ sur $[a;b]$ : $F$ est croissante.",
            r"Le piège : lire le sens de variation de $F$ sur celui de $f$. C'est le **signe** de $f$ qui"
            r" donne les variations de $F$."], H_W9)],
    specs_choix(0, 'f(x)', ['f′(x)', 'f(x) − f(a)', '∫ f′'])
    + specs_choix(1, '0', ['f(a)', '1', 'a'])
    + specs_choix(2, 'croissante', ['décroissante', 'constante', 'même sens que f']),
    "Choix : F′(x) = f(x) (pas f′(x) ni f(x) − f(a)) ; F(a) = 0 ; f positive → F croissante", cours=True,
    delay=30))

# =============================================================================================
# W10 — Carte : la valeur moyenne
# =============================================================================================

VERSO_W10 = [
    r"$f$ est continue sur $[a;b]$, avec $a<b$. Sa **valeur moyenne** sur $[a;b]$ est"
    r" $\mu=\dfrac{1}{b-a}" + I_AB + r"$.",
    r"Sens, pour $f$ positive : $\mu$ est la hauteur du rectangle de base $[a;b]$ qui a la **même aire** que"
    r" le domaine sous la courbe, $\mu\times(b-a)=" + I_AB + r"$.",
    r"Si $m\leqslant f(x)\leqslant M$ pour tout $x$ de $[a;b]$, alors $m\leqslant\mu\leqslant M$.",
    r"Ce n'est en général pas la moyenne de $f(a)$ et $f(b)$, ni la valeur au milieu de l'intervalle.",
    r"Exemple : $f(x)=x^2$ sur $[0;3]$ : $\displaystyle\int_0^3 x^2\,\mathrm{d}x=9$, donc $\mu=\dfrac{9}{3}=3$,"
    r" alors que $\dfrac{f(0)+f(3)}{2}=4{,}5$."]
ajouter('W10-cours-carte-valeur-moyenne', modele(
    'Cours : la valeur moyenne, formule et sens (carte)', N_MOY, 'TCOMP-268', 1,
    [carte_v(r"Quelle est la valeur moyenne d'une fonction $f$ continue sur $[a;b]$ ? Que représente-t-elle"
             r" sur un dessin ? Entre quels nombres se trouve-t-elle ?", VERSO_W10,
             "Pense à un rectangle de même aire que le domaine sous la courbe."),
     carte_v(r"Quelle est la valeur moyenne de $f(x)=x^2$ sur $[0;3]$ ? Est-ce la moyenne de $f(0)$ et de"
             r" $f(3)$ ?", VERSO_W10, "Calcule l'intégrale, puis divise par la longueur de l'intervalle.")],
    [], "Carte de cours : μ = 1/(b − a) × intégrale ; hauteur du rectangle de même aire ; m ⩽ f ⩽ M → m ⩽ μ ⩽ M ;"
    " exemple x² sur [0 ; 3]", cours=True, carte=True))

# =============================================================================================
# W11 — Problème : interpréter une intégrale en contexte (coût, médicament, énergie, température, Gini)
# =============================================================================================

E = math.e

# v0 : coût marginal C′(q) = 2q + 10 (milliers d'euros par tonne), de 10 à 20 tonnes
F0 = lambda q: q ** 2 + 10 * q
CM0 = lambda q: 2 * q + 10
j0 = F0(20) - F0(10)
e0 = [CM0(20) - CM0(10), F0(20), CM0(20) * (20 - 10)]
distinctes('W11 v0', j0, e0)
assert j0 == 400 and e0 == [20, 600, 500]

# v1 : concentration c(t) = 12e^(−0,5t) (mg/L), moyenne sur [0 ; 4]
F1 = lambda t: -24 * E ** (-0.5 * t)
c1 = lambda t: 12 * E ** (-0.5 * t)
j1 = (F1(4) - F1(0)) / 4
e1 = [F1(4) - F1(0), (c1(0) + c1(4)) / 2, F1(4) / 4]
J1, J1v = arr(j1, 2)
E1 = [arr(v, 2) for v in e1]
distinctes('W11 v1', float(J1), [float(x[0]) for x in E1])

# v2 : puissance P(t) = 10e^(−0,2t) (kW), énergie sur [0 ; 4] (kWh)
F2 = lambda t: -50 * E ** (-0.2 * t)
P2 = lambda t: 10 * E ** (-0.2 * t)
j2 = F2(4) - F2(0)
e2 = [P2(4) * 4, F2(4), j2 / 4]
J2, J2v = arr(j2, 2)
E2 = [arr(v, 2) for v in e2]
distinctes('W11 v2', float(J2), [float(x[0]) for x in E2])

# v3 : température T(t) = −0,05t² + 1,2t + 8 (°C), moyenne sur [0 ; 24]
F3 = lambda t: -0.05 * t ** 3 / 3 + 0.6 * t ** 2 + 8 * t
T3 = lambda t: -0.05 * t ** 2 + 1.2 * t + 8
j3 = (F3(24) - F3(0)) / 24
e3 = [F3(24) - F3(0), (T3(0) + T3(24)) / 2, T3(12)]
J3, J3v = arr(j3, 1)
E3 = [arr(v, 1) for v in e3]
distinctes('W11 v3', float(J3), [float(x[0]) for x in E3])
assert (J3, [x[0] for x in E3]) == ('12.8', ['307.2', '8', '15.2'])

# v4 : courbe de Lorenz L(x) = x⁴, G = 2∫₀¹(x − L(x))dx = 3/5
n = 4
j4 = 2 * (1 / 2 - 1 / (n + 1))
e4 = [1 / 2 - 1 / (n + 1), 1 / (n + 1), n / (n + 1)]
distinctes('W11 v4', j4, e4)
assert abs(j4 - 0.6) < 1e-12

M0_DIFF = (r"Tu as fait la différence des coûts marginaux. L'augmentation du coût total est l'intégrale du coût"
           r" marginal : on prend une primitive, puis la différence de ses valeurs en $20$ et en $10$.")
M0_BAS = r"Tu as oublié de retrancher la valeur de la primitive en $10$ : la production part de $10$ tonnes, pas de $0$."
M0_CST = (r"Tu as multiplié le coût marginal en $20$ par $10$ tonnes, comme s'il était constant. Il augmente"
          r" avec $q$ : il faut intégrer.")
M1_T = r"C'est l'intégrale sur $[0;4]$. La concentration moyenne s'obtient en la divisant par la durée, $4$ heures."
M1_EXT = (r"Tu as fait la moyenne des concentrations au début et à la fin. La concentration moyenne tient compte"
          r" de toutes les valeurs : c'est l'intégrale divisée par la durée.")
M1_F0 = (r"Tu as oublié de retrancher la valeur de la primitive en $0$ : elle ne vaut pas $0$ ici. Une"
         r" concentration moyenne est positive.")
M2_CST = (r"Tu as multiplié la puissance au bout de $4$ heures par la durée, comme si elle était constante. Elle"
          r" diminue : l'énergie est l'intégrale de la puissance.")
M2_F0 = (r"Tu as oublié de retrancher la valeur de la primitive en $0$ : elle ne vaut pas $0$ ici. Une énergie"
         r" consommée est positive.")
M2_T = (r"Tu as divisé par la durée : c'est la puissance moyenne, en kW. L'énergie, en kWh, est l'intégrale"
        r" elle-même.")
M3_T = r"C'est l'intégrale sur $[0;24]$. La température moyenne s'obtient en la divisant par la durée, $24$ heures."
M3_EXT = (r"Tu as fait la moyenne des températures à $0$ h et à $24$ h. La température moyenne tient compte de"
          r" toutes les valeurs de la journée : c'est l'intégrale divisée par $24$.")
M3_MIL = (r"C'est la température à midi, au milieu de la journée. La valeur moyenne n'est pas la valeur au milieu"
          r" de l'intervalle.")
M4_DEUX = r"Tu as oublié le facteur $2$ de la définition de l'indice de Gini."
M4_L = (r"Tu as calculé l'aire sous la courbe de Lorenz seule. L'indice mesure l'aire entre la droite"
        r" d'égalité $y=x$ et la courbe de Lorenz, puis la double.")
M4_DIST = (r"Le facteur $2$ multiplie toute l'intégrale : il double aussi l'aire sous la courbe de Lorenz, pas"
           r" seulement celle sous la droite $y=x$.")

v_w11 = [
    variation(r"Une entreprise fabrique $q$ tonnes d'un produit, pour $q$ entre $0$ et $30$. Son **coût marginal**,"
              r" en milliers d'euros par tonne, est $C'(q)=2q+10$ : c'est la dérivée du coût total $C(q)$." '\n\n'
              r"La production passe de $10$ à $20$ tonnes. De combien le coût total augmente-t-il, en milliers"
              r" d'euros ?" '\n\n$?$ milliers d\'euros',
              [case(str(j0), [erreur(str(e0[0]), M0_DIFF, 'Différence des coûts marginaux'),
                              erreur(str(e0[1]), M0_BAS, 'Borne du bas oubliée'),
                              erreur(str(e0[2]), M0_CST, 'Coût marginal pris constant')])],
              [r"Le coût total est une primitive du coût marginal : l'augmentation est"
               r" $C(20)-C(10)=\displaystyle\int_{10}^{20}(2q+10)\,\mathrm{d}q$.",
               r"Une primitive de $2q+10$ est $q\mapsto q^2+10q$.",
               r"$\left(20^2+10\times20\right)-\left(10^2+10\times10\right)=600-200=" + P0 + str(j0) + r"}$ milliers"
               r" d'euros."],
              r"Le coût total est une primitive du coût marginal : intègre $C'$ de $10$ à $20$."),
    variation(r"Après une injection, la concentration d'un médicament dans le sang, en mg/L, est"
              r" $c(t)=12e^{-0{,}5t}$, où $t$ est le temps en heures." '\n\n'
              r"Quelle est la concentration moyenne pendant les $4$ premières heures, en mg/L, arrondie au"
              r" centième ?" '\n\n$?$ mg/L',
              [case(J1, [erreur(E1[0][0], M1_T, 'Oubli de 1/T'),
                         erreur(E1[1][0], M1_EXT, 'Moyenne des valeurs extrêmes'),
                         erreur(E1[2][0], M1_F0, 'Primitive en 0 oubliée')])],
              [r"La concentration moyenne sur $[0;4]$ est la valeur moyenne"
               r" $\dfrac{1}{4}\displaystyle\int_0^4 c(t)\,\mathrm{d}t$.",
               r"Une primitive de $t\mapsto12e^{-0{,}5t}$ est $t\mapsto-24e^{-0{,}5t}$, donc"
               r" $\displaystyle\int_0^4 c(t)\,\mathrm{d}t=-24e^{-2}+24$.",
               r"Concentration moyenne : $\dfrac{24-24e^{-2}}{4}=6-6e^{-2}\approx" + P0 + J1v + r"}$ mg/L."],
              r"Une moyenne sur $[0;4]$ : intégrale sur $[0;4]$, divisée par la longueur de l'intervalle."),
    variation(r"Après son démarrage, la puissance électrique consommée par une machine, en kilowatts (kW), est"
              r" $P(t)=10e^{-0{,}2t}$, où $t$ est le temps en heures. L'énergie consommée entre deux instants est"
              r" l'intégrale de la puissance entre ces instants." '\n\n'
              r"Quelle énergie la machine consomme-t-elle pendant les $4$ premières heures, en kilowattheures"
              r" (kWh), arrondie au centième ?" '\n\n$?$ kWh',
              [case(J2, [erreur(E2[0][0], M2_CST, 'Puissance prise constante'),
                         erreur(E2[1][0], M2_F0, 'Primitive en 0 oubliée'),
                         erreur(E2[2][0], M2_T, 'Divisé par la durée')])],
              [r"L'énergie consommée est $\displaystyle\int_0^4 P(t)\,\mathrm{d}t$.",
               r"Une primitive de $t\mapsto10e^{-0{,}2t}$ est $t\mapsto-50e^{-0{,}2t}$.",
               r"$\displaystyle\int_0^4 P(t)\,\mathrm{d}t=-50e^{-0{,}8}+50\approx" + P0 + J2v + r"}$ kWh."],
              r"Intègre la puissance de $0$ à $4$ ; une primitive de l'exponentielle de $-0{,}2t$ se trouve en"
              r" divisant par $-0{,}2$."),
    variation(r"Un jour de printemps, la température extérieure, en °C, est modélisée par"
              r" $T(t)=-0{,}05t^2+1{,}2t+8$, où $t$ est l'heure, de $0$ à $24$." '\n\n'
              r"Quelle est la température moyenne sur cette journée, en °C ?" '\n\n$?$ °C',
              [case(J3, [erreur(E3[0][0], M3_T, 'Oubli de 1/24'),
                         erreur(E3[1][0], M3_EXT, 'Moyenne de T(0) et T(24)'),
                         erreur(E3[2][0], M3_MIL, 'Valeur à midi')])],
              [r"La température moyenne sur $[0;24]$ est $\dfrac{1}{24}\displaystyle\int_0^{24}T(t)\,\mathrm{d}t$.",
               r"Une primitive de $T$ est $t\mapsto-\dfrac{0{,}05}{3}t^3+0{,}6t^2+8t$, qui vaut"
               r" $-230{,}4+345{,}6+192=307{,}2$ en $24$ et $0$ en $0$.",
               r"Température moyenne : $\dfrac{307{,}2}{24}=" + P0 + J3v + r"}$ °C."],
              r"Une moyenne sur la journée : intégrale sur $[0;24]$, divisée par $24$."),
    variation(r"Dans un pays, la répartition des revenus est décrite par la **courbe de Lorenz** $L(x)=x^4$, pour"
              r" $x$ dans $[0;1]$ : les $100x$ % les plus pauvres de la population touchent $100L(x)$ % des"
              r" revenus." '\n\n'
              r"L'**indice de Gini** est $G=2\displaystyle\int_0^1\left(x-L(x)\right)\mathrm{d}x$ : il vaut $0$"
              r" quand les revenus sont égaux ($L(x)=x$), et il est d'autant plus proche de $1$ que les revenus"
              r" sont inégaux." '\n\n'
              r"Calcule l'indice de Gini de ce pays." '\n\n$G=?$',
              [case(r'\frac{3}{5}', [erreur(r'\frac{3}{10}', M4_DEUX, 'Facteur 2 oublié'),
                                     erreur(r'\frac{1}{5}', M4_L, 'Intégrale de L seule'),
                                     erreur(r'\frac{4}{5}', M4_DIST, 'Facteur 2 mal distribué')])],
              [r"Une primitive de $x-x^4$ est $x\mapsto\dfrac{x^2}{2}-\dfrac{x^5}{5}$.",
               r"$\displaystyle\int_0^1\left(x-x^4\right)\mathrm{d}x=\dfrac{1}{2}-\dfrac{1}{5}=\dfrac{3}{10}$.",
               r"$G=2\times\dfrac{3}{10}=" + P0 + r"\dfrac{3}{5}}$, soit $0{,}6$ : les revenus sont assez"
               r" inégaux."],
              r"Calcule d'abord l'intégrale de $x-x^4$ sur $[0;1]$, puis multiplie par $2$."),
]
s_w11 = [
    spec('Réponse juste', 0, str(j0), 'correct'),
    spec('Différence des coûts marginaux', 0, str(e0[0]), 'incorrect', message=M0_DIFF),
    spec('Borne du bas oubliée', 0, str(e0[1]), 'incorrect', message=M0_BAS),
    spec('Coût marginal pris constant', 0, str(e0[2]), 'incorrect', message=M0_CST),
    spec('Réponse juste', 1, J1v, 'correct'),
    spec('Oubli de 1/T', 1, E1[0][1], 'incorrect', message=M1_T),
    spec('Moyenne des valeurs extrêmes', 1, E1[1][1], 'incorrect', message=M1_EXT),
    spec('Primitive en 0 oubliée', 1, E1[2][1], 'incorrect', message=M1_F0),
    spec('Réponse juste', 2, J2v, 'correct'),
    spec('Puissance prise constante', 2, E2[0][1], 'incorrect', message=M2_CST),
    spec('Primitive en 0 oubliée', 2, E2[1][1], 'incorrect', message=M2_F0),
    spec('Divisé par la durée', 2, E2[2][1], 'incorrect', message=M2_T),
    spec('Réponse juste', 3, J3v, 'correct'),
    spec('Oubli de 1/24', 3, E3[0][1], 'incorrect', message=M3_T),
    spec('Moyenne de T(0) et T(24)', 3, E3[1][1], 'incorrect', message=M3_EXT),
    spec('Valeur à midi', 3, E3[2][1], 'incorrect', message=M3_MIL),
    spec('Réponse juste', 4, r'\frac{3}{5}', 'correct'),
    spec('Réponse juste (décimale)', 4, '0{,}6', 'correct'),
    spec('Facteur 2 oublié', 4, r'\frac{3}{10}', 'incorrect', message=M4_DEUX),
    spec('Intégrale de L seule', 4, r'\frac{1}{5}', 'incorrect', message=M4_L),
    spec('Facteur 2 mal distribué', 4, r'\frac{4}{5}', 'incorrect', message=M4_DIST),
]
ajouter('W11-probleme-interpreter-une-integrale-en-contexte', modele(
    'Problème : interpréter une intégrale en contexte (coût, énergie, Gini)', N_AIRE, 'TCOMP-280', 3, v_w11,
    s_w11,
    "Intégrale en contexte : coût marginal → augmentation du coût ; concentration moyenne d'un médicament ;"
    " puissance → énergie ; température moyenne sur 24 h ; courbe de Lorenz x⁴ → indice de Gini", delay=180,
    options={'constraints': {'spaces': 'off'}},
    shared={'blankDefaults': {'acceptDecimal': True}}))


def sans_echappement(x):
    """Les chaînes brutes r'…\\'…' gardent la barre oblique devant l'apostrophe : on la retire."""
    if isinstance(x, str):
        return x.replace("\\'", "'")
    if isinstance(x, list):
        return [sans_echappement(v) for v in x]
    if isinstance(x, dict):
        return {k: sans_echappement(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    m = sans_echappement(m)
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
