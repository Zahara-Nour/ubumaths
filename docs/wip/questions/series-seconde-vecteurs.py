"""Écrit les 16 modèles neufs du chantier series-seconde-vecteurs (2de, « Décrire un déplacement : les
vecteurs ») dans scripts/questions/2-series-vecteurs/.

Phase 0 validée par David le 2026-12-13 : docs/archive/wip/series-seconde-vecteurs-progress.md, section
« Lot des modèles : phase 0 », groupes A à H.

Formes (comme le lot series-seconde-information) :
- Cours : marqueur « question de cours » (`options.courseQuestion`) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes : choix simple (bonne proposition écrite en premier, index 0), sans calcul.
Aucune case d'écriture : les erreurs prévues sont les pièges des choix. Un coup de pouce par
variation, qui ne donne jamais la réponse.

Rangement = nœud du point (arbre en prod, 2026-12-13).

Usage : python3 docs/wip/questions/series-seconde-vecteurs.py scripts/questions/2-series-vecteurs
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

N_VECT = 'Géométrie > Vecteurs'
N_EGAL = 'Géométrie > Vecteurs > égalité de vecteurs'
N_SOMME = 'Géométrie > Vecteurs > somme et relation de Chasles'
N_PROD = 'Géométrie > Vecteurs > produit par un réel'
N_COLIN = 'Géométrie > Vecteurs > colinéarité'
N_COORD = 'Géométrie > Vecteurs > coordonnées'
N_NORME = 'Géométrie > Vecteurs > norme'
N_MIL = 'Géométrie > Géométrie repérée > milieu et distance'
PRIM = r'\textcolor{{{color:primary.0}}}'


def p(x):
    """Formule mise en couleur, entre dollars."""
    return '$' + PRIM + '{' + x + '}$'


def PRIM_T(mots):
    """Mots mis en couleur : \\textcolor toujours entre dollars."""
    return '$' + PRIM + r'{\text{' + mots + '}}$'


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
# A. Égalité de vecteurs et milieu · Cours (2-287, 2-288)
# =============================================================================================

ajouter('C1-cours-carte-egalite-de-vecteurs', modele(
    'Cours : égalité de vecteurs', N_EGAL, '2-287', 1,
    [carte_v(r"Que représente le vecteur $\overrightarrow{AB}$ ? Quand deux vecteurs sont-ils égaux ?"
             r" Comment dire avec des vecteurs que $I$ est le milieu de $[AB]$ ?",
             [r"$\overrightarrow{AB}$ est le **déplacement** qui mène de $A$ à $B$ : une direction (celle"
              r" de la droite $(AB)$), un sens (de $A$ vers $B$) et une longueur ($AB$).",
              r"$\vec{u}=\vec{v}$ quand ils ont " + PRIM_T('même direction, même sens et même longueur')
              + r". Toutes les flèches qui représentent $\vec{u}$ sont ses **représentants**.",
              r"$\overrightarrow{AB}=\overrightarrow{DC}$ si et seulement si $ABCD$ est un"
              r" parallélogramme (éventuellement aplati).",
              r"Le **vecteur nul** : $\overrightarrow{AA}=\vec{0}$. Et $\overrightarrow{AB}=\vec{0}$"
              r" si et seulement si $A=B$.",
              r"$I$ est le milieu de $[AB]$ si et seulement si " + p(r"\overrightarrow{AI}=\overrightarrow{IB}") + r"."],
             'Pense à un déplacement : où va-t-on, dans quel sens, de combien ?')],
    [], 'Carte de cours : vecteur déplacement, égalité (direction, sens, longueur), parallélogramme,'
    ' vecteur nul, milieu', carte=True))

H_C2 = "Deux vecteurs égaux : même direction, même sens, même longueur. Les trois à la fois ?"
V_C2, S_C2 = serie_vf([
    (r"Vrai ou faux : $\overrightarrow{AB}=\overrightarrow{BA}$.", False,
     [r"$\overrightarrow{AB}$ et $\overrightarrow{BA}$ ont la même direction et la même longueur,"
      r" mais pas le même sens : $\overrightarrow{BA}=" + PRIM + r"{-\overrightarrow{AB}}$."]),
    (r"Vrai ou faux : deux vecteurs de même longueur sont égaux.", False,
     [r"Il faut aussi la même direction et le même sens : deux flèches de même longueur peuvent"
      r" partir dans des directions différentes."]),
    (r"Vrai ou faux : si $\overrightarrow{AB}=\overrightarrow{DC}$, alors $ABCD$ est un"
     r" parallélogramme (éventuellement aplati).", True,
     [r"C'est la caractérisation du parallélogramme : $\overrightarrow{AB}=\overrightarrow{DC}$"
      r" " + PRIM_T('si et seulement si') + r" $ABCD$ est un parallélogramme."]),
    (r"Vrai ou faux : $\overrightarrow{AB}=\vec{0}$ si et seulement si les points $A$ et $B$ sont"
     r" confondus.", True,
     [r"Le vecteur nul est le déplacement de longueur $0$ : on ne bouge pas, donc $" + PRIM + r"{A=B}$."]),
    (r"Vrai ou faux : $I$ est le milieu de $[AB]$ si et seulement si"
     r" $\overrightarrow{AI}=\overrightarrow{BI}$.", False,
     [r"$\overrightarrow{AI}$ et $\overrightarrow{BI}$ sont de sens contraires."
      r" La bonne égalité est " + p(r"\overrightarrow{AI}=\overrightarrow{IB}") + r"."])],
    H_C2)
ajouter('C2-cours-vrai-faux-egalite-de-vecteurs', modele(
    'Cours : égalité de vecteurs, vrai ou faux', N_EGAL, '2-288', 1, V_C2, S_C2,
    'Vrai ou faux : AB ≠ BA, même longueur ne suffit pas, parallélogramme, vecteur nul, milieu'))

# =============================================================================================
# B. Somme de vecteurs · Cours (2-297)
# =============================================================================================

ajouter('C3-cours-carte-somme-de-vecteurs', modele(
    'Cours : somme de deux vecteurs', N_SOMME, '2-297', 1,
    [carte_v(r"Comment additionne-t-on deux vecteurs ? Qu'est-ce que la relation de Chasles ? La règle"
             r" du parallélogramme ?",
             [r"$\vec{u}+\vec{v}$ : on enchaîne les deux déplacements, $\vec{u}$ puis $\vec{v}$.",
              r"**Relation de Chasles** : " + p(r"\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}")
              + r" (l'extrémité du premier est l'origine du second).",
              r"**Règle du parallélogramme** : si $ABCD$ est un parallélogramme, "
              + p(r"\overrightarrow{AB}+\overrightarrow{AD}=\overrightarrow{AC}")
              + r" (deux représentants de même origine).",
              r"L'opposé : $-\overrightarrow{AB}=\overrightarrow{BA}$ ; la différence :"
              r" $\vec{u}-\vec{v}=\vec{u}+\left(-\vec{v}\right)$."],
             'Pense à deux trajets mis bout à bout.')],
    [], 'Carte de cours : somme = deux déplacements enchaînés, Chasles, règle du parallélogramme,'
    ' opposé, différence', carte=True))

H_C4 = "Écris chaque somme bout à bout : l'extrémité du premier vecteur doit être l'origine du second."
V_C4, S_C4 = serie_vf([
    (r"Vrai ou faux : $\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$.", True,
     [r"C'est la relation de Chasles : de $A$ à $B$, puis de $B$ à $C$, revient à aller de $A$ à"
      r" $" + PRIM + r"{C}$."]),
    (r"Vrai ou faux : $\overrightarrow{AB}+\overrightarrow{AC}=\overrightarrow{BC}$.", False,
     [r"Les deux vecteurs ont la même origine : Chasles ne s'applique pas tel quel.",
      r"En revanche $\overrightarrow{BA}+\overrightarrow{AC}=" + PRIM + r"{\overrightarrow{BC}}$."]),
    (r"Vrai ou faux : pour tous vecteurs $\vec{u}$ et $\vec{v}$,"
     r" $\|\vec{u}+\vec{v}\|=\|\vec{u}\|+\|\vec{v}\|$.", False,
     [r"Les longueurs ne s'ajoutent que si les deux vecteurs ont même direction et même sens.",
      r"Par exemple $\vec{u}+\left(-\vec{u}\right)=\vec{0}$ : longueur $" + PRIM + r"{0}$, pas"
      r" $2\|\vec{u}\|$."]),
    (r"Vrai ou faux : si $ABCD$ est un parallélogramme, alors"
     r" $\overrightarrow{AB}+\overrightarrow{AD}=\overrightarrow{AC}$.", True,
     [r"$\overrightarrow{AD}=\overrightarrow{BC}$, donc $\overrightarrow{AB}+\overrightarrow{AD}"
      r"=\overrightarrow{AB}+\overrightarrow{BC}=" + PRIM + r"{\overrightarrow{AC}}$."]),
    (r"Vrai ou faux : $\overrightarrow{AB}-\overrightarrow{AC}=\overrightarrow{CB}$.", True,
     [r"$\overrightarrow{AB}-\overrightarrow{AC}=\overrightarrow{CA}+\overrightarrow{AB}"
      r"=" + PRIM + r"{\overrightarrow{CB}}$ (Chasles)."])],
    H_C4)
ajouter('C4-cours-vrai-faux-somme-de-vecteurs', modele(
    'Cours : somme de vecteurs, vrai ou faux', N_SOMME, '2-297', 1, V_C4, S_C4,
    'Vrai ou faux : Chasles, même origine, longueurs non additives, règle du parallélogramme,'
    ' différence'))

# =============================================================================================
# C. Produit par un réel et colinéarité · Cours (2-289, 2-290)
# =============================================================================================

ajouter('C5-cours-carte-produit-et-colinearite', modele(
    'Cours : produit par un réel, colinéarité', N_PROD, '2-289', 1,
    [carte_v(r"Que vaut $k\vec{u}$ ($k$ réel) ? Quand deux vecteurs sont-ils colinéaires ?",
             [r"$k\vec{u}$ a la **direction** de $\vec{u}$ ; le **même sens** si $k>0$, le **sens"
              r" contraire** si $k<0$ ; une longueur " + p(r"|k|\times\|\vec{u}\|") + r".",
              r"$\vec{u}\neq\vec{0}$ et $\vec{v}$ sont **colinéaires** quand il existe un réel $k$"
              r" tel que " + p(r"\vec{v}=k\vec{u}") + r" : même direction.",
              r"Le vecteur nul est colinéaire à tout vecteur ($\vec{0}=0\times\vec{u}$).",
              r"Si $\vec{i}$ et $\vec{j}$ ne sont pas colinéaires, tout vecteur s'écrit"
              r" $\vec{w}=x\vec{i}+y\vec{j}$."],
             'Pense à étirer une flèche, et à la retourner.')],
    [], 'Carte de cours : direction, sens et longueur de ku, colinéarité, vecteur nul, combinaison de'
    ' deux vecteurs non colinéaires', carte=True))

H_C6 = "k u a la direction de u ; son sens dépend du signe de k, sa longueur de |k|."
V_C6, S_C6 = serie_vf([
    (r"Vrai ou faux : le vecteur $-2\vec{u}$ a le même sens que $\vec{u}$.", False,
     [r"$-2<0$ : $-2\vec{u}$ a la direction de $\vec{u}$, mais le " + PRIM_T('sens contraire') + r"."]),
    (r"Vrai ou faux : $\|3\vec{u}\|=3\|\vec{u}\|$.", True,
     [r"La longueur de $k\vec{u}$ est $|k|\times\|\vec{u}\|$, ici $" + PRIM + r"{3\|\vec{u}\|}$."]),
    (r"Vrai ou faux : deux vecteurs colinéaires sont égaux.", False,
     [r"Colinéaires veut dire « même direction » seulement : $\vec{u}$ et $2\vec{u}$ sont"
      r" colinéaires, mais pas égaux (si $\vec{u}\neq\vec{0}$)."]),
    (r"Vrai ou faux : le vecteur nul est colinéaire à tout vecteur.", True,
     [r"$\vec{0}=" + PRIM + r"{0}\times\vec{u}$ pour tout vecteur $\vec{u}$."]),
    (r"Vrai ou faux : si $\vec{v}=-\vec{u}$, alors $\vec{u}$ et $\vec{v}$ sont colinéaires.", True,
     [r"$\vec{v}=" + PRIM + r"{(-1)}\,\vec{u}$ : ils ont la même direction (sens contraires)."])],
    H_C6)
ajouter('C6-cours-vrai-faux-colinearite', modele(
    'Cours : produit par un réel et colinéarité, vrai ou faux', N_COLIN, '2-290', 1, V_C6, S_C6,
    'Vrai ou faux : sens de -2u, longueur de 3u, colinéaires ≠ égaux, vecteur nul, -u'))

# =============================================================================================
# D. Base et coordonnées d'un vecteur · Cours (2-292, 2-434)
# =============================================================================================

ajouter('C7-cours-carte-base-et-coordonnees', modele(
    "Cours : base orthonormée et coordonnées d'un vecteur", N_COORD, '2-292', 1,
    [carte_v(r"Qu'est-ce qu'une base orthonormée ? Que sont les coordonnées d'un vecteur ?",
             [r"$(\vec{i},\vec{j})$ est une **base orthonormée** quand $\vec{i}$ et $\vec{j}$ ont des"
              r" directions perpendiculaires et $\|\vec{i}\|=\|\vec{j}\|=1$.",
              r"Tout vecteur s'écrit $\vec{u}=x\vec{i}+y\vec{j}$ : on note "
              + p(r"\vec{u}\begin{pmatrix}x\\y\end{pmatrix}") + r", ce sont ses **coordonnées**.",
              r"Sur un repère : $x$ est le déplacement horizontal, $y$ le déplacement vertical (comptés"
              r" avec leur signe).",
              r"Le vecteur position $\overrightarrow{OM}$ a les coordonnées du point $M$."],
             "Pense aux pas que l'on fait : combien vers la droite, combien vers le haut ?")],
    [], 'Carte de cours : base orthonormée, u = xi + yj, lecture sur un repère, vecteur position',
    carte=True))

H_C8 = "Les coordonnées de x i + y j sont (x ; y) : le coefficient de i d'abord, celui de j ensuite."
V_C8, S_C8 = serie_vf([
    (r"Vrai ou faux : le vecteur $\vec{u}=3\vec{i}-\vec{j}$ a pour coordonnées"
     r" $\begin{pmatrix}3\\-1\end{pmatrix}$.", True,
     [r"Le coefficient de $\vec{i}$ est $3$, celui de $\vec{j}$ est $-1$ : "
      + p(r"\vec{u}\begin{pmatrix}3\\-1\end{pmatrix}") + r"."]),
    (r"Vrai ou faux : le vecteur $\vec{u}=2\vec{j}$ a pour coordonnées"
     r" $\begin{pmatrix}2\\0\end{pmatrix}$.", False,
     [r"$\vec{u}=0\vec{i}+2\vec{j}$ : " + p(r"\vec{u}\begin{pmatrix}0\\2\end{pmatrix}") + r"."]),
    (r"Vrai ou faux : deux vecteurs égaux ont les mêmes coordonnées.", True,
     [r"Les coordonnées décrivent le déplacement : même déplacement, " + PRIM_T('mêmes coordonnées') + r"."]),
    (r"Vrai ou faux : les coordonnées d'un vecteur dépendent du représentant choisi.", False,
     [r"Tous les représentants d'un vecteur décrivent le même déplacement : ils ont "
      + PRIM_T('les mêmes coordonnées') + r"."]),
    (r"Vrai ou faux : une base formée de deux vecteurs de directions perpendiculaires est toujours"
     r" orthonormée.", False,
     [r"Il faut aussi $\|\vec{i}\|=\|\vec{j}\|=" + PRIM + r"{1}$ : perpendiculaires ne suffit pas."])],
    H_C8)
ajouter('C8-cours-vrai-faux-coordonnees', modele(
    "Cours : coordonnées d'un vecteur, vrai ou faux", N_COORD, '2-434', 1, V_C8, S_C8,
    'Vrai ou faux : 3i - j, 2j, vecteurs égaux, représentants, base orthogonale non normée'))

# =============================================================================================
# E. Calculer avec des coordonnées · Cours (2-300, 2-293) et Méthodes (2-294)
# =============================================================================================

ajouter('C9-cours-carte-calculer-avec-des-coordonnees', modele(
    'Cours : calculer avec des coordonnées', N_COORD, '2-300', 1,
    [carte_v(r"Dans une base, comment calcule-t-on les coordonnées de $\overrightarrow{AB}$, de"
             r" $\vec{u}+\vec{v}$, de $k\vec{u}$ ? Et la norme de $\vec{u}$ ?",
             [r"" + p(r"\overrightarrow{AB}\begin{pmatrix}x_B-x_A\\y_B-y_A\end{pmatrix}")
              + r" : arrivée moins départ.",
              r"Avec $\vec{u}\begin{pmatrix}x\\y\end{pmatrix}$ et $\vec{v}\begin{pmatrix}x'\\y'\end{pmatrix}$ :"
              r" $\vec{u}+\vec{v}\begin{pmatrix}x+x'\\y+y'\end{pmatrix}$ et"
              r" $k\vec{u}\begin{pmatrix}kx\\ky\end{pmatrix}$.",
              r"$\vec{u}=\vec{v}$ si et seulement si $x=x'$ et $y=y'$.",
              r"Dans une base **orthonormée** : " + p(r"\|\vec{u}\|=\sqrt{x^2+y^2}") + r"."],
             'Pense « arrivée moins départ » pour un vecteur entre deux points.')],
    [], 'Carte de cours : coordonnées de AB, de u + v, de ku, égalité, norme en base orthonormée',
    carte=True))

H_C10 = "Arrivée moins départ ; et la norme se calcule par Pythagore, en base orthonormée seulement."
V_C10, S_C10 = serie_vf([
    (r"Vrai ou faux : $\overrightarrow{AB}\begin{pmatrix}x_A-x_B\\y_A-y_B\end{pmatrix}$.", False,
     [r"C'est « arrivée moins départ » : "
      + p(r"\overrightarrow{AB}\begin{pmatrix}x_B-x_A\\y_B-y_A\end{pmatrix}") + r".",
      r"$\begin{pmatrix}x_A-x_B\\y_A-y_B\end{pmatrix}$ sont les coordonnées de $\overrightarrow{BA}$."]),
    (r"Vrai ou faux : si $\vec{u}\begin{pmatrix}x\\y\end{pmatrix}$, alors $3\vec{u}$ a pour"
     r" coordonnées $\begin{pmatrix}3x\\3y\end{pmatrix}$.", True,
     [r"On multiplie " + PRIM_T('chaque coordonnée') + r" par $3$."]),
    (r"Vrai ou faux : dans une base orthonormée, si $\vec{u}\begin{pmatrix}x\\y\end{pmatrix}$,"
     r" alors $\|\vec{u}\|=x+y$.", False,
     [r"Par le théorème de Pythagore : " + p(r"\|\vec{u}\|=\sqrt{x^2+y^2}") + r".",
      r"Par exemple $\vec{u}\begin{pmatrix}3\\4\end{pmatrix}$ : $\|\vec{u}\|=5$, pas $7$."]),
    (r"Vrai ou faux : la formule $\|\vec{u}\|=\sqrt{x^2+y^2}$ vaut dans n'importe quelle base.", False,
     [r"Elle vient du théorème de Pythagore : il faut $\vec{i}\perp\vec{j}$ et"
      r" $\|\vec{i}\|=\|\vec{j}\|=1$, une base " + PRIM_T('orthonormée') + r"."]),
    (r"Vrai ou faux : $\vec{u}\begin{pmatrix}2\\-1\end{pmatrix}+\vec{v}\begin{pmatrix}-2\\1\end{pmatrix}"
     r"=\vec{0}$.", True,
     [r"$2+(-2)=0$ et $-1+1=0$ : $\vec{u}+\vec{v}" + PRIM + r"{\begin{pmatrix}0\\0\end{pmatrix}}$,"
      r" c'est le vecteur nul ($\vec{v}=-\vec{u}$)."])],
    H_C10)
ajouter('C10-cours-vrai-faux-calculer-avec-des-coordonnees', modele(
    'Cours : calculer avec des coordonnées, vrai ou faux', N_NORME, '2-293', 1, V_C10, S_C10,
    'Vrai ou faux : AB arrivée moins départ, 3u, norme ≠ x + y, base orthonormée, u + v = 0'))

H_M1 = "Écris d'abord ce que tu connais, puis la relation entre les vecteurs : la formule vient après."
V_M1, S_M1 = serie_choix([
    (r"On connaît les points $A(x_A\,;\,y_A)$ et $B(x_B\,;\,y_B)$. Pour obtenir les coordonnées de"
     r" $\overrightarrow{AB}$, quel calcul fait-on ?",
     r"$\begin{pmatrix}x_B-x_A\\y_B-y_A\end{pmatrix}$",
     [r"$\begin{pmatrix}x_A-x_B\\y_A-y_B\end{pmatrix}$", r"$\begin{pmatrix}x_A+x_B\\y_A+y_B\end{pmatrix}$",
      r"$\begin{pmatrix}x_B-x_A\\x_B-y_A\end{pmatrix}$"],
     [r"Arrivée moins départ : " + p(r"\overrightarrow{AB}\begin{pmatrix}x_B-x_A\\y_B-y_A\end{pmatrix}") + r"."],
     ('arrivée − départ', ['départ − arrivée', 'somme', 'abscisse et ordonnée mêlées'])),
    (r"On connaît le point $A(x_A\,;\,y_A)$ et le vecteur $\overrightarrow{AB}\begin{pmatrix}a\\b\end{pmatrix}$."
     r" Pour obtenir les coordonnées de $B$, quel calcul fait-on ?",
     r"$x_B=x_A+a$ et $y_B=y_A+b$",
     [r"$x_B=x_A-a$ et $y_B=y_A-b$", r"$x_B=a$ et $y_B=b$", r"$x_B=a-x_A$ et $y_B=b-y_A$"],
     [r"$a=x_B-x_A$, donc " + p(r"x_B=x_A+a") + r" ; de même $y_B=y_A+b$."],
     ('x_A + a', ['x_A − a', 'les coordonnées du vecteur', 'a − x_A'])),
    (r"$A'$ est l'image du point $A(x_A\,;\,y_A)$ par la translation de vecteur"
     r" $\vec{u}\begin{pmatrix}a\\b\end{pmatrix}$. Pour obtenir les coordonnées de $A'$, quel calcul fait-on ?",
     r"$x_{A'}=x_A+a$ et $y_{A'}=y_A+b$, car $\overrightarrow{AA'}=\vec{u}$",
     [r"$x_{A'}=x_A-a$ et $y_{A'}=y_A-b$", r"$x_{A'}=a\,x_A$ et $y_{A'}=b\,y_A$",
      r"$x_{A'}=a$ et $y_{A'}=b$"],
     [r"La translation de vecteur $\vec{u}$ envoie $A$ sur $A'$ tel que "
      + p(r"\overrightarrow{AA'}=\vec{u}") + r" : $x_{A'}-x_A=a$, donc $x_{A'}=x_A+a$."],
     ('AA\' = u', ['x_A − a', 'produit', 'les coordonnées du vecteur'])),
    (r"On connaît les points $A$, $B$ et $C$. Pour trouver le point $D$ tel que $ABCD$ soit un"
     r" parallélogramme, quelle égalité utilise-t-on ?",
     r"$\overrightarrow{AB}=\overrightarrow{DC}$",
     [r"$\overrightarrow{AB}=\overrightarrow{CD}$", r"$\overrightarrow{AB}=\overrightarrow{AC}$",
      r"$AB=DC$ (les longueurs)"],
     [r"$ABCD$ est un parallélogramme si et seulement si "
      + p(r"\overrightarrow{AB}=\overrightarrow{DC}") + r" : on lit les sommets dans l'ordre,"
      r" $A\to B$ et $D\to C$ vont dans le même sens."],
     ('AB = DC', ['AB = CD', 'AB = AC', 'longueurs'])),
    (r"Dans un repère orthonormé, on connaît les coordonnées $x$ et $y$ de $\vec{u}$. Pour obtenir"
     r" la longueur $\|\vec{u}\|$, quel calcul fait-on ?",
     r"$\sqrt{x^2+y^2}$",
     [r"$x+y$", r"$x^2+y^2$", r"$\sqrt{x+y}$"],
     [r"Par le théorème de Pythagore : " + p(r"\|\vec{u}\|=\sqrt{x^2+y^2}") + r"."],
     ('√(x² + y²)', ['x + y', 'racine oubliée', '√(x + y)']))],
    H_M1)
ajouter('M1-methode-quel-calcul-avec-des-coordonnees', modele(
    'Méthode : vecteurs et coordonnées, quel calcul', N_COORD, '2-294', 2, V_M1, S_M1,
    'Choisir le calcul : AB arrivée moins départ, B = A + AB, translation, AB = DC, norme (pièges :'
    ' départ − arrivée, AB = CD, x + y)', delay=45))

# =============================================================================================
# F. Distance et milieu · Cours (2-302, 2-301)
# =============================================================================================

ajouter('C11-cours-carte-distance-et-milieu', modele(
    'Cours : distance et milieu dans un repère', N_MIL, '2-302', 1,
    [carte_v(r"Dans un repère, comment calcule-t-on la distance $AB$ ? Les coordonnées du milieu de $[AB]$ ?",
             [r"Dans un repère **orthonormé** : "
              + p(r"AB=\sqrt{(x_B-x_A)^2+(y_B-y_A)^2}") + r", la norme de $\overrightarrow{AB}$.",
              r"Le milieu $I$ de $[AB]$ : "
              + p(r"I\left(\dfrac{x_A+x_B}{2}\,;\,\dfrac{y_A+y_B}{2}\right)") + r" (dans tout repère).",
              r"$ABCD$ est un parallélogramme si et seulement si ses diagonales $[AC]$ et $[BD]$ ont le"
              r" même milieu.",
              r"Dans un repère qui n'est pas orthonormé, la formule de la distance ne vaut pas."],
             'Pense à Pythagore pour la distance, à une moyenne pour le milieu.')],
    [], 'Carte de cours : distance en repère orthonormé, milieu, diagonales du parallélogramme',
    carte=True))

H_C12 = "La distance : Pythagore dans un repère orthonormé. Le milieu : la moyenne des coordonnées."
V_C12, S_C12 = serie_vf([
    (r"Vrai ou faux : dans un repère orthonormé, $AB=\sqrt{(x_B-x_A)^2+(y_B-y_A)^2}$.", True,
     [r"$AB$ est la norme de $\overrightarrow{AB}\begin{pmatrix}x_B-x_A\\y_B-y_A\end{pmatrix}$ :"
      r" " + PRIM_T('Pythagore') + r"."]),
    (r"Vrai ou faux : dans un repère orthonormé, $AB=(x_B-x_A)+(y_B-y_A)$.", False,
     [r"On n'ajoute pas les écarts : " + p(r"AB=\sqrt{(x_B-x_A)^2+(y_B-y_A)^2}") + r".",
      r"Ta formule peut même donner une longueur négative."]),
    (r"Vrai ou faux : le milieu de $[AB]$ a pour coordonnées"
     r" $\left(\dfrac{x_B-x_A}{2}\,;\,\dfrac{y_B-y_A}{2}\right)$.", False,
     [r"C'est la moyenne : " + p(r"\left(\dfrac{x_A+x_B}{2}\,;\,\dfrac{y_A+y_B}{2}\right)") + r".",
      r"$\dfrac{x_B-x_A}{2}$ est la moitié de l'écart, pas une abscisse."]),
    (r"Vrai ou faux : $ABCD$ est un parallélogramme si et seulement si $[AC]$ et $[BD]$ ont le même"
     r" milieu.", True,
     [r"Un quadrilatère est un parallélogramme si et seulement si " + PRIM_T('ses diagonales ont le même milieu') + r"."]),
    (r"Vrai ou faux : $AB=BA$.", True,
     [r"Une distance ne dépend pas de l'ordre : $(x_A-x_B)^2=(x_B-x_A)^2$. En revanche"
      r" $\overrightarrow{BA}=" + PRIM + r"{-\overrightarrow{AB}}$."])],
    H_C12)
ajouter('C12-cours-vrai-faux-distance-et-milieu', modele(
    'Cours : distance et milieu, vrai ou faux', N_MIL, '2-301', 1, V_C12, S_C12,
    'Vrai ou faux : formule de la distance, somme des écarts, milieu = moyenne, diagonales, AB = BA'))

# =============================================================================================
# G. Déterminant et colinéarité · Cours (2-295, 2-435)
# =============================================================================================

ajouter('C13-cours-carte-determinant-et-colinearite', modele(
    'Cours : déterminant et colinéarité', N_COLIN, '2-295', 1,
    [carte_v(r"Qu'est-ce que le déterminant de deux vecteurs ? À quoi sert-il ?",
             [r"Dans une base orthonormée, avec $\vec{u}\begin{pmatrix}x\\y\end{pmatrix}$ et"
              r" $\vec{v}\begin{pmatrix}x'\\y'\end{pmatrix}$ : "
              + p(r"\det(\vec{u},\vec{v})=\begin{vmatrix}x&x'\\y&y'\end{vmatrix}=xy'-x'y") + r".",
              r"$\vec{u}$ et $\vec{v}$ sont **colinéaires** si et seulement si"
              r" $\det(\vec{u},\vec{v})=0$, c'est-à-dire si leurs coordonnées sont proportionnelles.",
              r"$A$, $B$, $C$ **alignés** si et seulement si $\overrightarrow{AB}$ et"
              r" $\overrightarrow{AC}$ sont colinéaires.",
              r"$(AB)$ et $(CD)$ **parallèles** si et seulement si $\overrightarrow{AB}$ et"
              r" $\overrightarrow{CD}$ sont colinéaires."],
             'Pense à un produit en croix.')],
    [], 'Carte de cours : det = xy\' - x\'y, colinéarité, alignement, parallélisme', carte=True))

H_C14 = "det(u, v) = xy' − x'y : un produit en croix, avec un signe moins."
V_C14, S_C14 = serie_vf([
    (r"Vrai ou faux : si $\vec{u}\begin{pmatrix}x\\y\end{pmatrix}$ et $\vec{v}\begin{pmatrix}x'\\y'\end{pmatrix}$,"
     r" alors $\det(\vec{u},\vec{v})=xy'+x'y$.", False,
     [r"C'est une différence : " + p(r"\det(\vec{u},\vec{v})=xy'-x'y") + r"."]),
    (r"Vrai ou faux : $\det(\vec{u},\vec{v})=0$ si et seulement si $\vec{u}$ et $\vec{v}$ sont"
     r" colinéaires.", True,
     [r"C'est le " + PRIM_T('critère de colinéarité') + r" (démontré en cours)."]),
    (r"Vrai ou faux : les points $A$, $B$ et $C$ sont alignés si et seulement si"
     r" $\det\left(\overrightarrow{AB},\overrightarrow{AC}\right)=0$.", True,
     [r"$A$, $B$, $C$ alignés $\iff$ $\overrightarrow{AB}$ et $\overrightarrow{AC}$ colinéaires"
      r" $\iff$ " + p(r"\det\left(\overrightarrow{AB},\overrightarrow{AC}\right)=0") + r"."]),
    (r"Vrai ou faux : $\det(\vec{u},\vec{v})=\det(\vec{v},\vec{u})$ pour tous vecteurs $\vec{u}$ et"
     r" $\vec{v}$.", False,
     [r"$\det(\vec{v},\vec{u})=x'y-xy'=" + PRIM + r"{-\det(\vec{u},\vec{v})}$ : on obtient l'opposé"
      r" (égaux seulement quand ils sont nuls)."]),
    (r"Vrai ou faux : $\vec{u}\begin{pmatrix}2\\3\end{pmatrix}$ et $\vec{v}\begin{pmatrix}4\\6\end{pmatrix}$"
     r" sont colinéaires.", True,
     [r"$\det(\vec{u},\vec{v})=2\times6-4\times3=" + PRIM + r"{0}$ ; d'ailleurs $\vec{v}=2\vec{u}$."])],
    H_C14)
ajouter('C14-cours-vrai-faux-determinant', modele(
    'Cours : déterminant et colinéarité, vrai ou faux', N_COLIN, '2-435', 1, V_C14, S_C14,
    'Vrai ou faux : formule du déterminant, critère de colinéarité, alignement, det(v, u), un exemple'))

# =============================================================================================
# H. Problèmes de géométrie · Méthodes (2-493)
# =============================================================================================

H_M2 = "Que veut-on démontrer : un alignement, un parallélisme, une égalité de longueurs, un angle droit ?"
V_M2, S_M2 = serie_choix([
    (r"Dans un repère, on veut démontrer que les points $A$, $B$ et $C$ sont alignés. Quelle méthode"
     r" choisit-on ?",
     r"calculer $\det\left(\overrightarrow{AB},\overrightarrow{AC}\right)$ et vérifier qu'il est nul",
     [r"calculer $AB$, $AC$ et $BC$ et vérifier que $AB=AC$",
      r"calculer les coordonnées du milieu de $[AB]$",
      r"vérifier que $\overrightarrow{AB}=\overrightarrow{AC}$"],
     [r"Alignés $\iff$ $\overrightarrow{AB}$ et $\overrightarrow{AC}$ colinéaires $\iff$ "
      + p(r"\det\left(\overrightarrow{AB},\overrightarrow{AC}\right)=0") + r"."],
     ('déterminant', ['longueurs', 'milieu', 'vecteurs égaux'])),
    (r"Dans un repère, on veut démontrer que $ABCD$ est un parallélogramme. Quelle méthode"
     r" choisit-on ?",
     r"vérifier que $\overrightarrow{AB}=\overrightarrow{DC}$ (mêmes coordonnées)",
     [r"vérifier que $\overrightarrow{AB}=\overrightarrow{CD}$",
      r"vérifier que $\det\left(\overrightarrow{AB},\overrightarrow{AC}\right)=0$",
      r"vérifier que $AB=BC$"],
     [r"$ABCD$ parallélogramme $\iff$ " + p(r"\overrightarrow{AB}=\overrightarrow{DC}")
      + r" (ou : $[AC]$ et $[BD]$ ont le même milieu)."],
     ('AB = DC', ['AB = CD', 'alignement', 'côtés consécutifs égaux'])),
    (r"Dans un repère orthonormé, on veut démontrer que le triangle $ABC$ est rectangle. Quelle méthode"
     r" choisit-on ?",
     r"calculer $AB^2$, $AC^2$ et $BC^2$ et appliquer la réciproque du théorème de Pythagore",
     [r"vérifier que $\det\left(\overrightarrow{AB},\overrightarrow{AC}\right)=0$",
      r"vérifier que $\overrightarrow{AB}=\overrightarrow{BC}$",
      r"calculer les coordonnées du milieu de $[BC]$ seulement"],
     [r"Un angle droit se démontre ici par les longueurs : si "
      + p(r"BC^2=AB^2+AC^2") + r", le triangle est rectangle en $A$.",
      r"Un déterminant nul dirait que $A$, $B$, $C$ sont alignés : ce ne serait plus un triangle."],
     ('Pythagore', ['colinéarité', 'vecteurs égaux', 'milieu seul'])),
    (r"Dans un repère orthonormé, on veut démontrer que le triangle $ABC$ est isocèle en $A$. Quelle"
     r" méthode choisit-on ?",
     r"calculer $AB$ et $AC$ et vérifier qu'elles sont égales",
     [r"vérifier que $\overrightarrow{AB}=\overrightarrow{AC}$",
      r"vérifier que $\det\left(\overrightarrow{AB},\overrightarrow{AC}\right)=0$",
      r"calculer $BC$ seulement"],
     [r"Isocèle en $A$ : " + p(r"AB=AC") + r", deux longueurs.",
      r"$\overrightarrow{AB}=\overrightarrow{AC}$ voudrait dire $B=C$."],
     ('deux longueurs', ['vecteurs égaux', 'alignement', 'une seule longueur'])),
    (r"Dans un repère, on veut démontrer que les droites $(AB)$ et $(CD)$ sont parallèles. Quelle"
     r" méthode choisit-on ?",
     r"calculer $\det\left(\overrightarrow{AB},\overrightarrow{CD}\right)$ et vérifier qu'il est nul",
     [r"vérifier que $AB=CD$", r"vérifier que $[AB]$ et $[CD]$ ont le même milieu",
      r"calculer $\det\left(\overrightarrow{AB},\overrightarrow{AC}\right)$"],
     [r"$(AB)\parallel(CD)$ $\iff$ $\overrightarrow{AB}$ et $\overrightarrow{CD}$ colinéaires $\iff$ "
      + p(r"\det\left(\overrightarrow{AB},\overrightarrow{CD}\right)=0") + r".",
      r"Des longueurs égales ne disent rien de la direction."],
     ('det(AB, CD)', ['longueurs', 'même milieu', 'det(AB, AC)'])),
    (r"Sans repère, on sait que $I$ est le milieu de $[AB]$ et on veut exprimer"
     r" $\overrightarrow{MA}+\overrightarrow{MB}$ en fonction de $\overrightarrow{MI}$. Quelle méthode"
     r" choisit-on ?",
     r"écrire $\overrightarrow{MA}=\overrightarrow{MI}+\overrightarrow{IA}$ et"
     r" $\overrightarrow{MB}=\overrightarrow{MI}+\overrightarrow{IB}$ (Chasles), avec"
     r" $\overrightarrow{IA}+\overrightarrow{IB}=\vec{0}$",
     [r"placer un repère et calculer des longueurs",
      r"écrire $\overrightarrow{MA}+\overrightarrow{MB}=\overrightarrow{AB}$",
      r"utiliser le déterminant"],
     [r"Chasles fait apparaître $I$, et $I$ milieu donne $\overrightarrow{IA}+\overrightarrow{IB}=\vec{0}$ :"
      r" " + p(r"\overrightarrow{MA}+\overrightarrow{MB}=2\overrightarrow{MI}") + r"."],
     ('Chasles et milieu', ['longueurs', 'somme confondue avec AB', 'déterminant']))],
    H_M2)
ajouter('M2-methode-quelle-methode-probleme-de-geometrie', modele(
    'Méthode : problème de géométrie, quelle méthode', N_VECT, '2-493', 2, V_M2, S_M2,
    'Choisir l\'outil : déterminant (alignement, parallélisme), AB = DC (parallélogramme),'
    ' longueurs (rectangle, isocèle), Chasles et milieu (pièges : longueurs pour l\'alignement,'
    ' AB = CD, colinéarité pour l\'angle droit)', delay=45))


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
