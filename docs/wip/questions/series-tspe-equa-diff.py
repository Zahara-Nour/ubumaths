"""Écrit les 7 modèles neufs du chantier series-tspe-equa-diff (Terminale spécialité, « Trouver une fonction à
partir de sa vitesse de variation : les équations différentielles ») dans scripts/questions/tspe-series-equa-diff/.

Phase 0 : docs/wip/series-tspe-equa-diff-progress.md, section « Lot des modèles : phase 0 », N1 à N7.
Modèle suivi : docs/wip/questions/series-tcomp-equa-diff.py (même chapitre en Tle comp.), mêmes briques.

Formes : cartes (`courseCard`, modèle à part) ; Cours et Méthodes = choix simple, sans calcul, ou étapes à ranger
(pas d'erreur prévue : le piège de chaque option est dit dans la correction) ; N7 = cases à écriture, trois erreurs
prévues par case, comparées ici à la bonne réponse et entre elles sur TOUS les tirages possibles (`verifier_n7`).
Un coup de pouce par variation.

Usage : python3 docs/wip/questions/series-tspe-equa-diff.py scripts/questions/tspe-series-equa-diff
"""
import itertools
import json
import os
import sys
from fractions import Fraction

DOSSIER = sys.argv[1]

# ---------------------------------------------------------------------------------------------
# Briques (comme docs/wip/questions/series-tcomp-equa-diff.py)
# ---------------------------------------------------------------------------------------------

# Messages d'erreur tels que la résolution les réécrit (sortie « obtenu » de question:specs) : les specs
# attendent cette forme.
REECRIT = {
 'Vérifie le signe : les coefficients de $x$ donnent $0=ap+m$, donc $p=-\\dfrac{m}{a}$.': 'Vérifie le signe : les coefficients de $x$ donnent $0 = a p + m$, donc $p=-\\dfrac{m}{a}$.',
 'Tu as inversé la fraction : $ap+m=0$ donne $p=-\\dfrac{m}{a}$.': 'Tu as inversé la fraction : $a p + m = 0$ donne $p=-\\dfrac{m}{a}$.',
 "Tu as recopié le coefficient de $x$ du second membre. $g'(x)=p$ ne dépend pas de $x$ : le terme en $x$ de $ag(x)+mx+n$ doit s'annuler, $ap+m=0$.": "Tu as recopié le coefficient de $x$ du second membre. $g'\\left( x \\right) = p$ ne dépend pas de $x$ : le terme en $x$ de $a g\\left( x \\right) + m x + n$ doit s'annuler, $a p + m = 0$.",
 "Tu as oublié $p$ : les termes constants donnent $p=aq+n$, car $g'(x)=p$, pas $0$.": "Tu as oublié $p$ : les termes constants donnent $p = a q + n$, car $g'\\left( x \\right) = p$, pas $0$.",
 'Vérifie le signe : $p=aq+n$ donne $aq=p-n$.': 'Vérifie le signe : $p = a q + n$ donne $a q = p - n$.',
 'Vérifie le signe : $p=aq+n$ donne $q=\\dfrac{p-n}{a}$, pas $\\dfrac{n-p}{a}$.': 'Vérifie le signe : $p = a q + n$ donne $q=\\dfrac{p-n}{a}$, pas $\\dfrac{n-p}{a}$.',
 'Vérifie le signe : $kA=aA+1$ donne $(k-a)A=1$, donc $A=\\dfrac{1}{k-a}$.': 'Vérifie le signe : $k A = a A + 1$ donne $\\left( k - a \\right) A = 1$, donc $A=\\dfrac{1}{k-a}$.',
 'Vérifie le signe : $kA=aA+1$ donne $A=\\dfrac{1}{k-a}$, pas $\\dfrac{1}{a-k}$.': 'Vérifie le signe : $k A = a A + 1$ donne $A=\\dfrac{1}{k-a}$, pas $\\dfrac{1}{a-k}$.',
 'Tu as oublié le terme $ay$ : en remplaçant, on obtient $kA=aA+1$, pas $kA=1$.': 'Tu as oublié le terme $a y$ : en remplaçant, on obtient $k A = a A + 1$, pas $k A = 1$.',
 'Tu as divisé par $a$ : dérive $g$ comme un produit. Les termes en $a\\alpha x$ se simplifient des deux côtés, et il reste $\\alpha=c$.': 'Tu as divisé par $a$ : dérive $g$ comme un produit. Les termes en $a \\alpha x$ se simplifient des deux côtés, et il reste $\\alpha = c$.',
 'Vérifie le signe : après simplification, il reste $\\alpha=c$.': 'Vérifie le signe : après simplification, il reste $\\alpha = c$.',
 'Tu as multiplié par $a$ : la dérivée de $x\\mapsto\\alpha x$ est $\\alpha$, pas $a\\alpha$. Il reste $\\alpha=c$.': 'Tu as multiplié par $a$ : la dérivée de $x\\mapsto\\alpha x$ est $\\alpha$, pas $a \\alpha$. Il reste $\\alpha = c$.',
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
         'description': description, 'grades': ['T_SPE'], 'level': level, 'delay': delay,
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


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs=None):
    c = {'expectedAnswer': attendue}
    if erreurs:
        c['expectedErrors'] = erreurs
    return c


def variation(enonce, variables, blanks, steps, hint, conditions=None):
    return {'statement': enonce, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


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
    """Garde : aucune erreur prévue n'égale la bonne réponse, ni une autre erreur (valeurs exactes)."""
    valeurs = [juste] + erreurs
    for i, a in enumerate(valeurs):
        for b in valeurs[i + 1:]:
            assert a != b, f'{nom} : deux réponses égales ({a})'


N_REF = 'Équations différentielles > y′ = f > primitives des fonctions de référence'
N_FORME = 'Équations différentielles > y′ = f > forme (v′∘u)×u′'
N_AYF = 'Équations différentielles > y′ = ay + f'

MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


P0 = r'\textcolor{{{color:primary.0}}}{'

# Places dans l'ordre AFFICHÉ, relevées par scripts/questions/ranger-attendus.ts.
ORDRES = {'N6-0': ['4', '0', '1', '2', '3'], 'N6-1': ['4', '0', '1', '2', '3']}

# =============================================================================================
# N1 — Carte : primitives de sinus et cosinus
# =============================================================================================

VERSO_N1 = [
    r"Sur $\mathbb{R}$, une primitive de $\sin$ est $-\cos$, car $(-\cos)'=-(-\sin)=\sin$.",
    r"Une primitive de $\cos$ est $\sin$, car $\sin'=\cos$.",
    r"Pour $a\neq0$ et $b$ réels, une primitive de $x\mapsto\cos(ax+b)$ est"
    r" $x\mapsto\dfrac{1}{a}\sin(ax+b)$ ;",
    r"une primitive de $x\mapsto\sin(ax+b)$ est $x\mapsto-\dfrac{1}{a}\cos(ax+b)$.",
    r"On vérifie en dérivant : $\left(\dfrac{1}{a}\sin(ax+b)\right)'=\dfrac{1}{a}\times a\cos(ax+b)"
    r"=\cos(ax+b)$.",
    r"Attention au signe : la primitive de $\sin$ est $-\cos$, et on **divise** par $a$, on ne multiplie pas.",
    r"Exemple : une primitive de $\sin(3x)$ est $-\dfrac{1}{3}\cos(3x)$."]
ajouter('N1-cours-carte-primitives-sinus-cosinus', modele(
    'Carte : primitives de sinus et cosinus', N_REF, 'TSPE-605', 1,
    [carte_v(r"Donne une primitive de $\sin$, de $\cos$, puis de $x\mapsto\cos(ax+b)$ et de"
             r" $x\mapsto\sin(ax+b)$ ($a\neq0$).", VERSO_N1,
             "Pense à l'envers : quelle fonction a pour dérivée celle-ci ?"),
     carte_v(r"Quelle est une primitive de $x\mapsto\sin(3x)$ ? Comment le vérifier ?", VERSO_N1,
             r"Dérive $\cos(3x)$, puis ajuste le facteur et le signe.")],
    [], "Carte de cours : sin → −cos, cos → sin, cos(ax + b) → (1/a) sin(ax + b), sin(ax + b) → −(1/a)"
    " cos(ax + b), vérification en dérivant, exemple sin(3x)", cours=True, carte=True))

# =============================================================================================
# N2 — Carte : primitives de la forme (v′∘u)×u′
# =============================================================================================

VERSO_N2 = [
    r"$u$ est dérivable sur un intervalle $I$, et $v$ dérivable sur un intervalle qui contient les valeurs"
    r" de $u$. Comme $(v\circ u)'=(v'\circ u)\times u'$, une primitive de $(v'\circ u)\times u'$ est"
    r" $v\circ u$.",
    r"D'où une primitive de :",
    r"$u'u^n$ ($n$ entier, $n\neq-1$) est $\dfrac{u^{n+1}}{n+1}$ ($u$ ne s'annule pas sur $I$ si $n<0$) ;",
    r"$\dfrac{u'}{u^2}$ est $-\dfrac{1}{u}$ ($u$ ne s'annule pas sur $I$) ;",
    r"$\dfrac{u'}{\sqrt{u}}$ est $2\sqrt{u}$ ($u>0$ sur $I$) ;",
    r"$u'\cos u$ est $\sin u$, et $u'\sin u$ est $-\cos u$ ;",
    r"et toujours $u'e^{u}$ a pour primitive $e^{u}$, et $\dfrac{u'}{u}$ a pour primitive $\ln u$ si $u>0$.",
    r"Ajuster un facteur constant : $x(x^2+1)^3=\dfrac{1}{2}\times2x(x^2+1)^3$, avec $u(x)=x^2+1$ et"
    r" $u'(x)=2x$. Une primitive est $\dfrac{1}{2}\times\dfrac{(x^2+1)^4}{4}=\dfrac{(x^2+1)^4}{8}$."]
ajouter('N2-cours-carte-forme-v-rond-u-fois-u-prime', modele(
    'Carte : primitives de la forme (v′∘u)×u′', N_FORME, 'TSPE-468', 1,
    [carte_v(r"Quelle est une primitive de $(v'\circ u)\times u'$ ? Qu'en déduit-on pour $u'u^n$,"
             r" $\dfrac{u'}{u^2}$, $\dfrac{u'}{\sqrt{u}}$, $u'\cos u$ et $u'\sin u$ ?", VERSO_N2,
             r"Pense à la dérivée de $v\circ u$."),
     carte_v(r"Comment trouver une primitive de $x(x^2+1)^3$, qui n'est pas exactement de la forme"
             r" $u'u^n$ ?", VERSO_N2, r"Compare $x$ avec la dérivée de $x^2+1$.")],
    [], "Carte de cours : (v′∘u)×u′ → v∘u ; u′uⁿ → uⁿ⁺¹/(n + 1), u′/u² → −1/u, u′/√u → 2√u, u′ cos u →"
    " sin u, u′ sin u → −cos u ; ajuster un facteur constant, exemple x(x² + 1)³", cours=True, carte=True))

# =============================================================================================
# N3 — Méthode : quelle forme (v′∘u)×u′ reconnaître ?
# =============================================================================================

F_UN = r"la forme $u'u^n$"
F_U2 = r"la forme $\dfrac{u'}{u^2}$"
F_LN = r"la forme $\dfrac{u'}{u}$"
F_EXP = r"la forme $u'e^{u}$"
F_COS = r"la forme $u'\cos u$"
F_SIN = r"la forme $u'\sin u$"
H_N3 = r"Repère une fonction $u$ dont la dérivée $u'$ apparaît aussi, à un facteur constant près."
Q_N3 = "\n\nSans calculer, quelle forme reconnaît-on pour en trouver une primitive ?"
ajouter('N3-methode-quelle-forme-v-rond-u-fois-u-prime', modele(
    'Méthode : quelle forme (v′∘u)×u′ reconnaître ?', N_FORME, 'TSPE-468', 2,
    [choix(r"On cherche une primitive de $f(x)=x(x^2+1)^3$ sur $\mathbb{R}$." + Q_N3,
           r"la forme $u'u^n$ à un facteur près : $f=\dfrac{1}{2}\times2x(x^2+1)^3$",
           [r"la forme $u'u^n$ telle quelle : une primitive est $\dfrac{(x^2+1)^4}{4}$", F_U2, F_LN],
           [r"Avec $u(x)=x^2+1$, $u'(x)=2x$ : $f=\dfrac{1}{2}u'u^3$, et une primitive est"
            r" $\dfrac{1}{2}\times\dfrac{(x^2+1)^4}{4}=\dfrac{(x^2+1)^4}{8}$.",
            r"Le piège : $\dfrac{(x^2+1)^4}{4}$ a pour dérivée $2x(x^2+1)^3$, le double de $f$ : il faut"
            r" ajuster le facteur."], H_N3),
     choix(r"On cherche une primitive de $f(x)=\dfrac{2x}{(x^2+1)^2}$ sur $\mathbb{R}$." + Q_N3, F_U2,
           [F_LN, F_EXP, F_COS],
           [r"Avec $u(x)=x^2+1$, qui ne s'annule pas, et $u'(x)=2x$ : $f=\dfrac{u'}{u^2}$, et une primitive"
            r" est $-\dfrac{1}{x^2+1}$. C'est aussi $u'u^{-2}$.",
            r"Le piège : $\dfrac{u'}{u}$. Ici $u$ est **au carré** au dénominateur : $\ln(x^2+1)$ a pour"
            r" dérivée $\dfrac{2x}{x^2+1}$, pas $f$."], H_N3),
     choix(r"On cherche une primitive de $f(x)=x\cos(x^2)$ sur $\mathbb{R}$." + Q_N3,
           r"la forme $u'\cos u$ à un facteur près : $f=\dfrac{1}{2}\times2x\cos(x^2)$",
           [r"la forme $u'\cos u$ telle quelle : une primitive est $\sin(x^2)$", F_SIN, F_UN],
           [r"Avec $u(x)=x^2$, $u'(x)=2x$ : $f=\dfrac{1}{2}u'\cos u$, et une primitive est"
            r" $\dfrac{1}{2}\sin(x^2)$.",
            r"Le piège : $\sin(x^2)$ a pour dérivée $2x\cos(x^2)$, le double de $f$ : il faut ajuster le"
            r" facteur."], H_N3),
     choix(r"On cherche une primitive de $f(x)=\cos(3x+1)$ sur $\mathbb{R}$." + Q_N3,
           r"la forme $u'\cos u$ avec $u(x)=3x+1$ : $f=\dfrac{1}{3}\times3\cos(3x+1)$",
           [r"aucune forme composée : une primitive est $\sin(3x+1)$, comme pour $\cos$",
            r"la forme $u'\cos u$ : une primitive est $3\sin(3x+1)$", F_SIN],
           [r"Avec $u(x)=3x+1$, $u'(x)=3$ est constante : $f=\dfrac{1}{3}u'\cos u$, et une primitive est"
            r" $\dfrac{1}{3}\sin(3x+1)$.",
            r"Le piège : $\sin(3x+1)$ a pour dérivée $3\cos(3x+1)$ ; multiplier par $3$ au lieu de diviser"
            r" donne une fonction de dérivée $9\cos(3x+1)$."], H_N3)],
    specs_choix(0, "u′uⁿ à un facteur près", ["u′uⁿ telle quelle", 'u′/u²', 'u′/u'])
    + specs_choix(1, 'u′/u²', ['u′/u', "u′eᵘ", 'u′ cos u'])
    + specs_choix(2, 'u′ cos u à un facteur près', ['u′ cos u telle quelle', 'u′ sin u', 'u′uⁿ'])
    + specs_choix(3, 'u′ cos u, u′ = 3', ['sin(3x + 1) directement', '3 sin(3x + 1)', 'u′ sin u']),
    "Reconnaître la forme sans calculer : x(x² + 1)³ → u′uⁿ à un facteur près, 2x/(x² + 1)² → u′/u²,"
    " x cos(x²) → u′ cos u à un facteur près, cos(3x + 1) → u′ cos u avec u′ = 3", delay=45))

# =============================================================================================
# N4 — Carte : solutions de y′ = ay + f
# =============================================================================================

VERSO_N4 = [
    r"$a$ est un réel et $f$ une fonction définie sur un intervalle $I$. On connaît une **solution"
    r" particulière** $g$ de $(E) : y'=ay+f$.",
    r"Une fonction $h$ dérivable sur $I$ est solution de $(E)$ si et seulement si $h-g$ est solution de"
    r" $y'=ay$ : $(h-g)'=h'-g'$, et $g'=ag+f$.",
    r"Les solutions de $(E)$ sont donc les fonctions $x\mapsto Ce^{ax}+g(x)$, $C$ réel : les solutions de"
    r" $y'=ay$, plus la solution particulière.",
    r"Avec une condition initiale $h(x_0)=y_0$, il y a **une seule** solution.",
    r"Exemple : $g(x)=2x+1$ est solution de $y'=2y-4x$, car $g'(x)=2$ et $2(2x+1)-4x=2$. Les solutions"
    r" sont les $x\mapsto Ce^{2x}+2x+1$.",
    r"Avec $f$ constante égale à $b$, on retrouve $y'=ay+b$ : la solution constante $-\dfrac{b}{a}$ est"
    r" une solution particulière."]
ajouter('N4-cours-carte-solutions-y-prime-egal-ay-plus-f', modele(
    'Carte : solutions de y′ = ay + f', N_AYF, 'TSPE-470', 1,
    [carte_v(r"On connaît une solution particulière $g$ de $y'=ay+f$. Quelles sont toutes les solutions ?"
             r" Pourquoi ?", VERSO_N4, r"Cherche l'équation que vérifie $h-g$."),
     carte_v(r"$g(x)=2x+1$ est une solution de $y'=2y-4x$. Quelles sont toutes les solutions de cette"
             r" équation ?", VERSO_N4, r"Ajoute à $g$ les solutions de $y'=2y$.")],
    [], "Carte de cours : h solution ⇔ h − g solution de y′ = ay ; solutions x ↦ C e^(ax) + g(x) ; une seule"
    " avec une condition initiale ; exemple y′ = 2y − 4x avec g(x) = 2x + 1", cours=True, carte=True))

# =============================================================================================
# N5 — Cours : les solutions de y′ = ay + f (choix simple)
# =============================================================================================

H_N5 = r"Les solutions de $y'=ay+f$ sont celles de $y'=ay$, plus une solution particulière."
ajouter('N5-cours-solutions-y-prime-egal-ay-plus-f', modele(
    'Cours : les solutions de y′ = ay + f', N_AYF, 'TSPE-470', 1,
    [choix(r"$a$ est un réel, $f$ une fonction, et $g$ une solution particulière de l'équation"
           r" différentielle $(E) : y'=ay+f$. Les solutions de $(E)$ sont les fonctions :",
           r"$x\mapsto Ce^{ax}+g(x)$, $C\in\mathbb{R}$",
           [r"$x\mapsto Cg(x)$, $C\in\mathbb{R}$",
            r"$x\mapsto Ce^{ax}$, $C\in\mathbb{R}$",
            r"$x\mapsto g(x)+C$, $C\in\mathbb{R}$"],
           [r"Les solutions de $(E)$ sont les $x\mapsto Ce^{ax}+g(x)$ : les solutions de $y'=ay$, plus la"
            r" solution particulière $g$.",
            r"Le piège : $g(x)+C$ ajoute une constante, qui n'est pas solution de $y'=ay$ ; et $Ce^{ax}$"
            r" seul oublie $g$, il ne résout que $y'=ay$."], H_N5),
     choix(r"$g$ est une solution particulière de $(E) : y'=ay+f$, et $h$ une fonction dérivable. $h$ est"
           r" solution de $(E)$ si et seulement si $h-g$ est solution de :",
           r"$y'=ay$",
           [r"$y'=ay+f$",
            r"$y'=f$",
            r"$y'=ay-f$"],
           [r"$(h-g)'=h'-g'$ et $g'=ag+f$. Donc $h'=ah+f$ équivaut à $(h-g)'=ah+f-(ag+f)=a(h-g)$ : $h-g$"
            r" est solution de $y'=ay$.",
            r"Le piège : garder $f$. Il disparaît dans la différence, puisque $h$ et $g$ ont le même second"
            r" membre."], H_N5),
     choix(r"La fonction $g$ définie sur $\mathbb{R}$ par $g(x)=-\dfrac{1}{2}x-\dfrac{1}{4}$ est une"
           r" solution de l'équation différentielle $y'=2y+x$. Les solutions de cette équation sont les"
           r" fonctions :",
           r"$x\mapsto Ce^{2x}-\dfrac{1}{2}x-\dfrac{1}{4}$, $C\in\mathbb{R}$",
           [r"$x\mapsto Ce^{2x}$, $C\in\mathbb{R}$",
            r"$x\mapsto Ce^{-2x}-\dfrac{1}{2}x-\dfrac{1}{4}$, $C\in\mathbb{R}$",
            r"$x\mapsto C\left(-\dfrac{1}{2}x-\dfrac{1}{4}\right)$, $C\in\mathbb{R}$"],
           [r"Ici $a=2$ : les solutions de $y'=2y$ sont les $x\mapsto Ce^{2x}$, et on ajoute $g$. Les"
            r" solutions sont les $x\mapsto Ce^{2x}-\dfrac{1}{2}x-\dfrac{1}{4}$.",
            r"On vérifie $g$ : $g'(x)=-\dfrac{1}{2}$ et $2g(x)+x=-x-\dfrac{1}{2}+x=-\dfrac{1}{2}$.",
            r"Le piège : $Ce^{2x}$ seul résout $y'=2y$, sans le second membre $x$."], H_N5)],
    specs_choix(0, 'C e^(ax) + g', ['C g', 'C e^(ax) seul', 'g + C'])
    + specs_choix(1, "y′ = ay", ["y′ = ay + f", "y′ = f", "y′ = ay − f"])
    + specs_choix(2, 'C e^(2x) + g', ['C e^(2x) seul', 'C e^(−2x) + g', 'C g']),
    "Choix : solutions C e^(ax) + g(x), h − g solution de y′ = ay, exemple y′ = 2y + x avec"
    " g(x) = −x/2 − 1/4", cours=True, delay=30))

# =============================================================================================
# N6 — Méthode : résoudre y′ = ay + f avec une solution particulière
# =============================================================================================

H_N6 = (r"On vérifie la solution particulière, on écrit toutes les solutions, puis on fixe $C$ avec la"
        r" condition initiale.")
ajouter('N6-methode-resoudre-y-prime-egal-ay-plus-f', modele(
    'Méthode : résoudre y′ = ay + f avec une solution particulière', N_AYF, 'TSPE-470', 2,
    [ranger(r"On cherche la solution $h$ de l'équation différentielle $y'=2y-4x$ telle que $h(0)=3$, sachant"
            r" que $g(x)=2x+1$ en est une solution particulière. Remets les étapes dans l'ordre.",
            [r"On vérifie que $g$ est solution : $g'(x)=2$ et $2g(x)-4x=4x+2-4x=2$.",
             r"$h$ est solution si et seulement si $h-g$ est solution de $y'=2y$.",
             r"Les solutions sont les fonctions $x\mapsto Ce^{2x}+2x+1$, $C\in\mathbb{R}$.",
             r"Condition initiale : $h(0)=C+1=3$, donc $C=2$.",
             r"Conclusion : $h(x)=2e^{2x}+2x+1$."],
            [r"On vérifie $g$, on en déduit la forme de toutes les solutions, puis la condition initiale fixe"
             r" $C$.",
             r"Le piège : prendre $C=3$, sans retirer $g(0)=1$, ou utiliser la condition initiale avant"
             r" d'avoir la forme générale."], H_N6),
     ranger(r"On cherche la solution $h$ de l'équation différentielle $y'=-2y+3e^{x}$ telle que $h(0)=4$,"
            r" sachant que $g(x)=e^{x}$ en est une solution particulière. Remets les étapes dans l'ordre.",
            [r"On vérifie que $g$ est solution : $g'(x)=e^{x}$ et $-2g(x)+3e^{x}=e^{x}$.",
             r"$h$ est solution si et seulement si $h-g$ est solution de $y'=-2y$.",
             r"Les solutions sont les fonctions $x\mapsto Ce^{-2x}+e^{x}$, $C\in\mathbb{R}$.",
             r"Condition initiale : $h(0)=C+1=4$, donc $C=3$.",
             r"Conclusion : $h(x)=3e^{-2x}+e^{x}$."],
            [r"Même démarche : la solution particulière donne toutes les solutions, la condition initiale"
             r" en choisit une.",
             r"Le piège : écrire $Ce^{x}$, en prenant l'exponentielle du second membre au lieu de $e^{-2x}$,"
             r" celle de $y'=-2y$."], H_N6),
     choix(r"On veut résoudre l'équation différentielle $(E) : y'=3y-3x^2+2x$. L'énoncé dit que"
           r" $g(x)=x^2$ est une solution particulière de $(E)$." '\n\n'
           r"Sans calculer, quelle démarche suit-on pour trouver toutes ses solutions ?",
           r"on écrit les solutions de $y'=3y$, puis on leur ajoute $g$ : les $x\mapsto Ce^{3x}+x^2$",
           [r"$g$ est la solution de $(E)$ : il n'y a rien d'autre à chercher",
            r"on multiplie $g$ par une constante : les $x\mapsto Cx^2$",
            r"on cherche une solution constante de $(E)$, comme pour $y'=ay+b$"],
           [r"$h$ est solution de $(E)$ si et seulement si $h-g$ est solution de $y'=3y$ : les solutions"
            r" sont les $x\mapsto Ce^{3x}+x^2$.",
            r"Le piège : croire que $g$ est la seule solution. Une équation différentielle en a une"
            r" infinité ; et le second membre n'est pas constant, il n'y a pas de solution constante."],
           r"$h-g$ est solution d'une équation que tu sais résoudre.")],
    specs_ranger(0, ORDRES['N6-0']) + specs_ranger(1, ORDRES['N6-1'])
    + specs_choix(2, 'solutions de y′ = 3y plus g', ['g seule', 'C g', 'solution constante']),
    "Ranger les étapes (vérifier g, h − g solution de y′ = ay, h = C e^(ax) + g, condition initiale,"
    " conclusion) pour y′ = 2y − 4x et y′ = −2y + 3eˣ ; choix : que faire d'une solution particulière donnée",
    delay=60))

# =============================================================================================
# N7 — Solution particulière de y′ = ay + f de forme donnée (saisie, tirages)
# =============================================================================================

# Tirages. v0 : a, p, q tirés, m = −ap et n = p − aq calculés (réponses entières). v1 : a, k. v2 : a, c.
A_V = '2..3;±'
P_V = '2..4;±'
Q_V = '1..4;±'
K_V = '1..4;±'
C_V = '2..5;±'
COND_V0 = ['a*q != p', '2*a*q != 3*p', '2*a*q != p']
COND_V1 = ['k != a', 'k != -a', 'a != 2*k']


def plage(expr):
    bornes, signe = (expr.split(';') + [''])[:2]
    lo, hi = (int(x) for x in bornes.split('..'))
    vals = list(range(lo, hi + 1))
    if signe == '±':
        vals = vals + [-v for v in vals]
    return vals


def verifier_n7():
    """Parcourt TOUS les tirages possibles : aucune erreur prévue n'égale la bonne réponse ni une autre."""
    F = Fraction
    n0 = n1 = n2 = 0
    for a, p, q in itertools.product(plage(A_V), plage(P_V), plage(Q_V)):
        if a * q == p or 2 * a * q == 3 * p or 2 * a * q == p:
            continue
        m, n = -a * p, p - a * q
        assert F(p) == F(-m, a) and F(p) == F(a * q + n) and n != 0
        distinctes(f'N7 v0 p {a},{p},{q}', F(p), [F(m, a), F(-a, m), F(m)])
        distinctes(f'N7 v0 q {a},{p},{q}', F(q), [F(-n, a), F(p + n, a), F(n - p, a)])
        n0 += 1
    for a, k in itertools.product(plage(A_V), plage(K_V)):
        if k == a or k == -a or a == 2 * k:
            continue
        distinctes(f'N7 v1 {a},{k}', F(1, k - a), [F(1, k + a), F(1, a - k), F(1, k)])
        n1 += 1
    for a, c in itertools.product(plage(A_V), plage(C_V)):
        distinctes(f'N7 v2 {a},{c}', F(c), [F(c, a), F(-c), F(a * c)])
        n2 += 1
    return n0, n1, n2


TIRAGES_N7 = verifier_n7()

SM = '{{if:m>0|+}}{{m}}x{{if:n>0|+}}{{n}}'
KX = '{{if:k==1|x}}{{if:k==-1|-x}}{{if:k!=1 && k!=-1|{{k}}x}}'
KA = '{{if:k==1|A}}{{if:k==-1|-A}}{{if:k!=1 && k!=-1|{{k}}A}}'
MOINS_A = '{{if:a>0|-{{a}}}}{{if:a<0|+{{eval:-a}}}}'
SC = '{{if:c>0|+}}{{c}}'

M7_P_SIGNE = (r"Vérifie le signe : les coefficients de $x$ donnent $0=ap+m$, donc $p=-\dfrac{m}{a}$.")
M7_P_INV = r"Tu as inversé la fraction : $ap+m=0$ donne $p=-\dfrac{m}{a}$."
M7_P_M = (r"Tu as recopié le coefficient de $x$ du second membre. $g'(x)=p$ ne dépend pas de $x$ : le terme"
          r" en $x$ de $ag(x)+mx+n$ doit s'annuler, $ap+m=0$.")
M7_Q_OUBLI = (r"Tu as oublié $p$ : les termes constants donnent $p=aq+n$, car $g'(x)=p$, pas $0$.")
M7_Q_SIGNE = r"Vérifie le signe : $p=aq+n$ donne $aq=p-n$."
M7_Q_INV = r"Vérifie le signe : $p=aq+n$ donne $q=\dfrac{p-n}{a}$, pas $\dfrac{n-p}{a}$."
M7_A_PLUS = (r"Vérifie le signe : $kA=aA+1$ donne $(k-a)A=1$, donc $A=\dfrac{1}{k-a}$.")
M7_A_INV = r"Vérifie le signe : $kA=aA+1$ donne $A=\dfrac{1}{k-a}$, pas $\dfrac{1}{a-k}$."
M7_A_K = (r"Tu as oublié le terme $ay$ : en remplaçant, on obtient $kA=aA+1$, pas $kA=1$.")
M7_AL_DIV = (r"Tu as divisé par $a$ : dérive $g$ comme un produit. Les termes en $a\alpha x$ se simplifient"
             r" des deux côtés, et il reste $\alpha=c$.")
M7_AL_SIGNE = r"Vérifie le signe : après simplification, il reste $\alpha=c$."
M7_AL_MUL = (r"Tu as multiplié par $a$ : la dérivée de $x\mapsto\alpha x$ est $\alpha$, pas $a\alpha$. Il"
             r" reste $\alpha=c$.")
H_N7 = r"Calcule $g'(x)$, remplace dans l'équation, puis identifie les coefficients pour tout $x$."

v_n7 = [
    variation(r"On considère l'équation différentielle $(E) : y'={{a}}y" + SM + r"$." '\n\n'
              r"On cherche une solution particulière de $(E)$ de la forme $g(x)=px+q$, où $p$ et $q$ sont des"
              r" réels." '\n\n$p=?$\n\n$q=?$',
              [var('a', A_V), var('p', P_V), var('q', Q_V), var('m', '{{eval:-a*p}}'),
               var('n', '{{eval:p-a*q}}')],
              [case('{{p}}', [erreur('{{eval:m/a}}', M7_P_SIGNE, 'Signe'),
                              erreur('{{eval:-a/m}}', M7_P_INV, 'Fraction inversée'),
                              erreur('{{m}}', M7_P_M, 'Coefficient recopié')]),
               case('{{q}}', [erreur('{{eval:-n/a}}', M7_Q_OUBLI, 'p oublié'),
                              erreur('{{eval:(p+n)/a}}', M7_Q_SIGNE, 'Signe'),
                              erreur('{{eval:(n-p)/a}}', M7_Q_INV, 'Signe de la différence')])],
              [r"$g'(x)=p$. $g$ est solution si, pour tout $x$, $p={{a}}(px+q)" + SM + r"$, c'est-à-dire"
               r" $p={{a}}q{{if:n>0|+}}{{n}}+({{a}}p{{if:m>0|+}}{{m}})x$.",
               r"Le coefficient de $x$ est nul : ${{a}}p{{if:m>0|+}}{{m}}=0$, donc $p=" + P0 + r" {{p}} }$.",
               r"Les termes constants sont égaux : ${{p}}={{a}}q{{if:n>0|+}}{{n}}$, donc $q=" + P0
               + r" {{q}} }$.",
               r"Ainsi $g(x)={{p}}x{{if:q>0|+}}{{q}}$."], H_N7, conditions=COND_V0),
    variation(r"On considère l'équation différentielle $(E) : y'={{a}}y+e^{" + KX + r"}$." '\n\n'
              r"On cherche une solution particulière de $(E)$ de la forme $g(x)=Ae^{" + KX + r"}$, où $A$ est"
              r" un réel." '\n\n$A=?$',
              [var('a', A_V), var('k', K_V)],
              [case('{{eval:1/(k-a)}}', [erreur('{{eval:1/(k+a)}}', M7_A_PLUS, 'Signe de a'),
                                         erreur('{{eval:1/(a-k)}}', M7_A_INV, 'Différence inversée'),
                                         erreur('{{eval:1/k}}', M7_A_K, 'Terme ay oublié')])],
              [r"$g'(x)=" + KA + r"e^{" + KX + r"}$ et ${{a}}g(x)+e^{" + KX + r"}=({{a}}A+1)e^{" + KX
               + r"}$.",
               r"L'exponentielle ne s'annule pas : $g$ est solution si $" + KA + r"={{a}}A+1$.",
               r"Donc $A=\dfrac{1}{ {{k}}" + MOINS_A + r" }=" + P0 + r" {{eval:1/(k-a)}} }$."],
              H_N7, conditions=COND_V1),
    variation(r"On considère l'équation différentielle $(E) : y'={{a}}y" + SC + r"e^{ {{a}}x}$." '\n\n'
              r"On cherche une solution particulière de $(E)$ de la forme $g(x)=\alpha xe^{ {{a}}x}$, où"
              r" $\alpha$ est un réel." '\n\n' r'$\alpha=?$',
              [var('a', A_V), var('c', C_V)],
              [case('{{c}}', [erreur('{{eval:c/a}}', M7_AL_DIV, 'Division par a'),
                              erreur('{{eval:-c}}', M7_AL_SIGNE, 'Signe'),
                              erreur('{{eval:a*c}}', M7_AL_MUL, 'Multiplication par a')])],
              [r"Dérivée d'un produit : $g'(x)={{a}}\alpha xe^{ {{a}}x}+\alpha e^{ {{a}}x}$.",
               r"Et ${{a}}g(x)" + SC + r"e^{ {{a}}x}={{a}}\alpha xe^{ {{a}}x}" + SC + r"e^{ {{a}}x}$.",
               r"Les termes en $xe^{ {{a}}x}$ sont les mêmes : il reste $\alpha e^{ {{a}}x}={{c}}e^{ {{a}}x}$,"
               r" donc $\alpha=" + P0 + r" {{c}} }$."], H_N7),
]
V0 = {'a': 2, 'p': 3, 'q': 1}           # m = −6, n = 1
V0b = {'a': -3, 'p': 2, 'q': 2}         # m = 6, n = 8
V1 = {'a': 2, 'k': -1}                  # A = −1/3
V1b = {'a': -3, 'k': 1}                 # A = 1/4
V2 = {'a': 2, 'c': 3}
s_n7 = [
    spec('Réponses justes', 0, ['3', '1'], 'correct', V0),
    spec('p : signe', 0, ['-3', '1'], 'incorrect', V0, message=M7_P_SIGNE),
    spec('p : fraction inversée', 0, [r'\frac{1}{3}', '1'], 'incorrect', V0, message=M7_P_INV),
    spec('p : coefficient recopié', 0, ['-6', '1'], 'incorrect', V0, message=M7_P_M),
    spec('q : p oublié', 0, ['3', r'-\frac{1}{2}'], 'incorrect', V0, message=M7_Q_OUBLI),
    spec('q : signe', 0, ['3', '2'], 'incorrect', V0, message=M7_Q_SIGNE),
    spec('q : signe de la différence', 0, ['3', '-1'], 'incorrect', V0, message=M7_Q_INV),
    spec('Réponses justes (a négatif)', 0, ['2', '2'], 'correct', V0b),
    spec('Réponse juste', 1, r'-\frac{1}{3}', 'correct', V1),
    spec('Signe de a', 1, '1', 'incorrect', V1, message=M7_A_PLUS),
    spec('Différence inversée', 1, r'\frac{1}{3}', 'incorrect', V1, message=M7_A_INV),
    spec('Terme ay oublié', 1, '-1', 'incorrect', V1, message=M7_A_K),
    spec('Réponse juste (décimale)', 1, '0{,}25', 'correct', V1b),
    spec('Réponse juste', 2, '3', 'correct', V2),
    spec('Division par a', 2, r'\frac{3}{2}', 'incorrect', V2, message=M7_AL_DIV),
    spec('Signe', 2, '-3', 'incorrect', V2, message=M7_AL_SIGNE),
    spec('Multiplication par a', 2, '6', 'incorrect', V2, message=M7_AL_MUL),
]
ajouter('N7-application-solution-particuliere-de-forme-donnee', modele(
    'Solution particulière de y′ = ay + f de forme donnée', N_AYF, 'TSPE-470', 2, v_n7, s_n7,
    "Trouver la solution particulière de forme donnée : px + q pour y′ = ay + mx + n ; A e^(kx) pour"
    " y′ = ay + e^(kx) ; αx e^(ax) pour y′ = ay + c e^(ax) (a ≠ ±1)", delay=90,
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
print('N7, tirages vérifiés (v0, v1, v2) :', TIRAGES_N7)
