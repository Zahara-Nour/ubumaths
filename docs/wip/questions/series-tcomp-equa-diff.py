"""Écrit les 14 modèles neufs du chantier series-tcomp-equa-diff (Terminale maths complémentaires,
« Trouver une fonction à partir de sa vitesse de variation : primitives et équations différentielles ») dans
scripts/questions/tcomp-series-equa-diff/.

Phase 0 : docs/wip/series-tcomp-equa-diff-progress.md, section « Lot des modèles : phase 0 », W1 à W14.

Formes : Cours = cartes (`courseCard`, modèle à part) ou choix simple ; Méthodes = choix simple de la démarche,
sans calcul, ou étapes à ranger ; Applications et Problèmes = cases à écriture, trois erreurs prévues par case
(valeurs fixes, calculées et comparées ici : aucune erreur n'égale la bonne réponse). Les choix et les étapes
à ranger n'ont pas d'erreur prévue : le piège de chaque option est dit dans la correction. Un coup de pouce par
variation.

Usage : python3 docs/wip/questions/series-tcomp-equa-diff.py scripts/questions/tcomp-series-equa-diff
"""
import json
import math
import os
import sys

DOSSIER = sys.argv[1]

# ---------------------------------------------------------------------------------------------
# Briques (comme docs/wip/questions/series-tcomp-geometrique.py)
# ---------------------------------------------------------------------------------------------

# Messages d'erreur tels que la résolution les réécrit (sortie « obtenu » de question:specs) : les specs
# attendent cette forme.
REECRIT = {
 "Tu as oublié le $-6$ du second membre : en comparant les deux membres, il faut $2k-6=0$.": "Tu as oublié le $-6$ du second membre : en comparant les deux membres, il faut $2 k - 6 = 0$.",
 "Vérifie le signe : $2k-6=0$ donne $k=3$. La solution constante de $y'=ay+b$ est $-\\dfrac{b}{a}$.": "Vérifie le signe : $2 k - 6 = 0$ donne $k = 3$. La solution constante de $y'=ay+b$ est $-\\dfrac{b}{a}$.",
 "Dérive bien l'exponentielle : la dérivée de l'exponentielle de $2x$ est $2$ fois l'exponentielle de $2x$, pas l'exponentielle elle-même.": "Dérive bien l'exponentielle : la dérivée de l'exponentielle de $2 x$ est $2$ fois l'exponentielle de $2 x$, pas l'exponentielle elle-même.",
 "$f(0)=C+3$ : il faut retirer la constante $3$ avant de trouver $C$.": "$f\\left( 0 \\right) = C + 3$ : il faut retirer la constante $3$ avant de trouver $C$.",
 "$C+3=5$ donne $C=5-3$ : vérifie le signe.": "$C + 3 = 5$ donne $C = 5 - 3$ : vérifie le signe.",
 "L'exponentielle de $0$ vaut $1$, pas le nombre e : on a simplement $f(0)=C+3$.": "L'exponentielle de $0$ vaut $1$, pas le nombre e : on a simplement $f\\left( 0 \\right) = C + 3$.",
 "Tu as remplacé $y'$ par $f(x)$. Il faut **dériver** : $f'(x)=2x+k$, puis comparer avec $2x+3$.": "Tu as remplacé $y'$ par $f\\left( x \\right)$. Il faut **dériver** : $f'\\left( x \\right) = 2 x + k$, puis comparer avec $2 x + 3$.",
 "$2x+k=2x+3$ pour tout $x$ donne $k=3$ : vérifie le signe.": "$2 x + k = 2 x + 3$ pour tout $x$ donne $k = 3$ : vérifie le signe.",
 "Tu as comparé $f(1)$ et non $f'(1)$ : c'est la **dérivée** qui doit valoir $2x+3$.": "Tu as comparé $f\\left( 1 \\right)$ et non $f'\\left( 1 \\right)$ : c'est la **dérivée** qui doit valoir $2 x + 3$.",
 "La pente se prend au point de départ du pas, $x_n$, pas au point d'arrivée $x_n+h$.": "La pente se prend au point de départ du pas, $x_n$, pas au point d'arrivée $x_n + h$.",
 "La condition initiale ne donne pas $C$ directement : on écrit $f(0)=C+c$, où $c$ est la solution constante, puis on en déduit $C$.": "La condition initiale ne donne pas $C$ directement : on écrit $f\\left( 0 \\right) = C + c$, où $c$ est la solution constante, puis on en déduit $C$.",
 "La constante $C$ **multiplie** l'exponentielle : $N(t)=Ce^{0{,}03t}$, et $N(0)=C$.": "La constante $C$ **multiplie** l'exponentielle : $N(t)=Ce^{0{,}03t}$, et $N \\left( 0 \\right) = C$.",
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


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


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


def specs_ranger(vi, juste):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct'),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect')]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect'))
    return out


def distinctes(nom, juste, erreurs):
    """Garde : aucune erreur prévue n'égale la bonne réponse, ni une autre erreur."""
    valeurs = [juste] + erreurs
    for i, a in enumerate(valeurs):
        for b in valeurs[i + 1:]:
            if math.isinf(a) or math.isinf(b):
                assert a != b, f'{nom} : deux réponses égales ({a})'
            else:
                assert abs(a - b) > 1e-9, f'{nom} : deux réponses égales ({a})'


def fonctions_distinctes(nom, juste, erreurs):
    """Garde pour une réponse fonction : comparée en plusieurs valeurs de t."""
    for k, f in enumerate(erreurs):
        assert any(abs(juste(t) - f(t)) > 1e-6 for t in (0, 0.5, 1, 2, 5)), f'{nom} : erreur {k} = juste'
        for g in erreurs[k + 1:]:
            assert any(abs(g(t) - f(t)) > 1e-6 for t in (0, 0.5, 1, 2, 5)), f'{nom} : deux erreurs égales'


def arr(x, n):
    """Arrondi à 10^-n, écrit avec un point (réponse attendue) et avec une virgule (specs)."""
    s = f'{round(x + 1e-12, n):.{n}f}'
    if n > 0:
        s = s.rstrip('0').rstrip('.')
    return s, s.replace('.', '{,}')


N_PRIM = 'Équations différentielles > y′ = f > primitives : notion'
N_REF = 'Équations différentielles > y′ = f > primitives des fonctions de référence'
N_FORME = 'Équations différentielles > y′ = f > forme (v′∘u)×u′'
N_SOL = 'Équations différentielles > Généralités > notion de solution'
N_AY = 'Équations différentielles > y′ = ay'
N_AYB = 'Équations différentielles > y′ = ay + b'
N_EULER = "Équations différentielles > Généralités > méthode d'Euler"

MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


P0 = r'\textcolor{{{color:primary.0}}}{'

# Places dans l'ordre AFFICHÉ, relevées par scripts/questions/ranger-attendus.ts.
ORDRES = {'W11-0': ['3', '0', '1', '2'], 'W11-1': ['4', '0', '1', '2', '3']}

# =============================================================================================
# W1 — Carte : primitive d'une fonction
# =============================================================================================

VERSO_W1 = [
    r"$f$ est une fonction définie sur un intervalle $I$. Une **primitive** de $f$ sur $I$ est une fonction"
    r" $F$ dérivable sur $I$ telle que $F'=f$ sur $I$.",
    r"Autrement dit, $F$ est une solution de l'équation différentielle $y'=f$ : on connaît la vitesse de"
    r" variation $f$, on cherche la fonction.",
    r"Si $F$ est une primitive de $f$, alors pour toute constante $C$, $F+C$ en est une aussi : $(F+C)'=F'=f$.",
    r"Deux primitives de $f$ sur $I$ **diffèrent d'une constante** : si $F$ et $G$ en sont, $G-F$ est"
    r" constante sur $I$.",
    r"Pour $x_0$ dans $I$ et un réel $y_0$, il existe **une seule** primitive $F$ de $f$ telle que"
    r" $F(x_0)=y_0$.",
    r"Exemple : $F(x)=x^2$ et $G(x)=x^2+7$ sont deux primitives de $f(x)=2x$ ; celle qui vaut $3$ en $0$"
    r" est $x\mapsto x^2+3$."]
ajouter('W1-cours-carte-primitive', modele(
    "Carte : primitive d'une fonction", N_PRIM, 'TCOMP-246', 1,
    [carte_v("Qu'est-ce qu'une primitive d'une fonction f sur un intervalle I ? Combien f en a-t-elle, et"
             " combien prennent une valeur donnée en un point ?", VERSO_W1,
             'Une primitive se reconnaît en la dérivant.'),
     carte_v(r"$F(x)=x^2$ et $G(x)=x^2+7$ : pourquoi sont-elles toutes deux des primitives de $f(x)=2x$ ?"
             r" Laquelle des primitives de $f$ vaut $3$ en $0$ ?", VERSO_W1,
             'Dérive F et G, puis compare-les.')],
    [], "Carte de cours : F′ = f sur I, solution de y′ = f, F + C aussi primitive, deux primitives"
    " diffèrent d'une constante, une seule avec F(x₀) = y₀", cours=True, carte=True))

# =============================================================================================
# W2 — Cours : primitives, vrai ou faux (choix simple)
# =============================================================================================

H_W2 = r"Une primitive $F$ de $f$ vérifie $F'=f$ : dérive pour vérifier."
ajouter('W2-cours-primitives-vrai-ou-faux', modele(
    'Cours : primitives, vrai ou faux', N_PRIM, 'TCOMP-247', 1,
    [choix(r"$f$ est une fonction définie sur un intervalle $I$. Dire que $F$ est une primitive de $f$"
           r" sur $I$ signifie :",
           r"$F$ est dérivable sur $I$ et $F'=f$",
           [r"$f$ est dérivable sur $I$ et $f'=F$",
            r"$F'=f'$ sur $I$",
            r"$F=f+C$, pour une constante $C$"],
           [r"Par définition, $F$ est une primitive de $f$ sur $I$ quand $F'=f$ sur $I$.",
            r"$f'=F$ dit l'inverse : ce serait $f$ qui serait une primitive de $F$. Et $F=f+C$ confond"
            r" « primitive » et « constante ajoutée »."], H_W2),
     choix(r"$F$ est une primitive de $f$ sur $I$. La fonction $G$ définie sur $I$ par $G(x)=F(x)+5$ :",
           r"est aussi une primitive de $f$ sur $I$",
           [r"n'est pas une primitive de $f$, car $G'=f+5$",
            r"est une primitive de $f+5$",
            r"n'est une primitive de $f$ que si $F(0)=-5$"],
           [r"$G'(x)=F'(x)+0=f(x)$ : la dérivée d'une constante est nulle, donc $G$ est aussi une"
            r" primitive de $f$.",
            r"Le piège : croire que le $+5$ se retrouve dans la dérivée. Une primitive de $f+5$ serait"
            r" $F(x)+5x$."], H_W2),
     choix(r"$F$ et $G$ sont deux primitives d'une même fonction $f$ sur un intervalle $I$. Alors :",
           r"$G-F$ est constante sur $I$",
           [r"$G=F$ sur $I$",
            r"$G-F=f$ sur $I$",
            r"$G+F$ est constante sur $I$"],
           [r"$(G-F)'=G'-F'=f-f=0$ sur l'intervalle $I$ : $G-F$ est constante.",
            r"$G$ et $F$ ne sont pas forcément égales : $x^2$ et $x^2+1$ sont deux primitives de $2x$."],
           H_W2),
     choix(r"$f$ est une fonction continue sur un intervalle $I$ qui contient $1$. Combien $f$ a-t-elle de"
           r" primitives $F$ sur $I$ telles que $F(1)=2$ ?",
           r"une seule",
           [r"une infinité",
            r"aucune",
            r"deux"],
           [r"Les primitives de $f$ sont les $F+C$, $C$ réel. La condition $F(1)+C=2$ fixe $C$ : il y en a"
            r" **une seule**.",
            r"« Une infinité » est le nombre de primitives **sans** condition."], H_W2)],
    specs_choix(0, 'définition', ["f′ = F", "F′ = f′", "F = f + C"])
    + specs_choix(1, 'F + 5 primitive', ['G′ = f + 5', 'primitive de f + 5', 'si F(0) = −5'])
    + specs_choix(2, 'G − F constante', ['G = F', 'G − F = f', 'G + F constante'])
    + specs_choix(3, 'une seule', ['une infinité', 'aucune', 'deux']),
    "Choix : définition F′ = f, F + 5 aussi primitive, deux primitives diffèrent d'une constante, une seule"
    " primitive telle que F(1) = 2", cours=True, delay=30))

# =============================================================================================
# W3 — Carte : primitives des fonctions de référence
# =============================================================================================

VERSO_W3 = [
    r"Sur un intervalle où la fonction est définie, une primitive de :",
    r"$x\mapsto a$ ($a$ réel) est $x\mapsto ax$ ;",
    r"$x\mapsto x^n$ ($n$ entier, $n\neq-1$) est $x\mapsto\dfrac{x^{n+1}}{n+1}$ ;",
    r"$x\mapsto\dfrac{1}{x^2}$ est $x\mapsto-\dfrac{1}{x}$ (sur $]0;+\infty[$ ou $]-\infty;0[$) ;",
    r"$x\mapsto\dfrac{1}{\sqrt{x}}$ est $x\mapsto2\sqrt{x}$ (sur $]0;+\infty[$) ;",
    r"$x\mapsto\dfrac{1}{x}$ est $x\mapsto\ln x$ (sur $]0;+\infty[$) ;",
    r"$x\mapsto e^{x}$ est $x\mapsto e^{x}$.",
    r"Linéarité : si $F$ et $G$ sont des primitives de $f$ et $g$, alors $F+G$ est une primitive de $f+g$,"
    r" et $kF$ une primitive de $kf$.",
    r"Exemple : une primitive de $3x^2-\dfrac{4}{x}$ sur $]0;+\infty[$ est $x^3-4\ln x$."]
ajouter('W3-cours-carte-primitives-de-reference', modele(
    'Carte : primitives des fonctions de référence', N_REF, 'TCOMP-251', 1,
    [carte_v(r"Donne une primitive de chaque fonction de référence : $a$, $x^n$ ($n\neq-1$), $\dfrac{1}{x^2}$,"
             r" $\dfrac{1}{\sqrt{x}}$, $\dfrac{1}{x}$, $e^{x}$. Comment primitiver une somme ?", VERSO_W3,
             "Pense à l'envers : quelle fonction a pour dérivée celle-ci ?"),
     carte_v(r"Quelle est une primitive de $3x^2-\dfrac{4}{x}$ sur $]0;+\infty[$ ? Sur quelles primitives"
             r" de référence s'appuie-t-on ?", VERSO_W3,
             'Primitive chaque terme, puis additionne.')],
    [], "Carte de cours : primitives de a, xⁿ (n ≠ −1), 1/x², 1/√x, 1/x, eˣ, linéarité, exemple",
    cours=True, carte=True))

# =============================================================================================
# W4 — Carte : primitives des formes 2uu′, u′eᵘ, u′/u
# =============================================================================================

VERSO_W4 = [
    r"$u$ est une fonction dérivable sur un intervalle $I$. Une primitive de :",
    r"$2u'u$ est $u^2$, car $(u^2)'=2u'u$ ;",
    r"$u'e^{u}$ est $e^{u}$, car $(e^{u})'=u'e^{u}$ ;",
    r"$\dfrac{u'}{u}$ est $\ln u$, **si $u>0$ sur $I$**, car $(\ln u)'=\dfrac{u'}{u}$.",
    r"Ajuster un facteur constant : $xe^{x^2}=\dfrac{1}{2}\times2xe^{x^2}$, avec $u=x^2$ et $u'=2x$. Une"
    r" primitive est donc $\dfrac{1}{2}e^{x^2}$.",
    r"On vérifie toujours en dérivant le résultat."]
ajouter('W4-cours-carte-formes-2uu-ueu-u-sur-u', modele(
    "Carte : primitives des formes 2uu′, u′eᵘ, u′/u", N_FORME, 'TCOMP-252', 1,
    [carte_v(r"Quelles sont les primitives de $2u'u$, de $u'e^{u}$ et de $\dfrac{u'}{u}$ ? À quelle"
             r" condition la dernière est-elle valable ?", VERSO_W4,
             'Dérive u², exp(u) et ln u.'),
     carte_v(r"Comment trouver une primitive de $xe^{x^2}$, qui n'est pas exactement de la forme"
             r" $u'e^{u}$ ?", VERSO_W4, "Compare x avec la dérivée de x².")],
    [], "Carte de cours : 2uu′ → u², u′eᵘ → eᵘ, u′/u → ln u si u > 0, ajuster un facteur constant",
    cours=True, carte=True))

# =============================================================================================
# W5 — Méthode : quelle forme reconnaître pour une primitive ?
# =============================================================================================

F_EXP = r"la forme $u'e^{u}$"
F_2UU = r"la forme $2u'u$"
F_LN = r"la forme $\dfrac{u'}{u}$"
F_DEV = r"aucune de ces formes : on développe, puis on primitive terme à terme"
H_W5 = r"Repère une fonction $u$ dont la dérivée $u'$ apparaît aussi dans l'expression."
Q_W5 = "\n\nSans calculer, quelle forme reconnaît-on pour en trouver une primitive ?"
ajouter('W5-methode-quelle-forme-pour-une-primitive', modele(
    'Méthode : quelle forme reconnaître pour une primitive ?', N_FORME, 'TCOMP-350', 2,
    [choix(r"On cherche une primitive de $f(x)=3x^2e^{x^3}$ sur $\mathbb{R}$." + Q_W5, F_EXP,
           [F_2UU, F_LN, F_DEV],
           [r"Avec $u(x)=x^3$, $u'(x)=3x^2$ : $f=u'e^{u}$, et une primitive est $e^{x^3}$.",
            r"Développer ne sert à rien ici : $e^{x^3}$ n'est pas un polynôme."], H_W5),
     choix(r"On cherche une primitive de $f(x)=2x(x^2+1)$ sur $\mathbb{R}$." + Q_W5, F_2UU + r", à un facteur près",
           [F_EXP, F_LN, F_DEV],
           [r"Avec $u(x)=x^2+1$, $u'(x)=2x$ : $f=u'u=\dfrac{1}{2}\times2u'u$. Comme $(u^2)'=2u'u$, une"
            r" primitive est $\dfrac{1}{2}(x^2+1)^2$.",
            r"Développer marcherait aussi ($2x^3+2x$), mais reconnaître $u'u$ est la démarche visée."], H_W5),
     choix(r"On cherche une primitive de $f(x)=\dfrac{2x}{x^2+1}$ sur $\mathbb{R}$." + Q_W5, F_LN,
           [F_2UU, F_EXP, F_DEV],
           [r"Avec $u(x)=x^2+1>0$, $u'(x)=2x$ : $f=\dfrac{u'}{u}$, et une primitive est $\ln(x^2+1)$.",
            r"$u$ est au **dénominateur** : ce n'est pas $2u'u$."], H_W5),
     choix(r"On cherche une primitive de $f(x)=(x+1)^2$ sur $\mathbb{R}$." + Q_W5, F_DEV,
           [F_2UU, F_EXP, F_LN],
           [r"$f(x)=x^2+2x+1$ : une primitive est $\dfrac{x^3}{3}+x^2+x$.",
            r"Le piège : $(x+1)^2$ est $u^2$, pas $2u'u$. $u^2$ est la **primitive** de $2u'u$, pas la"
            r" fonction à primitiver."], H_W5),
     choix(r"On cherche une primitive de $f(x)=xe^{x^2}$ sur $\mathbb{R}$." + Q_W5,
           r"la forme $u'e^{u}$ à un facteur près : $f=\dfrac{1}{2}\times2xe^{x^2}$",
           [r"la forme $u'e^{u}$ telle quelle : une primitive est $e^{x^2}$", F_2UU, F_DEV],
           [r"Avec $u(x)=x^2$, $u'(x)=2x$ : $f=\dfrac{1}{2}u'e^{u}$, et une primitive est"
            r" $\dfrac{1}{2}e^{x^2}$.",
            r"$e^{x^2}$ a pour dérivée $2xe^{x^2}$, le double de $f$ : il faut ajuster le facteur."],
           H_W5)],
    specs_choix(0, "u′eᵘ", ['2uu′', 'u′/u', 'développer'])
    + specs_choix(1, '2uu′', ["u′eᵘ", 'u′/u', 'développer'])
    + specs_choix(2, 'u′/u', ['2uu′', "u′eᵘ", 'développer'])
    + specs_choix(3, 'développer', ['2uu′', "u′eᵘ", 'u′/u'])
    + specs_choix(4, "u′eᵘ à un facteur près", ["u′eᵘ telle quelle", '2uu′', 'développer']),
    "Reconnaître la forme sans calculer : 3x²e^(x³) → u′eᵘ, 2x(x² + 1) → 2uu′, 2x/(x² + 1) → u′/u,"
    " (x + 1)² → développer, x e^(x²) → u′eᵘ à un facteur ½ près", delay=45))

# =============================================================================================
# W6 — Carte : équation différentielle et solution
# =============================================================================================

VERSO_W6 = [
    r"Une **équation différentielle** est une égalité entre une fonction inconnue $y$, sa dérivée $y'$ et"
    r" la variable : par exemple $y'=2y$ ou $y'=3x^2$. L'inconnue est une **fonction**, pas un nombre.",
    r"Une **solution** sur un intervalle $I$ est une fonction $f$ dérivable sur $I$ qui vérifie l'égalité"
    r" **pour tout $x$ de $I$** : pour $y'=2y$, il faut $f'(x)=2f(x)$ pour tout $x$.",
    r"Pour vérifier qu'une fonction est solution : on calcule $f'(x)$, puis on compare avec le second"
    r" membre, pour tout $x$.",
    r"Une équation différentielle a en général **une infinité** de solutions ; une **condition initiale**"
    r" ($f(0)=1$ par exemple) en désigne une seule.",
    r"Exemple : $f(x)=e^{2x}$ est solution de $y'=2y$, car $f'(x)=2e^{2x}=2f(x)$ pour tout $x$."]
ajouter('W6-cours-carte-equation-differentielle', modele(
    'Carte : équation différentielle et solution', N_SOL, 'TCOMP-245', 1,
    [carte_v("Qu'est-ce qu'une équation différentielle ? Qu'appelle-t-on une solution ? Combien y en a-t-il ?",
             VERSO_W6, "L'inconnue n'est pas un nombre."),
     carte_v(r"Comment vérifier que $f(x)=e^{2x}$ est solution de $y'=2y$ ? En existe-t-il d'autres ?",
             VERSO_W6, "Calcule f′(x), puis compare avec 2f(x).")],
    [], "Carte de cours : inconnue fonction, solution dérivable qui vérifie l'égalité pour tout x, infinité de"
    " solutions, une seule avec une condition initiale, exemple e^(2x)", cours=True, carte=True))

# =============================================================================================
# W7 — Vérifier qu'une fonction est solution : trouver le paramètre
# =============================================================================================

M7_OUBLI = r"Tu as oublié le $-6$ du second membre : en comparant les deux membres, il faut $2k-6=0$."
M7_SIGNE = r"Vérifie le signe : $2k-6=0$ donne $k=3$. La solution constante de $y'=ay+b$ est $-\dfrac{b}{a}$."
M7_DERIV = (r"Dérive bien l'exponentielle : la dérivée de l'exponentielle de $2x$ est $2$ fois l'exponentielle"
            r" de $2x$, pas l'exponentielle elle-même.")
M7_C_Y0 = r"$f(0)=C+3$ : il faut retirer la constante $3$ avant de trouver $C$."
M7_C_SIGNE = r"$C+3=5$ donne $C=5-3$ : vérifie le signe."
M7_C_E = r"L'exponentielle de $0$ vaut $1$, pas le nombre e : on a simplement $f(0)=C+3$."
M7_YYP = (r"Tu as remplacé $y'$ par $f(x)$. Il faut **dériver** : $f'(x)=2x+k$, puis comparer avec"
          r" $2x+3$.")
M7_K_SIGNE = r"$2x+k=2x+3$ pour tout $x$ donne $k=3$ : vérifie le signe."
M7_F1 = r"Tu as comparé $f(1)$ et non $f'(1)$ : c'est la **dérivée** qui doit valoir $2x+3$."
H_W7 = r"Calcule $f'(x)$, remplace dans l'équation, puis écris que l'égalité est vraie pour tout $x$."

distinctes('W7 v0', 3, [0, -3, 1.5])
distinctes('W7 v1', 2, [5, 8, 2 / math.e])
distinctes('W7 v2', 3, [2, -3, 4])
v_w7 = [
    variation(r"On considère l'équation différentielle $(E) : y'=2y-6$ et la fonction $f$ définie sur"
              r" $\mathbb{R}$ par $f(x)=3e^{2x}+k$, où $k$ est un réel." '\n\n'
              r"Pour quelle valeur de $k$ la fonction $f$ est-elle solution de $(E)$ ?" '\n\n$k=?$',
              [case('3', [erreur('0', M7_OUBLI, 'Second membre oublié'),
                          erreur('-3', M7_SIGNE, 'Signe'),
                          erreur(r'\frac{3}{2}', M7_DERIV, 'Dérivée de l\'exponentielle')])],
              [r"$f'(x)=3\times2e^{2x}=6e^{2x}$ et $2f(x)-6=6e^{2x}+2k-6$.",
               r"$f$ est solution si $6e^{2x}=6e^{2x}+2k-6$ pour tout $x$, c'est-à-dire $2k-6=0$.",
               r"Donc $k=" + P0 + r"3}$ : la constante $3$ est la solution constante $-\dfrac{-6}{2}$."],
              H_W7),
    variation(r"Pour tout réel $C$, la fonction $f$ définie sur $\mathbb{R}$ par $f(x)=Ce^{-2x}+3$ est"
              r" solution de l'équation différentielle $y'=-2y+6$." '\n\n'
              r"Pour quelle valeur de $C$ a-t-on $f(0)=5$ ?" '\n\n$C=?$',
              [case('2', [erreur('5', M7_C_Y0, 'C = f(0)'),
                          erreur('8', M7_C_SIGNE, 'Signe'),
                          erreur(r'\frac{2}{e}', M7_C_E, 'Exponentielle de 0')])],
              [r"$f(0)=Ce^{0}+3=C+3$, car $e^{0}=1$.",
               r"$C+3=5$ donne $C=" + P0 + r"2}$ : $f(x)=2e^{-2x}+3$."],
              r"Remplace $x$ par $0$ : que vaut $e^{0}$ ?"),
    variation(r"On considère l'équation différentielle $(E) : y'=2x+3$ et la fonction $f$ définie sur"
              r" $\mathbb{R}$ par $f(x)=x^2+kx$, où $k$ est un réel." '\n\n'
              r"Pour quelle valeur de $k$ la fonction $f$ est-elle solution de $(E)$ ?" '\n\n$k=?$',
              [case('3', [erreur('2', M7_YYP, 'y au lieu de y′'),
                          erreur('-3', M7_K_SIGNE, 'Signe'),
                          erreur('4', M7_F1, 'f(1) au lieu de f′(1)')])],
              [r"$f'(x)=2x+k$.",
               r"$f$ est solution si $2x+k=2x+3$ pour tout $x$, donc $k=" + P0 + r"3}$.",
               r"$f$ est alors une primitive de $x\mapsto2x+3$."], H_W7),
]
s_w7 = [
    spec('Réponse juste', 0, '3', 'correct'),
    spec('Second membre oublié', 0, '0', 'incorrect', message=M7_OUBLI),
    spec('Signe', 0, '-3', 'incorrect', message=M7_SIGNE),
    spec('Dérivée de l\'exponentielle', 0, r'\frac{3}{2}', 'incorrect', message=M7_DERIV),
    spec('Réponse juste', 1, '2', 'correct'),
    spec('C = f(0)', 1, '5', 'incorrect', message=M7_C_Y0),
    spec('Signe', 1, '8', 'incorrect', message=M7_C_SIGNE),
    spec('Exponentielle de 0', 1, r'\frac{2}{e}', 'incorrect', message=M7_C_E),
    spec('Réponse juste', 2, '3', 'correct'),
    spec('y au lieu de y′', 2, '2', 'incorrect', message=M7_YYP),
    spec('Signe', 2, '-3', 'incorrect', message=M7_K_SIGNE),
    spec('f(1) au lieu de f′(1)', 2, '4', 'incorrect', message=M7_F1),
]
ajouter('W7-application-trouver-le-parametre-solution', modele(
    "Vérifier qu'une fonction est solution : trouver le paramètre", N_SOL, 'TCOMP-250', 2, v_w7, s_w7,
    "Trouver le paramètre : 3e^(2x) + k solution de y′ = 2y − 6 ; C e^(−2x) + 3 avec f(0) = 5 ; x² + kx"
    " solution de y′ = 2x + 3", delay=60, shared={'blankDefaults': {'acceptDecimal': True}}))

# =============================================================================================
# W8 — Carte : solutions de y′ = ay
# =============================================================================================

VERSO_W8 = [
    r"$a$ est un réel. Les solutions sur $\mathbb{R}$ de l'équation différentielle $y'=ay$ sont les"
    r" fonctions $x\mapsto Ce^{ax}$, où $C$ est un réel quelconque.",
    r"Pour $x_0$ et $y_0$ réels donnés, il existe **une seule** solution $f$ telle que $f(x_0)=y_0$.",
    r"Exemple : les solutions de $y'=-3y$ sont les $x\mapsto Ce^{-3x}$. Celle qui vaut $4$ en $0$ :"
    r" $Ce^{0}=C=4$, donc $f(x)=4e^{-3x}$.",
    r"Attention au coefficient : pour $2y'=y$, on écrit d'abord $y'=\dfrac{1}{2}y$, donc $a=\dfrac{1}{2}$."]
ajouter('W8-cours-carte-solutions-y-prime-egal-ay', modele(
    'Carte : solutions de y′ = ay', N_AY, 'TCOMP-253', 1,
    [carte_v(r"Quelles sont les solutions de l'équation différentielle $y'=ay$ ? Combien vérifient une"
             r" condition $f(x_0)=y_0$ ?", VERSO_W8, "Pense à la dérivée de x ↦ e^(ax)."),
     carte_v(r"Quelles sont les solutions de $y'=-3y$ ? Laquelle vaut $4$ en $0$ ?", VERSO_W8,
             'Remplace a par −3 dans la forme générale.')],
    [], "Carte de cours : solutions x ↦ C e^(ax), C réel ; une seule avec f(x₀) = y₀ ; exemple y′ = −3y ;"
    " 2y′ = y donne a = ½", cours=True, carte=True))

# =============================================================================================
# W9 — Cours : les solutions de y′ = ay (choix simple)
# =============================================================================================

H_W9 = r"Mets d'abord l'équation sous la forme $y'=ay$ et lis $a$."
ajouter('W9-cours-solutions-y-prime-egal-ay', modele(
    'Cours : les solutions de y′ = ay', N_AY, 'TCOMP-253', 1,
    [choix(r"$a$ est un réel. Les solutions sur $\mathbb{R}$ de l'équation différentielle $y'=ay$ sont les"
           r" fonctions :",
           r"$x\mapsto Ce^{ax}$, où $C$ est un réel quelconque",
           [r"$x\mapsto e^{ax}$ seulement",
            r"$x\mapsto e^{ax}+C$, où $C$ est un réel quelconque",
            r"$x\mapsto Ce^{-ax}$, où $C$ est un réel quelconque"],
           [r"Les solutions de $y'=ay$ sont les $x\mapsto Ce^{ax}$, $C\in\mathbb{R}$.",
            r"$e^{ax}+C$ n'est pas solution si $C\neq0$ : sa dérivée $ae^{ax}$ ne vaut pas"
            r" $a\left(e^{ax}+C\right)$. La constante **multiplie**, elle ne s'ajoute pas."], H_W9),
     choix(r"Les solutions sur $\mathbb{R}$ de l'équation différentielle $y'=-2y$ sont les fonctions :",
           r"$x\mapsto Ce^{-2x}$, $C\in\mathbb{R}$",
           [r"$x\mapsto Ce^{2x}$, $C\in\mathbb{R}$",
            r"$x\mapsto e^{-2x}+C$, $C\in\mathbb{R}$",
            r"$x\mapsto -2Ce^{x}$, $C\in\mathbb{R}$"],
           [r"Ici $a=-2$ : les solutions sont les $x\mapsto Ce^{-2x}$.",
            r"$Ce^{2x}$ oublie le signe de $a$ ; $-2Ce^{x}$ met $a$ devant au lieu de le mettre dans"
            r" l'exposant."], H_W9),
     choix(r"Les solutions sur $\mathbb{R}$ de l'équation différentielle $2y'=y$ sont les fonctions :",
           r"$x\mapsto Ce^{\frac{1}{2}x}$, $C\in\mathbb{R}$",
           [r"$x\mapsto Ce^{2x}$, $C\in\mathbb{R}$",
            r"$x\mapsto Ce^{-\frac{1}{2}x}$, $C\in\mathbb{R}$",
            r"$x\mapsto\dfrac{1}{2}Ce^{x}$, $C\in\mathbb{R}$"],
           [r"On divise par $2$ : $y'=\dfrac{1}{2}y$, donc $a=\dfrac{1}{2}$ et les solutions sont les"
            r" $x\mapsto Ce^{\frac{1}{2}x}$.",
            r"$Ce^{2x}$ lit $a=2$ sans avoir isolé $y'$."], H_W9)],
    specs_choix(0, 'C e^(ax)', ["e^(ax) seule", 'e^(ax) + C', 'C e^(−ax)'])
    + specs_choix(1, 'C e^(−2x)', ['C e^(2x)', 'e^(−2x) + C', '−2C eˣ'])
    + specs_choix(2, 'C e^(x/2)', ['C e^(2x)', 'C e^(−x/2)', '½ C eˣ']),
    "Choix : forme générale C e^(ax), solutions de y′ = −2y, de 2y′ = y (a = ½)", cours=True, delay=30))

# =============================================================================================
# W10 — Carte : solutions de y′ = ay + b
# =============================================================================================

VERSO_W10 = [
    r"$a$ et $b$ sont des réels, $a\neq0$. L'équation $y'=ay+b$ a une **solution constante** :"
    r" $0=ac+b$ donne $c=-\dfrac{b}{a}$.",
    r"Ses solutions sur $\mathbb{R}$ sont les fonctions $x\mapsto Ce^{ax}-\dfrac{b}{a}$, $C$ réel.",
    r"Avec une condition initiale $f(x_0)=y_0$, il y a **une seule** solution.",
    r"Si $a<0$, $e^{ax}$ tend vers $0$ en $+\infty$ : toutes les solutions tendent vers la solution"
    r" constante $-\dfrac{b}{a}$. Si $a>0$ et $C\neq0$, elles tendent vers $+\infty$ ou $-\infty$ selon"
    r" le signe de $C$.",
    r"Exemple : $y'=-2y+6$ a pour solution constante $3$ ; ses solutions sont les $x\mapsto Ce^{-2x}+3$,"
    r" qui tendent toutes vers $3$."]
ajouter('W10-cours-carte-solutions-y-prime-egal-ay-plus-b', modele(
    'Carte : solutions de y′ = ay + b', N_AYB, 'TCOMP-248', 1,
    [carte_v(r"Quelles sont les solutions de $y'=ay+b$ ($a\neq0$) ? Quelle est la solution constante ? Que"
             r" deviennent les solutions en $+\infty$ ?", VERSO_W10,
             'Cherche d\'abord une solution constante.'),
     carte_v(r"Quelles sont les solutions de $y'=-2y+6$ ? Vers quoi tendent-elles en $+\infty$ ?",
             VERSO_W10, 'Une solution constante a une dérivée nulle.')],
    [], "Carte de cours : solution constante −b/a, solutions C e^(ax) − b/a, une seule avec condition"
    " initiale, limite selon le signe de a, exemple y′ = −2y + 6", cours=True, carte=True))

# =============================================================================================
# W11 — Méthode : résoudre y′ = ay + b avec une condition initiale (étapes à ranger)
# =============================================================================================

H_W11 = "On cherche la solution constante, puis toutes les solutions, puis celle qui vérifie la condition."
ajouter('W11-methode-resoudre-y-prime-egal-ay-plus-b-etapes', modele(
    'Méthode : résoudre y′ = ay + b avec une condition initiale, étapes', N_AYB, 'TCOMP-255', 2,
    [ranger(r"On cherche la solution $f$ de l'équation différentielle $y'=-2y+6$ telle que $f(0)=1$."
            r" Remets les étapes dans l'ordre.",
            [r"Solution constante : $0=-2c+6$ donne $c=3$.",
             r"Les solutions sont les fonctions $x\mapsto Ce^{-2x}+3$, $C\in\mathbb{R}$.",
             r"Condition initiale : $f(0)=C+3=1$, donc $C=-2$.",
             r"Conclusion : $f(x)=-2e^{-2x}+3$."],
            [r"On trouve la solution constante, qui donne la forme des solutions ; la condition initiale"
             r" fixe ensuite $C$.",
             r"Le piège : utiliser $f(0)=1$ avant d'avoir la forme générale, ou prendre $C=1$ sans retirer"
             r" la solution constante."], H_W11),
     ranger(r"On cherche la solution $f$ de l'équation différentielle $y'+4y=8$ telle que $f(0)=5$."
            r" Remets les étapes dans l'ordre.",
            [r"On isole $y'$ : $y'=-4y+8$.",
             r"Solution constante : $c=-\dfrac{8}{-4}=2$.",
             r"Les solutions sont les fonctions $x\mapsto Ce^{-4x}+2$, $C\in\mathbb{R}$.",
             r"Condition initiale : $f(0)=C+2=5$, donc $C=3$.",
             r"Conclusion : $f(x)=3e^{-4x}+2$."],
            [r"L'équation n'est pas sous la forme $y'=ay+b$ : on isole d'abord $y'$, ce qui donne $a=-4$"
             r" et $b=8$.",
             r"Le piège : lire $a=4$ dans $y'+4y=8$, sans changer le signe."], H_W11)],
    specs_ranger(0, ORDRES['W11-0']) + specs_ranger(1, ORDRES['W11-1']),
    "Ranger les étapes : (isoler y′), solution constante, solutions C e^(ax) − b/a, condition initiale,"
    " conclusion ; y′ = −2y + 6 et y′ + 4y = 8", delay=60))

# =============================================================================================
# W12 — Méthode : quel type d'équation différentielle, quelle démarche ?
# =============================================================================================

D_PRIM = r"chercher une primitive du second membre"
D_AY = r"écrire directement les solutions $x\mapsto Ce^{ax}$"
D_AYB = r"chercher la solution constante, puis écrire les solutions $x\mapsto Ce^{ax}-\dfrac{b}{a}$"
D_REEC = r"isoler d'abord $y'$ pour se ramener à $y'=ay+b$"
H_W12 = r"Regarde où est $y$ : à droite, absent, ou à gauche avec $y'$ ?"
Q_W12 = "\n\nSans calculer, quelle démarche suit-on pour trouver ses solutions ?"
ajouter('W12-methode-quel-type-d-equation-differentielle', modele(
    "Méthode : quel type d'équation différentielle, quelle démarche ?", N_AYB, 'TCOMP-248', 2,
    [choix(r"On considère l'équation différentielle $y'=3x^2+1$." + Q_W12, D_PRIM, [D_AY, D_AYB, D_REEC],
           [r"$y$ n'apparaît pas : l'équation est $y'=f(x)$, ses solutions sont les primitives de"
            r" $x\mapsto3x^2+1$, les $x\mapsto x^3+x+C$.",
            r"Le piège : y voir $y'=ay+b$. Il n'y a pas de $y$ dans le second membre."], H_W12),
     choix(r"On considère l'équation différentielle $y'=-0{,}5y$." + Q_W12, D_AY, [D_PRIM, D_AYB, D_REEC],
           [r"C'est $y'=ay$ avec $a=-0{,}5$ : les solutions sont les $x\mapsto Ce^{-0{,}5x}$.",
            r"Pas de terme constant : il n'y a pas de solution constante à chercher (elle vaut $0$)."],
           H_W12),
     choix(r"On considère l'équation différentielle $y'=2y-4$." + Q_W12, D_AYB, [D_AY, D_PRIM, D_REEC],
           [r"C'est $y'=ay+b$ avec $a=2$, $b=-4$ : solution constante $2$, puis les solutions"
            r" $x\mapsto Ce^{2x}+2$.",
            r"Le piège : écrire $Ce^{2x}$ en oubliant le terme constant $-4$."], H_W12),
     choix(r"On considère l'équation différentielle $y'+3y=6$." + Q_W12, D_REEC, [D_AYB, D_AY, D_PRIM],
           [r"$y$ est à gauche avec $y'$ : on écrit $y'=-3y+6$, donc $a=-3$ et $b=6$, puis on résout.",
            r"Le piège : lire directement $a=3$ dans $y'+3y=6$."], H_W12)],
    specs_choix(0, 'primitive', ['C e^(ax)', 'solution constante', 'isoler y′'])
    + specs_choix(1, 'C e^(ax)', ['primitive', 'solution constante', 'isoler y′'])
    + specs_choix(2, 'solution constante', ['C e^(ax)', 'primitive', 'isoler y′'])
    + specs_choix(3, 'isoler y′', ['solution constante', 'C e^(ax)', 'primitive']),
    "Choisir la démarche : y′ = 3x² + 1 → primitive ; y′ = −0,5y → C e^(−0,5x) ; y′ = 2y − 4 → solution"
    " constante puis générale ; y′ + 3y = 6 → isoler y′ d'abord", delay=45))

# =============================================================================================
# W13 — Méthode d'Euler à la main : deux pas
# =============================================================================================


def euler(F, x0, y0, h, n, pente_suivante=False):
    x, y = x0, y0
    for _ in range(n):
        if pente_suivante:
            y = y + h * F(x + h, y)
        else:
            y = y + h * F(x, y)
        x = x + h
    return y


M13_H = r"Tu as oublié de multiplier la pente par le pas : $y_{n+1}=y_n+h\times(\ldots)$, avec $h=0{,}1$."
M13_UN = r"C'est $y_1$, une valeur approchée de $f(0{,}1)$. Pour $f(0{,}2)$, il faut faire un deuxième pas."
M13_XY = r"Tu as mis $x_n$ à la place de $y_n$ dans la pente : ici, elle se calcule avec $y_n$."
M13_SUIV = r"La pente se prend au point de départ du pas, $x_n$, pas au point d'arrivée $x_n+h$."

F0 = lambda x, y: 2 * y - 1
F1 = lambda x, y: x + 1
j0 = euler(F0, 0, 1, 0.1, 2)
e0 = [euler(F0, 0, 1, 1, 2), euler(F0, 0, 1, 0.1, 1), euler(lambda x, y: 2 * x - 1, 0, 1, 0.1, 2)]
j1 = euler(F1, 0, 0, 0.1, 2)
# h oublié : y augmente de la pente entière, x avance quand même de 0,1
e1 = [0 + F1(0, 0) + F1(0.1, 0), euler(F1, 0, 0, 0.1, 1), euler(F1, 0, 0, 0.1, 2, pente_suivante=True)]
e0h = 1 + F0(0, 1)
e0h = e0h + F0(0.1, e0h)
e0[0] = e0h
distinctes('W13 v0', round(j0, 6), [round(v, 6) for v in e0])
distinctes('W13 v1', round(j1, 6), [round(v, 6) for v in e1])
# x et y échangés dans y′ = x + 1 (pente y + 1) : 0,21, la bonne réponse ; écartée au profit de la pente
# prise au point suivant.
assert abs(euler(lambda x, y: y + 1, 0, 0, 0.1, 2) - j1) < 1e-9
J0, J0v = arr(j0, 4)
J1, J1v = arr(j1, 4)
E0 = [arr(v, 4) for v in e0]
E1 = [arr(v, 4) for v in e1]
H_W13 = r"Un pas : $x_{n+1}=x_n+0{,}1$ et $y_{n+1}=y_n+0{,}1\times(\text{pente en }(x_n\,;y_n))$."
v_w13 = [
    variation(r"$f$ est la solution de l'équation différentielle $y'=2y-1$ telle que $f(0)=1$. On cherche une"
              r" valeur approchée de $f(0{,}2)$ par la méthode d'Euler, avec un pas $h=0{,}1$ :" '\n\n'
              r"$x_0=0$, $y_0=1$, et à chaque pas $x_{n+1}=x_n+h$, $y_{n+1}=y_n+h\times(2y_n-1)$." '\n\n'
              r"Fais deux pas. Valeur approchée de $f(0{,}2)$ : $y_2=?$",
              [case(J0, [erreur(E0[0][0], M13_H, 'h oublié'),
                         erreur(E0[1][0], M13_UN, 'Un seul pas'),
                         erreur(E0[2][0], M13_XY, 'x et y échangés')])],
              [r"Premier pas : $y_1=1+0{,}1\times(2\times1-1)=1{,}1$, en $x_1=0{,}1$.",
               r"Deuxième pas : $y_2=1{,}1+0{,}1\times(2\times1{,}1-1)=1{,}1+0{,}12=" + P0 + J0v + r"}$.",
               r"Donc $f(0{,}2)\approx" + J0v + r"$."], H_W13),
    variation(r"$f$ est la solution de l'équation différentielle $y'=x+1$ telle que $f(0)=0$. On cherche une"
              r" valeur approchée de $f(0{,}2)$ par la méthode d'Euler, avec un pas $h=0{,}1$ :" '\n\n'
              r"$x_0=0$, $y_0=0$, et à chaque pas $x_{n+1}=x_n+h$, $y_{n+1}=y_n+h\times(x_n+1)$." '\n\n'
              r"Fais deux pas. Valeur approchée de $f(0{,}2)$ : $y_2=?$",
              [case(J1, [erreur(E1[0][0], M13_H, 'h oublié'),
                         erreur(E1[1][0], M13_UN, 'Un seul pas'),
                         erreur(E1[2][0], M13_SUIV, 'Pente au point suivant')])],
              [r"Premier pas : $y_1=0+0{,}1\times(0+1)=0{,}1$, en $x_1=0{,}1$.",
               r"Deuxième pas : $y_2=0{,}1+0{,}1\times(0{,}1+1)=0{,}1+0{,}11=" + P0 + J1v + r"}$.",
               r"Donc $f(0{,}2)\approx" + J1v + r"$ (la valeur exacte est $f(0{,}2)=0{,}22$)."], H_W13),
]
s_w13 = [
    spec('Réponse juste', 0, J0v, 'correct'),
    spec('h oublié', 0, E0[0][1], 'incorrect', message=M13_H),
    spec('Un seul pas', 0, E0[1][1], 'incorrect', message=M13_UN),
    spec('x et y échangés', 0, E0[2][1], 'incorrect', message=M13_XY),
    spec('Réponse juste', 1, J1v, 'correct'),
    spec('h oublié', 1, E1[0][1], 'incorrect', message=M13_H),
    spec('Un seul pas', 1, E1[1][1], 'incorrect', message=M13_UN),
    spec('Pente au point suivant', 1, E1[2][1], 'incorrect', message=M13_SUIV),
]
ajouter('W13-methode-euler-a-la-main-deux-pas', modele(
    "Méthode d'Euler à la main : deux pas", N_EULER, 'TCOMP-258', 2, v_w13, s_w13,
    "Deux pas de la méthode d'Euler, h = 0,1 : y′ = 2y − 1 avec y(0) = 1 ; y′ = x + 1 avec y(0) = 0",
    delay=90))

# =============================================================================================
# W14 — Problème : modéliser une évolution par une équation différentielle
# =============================================================================================

H_W14 = (r"Écris l'équation sous la forme $y'=ay+b$, cherche la solution constante, puis fixe $C$ avec la"
         r" condition initiale.")
M_SIGNE_K = r"Vérifie le signe dans l'exponentielle : le coefficient $a$ de l'équation est négatif."
M_BA = r"La solution constante de $y'=ay+b$ est $-\dfrac{b}{a}$, pas $\dfrac{b}{a}$ : vérifie son signe."
M_CY0 = (r"La condition initiale ne donne pas $C$ directement : on écrit $f(0)=C+c$, où $c$ est la solution"
         r" constante, puis on en déduit $C$.")
M_LIM_Y0 = r"C'est la valeur au départ. Quand $t$ devient grand, le terme en exponentielle tend vers $0$."
M_LIM_BA = r"La limite est la solution constante, $-\dfrac{b}{a}$ : vérifie son signe."
M_LIM_INF = r"L'exponentielle a un exposant **négatif** : elle tend vers $0$, pas vers l'infini."
E = math.e

# v0 : refroidissement de Newton, θ′ = −0,1(θ − 20), θ(0) = 90
n_j = lambda t: 70 * E ** (-0.1 * t) + 20
n_e = [lambda t: 70 * E ** (0.1 * t) + 20, lambda t: 110 * E ** (-0.1 * t) - 20,
       lambda t: 90 * E ** (-0.1 * t) + 20]
fonctions_distinctes('W14 v0 a', n_j, n_e)
N2, N2v = arr(n_j(10), 1)
N2e = [arr(f(10), 1) for f in n_e]
distinctes('W14 v0 b', float(N2), [float(x[0]) for x in N2e])
distinctes('W14 v0 c', 20, [90, -20, math.inf])
# v1 : condensateur, u′ = −0,5u + 5, u(0) = 0
c_j = lambda t: -10 * E ** (-0.5 * t) + 10
c_e = [lambda t: -10 * E ** (0.5 * t) + 10, lambda t: 10 * E ** (-0.5 * t) - 10, lambda t: 10]
fonctions_distinctes('W14 v1 a', c_j, c_e)
C2, C2v = arr(c_j(2), 2)
C2e = [arr(f(2), 2) for f in c_e]
distinctes('W14 v1 b', float(C2), [float(x[0]) for x in C2e])
distinctes('W14 v1 c', 10, [0, -10, -math.inf])
# v2 : médicament en perfusion, q′ = −0,2q + 3, q(0) = 5
p_j = lambda t: -10 * E ** (-0.2 * t) + 15
p_e = [lambda t: -10 * E ** (0.2 * t) + 15, lambda t: 20 * E ** (-0.2 * t) - 15,
       lambda t: 5 * E ** (-0.2 * t) + 15]
fonctions_distinctes('W14 v2 a', p_j, p_e)
P2, P2v = arr(p_j(5), 2)
P2e = [arr(f(5), 2) for f in p_e]
distinctes('W14 v2 b', float(P2), [float(x[0]) for x in P2e])
distinctes('W14 v2 c', 15, [5, -15, -math.inf])
# v3 : population de Malthus, N′ = 0,03N, N(0) = 2000
m_j = lambda t: 2000 * E ** (0.03 * t)
m_e = [lambda t: 2000 * E ** (-0.03 * t), lambda t: E ** (0.03 * t) + 2000, lambda t: 2000 + 60 * t]
fonctions_distinctes('W14 v3 a', m_j, m_e)
M2, M2v = arr(m_j(10), 0)
M2e = [arr(f(10), 0) for f in m_e]
distinctes('W14 v3 b', float(M2), [float(x[0]) for x in M2e])
distinctes('W14 v3 c', math.inf, [2000, 0])

M_V_SIGNE = r"Ta formule a le mauvais signe dans l'exponentielle : le coefficient $a$ est négatif."
M_V_BA = r"Ta solution constante a le mauvais signe : c'est $-\dfrac{b}{a}$."
M_V_CY0 = r"Tu as pris $C$ égal à la valeur initiale, sans retirer la solution constante."

M_M_SIGNE = r"L'équation est $N'=0{,}03N$ : le coefficient est **positif**, l'exponentielle est $e^{0{,}03t}$."
M_M_ADD = r"La constante $C$ **multiplie** l'exponentielle : $N(t)=Ce^{0{,}03t}$, et $N(0)=C$."
M_M_AFF = (r"C'est une croissance de $60$ par an, toujours la même : un modèle affine. Ici la vitesse est"
           r" proportionnelle à $N$, la croissance est exponentielle.")
M_M_LIM0 = r"L'exposant $0{,}03t$ est positif : l'exponentielle tend vers $+\infty$, pas vers $0$."
M_M_LIMY0 = r"C'est l'effectif au départ. La population augmente sans cesse."

v_w14 = [
    variation(r"Un café sort de la machine à $90$ °C dans une pièce à $20$ °C. Selon la loi de Newton, sa"
              r" température $\theta(t)$, en °C, au bout de $t$ minutes vérifie" '\n\n'
              r"$\theta'(t)=-0{,}1\left(\theta(t)-20\right)$ et $\theta(0)=90$." '\n\n'
              r"Expression de la température : $\theta(t)=?$" '\n\n'
              r"Température au bout de $10$ minutes, arrondie au dixième : $?$ °C" '\n\n'
              r"Limite de $\theta(t)$ quand $t$ tend vers $+\infty$ : $?$",
              [case('70e^{-0.1t}+20', [erreur('70e^{0.1t}+20', M_SIGNE_K, 'Signe de k'),
                                       erreur('110e^{-0.1t}-20', M_BA, 'b/a'),
                                       erreur('90e^{-0.1t}+20', M_CY0, 'C = θ(0)')]),
               case(N2, [erreur(N2e[0][0], M_V_SIGNE, 'Signe de k'),
                         erreur(N2e[1][0], M_V_BA, 'b/a'),
                         erreur(N2e[2][0], M_V_CY0, 'C = θ(0)')]),
               case('20', [erreur('90', M_LIM_Y0, 'Valeur initiale'),
                           erreur('-20', M_LIM_BA, 'b/a'),
                           erreur(r'+\infty', M_LIM_INF, 'Signe de k')])],
              [r"$\theta'=-0{,}1\theta+2$ : $a=-0{,}1$ et $b=2$. Solution constante : $-\dfrac{2}{-0{,}1}=20$.",
               r"Les solutions sont les $t\mapsto Ce^{-0{,}1t}+20$, et $\theta(0)=C+20=90$ donne $C=70$ :"
               r" $\theta(t)=" + P0 + r"70e^{-0{,}1t}+20}$.",
               r"$\theta(10)=70e^{-1}+20\approx" + P0 + N2v + r"}$ °C.",
               r"$e^{-0{,}1t}$ tend vers $0$ : $\theta(t)$ tend vers $" + P0 + r"20}$, la température de la"
               r" pièce."], H_W14),
    variation(r"On charge un condensateur sous une tension de $10$ V. La tension $u(t)$ à ses bornes, en volts,"
              r" au bout de $t$ secondes vérifie" '\n\n'
              r"$u'(t)=-0{,}5\,u(t)+5$ et $u(0)=0$." '\n\n'
              r"Expression de la tension : $u(t)=?$" '\n\n'
              r"Tension au bout de $2$ secondes, arrondie au centième : $?$ V" '\n\n'
              r"Limite de $u(t)$ quand $t$ tend vers $+\infty$ : $?$",
              [case('-10e^{-0.5t}+10', [erreur('-10e^{0.5t}+10', M_SIGNE_K, 'Signe de k'),
                                        erreur('10e^{-0.5t}-10', M_BA, 'b/a'),
                                        erreur('10', M_CY0, 'C = u(0)')]),
               case(C2, [erreur(C2e[0][0], M_V_SIGNE, 'Signe de k'),
                         erreur(C2e[1][0], M_V_BA, 'b/a'),
                         erreur(C2e[2][0], M_V_CY0, 'C = u(0)')]),
               case('10', [erreur('0', M_LIM_Y0, 'Valeur initiale'),
                           erreur('-10', M_LIM_BA, 'b/a'),
                           erreur(r'-\infty', M_LIM_INF, 'Signe de k')])],
              [r"$a=-0{,}5$ et $b=5$. Solution constante : $-\dfrac{5}{-0{,}5}=10$.",
               r"Les solutions sont les $t\mapsto Ce^{-0{,}5t}+10$, et $u(0)=C+10=0$ donne $C=-10$ :"
               r" $u(t)=" + P0 + r"-10e^{-0{,}5t}+10}$.",
               r"$u(2)=-10e^{-1}+10\approx" + P0 + C2v + r"}$ V.",
               r"$e^{-0{,}5t}$ tend vers $0$ : $u(t)$ tend vers $" + P0 + r"10}$ V, la tension de charge."],
              H_W14),
    variation(r"Un patient reçoit un médicament en perfusion. La quantité $q(t)$ de médicament dans son sang, en"
              r" mg, au bout de $t$ heures vérifie" '\n\n'
              r"$q'(t)=-0{,}2\,q(t)+3$ et $q(0)=5$." '\n\n'
              r"Expression de la quantité : $q(t)=?$" '\n\n'
              r"Quantité au bout de $5$ heures, arrondie au centième : $?$ mg" '\n\n'
              r"Limite de $q(t)$ quand $t$ tend vers $+\infty$ : $?$",
              [case('-10e^{-0.2t}+15', [erreur('-10e^{0.2t}+15', M_SIGNE_K, 'Signe de k'),
                                        erreur('20e^{-0.2t}-15', M_BA, 'b/a'),
                                        erreur('5e^{-0.2t}+15', M_CY0, 'C = q(0)')]),
               case(P2, [erreur(P2e[0][0], M_V_SIGNE, 'Signe de k'),
                         erreur(P2e[1][0], M_V_BA, 'b/a'),
                         erreur(P2e[2][0], M_V_CY0, 'C = q(0)')]),
               case('15', [erreur('5', M_LIM_Y0, 'Valeur initiale'),
                           erreur('-15', M_LIM_BA, 'b/a'),
                           erreur(r'-\infty', M_LIM_INF, 'Signe de k')])],
              [r"$a=-0{,}2$ et $b=3$. Solution constante : $-\dfrac{3}{-0{,}2}=15$.",
               r"Les solutions sont les $t\mapsto Ce^{-0{,}2t}+15$, et $q(0)=C+15=5$ donne $C=-10$ :"
               r" $q(t)=" + P0 + r"-10e^{-0{,}2t}+15}$.",
               r"$q(5)=-10e^{-1}+15\approx" + P0 + P2v + r"}$ mg.",
               r"$e^{-0{,}2t}$ tend vers $0$ : $q(t)$ tend vers $" + P0 + r"15}$ mg, la quantité d'équilibre."],
              H_W14),
    variation(r"Dans le modèle de Malthus, l'effectif $N(t)$ d'une population de bactéries, au bout de $t$"
              r" heures, vérifie" '\n\n'
              r"$N'(t)=0{,}03\,N(t)$ et $N(0)=2000$." '\n\n'
              r"Expression de l'effectif : $N(t)=?$" '\n\n'
              r"Effectif au bout de $10$ heures, arrondi à l'unité : $?$" '\n\n'
              r"Limite de $N(t)$ quand $t$ tend vers $+\infty$ : $?$",
              [case('2000e^{0.03t}', [erreur('2000e^{-0.03t}', M_M_SIGNE, 'Signe de k'),
                                      erreur('e^{0.03t}+2000', M_M_ADD, 'C ajoutée'),
                                      erreur('2000+60t', M_M_AFF, 'Modèle affine')]),
               case(M2, [erreur(M2e[0][0], M_M_SIGNE, 'Signe de k'),
                         erreur(M2e[1][0], M_M_ADD, 'C ajoutée'),
                         erreur(M2e[2][0], M_M_AFF, 'Modèle affine')]),
               case(r'+\infty', [erreur('2000', M_M_LIMY0, 'Valeur initiale'),
                                 erreur('0', M_M_LIM0, 'Signe de k')])],
              [r"C'est $y'=ay$ avec $a=0{,}03$ : les solutions sont les $t\mapsto Ce^{0{,}03t}$, et $N(0)=C=2000$ :"
               r" $N(t)=" + P0 + r"2000e^{0{,}03t}}$.",
               r"$N(10)=2000e^{0{,}3}\approx" + P0 + M2v + r"}$.",
               r"$0{,}03>0$ : $e^{0{,}03t}$ tend vers $+\infty$, donc $N(t)$ tend vers $" + P0 + r"+\infty}$."
               r" Le modèle ne vaut que sur une durée limitée."],
              r"La vitesse est proportionnelle à $N$ : c'est une équation $y'=ay$."),
]
s_w14 = [
    spec('Réponses justes', 0, ['70e^{-0{,}1t}+20', N2v, '20'], 'correct'),
    spec('Réponses justes (fraction dans l\'exposant)', 0, [r'70e^{-\frac{t}{10}}+20', N2v, '20'], 'correct'),
    spec('Signe de k', 0, ['70e^{0{,}1t}+20', N2v, '20'], 'incorrect', message=M_SIGNE_K),
    spec('b/a', 0, ['110e^{-0{,}1t}-20', N2v, '20'], 'incorrect', message=M_BA),
    spec('C = θ(0)', 0, ['90e^{-0{,}1t}+20', N2v, '20'], 'incorrect', message=M_CY0),
    spec('Valeur : signe de k', 0, ['70e^{-0{,}1t}+20', N2e[0][1], '20'], 'incorrect', message=M_V_SIGNE),
    spec('Valeur : b/a', 0, ['70e^{-0{,}1t}+20', N2e[1][1], '20'], 'incorrect', message=M_V_BA),
    spec('Valeur : C = θ(0)', 0, ['70e^{-0{,}1t}+20', N2e[2][1], '20'], 'incorrect', message=M_V_CY0),
    spec('Limite : valeur initiale', 0, ['70e^{-0{,}1t}+20', N2v, '90'], 'incorrect', message=M_LIM_Y0),
    spec('Limite : b/a', 0, ['70e^{-0{,}1t}+20', N2v, '-20'], 'incorrect', message=M_LIM_BA),
    spec('Limite : signe de k', 0, ['70e^{-0{,}1t}+20', N2v, r'+\infty'], 'incorrect', message=M_LIM_INF),
    spec('Réponses justes', 1, ['-10e^{-0{,}5t}+10', C2v, '10'], 'correct'),
    spec('Réponses justes (ordre changé)', 1, ['10-10e^{-0{,}5t}', C2v, '10'], 'correct'),
    spec('Signe de k', 1, ['-10e^{0{,}5t}+10', C2v, '10'], 'incorrect', message=M_SIGNE_K),
    spec('b/a', 1, ['10e^{-0{,}5t}-10', C2v, '10'], 'incorrect', message=M_BA),
    spec('C = u(0)', 1, ['10', C2v, '10'], 'incorrect', message=M_CY0),
    spec('Valeur : signe de k', 1, ['-10e^{-0{,}5t}+10', C2e[0][1], '10'], 'incorrect', message=M_V_SIGNE),
    spec('Valeur : b/a', 1, ['-10e^{-0{,}5t}+10', C2e[1][1], '10'], 'incorrect', message=M_V_BA),
    spec('Valeur : C = u(0)', 1, ['-10e^{-0{,}5t}+10', C2e[2][1], '10'], 'incorrect', message=M_V_CY0),
    spec('Limite : valeur initiale', 1, ['-10e^{-0{,}5t}+10', C2v, '0'], 'incorrect', message=M_LIM_Y0),
    spec('Limite : b/a', 1, ['-10e^{-0{,}5t}+10', C2v, '-10'], 'incorrect', message=M_LIM_BA),
    spec('Limite : signe de k', 1, ['-10e^{-0{,}5t}+10', C2v, r'-\infty'], 'incorrect', message=M_LIM_INF),
    spec('Réponses justes', 2, ['-10e^{-0{,}2t}+15', P2v, '15'], 'correct'),
    spec('Signe de k', 2, ['-10e^{0{,}2t}+15', P2v, '15'], 'incorrect', message=M_SIGNE_K),
    spec('b/a', 2, ['20e^{-0{,}2t}-15', P2v, '15'], 'incorrect', message=M_BA),
    spec('C = q(0)', 2, ['5e^{-0{,}2t}+15', P2v, '15'], 'incorrect', message=M_CY0),
    spec('Valeur : signe de k', 2, ['-10e^{-0{,}2t}+15', P2e[0][1], '15'], 'incorrect', message=M_V_SIGNE),
    spec('Valeur : b/a', 2, ['-10e^{-0{,}2t}+15', P2e[1][1], '15'], 'incorrect', message=M_V_BA),
    spec('Valeur : C = q(0)', 2, ['-10e^{-0{,}2t}+15', P2e[2][1], '15'], 'incorrect', message=M_V_CY0),
    spec('Limite : valeur initiale', 2, ['-10e^{-0{,}2t}+15', P2v, '5'], 'incorrect', message=M_LIM_Y0),
    spec('Limite : b/a', 2, ['-10e^{-0{,}2t}+15', P2v, '-15'], 'incorrect', message=M_LIM_BA),
    spec('Limite : signe de k', 2, ['-10e^{-0{,}2t}+15', P2v, r'-\infty'], 'incorrect', message=M_LIM_INF),
    spec('Réponses justes', 3, ['2000e^{0{,}03t}', M2v, r'+\infty'], 'correct'),
    spec('Signe de k', 3, ['2000e^{-0{,}03t}', M2v, r'+\infty'], 'incorrect', message=M_M_SIGNE),
    spec('C ajoutée', 3, ['e^{0{,}03t}+2000', M2v, r'+\infty'], 'incorrect', message=M_M_ADD),
    spec('Modèle affine', 3, ['2000+60t', M2v, r'+\infty'], 'incorrect', message=M_M_AFF),
    spec('Valeur : signe de k', 3, ['2000e^{0{,}03t}', M2e[0][1], r'+\infty'], 'incorrect', message=M_M_SIGNE),
    spec('Valeur : C ajoutée', 3, ['2000e^{0{,}03t}', M2e[1][1], r'+\infty'], 'incorrect', message=M_M_ADD),
    spec('Valeur : modèle affine', 3, ['2000e^{0{,}03t}', M2e[2][1], r'+\infty'], 'incorrect', message=M_M_AFF),
    spec('Limite : valeur initiale', 3, ['2000e^{0{,}03t}', M2v, '2000'], 'incorrect', message=M_M_LIMY0),
    spec('Limite : signe de k', 3, ['2000e^{0{,}03t}', M2v, '0'], 'incorrect', message=M_M_LIM0),
]
ajouter('W14-probleme-modeliser-une-evolution', modele(
    'Problème : modéliser une évolution par une équation différentielle', N_AYB, 'TCOMP-255', 3, v_w14, s_w14,
    "Modèles d'évolution : refroidissement de Newton, charge d'un condensateur, médicament en perfusion,"
    " population de Malthus ; solution avec la condition initiale, une valeur, la limite", delay=240,
    options={'constraints': {'form': 'off', 'spaces': 'off'}},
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
