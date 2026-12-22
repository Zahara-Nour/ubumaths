"""Écrit les 11 modèles de cours neufs (cartes et vrai/faux, C1 à C11) du chantier
series-seconde-reference (2de, « Se faire un répertoire de courbes : les fonctions de référence »)
dans scripts/questions/2-series-reference/.

Phase 0 : docs/wip/series-seconde-reference-progress.md, section « Lot des modèles : phase 0 » ;
contenu : la composition validée, docs/wip/questions/series-seconde-reference-composition.py
(champ `ecrire` de chaque série). Les autres neufs du lot (M1 à M3, A2, A3, P1) ont leur propre
générateur et partagent le dossier de sortie.

Formes (comme series-seconde-statistiques.py) :
- marqueur « question de cours » (`options.courseQuestion`) ;
- cartes à retourner = modèles à part (`courseCard`), courbes dessinées par des blocs ```courbe
  (petits blocs, lisibles sur petit téléphone) ;
- vrai/faux en `melanger: non` (Vrai = 0, Faux = 1) ; aucune erreur prévue sur ces cases (outil
  n° 124) : le piège de chaque affirmation va dans la correction.
Un coup de pouce par variation, qui ne donne jamais la réponse. Aucune variable `e` (Euler).

Usage : python3 docs/wip/questions/series-seconde-reference-cours.py scripts/questions/2-series-reference
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

N_CARRE_DEF = 'Fonctions > Fonction carré > définition et courbe'
N_CARRE_VAR = 'Fonctions > Fonction carré > variations'
N_INV_DEF = 'Fonctions > Fonction inverse > définition et courbe'
N_ABS_COURBE = 'Fonctions > Fonction valeur absolue > courbe'
N_RAC_EQ = 'Fonctions > Fonction racine carrée > √x = k, √x < k'
N_CUBE_EQ = 'Fonctions > Fonction cube > x³ = k, x³ < k'
N_GEN_VAR = 'Fonctions > Généralités sur les fonctions > variations'

PRIM = r'\textcolor{{{color:primary.0}}}'

# Intervalles (LaTeX)
R = r'\mathbb{R}'
R_ETOILE = r'\mathbb{R}\setminus\{0\}'
NEG_F = r'\left]-\infty\,;0\right]'
NEG_O = r'\left]-\infty\,;0\right['
POS_F = r'\left[0\,;+\infty\right['
POS_O = r'\left]0\,;+\infty\right['


def p(x):
    """Formule mise en couleur, entre dollars."""
    return '$' + PRIM + '{' + x + '}$'


def PRIM_T(mots):
    """Mots mis en couleur : \\textcolor toujours entre dollars."""
    return '$' + PRIM + r'{\text{' + mots + '}}$'


def courbe(x, y, f, description, grille='1 ; 1', taille='petite', points=None):
    """Bloc ```courbe d'une seule fonction."""
    lignes = ['```courbe', 'x: ' + x, 'y: ' + y, 'grille: ' + grille, 'f(x) = ' + f + '   bleu']
    if points:
        lignes.append('points: ' + points)
    lignes += ['taille: ' + taille, 'description: ' + description, '```']
    return '\n'.join(lignes)


# ---------------------------------------------------------------------------------------------
# Briques (celles de series-seconde-statistiques.py)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status):
    return {'description': desc, 'variationIndex': vi, 'variables': {},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': status}}


def modele(title, noeud, point, variations, specs, description, carte=False):
    opts = {'courseQuestion': True}
    if carte:
        opts['courseCard'] = True
    return {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
            'description': description, 'grades': ['2'], 'level': 1, 'delay': 30,
            'status': 'draft', 'options': opts, 'shared': {}, 'variations': variations,
            'testSpecs': specs}


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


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


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Courbes des cinq fonctions (petits repères, lisibles sur petit téléphone)
COURBE_CARRE = courbe(
    '-3 ; 3', '-1 ; 9', 'x^2',
    "Parabole tournée vers le haut, sommet à l'origine, symétrique par rapport à l'axe des"
    " ordonnées ; passe par (−2 ; 4), (−1 ; 1), (1 ; 1) et (2 ; 4).",
    points='A(-2 ; 4), B(2 ; 4)')
COURBE_INVERSE = courbe(
    '-4 ; 4', '-4 ; 4', '1/x',
    "Hyperbole en deux branches : pour x > 0, au-dessus de l'axe des abscisses ; pour x < 0, en"
    " dessous ; symétrique par rapport à l'origine, passe par (1 ; 1) et (−1 ; −1).",
    points='A(-1 ; -1), B(1 ; 1)')
COURBE_ABS = courbe(
    '-4 ; 4', '-1 ; 4', 'abs(x)',
    "Courbe en V, pointe à l'origine, symétrique par rapport à l'axe des ordonnées ; passe par"
    " (−2 ; 2) et (2 ; 2).",
    points='A(-2 ; 2), B(2 ; 2)')
COURBE_RACINE = courbe(
    '-1 ; 10', '-1 ; 4', 'sqrt(x)',
    "Demi-parabole couchée qui part de l'origine et monte de plus en plus lentement ; passe par"
    " (1 ; 1), (4 ; 2) et (9 ; 3).",
    points='A(1 ; 1), B(4 ; 2), C(9 ; 3)')
COURBE_CUBE = courbe(
    '-3 ; 3', '-10 ; 10', 'x^3',
    "Courbe qui monte sur tout son domaine, symétrique par rapport à l'origine, aplatie près de"
    " l'origine ; passe par (−2 ; −8), (−1 ; −1), (1 ; 1) et (2 ; 8).",
    grille='1 ; 2', points='A(-2 ; -8), B(2 ; 8)')


# =============================================================================================
# Fonction carré · Cours (2-334, 2-355)
# =============================================================================================

ajouter('C1-cours-carte-fonction-carre', modele(
    'Cours : la fonction carré', N_CARRE_DEF, '2-334',
    [carte_v(r"Sur quel ensemble la fonction carré est-elle définie ? À quoi ressemble sa"
             r" courbe ? Quels sont son signe et son sens de variation ?",
             [r"La **fonction carré** est définie sur $" + R + r"$ par " + p(r"f(x)=x^2") + r".",
              r"Sa courbe est une **parabole** de sommet l'origine, symétrique par rapport à l'axe"
              r" des ordonnées, car " + p(r"(-x)^2=x^2") + r" : deux nombres opposés ont le même"
              r" carré." + '\n\n' + COURBE_CARRE,
              r"**Signe** : pour tout réel $x$, " + p(r"x^2\geqslant 0") + r", et $x^2=0$"
              r" seulement pour $x=0$.",
              r"**Variations** : la fonction carré est décroissante sur $" + NEG_F + r"$ et"
              r" croissante sur $" + POS_F + r"$ ; son minimum est " + p(r"0") + r", atteint en"
              r" $0$.",
              r"Sur $\left[0\,;1\right]$, $x^2\leqslant x$ (par exemple $0{,}5^2=0{,}25$) ; pour"
              r" $x\geqslant 1$, $x^2\geqslant x$."],
             r"Calcule quelques carrés : $(-2)^2$, $(-1)^2$, $0^2$, $1^2$, $2^2$. Que"
             r" remarques-tu ?")],
    [], 'Carte de cours : fonction carré définie sur ℝ, parabole symétrique par rapport à l\'axe'
    ' des ordonnées, x² ⩾ 0, variations et minimum 0 en 0, position de x² et x', carte=True))

H_C2 = (r"Teste l'affirmation sur quelques nombres, négatifs ou compris entre $0$ et $1$, ou pense"
        r" à la parabole.")
V_C2, S_C2 = serie_vf([
    (r"Vrai ou faux : $(-3)^2=-9$.", False,
     [r"$(-3)^2=(-3)\times(-3)=" + PRIM + r"{9}$ : un carré n'est jamais négatif.",
      r"Le piège : $-3^2$, sans parenthèses, vaut $-(3^2)=-9$ ; c'est ce que donne la"
      r" calculatrice si on oublie les parenthèses."]),
    (r"Vrai ou faux : pour tous réels $a$ et $b$, si $a<b$, alors $a^2<b^2$.", False,
     [r"Contre-exemple : $-3<1$, mais $(-3)^2=9$ et $1^2=1$ : " + p(r"9>1") + r".",
      r"La fonction carré n'est croissante que sur $" + POS_F + r"$ : sur $" + NEG_F + r"$,"
      r" elle " + PRIM_T("renverse l'ordre") + r"."]),
    (r"Vrai ou faux : la fonction carré est décroissante sur $" + NEG_F + r"$.", True,
     [r"Sur $" + NEG_F + r"$, la parabole descend jusqu'à l'origine : par exemple $-3<-1$ et"
      r" " + p(r"(-3)^2=9>(-1)^2=1") + r"."]),
    (r"Vrai ou faux : pour tout réel $x$, $x^2\geqslant x$.", False,
     [r"Contre-exemple : " + p(r"0{,}5^2=0{,}25<0{,}5") + r".",
      r"Sur $\left]0\,;1\right[$, $x^2<x$ : élever au carré un nombre entre $0$ et $1$ le rend"
      r" plus petit."]),
    (r"Vrai ou faux : deux nombres opposés ont le même carré.", True,
     [r"Pour tout réel $x$, " + p(r"(-x)^2=x^2") + r" : par exemple $(-4)^2=4^2=16$. C'est"
      r" pourquoi la parabole est symétrique par rapport à l'axe des ordonnées."])],
    H_C2)
ajouter('C2-cours-vrai-faux-fonction-carre', modele(
    'Cours : la fonction carré, vrai ou faux', N_CARRE_VAR, '2-355', V_C2, S_C2,
    'Vrai ou faux : (−3)² = −9, a < b ⇒ a² < b², décroissante sur ]−∞ ; 0], x² ⩾ x, opposés de'
    ' même carré'))

# =============================================================================================
# Fonction inverse · Cours (2-335)
# =============================================================================================

ajouter('C3-cours-carte-fonction-inverse', modele(
    'Cours : la fonction inverse', N_INV_DEF, '2-335',
    [carte_v(r"Sur quel ensemble la fonction inverse est-elle définie ? À quoi ressemble sa"
             r" courbe ? Quels sont son signe et son sens de variation ?",
             [r"La **fonction inverse** est définie sur $" + R_ETOILE + r"$ par "
              + p(r"f(x)=\dfrac{1}{x}") + r" : $0$ n'a pas d'inverse.",
              r"Sa courbe est une **hyperbole** en deux branches, symétrique par rapport à"
              r" l'origine, car " + p(r"\dfrac{1}{-x}=-\dfrac{1}{x}") + r"." + '\n\n'
              + COURBE_INVERSE,
              r"**Signe** : $\dfrac{1}{x}$ a " + PRIM_T('le signe de x') + r" : négatif sur $"
              + NEG_O + r"$, positif sur $" + POS_O + r"$.",
              r"**Variations** : la fonction inverse est décroissante sur $" + NEG_O + r"$ et"
              r" décroissante sur $" + POS_O + r"$, mais " + PRIM_T('pas sur') + r" $" + R_ETOILE
              + r"$ : $-1<1$ et $\dfrac{1}{-1}=-1<\dfrac{1}{1}=1$, l'ordre est conservé."],
             r"Calcule les inverses de $-2$, $-1$, $1$ et $2$, et demande-toi ce qui se passe"
             r" en $0$.")],
    [], 'Carte de cours : fonction inverse définie sur ℝ \\ {0}, hyperbole symétrique par rapport'
    ' à l\'origine, signe de x, décroissante sur chaque intervalle mais pas sur ℝ \\ {0}',
    carte=True))

H_C4 = (r"Teste l'affirmation sur des nombres négatifs et positifs, ou pense aux deux branches"
        r" de l'hyperbole.")
V_C4, S_C4 = serie_vf([
    (r"Vrai ou faux : la fonction inverse est décroissante sur $" + R_ETOILE + r"$.", False,
     [r"Contre-exemple : $-1<1$ et $\dfrac{1}{-1}=-1<\dfrac{1}{1}=1$ : l'ordre est"
      r" " + PRIM_T('conservé') + r".",
      r"Elle est décroissante sur $" + NEG_O + r"$ et sur $" + POS_O + r"$, chacun séparément ;"
      r" pas sur leur réunion."]),
    (r"Vrai ou faux : pour tous réels $a$ et $b$, si $0<a<b$, alors"
     r" $\dfrac{1}{a}>\dfrac{1}{b}$.", True,
     [r"La fonction inverse est décroissante sur $" + POS_O + r"$ : elle renverse l'ordre. Par"
      r" exemple $2<4$ et " + p(r"\dfrac{1}{2}>\dfrac{1}{4}") + r"."]),
    (r"Vrai ou faux : pour tout réel $x$ non nul, $\dfrac{1}{x}>0$.", False,
     [r"Contre-exemple : " + p(r"\dfrac{1}{-2}=-0{,}5<0") + r".",
      r"$\dfrac{1}{x}$ a le signe de $x$ : la branche de gauche de l'hyperbole est sous l'axe"
      r" des abscisses."]),
    (r"Vrai ou faux : l'inverse de $0$ est $0$.", False,
     [r"L'inverse de $x$ est le nombre $y$ tel que $x\times y=1$ ; or $0\times y=0$ pour tout"
      r" $y$ : " + PRIM_T("0 n'a pas d'inverse") + r".",
      r"On ne divise pas par $0$ : la fonction inverse n'est pas définie en $0$."]),
    (r"Vrai ou faux : la courbe de la fonction inverse est symétrique par rapport à"
     r" l'origine.", True,
     [r"Pour tout $x$ non nul, " + p(r"\dfrac{1}{-x}=-\dfrac{1}{x}") + r" : les points"
      r" $\left(x\,;\dfrac{1}{x}\right)$ et $\left(-x\,;-\dfrac{1}{x}\right)$ sont tous deux sur"
      r" la courbe, symétriques par rapport à l'origine."])],
    H_C4)
ajouter('C4-cours-vrai-faux-fonction-inverse', modele(
    'Cours : la fonction inverse, vrai ou faux', N_INV_DEF, '2-335', V_C4, S_C4,
    'Vrai ou faux : décroissante sur ℝ \\ {0}, 0 < a < b ⇒ 1/a > 1/b, 1/x > 0, inverse de 0,'
    ' symétrie par rapport à l\'origine'))

# =============================================================================================
# Fonction valeur absolue · Cours (2-333)
# =============================================================================================

ajouter('C5-cours-carte-fonction-valeur-absolue', modele(
    'Cours : la fonction valeur absolue', N_ABS_COURBE, '2-333',
    [carte_v(r"Comment définit-on la valeur absolue $|x|$ d'un réel $x$ ? À quoi ressemble la"
             r" courbe de la fonction valeur absolue ? Quels sont son signe et son sens de"
             r" variation ?",
             [r"Pour tout réel $x$ : " + p(r"|x|=x") + r" si $x\geqslant 0$, et "
              + p(r"|x|=-x") + r" si $x<0$. C'est la **distance** de $x$ à $0$ : $|-3|=3$,"
              r" $|2|=2$.",
              r"Sa courbe est en **V**, de pointe l'origine, symétrique par rapport à l'axe des"
              r" ordonnées, car $|-x|=|x|$ : c'est la droite $y=-x$ pour $x<0$ et la droite $y=x$"
              r" pour $x\geqslant 0$." + '\n\n' + COURBE_ABS,
              r"**Signe** : pour tout réel $x$, " + p(r"|x|\geqslant 0") + r", et $|x|=0$"
              r" seulement pour $x=0$.",
              r"**Variations** : la fonction valeur absolue est décroissante sur $" + NEG_F
              + r"$ et croissante sur $" + POS_F + r"$ ; son minimum est " + p(r"0")
              + r", atteint en $0$."],
             r"Calcule $|-2|$, $|-1|$, $|0|$, $|1|$ et $|2|$, puis place les points.")],
    [], 'Carte de cours : |x| = x ou −x (distance à 0), courbe en V symétrique par rapport à'
    ' l\'axe des ordonnées, |x| ⩾ 0, variations et minimum 0 en 0', carte=True))

# =============================================================================================
# Fonction racine carrée · Cours (2-467, 2-469)
# =============================================================================================

ajouter('C6-cours-carte-fonction-racine-carree', modele(
    'Cours : la fonction racine carrée', N_RAC_EQ, '2-467',
    [carte_v(r"Sur quel ensemble la fonction racine carrée est-elle définie ? À quoi ressemble sa"
             r" courbe ? Comment résout-on $\sqrt{x}=k$ et $\sqrt{x}<k$ ?",
             [r"La **fonction racine carrée** est définie sur " + p(POS_F) + r" par"
              r" $f(x)=\sqrt{x}$ : $\sqrt{x}$ est le nombre positif dont le carré est $x$ ; un"
              r" nombre négatif n'a pas de racine carrée.",
              r"Sa courbe est une **demi-parabole couchée** qui part de l'origine. Pour tout"
              r" $x\geqslant 0$, $\sqrt{x}\geqslant 0$, et la fonction est **croissante** sur $"
              + POS_F + r"$." + '\n\n' + COURBE_RACINE,
              r"**Équation** : pour $k\geqslant 0$, " + p(r"\sqrt{x}=k\iff x=k^2") + r" ; par"
              r" exemple $\sqrt{x}=5\iff x=25$. Si $k<0$, $\sqrt{x}=k$ n'a "
              + PRIM_T('aucune solution') + r" : une racine carrée n'est jamais négative.",
              r"**Inéquation** : pour $k>0$, $\sqrt{x}<k\iff " + PRIM + r"{0\leqslant x<k^2}$ ;"
              r" par exemple les solutions de $\sqrt{x}<3$ forment $\left[0\,;9\right[$. Ne pas"
              r" oublier $x\geqslant 0$."],
             r"Pense à $\sqrt{4}$ et à $\sqrt{9}$, et demande-toi si l'on peut prendre la racine"
             r" carrée d'un nombre négatif.")],
    [], 'Carte de cours : racine carrée définie sur [0 ; +∞[, demi-parabole, positive et'
    ' croissante ; √x = k ⟺ x = k² (k ⩾ 0), aucune solution si k < 0 ; √x < k ⟺ 0 ⩽ x < k²',
    carte=True))

H_C7 = (r"Pense à l'ensemble de définition de $\sqrt{x}$, au signe d'une racine carrée et au sens"
        r" de variation de la fonction.")
V_C7, S_C7 = serie_vf([
    (r"Vrai ou faux : $\sqrt{x}$ est défini pour tout réel $x$.", False,
     [r"Un nombre négatif n'a pas de racine carrée : $\sqrt{-4}$ n'existe pas, car aucun carré"
      r" ne vaut $-4$.",
      r"La fonction racine carrée est définie sur " + p(POS_F) + r" seulement."]),
    (r"Vrai ou faux : pour tous réels $a$ et $b$, si $0\leqslant a<b$, alors"
     r" $\sqrt{a}<\sqrt{b}$.", True,
     [r"La fonction racine carrée est croissante sur $" + POS_F + r"$ : elle conserve l'ordre."
      r" Par exemple $4<9$ et " + p(r"\sqrt{4}=2<\sqrt{9}=3") + r"."]),
    (r"Vrai ou faux : l'équation $\sqrt{x}=-2$ a pour solution $4$.", False,
     [r"$\sqrt{4}=2$, pas $-2$ : une racine carrée n'est jamais négative, donc $\sqrt{x}=-2$ n'a"
      r" " + PRIM_T('aucune solution') + r".",
      r"Le piège : élever $-2$ au carré sans regarder le signe."]),
    (r"Vrai ou faux : les solutions de $\sqrt{x}<3$ forment l'intervalle"
     r" $\left]-\infty\,;9\right[$.", False,
     [r"$\sqrt{x}$ n'existe que pour $x\geqslant 0$ : les solutions forment"
      r" " + p(r"\left[0\,;9\right[") + r".",
      r"Le piège : oublier l'ensemble de définition ; $\sqrt{-1}$ n'existe pas, $-1$ n'est pas"
      r" solution."]),
    (r"Vrai ou faux : l'équation $\sqrt{x}=5$ a pour solution $25$.", True,
     [r"$5\geqslant 0$, donc $\sqrt{x}=5\iff x=5^2=" + PRIM + r"{25}$ : c'est la seule"
      r" solution."])],
    H_C7)
ajouter('C7-cours-vrai-faux-fonction-racine-carree', modele(
    'Cours : la fonction racine carrée, vrai ou faux', N_RAC_EQ, '2-469', V_C7, S_C7,
    'Vrai ou faux : √x défini sur ℝ, 0 ⩽ a < b ⇒ √a < √b, √x = −2, √x < 3 sur ]−∞ ; 9[,'
    ' √x = 5'))

# =============================================================================================
# Fonction cube · Cours (2-470, 2-472)
# =============================================================================================

ajouter('C8-cours-carte-fonction-cube', modele(
    'Cours : la fonction cube', N_CUBE_EQ, '2-470',
    [carte_v(r"Sur quel ensemble la fonction cube est-elle définie ? À quoi ressemble sa"
             r" courbe ? Comment résout-on $x^3=k$ et $x^3<k$ ?",
             [r"La **fonction cube** est définie sur $" + R + r"$ par " + p(r"f(x)=x^3") + r".",
              r"Sa courbe est symétrique par rapport à l'origine, car " + p(r"(-x)^3=-x^3")
              + r"." + '\n\n' + COURBE_CUBE,
              r"**Signe et variations** : $x^3$ a " + PRIM_T('le signe de x') + r" ; la fonction"
              r" cube est **croissante** sur $" + R + r"$.",
              r"**Équation** : pour tout réel $k$, $x^3=k$ a " + PRIM_T('une seule solution')
              + r" : $x^3=8\iff x=2$ et $x^3=-8\iff x=-2$.",
              r"**Inéquation** : si $r$ est la solution de $x^3=k$, alors " + p(r"x^3<k\iff x<r")
              + r" ; par exemple $x^3<8\iff x<2$."],
             r"Calcule $(-2)^3$, $(-1)^3$, $0^3$, $1^3$ et $2^3$ : que remarques-tu sur les"
             r" signes ?")],
    [], 'Carte de cours : fonction cube définie sur ℝ, courbe symétrique par rapport à l\'origine,'
    ' signe de x, croissante ; x³ = k a une seule solution r, x³ < k ⟺ x < r', carte=True))

H_C9 = (r"Calcule quelques cubes, de nombres positifs et négatifs, ou pense à la courbe de la"
        r" fonction cube.")
V_C9, S_C9 = serie_vf([
    (r"Vrai ou faux : $(-2)^3=8$.", False,
     [r"$(-2)^3=(-2)\times(-2)\times(-2)=4\times(-2)=" + PRIM + r"{-8}$ : le cube d'un nombre"
      r" négatif est négatif.",
      r"Le piège : raisonner comme pour le carré ; $x^3$ garde le signe de $x$."]),
    (r"Vrai ou faux : la fonction cube est croissante sur $" + R + r"$.", True,
     [r"Sa courbe monte sur tout $" + R + r"$ : par exemple $-2<1$ et " + p(r"(-2)^3=-8<1^3=1")
      + r"."]),
    (r"Vrai ou faux : l'équation $x^3=-8$ n'a pas de solution.", False,
     [r"$(-2)^3=-8$ : l'équation a pour solution " + p(r"-2") + r".",
      r"Le piège : confondre avec $x^2=-8$, sans solution. Un cube peut être négatif : $x^3=k$ a"
      r" une solution pour tout réel $k$."]),
    (r"Vrai ou faux : l'équation $x^3=27$ a deux solutions, $-3$ et $3$.", False,
     [r"$(-3)^3=-27$, pas $27$ : la seule solution est " + p(r"3") + r".",
      r"Le piège : raisonner comme pour $x^2=9$ ; la fonction cube est croissante sur $" + R
      + r"$, elle ne prend chaque valeur qu'une fois."]),
    (r"Vrai ou faux : pour tous réels $a$ et $b$, si $a<b$, alors $a^3<b^3$.", True,
     [r"La fonction cube est croissante sur $" + R + r"$ : elle conserve l'ordre, même pour des"
      r" nombres négatifs. Par exemple $-3<-2$ et " + p(r"-27<-8") + r"."])],
    H_C9)
ajouter('C9-cours-vrai-faux-fonction-cube', modele(
    'Cours : la fonction cube, vrai ou faux', N_CUBE_EQ, '2-472', V_C9, S_C9,
    'Vrai ou faux : (−2)³ = 8, croissante sur ℝ, x³ = −8 sans solution, x³ = 27 à deux'
    ' solutions, a < b ⇒ a³ < b³'))

# =============================================================================================
# Signe et comparaison · Cours (2-356)
# =============================================================================================

ajouter('C10-cours-carte-repertoire-des-courbes', modele(
    'Cours : le répertoire des courbes de référence', N_GEN_VAR, '2-356',
    [carte_v(r"Quelles sont les courbes des cinq fonctions de référence, leur signe et leur sens"
             r" de variation ? Comment comparer $f(a)$ et $f(b)$ sans les calculer ?",
             [r"**Carré** $x^2$ : positive ; décroissante sur $" + NEG_F + r"$, croissante sur $"
              + POS_F + r"$." + '\n\n' + COURBE_CARRE,
              r"**Inverse** $\dfrac{1}{x}$ : du signe de $x$ ; décroissante sur $" + NEG_O
              + r"$ et sur $" + POS_O + r"$." + '\n\n' + COURBE_INVERSE,
              r"**Valeur absolue** $|x|$ : positive ; décroissante sur $" + NEG_F
              + r"$, croissante sur $" + POS_F + r"$." + '\n\n' + COURBE_ABS,
              r"**Racine carrée** $\sqrt{x}$ : définie et positive sur $" + POS_F
              + r"$ ; croissante." + '\n\n' + COURBE_RACINE,
              r"**Cube** $x^3$ : du signe de $x$ ; croissante sur $" + R + r"$." + '\n\n'
              + COURBE_CUBE,
              r"**Comparer sans calculer** : sur un intervalle où $f$ est croissante, l'ordre est"
              r" " + PRIM_T('conservé') + r" ; où elle est décroissante, il est"
              r" " + PRIM_T('renversé') + r". Par exemple $0<2<3$, donc"
              r" $\dfrac{1}{2}>\dfrac{1}{3}$.",
              r"Pour le carré et la valeur absolue, si $a$ et $b$ sont de part et d'autre de $0$,"
              r" on compare leurs " + PRIM_T('distances à 0') + r" : $(-3)^2>2^2$ car $3>2$."],
             r"Pour chaque fonction, revois sa courbe : où monte-t-elle, où descend-elle ?")],
    [], 'Carte de cours : les cinq courbes de référence (carré, inverse, valeur absolue, racine'
    ' carrée, cube) avec signe et variations ; comparer f(a) et f(b) : ordre conservé ou renversé,'
    ' distances à 0', carte=True))

H_C11 = (r"Repère l'intervalle où se trouvent $a$ et $b$, puis le sens de variation de la"
         r" fonction sur cet intervalle.")
V_C11, S_C11 = serie_vf([
    (r"Vrai ou faux : pour tous réels $a$ et $b$, si $a<b$, alors $a^2<b^2$.", False,
     [r"Contre-exemple : $-3<1$, mais " + p(r"(-3)^2=9>1^2=1") + r".",
      r"La fonction carré n'est croissante que sur $" + POS_F + r"$ ; sur $" + NEG_F + r"$, elle"
      r" renverse l'ordre."]),
    (r"Vrai ou faux : pour tous réels $a$ et $b$, si $0<a<b$, alors"
     r" $\dfrac{1}{a}>\dfrac{1}{b}$.", True,
     [r"La fonction inverse est décroissante sur $" + POS_O + r"$ : elle "
      + PRIM_T("renverse l'ordre") + r". Par exemple $2<5$ et $\dfrac{1}{2}>\dfrac{1}{5}$."]),
    (r"Vrai ou faux : pour tous réels $a$ et $b$, si $0\leqslant a<b$, alors"
     r" $\sqrt{a}<\sqrt{b}$.", True,
     [r"La fonction racine carrée est croissante sur $" + POS_F + r"$ : elle "
      + PRIM_T("conserve l'ordre") + r". Par exemple $1<4$ et $\sqrt{1}=1<\sqrt{4}=2$."]),
    (r"Vrai ou faux : pour tous réels $a$ et $b$, si $a<b<0$, alors $|a|<|b|$.", False,
     [r"Contre-exemple : $-5<-2<0$, mais " + p(r"|-5|=5>|-2|=2") + r".",
      r"La fonction valeur absolue est décroissante sur $" + NEG_F + r"$ : elle renverse"
      r" l'ordre, donc $|a|>|b|$ ; $-5$ est plus loin de $0$ que $-2$."]),
    (r"Vrai ou faux : pour tous réels $a$ et $b$, si $a<b$, alors $a^3<b^3$.", True,
     [r"La fonction cube est croissante sur $" + R + r"$ : elle " + PRIM_T("conserve l'ordre")
      + r", même pour des nombres négatifs. Par exemple $-3<-2$ et $-27<-8$."])],
    H_C11)
ajouter('C11-cours-vrai-faux-comparer-des-images', modele(
    'Cours : comparer des images, vrai ou faux', N_GEN_VAR, '2-356', V_C11, S_C11,
    'Vrai ou faux : comparer a² et b², 1/a et 1/b, √a et √b, |a| et |b| (a < b < 0), a³ et b³'))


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


for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
