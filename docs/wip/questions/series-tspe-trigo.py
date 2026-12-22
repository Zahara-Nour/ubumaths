"""Écrit les modèles neufs N1 à N14 du chantier series-tspe-trigo (Terminale spécialité, « Modéliser un
phénomène périodique : sinus et cosinus ») dans scripts/questions/tspe-series-trigo/.

Phase 0 validée par David : docs/wip/series-tspe-trigo-progress.md, section « Lot des modèles : phase 0 » ;
détail des séries dans docs/wip/questions/series-tspe-trigo-composition.py.

Formes (comme series-tspe-equations-espace.py) :
- Cartes (N1, N3, N6, N9) : modèles à part (`courseCard`), deux recto pour un verso.
- Vrai ou faux (N2, N4, N7, N10) : `courseQuestion`, `melanger: non` (Vrai = 0, Faux = 1).
- Méthodes N5, N8 : choix simple de la démarche, la bonne écrite en premier (index 0) ; pas d'erreur
  prévue sur un choix écrit par l'auteur (refusé), le piège va dans la correction.
- N11, N12 : étapes à ranger (`signe: aucun`, ordre affiché relevé par scripts/questions/ranger-attendus.ts).
- Problèmes N13 (trapèze) et N14 (phénomène périodique, 3 variations) : cases à données fixes, erreurs
  prévues calculées ici et gardées seulement si elles diffèrent de la bonne réponse et entre elles.

Usage : python3 docs/wip/questions/series-tspe-trigo.py scripts/questions/tspe-series-trigo
"""
import json
import math
import os
import sys
from fractions import Fraction as Fr

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-tspe-produit-scalaire)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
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


def choix(enonce, bonne, autres, steps, hint):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint):
    return {'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
            'hint': hint}


def ranger(enonce, etapes, steps, hint):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def specs_choix(vi, juste, erreurs):
    out = [spec(juste, vi, '0', 'correct')]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect'))
    return out


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


def specs_ranger(vi, juste):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec("Étapes dans l'ordre", vi, juste, 'correct'),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect')]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect'))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


def frac(q):
    """LaTeX d'un rationnel."""
    q = Fr(q)
    if q.denominator == 1:
        return str(q.numerator)
    signe = '-' if q < 0 else ''
    return signe + r'\frac{' + str(abs(q.numerator)) + '}{' + str(q.denominator) + '}'


def cases_distinctes(juste, erreurs):
    """Garde les erreurs différentes de la bonne réponse et entre elles (valeurs comparées)."""
    vues, gardees = {juste}, []
    for valeur, latex, message, label in erreurs:
        if valeur in vues:
            continue
        vues.add(valeur)
        gardees.append((latex, message, label))
    return gardees


def blank_fixe(attendue, erreurs, extra=None):
    c = {'expectedAnswer': attendue}
    if extra:
        c.update(extra)
    if erreurs:
        c['expectedErrors'] = [erreur(l, m, lab) for (l, m, lab) in erreurs]
    return c


def specs_cases(vi, justes, par_case):
    """Une spec juste, une spec par erreur prévue (message attendu)."""
    out = [spec('Réponses justes', vi, justes, 'correct')]
    for i, errs in par_case.items():
        for (latex, msg, label) in errs:
            answers = list(justes)
            answers[i] = latex
            out.append(spec('Erreur : ' + label + ' (case ' + str(i + 1) + ')', vi, answers,
                            'incorrect', None, msg))
    return out


N_FT = 'Fonctions > Fonctions trigonométriques'
N_PP = N_FT + ' > parité et périodicité'
N_DV = N_FT + ' > dérivées et variations'
N_EQ = N_FT + ' > équations'
N_INEQ = N_FT + ' > inéquations'
PRIM = r'\textcolor{{{color:primary.0}}}'


def I(a, b, g='[', d=']'):
    """Intervalle LaTeX."""
    return r'\left' + g + a + r'\,;\,' + b + r'\right' + d


def courbe(f, desc, x='-2*pi ; 2*pi', y='-1.5 ; 1.5', couleur='bleu', points=''):
    return ('\n\n```courbe\nx: ' + x + '\ny: ' + y + '\ngrille: pi/2 ; 0.5\nf(x) = ' + f + '   ' + couleur
            + '\n' + (('points: ' + points + '\n') if points else '') + 'taille: moyenne\ndescription: '
            + desc + '\n```')


# =============================================================================================
# Partie 1 — Courbes et cercle (notion « Fonctions trigonométriques »)
# =============================================================================================

# N1 — carte, TSPE-453
VERSO_N1 = [
    r"Pour tout réel $x$, $M$ est le point du cercle trigonométrique associé à $x$ : $\cos x$ est son"
    r" **abscisse** et $\sin x$ son **ordonnée**. On définit ainsi deux fonctions sur $\mathbb{R}$ :"
    r" $x\mapsto\cos x$ et $x\mapsto\sin x$.",
    r"Pour tout réel $x$ : $-1\leqslant\cos x\leqslant1$, $-1\leqslant\sin x\leqslant1$ et"
    r" $\cos^{2}x+\sin^{2}x=1$.",
    r"Courbe de la fonction cosinus : elle passe par $\left(0\,;\,1\right)$, $\left(\dfrac{\pi}{2}\,;"
    r"\,0\right)$ et $\left(\pi\,;\,-1\right)$." + courbe('cos(x)', 'Courbe de la fonction cosinus'
                                                          ' entre −2π et 2π.'),
    r"Courbe de la fonction sinus : elle passe par $\left(0\,;\,0\right)$, $\left(\dfrac{\pi}{2}\,;"
    r"\,1\right)$ et $\left(\pi\,;\,0\right)$." + courbe('sin(x)', 'Courbe de la fonction sinus'
                                                         ' entre −2π et 2π.', couleur='rouge')]
ajouter('N01-cours-carte-fonctions-sinus-cosinus', modele(
    "Carte : les fonctions sinus et cosinus", N_FT, 'TSPE-453', 1,
    [carte_v(r"Comment définit-on les fonctions $x\mapsto\cos x$ et $x\mapsto\sin x$ à partir du cercle"
             r" trigonométrique ? Entre quelles valeurs varient-elles ?", VERSO_N1,
             'Abscisse et ordonnée du point du cercle associé à $x$.'),
     carte_v("À quoi ressemblent les courbes des fonctions cosinus et sinus ? Par quels points"
             " passent-elles en $0$, $\\dfrac{\\pi}{2}$ et $\\pi$ ?", VERSO_N1,
             r"Lis $\cos x$ et $\sin x$ sur le cercle en $0$, $\dfrac{\pi}{2}$ et $\pi$.")],
    [], "Carte de cours : cos x et sin x abscisse et ordonnée du point du cercle, valeurs entre −1 et 1,"
    " allure des deux courbes et points remarquables", cours=True, carte=True))

# N2 — vrai ou faux, TSPE-599
H_N2 = r"$\cos x$ est l'abscisse, $\sin x$ l'ordonnée du point du cercle associé à $x$."
ajouter('N02-cours-vrai-faux-fonctions-sinus-cosinus', modele(
    "Cours : vrai ou faux sur les fonctions sinus et cosinus", N_FT, 'TSPE-599', 1,
    [vrai_faux(r"Pour tout réel $x$, $-1\leqslant\sin x\leqslant1$.", True,
               [r"$\sin x$ est l'ordonnée d'un point du cercle trigonométrique, de rayon $1$ : elle est"
                r" entre $-1$ et $1$. De même pour $\cos x$."], H_N2),
     vrai_faux("La courbe de la fonction cosinus passe par l'origine du repère.", False,
               [r"$\cos 0=1$ : la courbe de cosinus passe par $\left(0\,;\,1\right)$. C'est celle de"
                r" **sinus** qui passe par l'origine, car $\sin 0=0$."], H_N2),
     vrai_faux(r"$\sin x$ est l'ordonnée du point du cercle trigonométrique associé au réel $x$.", True,
               [r"Le point $M$ associé à $x$ a pour coordonnées $\left(\cos x\,;\,\sin x\right)$ :"
                r" l'abscisse est $\cos x$, l'ordonnée $\sin x$."], H_N2),
     vrai_faux("La fonction sinus atteint son maximum $1$ en un seul réel.", False,
               [r"$\sin x=1$ pour $x=\dfrac{\pi}{2}$, mais aussi pour $\dfrac{\pi}{2}+2\pi$,"
                r" $\dfrac{\pi}{2}-2\pi$… : la fonction est $2\pi$-périodique, son maximum est atteint"
                r" une infinité de fois."], H_N2)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    "Vrai ou faux : sin entre −1 et 1, la courbe de cos ne passe pas par l'origine, sin x ordonnée du"
    " point du cercle, maximum de sin atteint une infinité de fois", cours=True, delay=45))


# =============================================================================================
# Partie 1 — Parité et périodicité
# =============================================================================================

# N3 — carte, TSPE-597
VERSO_N3 = [
    r"$\cos\left(-x\right)=\cos x$ : la fonction cosinus est **paire** ; sa courbe est symétrique par"
    r" rapport à l'**axe des ordonnées**.",
    r"$\sin\left(-x\right)=-\sin x$ : la fonction sinus est **impaire** ; sa courbe est symétrique par"
    r" rapport à l'**origine** du repère.",
    r"$\cos\left(x+2\pi\right)=\cos x$ et $\sin\left(x+2\pi\right)=\sin x$ : les deux fonctions sont"
    r" **$2\pi$-périodiques** ; leurs courbes sont inchangées par la translation de vecteur"
    r" $2\pi\,\vec{\imath}$.",
    r"On peut donc les étudier sur $\left[0\,;\,\pi\right]$, compléter par symétrie sur"
    r" $\left[-\pi\,;\,\pi\right]$, puis par translation."]
ajouter('N03-cours-carte-parite-periodicite', modele(
    "Carte : parité et périodicité de sinus et cosinus", N_PP, 'TSPE-597', 1,
    [carte_v("Les fonctions cosinus et sinus sont-elles paires ou impaires ? Que voit-on sur leurs"
             " courbes ?", VERSO_N3, r"Compare $\cos\left(-x\right)$ à $\cos x$ sur le cercle."),
     carte_v("Quelle est la période des fonctions cosinus et sinus ? Comment se traduit-elle sur leurs"
             " courbes ?", VERSO_N3, r"Un tour de cercle mesure $2\pi$.")],
    [], "Carte de cours : cos paire, sin impaire, 2π-périodiques, symétries et translation des courbes",
    cours=True, carte=True))

# N4 — vrai ou faux, TSPE-456
H_N4 = r"Sur le cercle, $x$ et $-x$ sont symétriques par rapport à l'axe des abscisses."
ajouter('N04-cours-vrai-faux-parite-periodicite', modele(
    "Cours : vrai ou faux sur la parité et la périodicité de sinus et cosinus", N_PP, 'TSPE-456', 1,
    [vrai_faux(r"Pour tout réel $x$, $\cos\left(-x\right)=-\cos x$.", False,
               [r"Les points associés à $x$ et $-x$ ont la **même abscisse** : $\cos\left(-x\right)="
                r"\cos x$. La fonction cosinus est paire. C'est $\sin\left(-x\right)=-\sin x$."], H_N4),
     vrai_faux("La courbe de la fonction sinus est symétrique par rapport à l'origine du repère.", True,
               [r"$\sin\left(-x\right)=-\sin x$ : la fonction sinus est impaire, sa courbe est"
                r" symétrique par rapport à l'origine."], H_N4),
     vrai_faux(r"Pour tout réel $x$, $\cos\left(x+\pi\right)=\cos x$.", False,
               [r"Les points associés à $x$ et $x+\pi$ sont symétriques par rapport à l'origine :"
                r" $\cos\left(x+\pi\right)=-\cos x$. La période de cosinus est $2\pi$, pas $\pi$."], H_N4),
     vrai_faux(r"Pour tracer la courbe de sinus sur $\mathbb{R}$, il suffit de la tracer sur un intervalle"
               r" de longueur $2\pi$, puis de la reproduire par translations.", True,
               [r"La fonction sinus est $2\pi$-périodique : sa courbe est inchangée par la translation de"
                r" vecteur $2\pi\,\vec{\imath}$."], H_N4)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True),
    "Vrai ou faux : cos(−x) = cos x, symétrie de la courbe de sin, cos(x + π) = −cos x, tracé sur une"
    " période puis translation", cours=True, delay=45))

# N5 — méthode, TSPE-598
H_N5 = r"Paire, impaire : on compare $f\left(-x\right)$ à $f(x)$ ; périodique : $f\left(x+T\right)$."
ajouter('N05-methode-parite-periodicite', modele(
    "Méthode : parité ou périodicité, quelle démarche ?", N_PP, 'TSPE-598', 2,
    [choix(r"Pour montrer qu'une fonction $f$ définie sur $\mathbb{R}$ est **paire**, on…",
           r"calcule $f\left(-x\right)$ et on trouve $f(x)$ pour tout réel $x$.",
           [r"calcule $f\left(-x\right)$ et on trouve $-f(x)$ pour tout réel $x$.",
            r"vérifie que $f\left(-1\right)=f(1)$.",
            r"calcule $f\left(x+2\pi\right)$ et on trouve $f(x)$."],
           [r"$f$ est paire quand $f\left(-x\right)=f(x)$ pour **tout** réel $x$ : on calcule"
            r" $f\left(-x\right)$ en général.",
            r"$f\left(-x\right)=-f(x)$ dit que $f$ est impaire ; une seule valeur ne prouve rien ;"
            r" $f\left(x+2\pi\right)$ concerne la période."], H_N5),
     choix(r"Pour montrer qu'une fonction $f$ définie sur $\mathbb{R}$ est **impaire**, on…",
           r"calcule $f\left(-x\right)$ et on trouve $-f(x)$ pour tout réel $x$.",
           [r"calcule $f\left(-x\right)$ et on trouve $f(x)$ pour tout réel $x$.",
            r"vérifie que $f\left(0\right)=0$.",
            r"vérifie que la courbe passe par l'origine."],
           [r"$f$ est impaire quand $f\left(-x\right)=-f(x)$ pour **tout** réel $x$.",
            r"$f\left(0\right)=0$ est une conséquence, pas une preuve : $x\mapsto x^{2}$ vérifie"
            r" $f\left(0\right)=0$ et n'est pas impaire."], H_N5),
     choix(r"Pour montrer qu'une fonction $f$ définie sur $\mathbb{R}$ est **périodique de période $T$**,"
           r" on…",
           r"calcule $f\left(x+T\right)$ et on trouve $f(x)$ pour tout réel $x$.",
           [r"calcule $f\left(-x\right)$ et on trouve $f(x)$ pour tout réel $x$.",
            r"calcule $f\left(T\right)$ et on trouve $f\left(0\right)$.",
            r"calcule $f(x)+T$ et on trouve $f(x)$."],
           [r"$f$ est $T$-périodique quand $f\left(x+T\right)=f(x)$ pour **tout** réel $x$ : on ajoute"
            r" $T$ à la variable, pas à la valeur.",
            r"$f\left(-x\right)$ concerne la parité ; une seule valeur ne suffit pas."], H_N5),
     choix(r"Une fonction $f$ est **paire** et **$2\pi$-périodique**. Pour connaître toute sa courbe, il"
           r" suffit de l'étudier sur…",
           r"$\left[0\,;\,\pi\right]$, puis de compléter par symétrie et par translation.",
           [r"$\left[0\,;\,2\pi\right]$ seulement, sans utiliser la parité.",
            r"$\left[0\,;\,\dfrac{\pi}{2}\right]$.",
            r"$\left[-\pi\,;\,0\right]$, puis de compléter par translation seule."],
           [r"La périodicité ramène à un intervalle de longueur $2\pi$, par exemple"
            r" $\left[-\pi\,;\,\pi\right]$ ; la parité ramène à sa moitié $\left[0\,;\,\pi\right]$.",
            r"$\left[0\,;\,2\pi\right]$ ne profite pas de la parité ; $\left[0\,;\,\dfrac{\pi}{2}\right]$"
            r" est trop court ; sur $\left[-\pi\,;\,0\right]$, la translation seule ne donne pas"
            r" $\left[0\,;\,\pi\right]$."], H_N5)],
    specs_choix(0, 'f(−x) = f(x)', ['−f(x)', 'une valeur', 'période'])
    + specs_choix(1, 'f(−x) = −f(x)', ['f(x)', 'f(0) = 0', 'origine'])
    + specs_choix(2, 'f(x + T) = f(x)', ['parité', 'une valeur', 'T ajouté à la valeur'])
    + specs_choix(3, '[0 ; π]', ['[0 ; 2π]', '[0 ; π/2]', 'translation seule']),
    "Choisir la démarche : paire, impaire, T-périodique, intervalle d'étude d'une fonction paire et"
    " 2π-périodique (pièges : une valeur, f(0) = 0, T ajouté à la valeur)", delay=45))


# =============================================================================================
# Partie 1 — Dérivées et variations
# =============================================================================================

# N6 — carte, TSPE-454
VERSO_N6 = [
    r"Pour tout réel $x$ : $\sin'(x)=\cos x$ et $\cos'(x)=-\sin x$.",
    r"Pour $a$ et $b$ réels : $\left(\cos\left(ax+b\right)\right)'=-a\sin\left(ax+b\right)$ et"
    r" $\left(\sin\left(ax+b\right)\right)'=a\cos\left(ax+b\right)$.",
    r"Sur $\left[-\pi\,;\,\pi\right]$ : $\cos$ est croissante sur $\left[-\pi\,;\,0\right]$, décroissante"
    r" sur $\left[0\,;\,\pi\right]$ (maximum $1$ en $0$).",
    r"$\sin$ est décroissante sur $\left[-\pi\,;\,-\dfrac{\pi}{2}\right]$, croissante sur"
    r" $\left[-\dfrac{\pi}{2}\,;\,\dfrac{\pi}{2}\right]$, décroissante sur $\left[\dfrac{\pi}{2}\,;\,"
    r"\pi\right]$ (minimum $-1$ en $-\dfrac{\pi}{2}$, maximum $1$ en $\dfrac{\pi}{2}$)."]
ajouter('N06-cours-carte-derivees-variations', modele(
    "Carte : dérivées et variations de sinus et cosinus", N_DV, 'TSPE-454', 1,
    [carte_v(r"Quelles sont les dérivées de $\sin$, de $\cos$, de $x\mapsto\cos\left(ax+b\right)$ et de"
             r" $x\mapsto\sin\left(ax+b\right)$ ?", VERSO_N6, r"Attention au signe de la dérivée de"
             r" $\cos$."),
     carte_v(r"Quelles sont les variations de $\cos$ et de $\sin$ sur $\left[-\pi\,;\,\pi\right]$ ?",
             VERSO_N6, 'Lis-les sur les courbes, ou sur le signe des dérivées.')],
    [], "Carte de cours : sin′ = cos, cos′ = −sin, dérivées de cos(ax + b) et sin(ax + b), variations"
    " sur [−π ; π]", cours=True, carte=True))

# N7 — vrai ou faux, TSPE-600
H_N7 = r"$\sin'=\cos$ et $\cos'=-\sin$."
ajouter('N07-cours-vrai-faux-derivees-variations', modele(
    "Cours : vrai ou faux sur les dérivées et variations de sinus et cosinus", N_DV, 'TSPE-600', 1,
    [vrai_faux("La dérivée de la fonction cosinus est la fonction sinus.", False,
               [r"$\cos'(x)=-\sin x$ : attention au signe moins. C'est la dérivée de sinus qui est"
                r" cosinus."], H_N7),
     vrai_faux(r"La fonction sinus est croissante sur $\left[-\dfrac{\pi}{2}\,;\,\dfrac{\pi}{2}\right]$.",
               True, [r"$\sin'(x)=\cos x\geqslant0$ sur $\left[-\dfrac{\pi}{2}\,;\,\dfrac{\pi}{2}\right]$ :"
                      r" sinus y croît de $-1$ à $1$."], H_N7),
     vrai_faux(r"La fonction cosinus est décroissante sur $\left[0\,;\,\pi\right]$.", True,
               [r"$\cos'(x)=-\sin x\leqslant0$ sur $\left[0\,;\,\pi\right]$ : cosinus y décroît de"
                r" $1$ à $-1$."], H_N7),
     vrai_faux(r"La dérivée de $x\mapsto\sin\left(2x\right)$ est $x\mapsto\cos\left(2x\right)$.", False,
               [r"$\left(\sin\left(ax+b\right)\right)'=a\cos\left(ax+b\right)$ : la dérivée est"
                r" $x\mapsto2\cos\left(2x\right)$. Le facteur $2$ vient de la dérivée de $2x$."], H_N7)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    "Vrai ou faux : cos′ = −sin, sin croissante sur [−π/2 ; π/2], cos décroissante sur [0 ; π],"
    " (sin 2x)′ = 2cos 2x", cours=True, delay=45))

# N8 — méthode, TSPE-459
H_N8 = r"Variations : signe de la dérivée ; signe d'une expression en $\cos x$ : le cercle."
ajouter('N08-methode-etudier-fonction-trigonometrique', modele(
    "Méthode : étudier une fonction trigonométrique, quelle démarche ?", N_DV, 'TSPE-459', 2,
    [choix(r"Pour dériver $f(x)=\cos\left(3x+1\right)$, on utilise…",
           r"la formule $\left(\cos\left(ax+b\right)\right)'=-a\sin\left(ax+b\right)$.",
           [r"la formule du produit $\left(uv\right)'=u'v+uv'$.",
            r"$\cos'=\sin$, sans autre facteur.",
            r"la formule du quotient."],
           [r"$f(x)=\cos\left(ax+b\right)$ avec $a=3$ et $b=1$ : $f'(x)=-3\sin\left(3x+1\right)$.",
            r"$\cos\left(3x+1\right)$ n'est pas un produit : $3x+1$ est **à l'intérieur** du cosinus."
            r" Et $\cos'=-\sin$."], H_N8),
     choix(r"Pour dériver $f(x)=x\sin x$, on utilise…",
           r"la formule du produit, avec $u(x)=x$ et $v(x)=\sin x$.",
           [r"la formule de $\sin\left(ax+b\right)$, avec $a=x$.",
            r"le produit des dérivées : $f'(x)=1\times\cos x$.",
            r"la formule du quotient."],
           [r"$f=uv$ avec $u(x)=x$, $v(x)=\sin x$ : $f'(x)=\sin x+x\cos x$.",
            r"La dérivée d'un produit n'est pas le produit des dérivées. Dans $\sin\left(ax+b\right)$,"
            r" $a$ est un nombre, pas $x$."], H_N8),
     choix(r"On a $f'(x)=1-2\cos x$ sur $\left[0\,;\,\pi\right]$. Pour étudier le signe de $f'(x)$, on…",
           r"résout $\cos x<\dfrac{1}{2}$ sur $\left[0\,;\,\pi\right]$ en lisant le cercle trigonométrique.",
           [r"remarque que $\cos x$ est positif, donc $f'(x)$ aussi.",
            r"résout $\cos x>\dfrac{1}{2}$ et on dit que $f'(x)$ y est positive.",
            r"calcule $f'(0)$ et $f'(\pi)$ et on en déduit le signe partout."],
           [r"$1-2\cos x>0\iff\cos x<\dfrac{1}{2}\iff x\in\left]\dfrac{\pi}{3}\,;\,\pi\right]$ sur"
            r" $\left[0\,;\,\pi\right]$ : le cercle donne l'intervalle.",
            r"$\cos x$ change de signe sur $\left[0\,;\,\pi\right]$ ; $\cos x>\dfrac{1}{2}$ donne"
            r" $f'(x)<0$, pas l'inverse ; deux valeurs ne disent rien entre elles."], H_N8),
     choix(r"On connaît le signe de $f'(x)$ sur $\left[0\,;\,\pi\right]$. Pour trouver le maximum de $f$"
           r" sur cet intervalle, on…",
           r"dresse le tableau de variations de $f$ et on compare les valeurs aux extrémums locaux et aux"
           r" bornes.",
           [r"résout $f(x)=0$.",
            r"prend la valeur de $f$ en $\pi$, la borne la plus grande.",
            r"cherche le maximum de $f'$."],
           [r"Le signe de $f'$ donne les variations de $f$ : le maximum est en un point où $f$ passe de"
            r" croissante à décroissante, ou à une borne.",
            r"$f(x)=0$ donne les points où la courbe coupe l'axe ; le maximum n'est pas forcément à la"
            r" borne de droite ; le maximum de $f'$ dit où $f$ croît le plus vite."], H_N8)],
    specs_choix(0, 'formule de cos(ax + b)', ['produit', 'cos′ = sin', 'quotient'])
    + specs_choix(1, 'produit', ['sin(ax + b)', 'produit des dérivées', 'quotient'])
    + specs_choix(2, 'cos x < 1/2 sur le cercle', ['cos positif', 'sens inverse', 'deux valeurs'])
    + specs_choix(3, 'tableau de variations', ['f(x) = 0', 'borne', 'maximum de f′']),
    "Choisir la démarche : dériver cos(3x + 1), dériver x sin x, signe de 1 − 2cos x, maximum par le"
    " tableau de variations (pièges : produit des dérivées, cos′ = sin, sens de l'inégalité)", delay=45))


# =============================================================================================
# Partie 2 — Équations et inéquations
# =============================================================================================

# N9 — carte, TSPE-457
VERSO_N9 = [
    r"$\cos x=a$ : les solutions sont les réels associés aux points du cercle d'**abscisse** $a$ (droite"
    r" verticale). Si $\cos\alpha=a$ : sur $\left]-\pi\,;\,\pi\right]$, $x=\alpha$ ou $x=-\alpha$.",
    r"$\sin x=a$ : points d'**ordonnée** $a$ (droite horizontale). Si $\sin\alpha=a$ : $x=\alpha$ ou"
    r" $x=\pi-\alpha$, à ramener dans l'intervalle demandé.",
    r"Dans $\mathbb{R}$, on ajoute $2k\pi$, $k\in\mathbb{Z}$. Si $a>1$ ou $a<-1$, il n'y a **aucune**"
    r" solution.",
    r"Une inéquation $\cos x\leqslant a$ se lit sur le même cercle : c'est un **arc**, celui des points"
    r" situés à gauche de la droite verticale ; on écrit ses bornes dans le sens direct."]
ajouter('N09-cours-carte-equations-inequations', modele(
    "Carte : équations et inéquations trigonométriques", N_EQ, 'TSPE-457', 1,
    [carte_v(r"Comment résout-on $\cos x=a$ sur $\left]-\pi\,;\,\pi\right]$, et $\sin x=a$ ? Quand n'y"
             r" a-t-il pas de solution ?", VERSO_N9, 'Trace la droite verticale, ou horizontale, sur le'
             ' cercle.'),
     carte_v(r"Comment lit-on sur le cercle les solutions de $\cos x\leqslant a$ sur"
             r" $\left[-\pi\,;\,\pi\right]$ ?", VERSO_N9, 'Ce sont des points du cercle, donc un arc.')],
    [], "Carte de cours : cos x = a (α, −α), sin x = a (α, π − α), 2kπ dans ℝ, aucune solution hors de"
    " [−1 ; 1], inéquation = arc", cours=True, carte=True))

# N10 — vrai ou faux, TSPE-457
H_N10 = r"Trace sur le cercle la droite $x=a$ (pour $\cos$) ou $y=a$ (pour $\sin$)."
ajouter('N10-cours-vrai-faux-equations-trigonometriques', modele(
    "Cours : vrai ou faux sur les équations cos x = a et sin x = a", N_EQ, 'TSPE-457', 1,
    [vrai_faux(r"L'équation $\cos x=2$ n'a pas de solution.", True,
               [r"Pour tout réel $x$, $\cos x\leqslant1$ : la droite verticale d'abscisse $2$ ne coupe"
                r" pas le cercle."], H_N10),
     vrai_faux(r"Sur $\left]-\pi\,;\,\pi\right]$, l'équation $\cos x=\dfrac{1}{2}$ a une seule solution.",
               False, [r"La droite d'abscisse $\dfrac{1}{2}$ coupe le cercle en **deux** points :"
                       r" $x=\dfrac{\pi}{3}$ et $x=-\dfrac{\pi}{3}$."], H_N10),
     vrai_faux(r"Si $\alpha$ est une solution de $\cos x=a$, alors $-\alpha$ en est une aussi.", True,
               [r"$\cos\left(-\alpha\right)=\cos\alpha=a$ : la fonction cosinus est paire."], H_N10),
     vrai_faux(r"Dans $\mathbb{R}$, l'équation $\sin x=0$ a exactement deux solutions.", False,
               [r"$\sin x=0$ pour $x=k\pi$, $k\in\mathbb{Z}$ : une **infinité** de solutions. Il n'y en a"
                r" deux que sur un intervalle de longueur $2\pi$ comme $\left[0\,;\,2\pi\right[$."],
               H_N10)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    "Vrai ou faux : cos x = 2 sans solution, cos x = 1/2 a deux solutions sur ]−π ; π], parité,"
    " sin x = 0 a une infinité de solutions dans ℝ", cours=True, delay=45))

# N11, N12 — ranger les étapes (ordres affichés relevés par ranger-attendus.ts)
ORDRES = {'N11-0': ['3', '0', '1', '2'], 'N11-1': ['3', '0', '1', '2'],
          'N12-0': ['3', '0', '1', '2'], 'N12-1': ['3', '0', '1', '2']}
ajouter('N11-methode-etapes-equation-trigonometrique', modele(
    "Méthode : résoudre cos x = a ou sin x = a sur le cercle", N_EQ, 'TSPE-457', 2,
    [ranger(r"On veut résoudre $\cos x=-\dfrac{1}{2}$ sur $\left]-\pi\,;\,\pi\right]$. Remets les étapes"
            r" dans l'ordre.",
            [r"Placer $-\dfrac{1}{2}$ sur l'axe des abscisses et tracer la droite verticale passant par"
             r" ce point.",
             r"Repérer les deux points où cette droite coupe le cercle.",
             r"Reconnaître une valeur remarquable : $\cos\dfrac{\pi}{3}=\dfrac{1}{2}$, donc le point du"
             r" haut est associé à $\pi-\dfrac{\pi}{3}=\dfrac{2\pi}{3}$.",
             r"Par symétrie, l'autre point est associé à $-\dfrac{2\pi}{3}$ : $S=\left\{-\dfrac{2\pi}{3}"
             r"\,;\,\dfrac{2\pi}{3}\right\}$."],
            [r"Les solutions sont les réels de $\left]-\pi\,;\,\pi\right]$ associés aux points du cercle"
             r" d'abscisse $-\dfrac{1}{2}$.",
             "```trig\npreset: custom\nangles: -2*pi/3, 2*pi/3\nequation: cos(x) = -1/2\nmode: points\n"
             "mesures: principales\n```",
             r"$S=" + PRIM + r"{\left\{-\dfrac{2\pi}{3}\,;\,\dfrac{2\pi}{3}\right\}}$."],
            "Commence par la droite verticale."),
     ranger(r"On veut résoudre $\sin x=\dfrac{\sqrt{2}}{2}$ sur $\left[0\,;\,2\pi\right[$. Remets les"
            r" étapes dans l'ordre.",
            [r"Placer $\dfrac{\sqrt{2}}{2}$ sur l'axe des ordonnées et tracer la droite horizontale"
             r" passant par ce point.",
             r"Repérer les deux points où cette droite coupe le cercle.",
             r"Reconnaître une valeur remarquable : $\sin\dfrac{\pi}{4}=\dfrac{\sqrt{2}}{2}$.",
             r"L'autre point est associé à $\pi-\dfrac{\pi}{4}=\dfrac{3\pi}{4}$ :"
             r" $S=\left\{\dfrac{\pi}{4}\,;\,\dfrac{3\pi}{4}\right\}$."],
            [r"Les solutions sont les réels de $\left[0\,;\,2\pi\right[$ associés aux points du cercle"
             r" d'ordonnée $\dfrac{\sqrt{2}}{2}$.",
             "```trig\npreset: custom\nangles: pi/4, 3*pi/4\nequation: sin(x) = sqrt(2)/2\nmode: points\n```",
             r"$S=" + PRIM + r"{\left\{\dfrac{\pi}{4}\,;\,\dfrac{3\pi}{4}\right\}}$."],
            "Commence par la droite horizontale.")],
    specs_ranger(0, ORDRES['N11-0']) + specs_ranger(1, ORDRES['N11-1']),
    "Étapes à ranger : cos x = −1/2 sur ]−π ; π], sin x = √2/2 sur [0 ; 2π[ (droite, points du cercle,"
    " valeur remarquable, symétrie)", delay=60))

ajouter('N12-methode-etapes-inequation-trigonometrique', modele(
    "Méthode : résoudre une inéquation trigonométrique sur le cercle", N_INEQ, 'TSPE-458', 2,
    [ranger(r"On veut résoudre $\cos x\leqslant\dfrac{1}{2}$ sur $\left[-\pi\,;\,\pi\right]$. Remets les"
            r" étapes dans l'ordre.",
            [r"Résoudre d'abord l'équation $\cos x=\dfrac{1}{2}$ : $x=-\dfrac{\pi}{3}$ ou"
             r" $x=\dfrac{\pi}{3}$.",
             r"Placer ces deux points sur le cercle et tracer la droite verticale d'abscisse"
             r" $\dfrac{1}{2}$.",
             r"Colorier l'arc des points dont l'abscisse est inférieure ou égale à $\dfrac{1}{2}$ : à"
             r" gauche de la droite.",
             r"Lire les réels de cet arc dans $\left[-\pi\,;\,\pi\right]$ : $S=\left[-\pi\,;\,"
             r"-\dfrac{\pi}{3}\right]\cup\left[\dfrac{\pi}{3}\,;\,\pi\right]$."],
            ["```trig\npreset: custom\nangles: -pi/3, pi/3, pi\nequation: cos(x) <= 1/2\nmode: arc\n"
             "mesures: principales\n```",
             r"L'arc passe par $\pi$ : sur $\left[-\pi\,;\,\pi\right]$ il se coupe en deux intervalles,"
             r" $S=" + PRIM + r"{\left[-\pi\,;\,-\dfrac{\pi}{3}\right]\cup\left[\dfrac{\pi}{3}\,;\,\pi"
             r"\right]}$."],
            "Commence par l'équation."),
     ranger(r"On veut résoudre $\sin x>-\dfrac{\sqrt{3}}{2}$ sur $\left[-\pi\,;\,\pi\right]$. Remets les"
            r" étapes dans l'ordre.",
            [r"Résoudre d'abord l'équation $\sin x=-\dfrac{\sqrt{3}}{2}$ : $x=-\dfrac{\pi}{3}$ ou"
             r" $x=-\dfrac{2\pi}{3}$.",
             r"Placer ces deux points sur le cercle et tracer la droite horizontale d'ordonnée"
             r" $-\dfrac{\sqrt{3}}{2}$.",
             r"Colorier l'arc des points dont l'ordonnée est strictement supérieure à"
             r" $-\dfrac{\sqrt{3}}{2}$ : au-dessus de la droite.",
             r"Lire les réels de cet arc dans $\left[-\pi\,;\,\pi\right]$ : $S=\left[-\pi\,;\,"
             r"-\dfrac{2\pi}{3}\right[\cup\left]-\dfrac{\pi}{3}\,;\,\pi\right]$."],
            ["```trig\npreset: custom\nangles: -2*pi/3, -pi/3, pi\nequation: sin(x) > -sqrt(3)/2\n"
             "mode: arc\nmesures: principales\n```",
             r"Les bornes $-\dfrac{2\pi}{3}$ et $-\dfrac{\pi}{3}$ sont exclues (inégalité stricte) ;"
             r" $S=" + PRIM + r"{\left[-\pi\,;\,-\dfrac{2\pi}{3}\right[\cup\left]-\dfrac{\pi}{3}\,;\,\pi"
             r"\right]}$."],
            "Commence par l'équation.")],
    specs_ranger(0, ORDRES['N12-0']) + specs_ranger(1, ORDRES['N12-1']),
    "Étapes à ranger : cos x ⩽ 1/2 et sin x > −√3/2 sur [−π ; π] (équation, points, arc, lecture des"
    " bornes)", delay=60))


# =============================================================================================
# Partie 2 — Étudier une fonction trigonométrique (problèmes, nœud « dérivées et variations »)
# =============================================================================================

def dec(q):
    """Rationnel écrit en décimal français s'il est décimal, sinon en fraction."""
    q = Fr(q)
    if q.denominator == 1:
        return str(q.numerator)
    if 10 ** 6 % q.denominator == 0:
        s = ('%.6f' % float(q)).rstrip('0')
        return s.replace('.', '{,}')
    return frac(q)


# N13 — trapèze inscrit dans un demi-cercle, TSPE-459
# A(−1;0), B(1;0), C(cos θ ; sin θ), D(−cos θ ; sin θ) : A(θ) = (2 + 2cos θ)/2 × sin θ = (1 + cos θ) sin θ.
# A′(θ) = −sin²θ + (1 + cos θ)cos θ = 2cos²θ + cos θ − 1 = (2cos θ − 1)(cos θ + 1) ; maximum en π/3 : 3√3/4.
FACT = r"\left(2\cos\theta-1\right)\left(\cos\theta+1\right)"
ERR_N13 = {
    0: [(r"\left(2\cos\theta+1\right)\left(\cos\theta-1\right)",
         r"Développe ta réponse pour vérifier : les signes des deux facteurs sont échangés.", 'Signes échangés'),
        (r"\left(2\cos\theta-1\right)\left(\cos\theta-1\right)",
         r"Développe ta réponse pour vérifier : le terme en $\cos\theta$ doit valoir $+\cos\theta$.",
         'Mauvais signe'),
        (r"\left(\cos\theta-\frac{1}{2}\right)\left(\cos\theta+1\right)",
         r"Il manque le coefficient $2$ : $2X^{2}+X-1=2\left(X-\dfrac{1}{2}\right)\left(X+1\right)$.",
         'Coefficient 2 oublié')],
    1: [(r"\frac{\pi}{6}", r"$\cos\theta=\dfrac{1}{2}$ donne $\theta=\dfrac{\pi}{3}$ : $\dfrac{\pi}{6}$ est"
         r" le réel dont le sinus vaut $\dfrac{1}{2}$.", 'Sinus et cosinus confondus'),
        (r"\frac{\pi}{4}", r"Le maximum est là où $A'$ s'annule en changeant de signe : $\cos\theta="
         r"\dfrac{1}{2}$.", 'π/4'),
        (r"\frac{\pi}{2}", r"En $\dfrac{\pi}{2}$, $\sin\theta$ est maximal, mais pas l'aire : regarde le"
         r" signe de $A'$.", 'Maximum de sin')],
    2: [(r"\frac{3\sqrt{3}}{2}", r"$A\left(\dfrac{\pi}{3}\right)=\left(1+\dfrac{1}{2}\right)\times"
         r"\dfrac{\sqrt{3}}{2}$ : vérifie le produit.", 'Produit mal calculé'),
        (r"\frac{\sqrt{3}}{2}", r"N'oublie pas le facteur $1+\cos\theta$ : $A\left(\theta\right)=\left(1+"
         r"\cos\theta\right)\sin\theta$.", 'Facteur oublié'),
        (r"\frac{2+\sqrt{3}}{4}", r"C'est $A\left(\dfrac{\pi}{6}\right)$ : le maximum est en"
         r" $\dfrac{\pi}{3}$.", 'Valeur en π/6')]}
ATT_N13 = [FACT, r"\frac{\pi}{3}", r"\frac{3\sqrt{3}}{4}"]
ENONCE_N13 = (
    r"Dans un repère orthonormé, on considère le demi-cercle de centre $O$, de rayon $1$, de diamètre"
    r" $\left[AB\right]$ avec $A\left(-1\,;\,0\right)$ et $B\left(1\,;\,0\right)$, situé au-dessus de l'axe"
    r" des abscisses.\n\nPour $\theta\in\left[0\,;\,\dfrac{\pi}{2}\right]$, on place sur ce demi-cercle les"
    r" points $C\left(\cos\theta\,;\,\sin\theta\right)$ et $D\left(-\cos\theta\,;\,\sin\theta\right)$."
    r" Le quadrilatère $ABCD$ est un trapèze de bases $\left[AB\right]$ et $\left[DC\right]$, et de"
    r" hauteur $\sin\theta$.\n\nSon aire est $\mathcal{A}\left(\theta\right)=\left(1+\cos\theta\right)"
    r"\sin\theta$. On cherche l'angle $\theta$ qui la rend maximale.\n\n"
    r"On admet que $\mathcal{A}'\left(\theta\right)=2\cos^{2}\theta+\cos\theta-1$. Factorise-la (pose"
    r" $X=\cos\theta$) : $\mathcal{A}'\left(\theta\right)=?$\n\n"
    r"Sur $\left[0\,;\,\dfrac{\pi}{2}\right]$, l'aire est maximale pour $\theta=?$\n\n"
    r"L'aire maximale vaut $?$")
STEPS_N13 = [
    r"Avec $X=\cos\theta$ : $2X^{2}+X-1$ a pour racines $-1$ et $\dfrac{1}{2}$, donc $\mathcal{A}'\left("
    r"\theta\right)=" + PRIM + r"{\left(2\cos\theta-1\right)\left(\cos\theta+1\right)}$.",
    r"Sur $\left[0\,;\,\dfrac{\pi}{2}\right]$, $\cos\theta+1>0$ : $\mathcal{A}'\left(\theta\right)$ a le"
    r" signe de $2\cos\theta-1$, positif tant que $\cos\theta>\dfrac{1}{2}$, c'est-à-dire pour"
    r" $\theta<\dfrac{\pi}{3}$.",
    r"$\mathcal{A}$ croît sur $\left[0\,;\,\dfrac{\pi}{3}\right]$ puis décroît : maximum en $\theta=" + PRIM
    + r"{\dfrac{\pi}{3}}$.",
    r"$\mathcal{A}\left(\dfrac{\pi}{3}\right)=\left(1+\dfrac{1}{2}\right)\times\dfrac{\sqrt{3}}{2}=" + PRIM
    + r"{\dfrac{3\sqrt{3}}{4}}$ (environ $1{,}30$)."]
ajouter('N13-probleme-trapeze-aire-maximale', modele(
    "Problème : trapèze d'aire maximale dans un demi-cercle", N_DV, 'TSPE-459', 3,
    [{'statement': ENONCE_N13, 'variables': [], 'conditions': [],
      'blanks': [blank_fixe(ATT_N13[0], ERR_N13[0], {'requiredForm': 'product'}),
                 blank_fixe(ATT_N13[1], ERR_N13[1]), blank_fixe(ATT_N13[2], ERR_N13[2])],
      'correction': {'steps': STEPS_N13},
      'hint': r"Le signe de $\mathcal{A}'$ est celui de $2\cos\theta-1$ : lis-le sur le cercle."}],
    specs_cases(0, ATT_N13, ERR_N13)
    + [dict(spec('Forme développée refusée', 0, [r"2\cos^{2}\theta+\cos\theta-1", ATT_N13[1], ATT_N13[2]],
                 'bad_form'), expected={'status': 'bad_form', 'constraintViolations': ['form']})],
    "Trapèze ABCD inscrit dans un demi-cercle de rayon 1 : factoriser A′(θ), angle et aire maximale"
    " (pièges : signes des facteurs, π/6 et π/3 confondus, facteur oublié)", delay=240))


# N14 — phénomène périodique, TSPE-459 : g(t) = a − b cos(ωt), ω = 2π/T, t ∈ [0 ; T].
# Maximum a + b en T/2 ; g(t) = a + b/2 ⇔ cos(ωt) = −1/2 ⇔ t = T/3 ou 2T/3.
SITUATIONS = [
    dict(nom='marée', a=5, b=2, T=12, f='h', unite_t='h', unite=r'\unit{m}',
         intro=r"Dans un port, la hauteur d'eau, en mètres, $t$ heures après une marée basse, est modélisée"
               r" par $h(t)=5-2\cos\left(\dfrac{\pi}{6}t\right)$ pour $t\in\left[0\,;\,12\right]$.",
         quoi="la hauteur d'eau"),
    dict(nom='grande roue', a=30, b=28, T=30, f='h', unite_t='min', unite=r'\unit{m}',
         intro=r"La hauteur, en mètres, d'une nacelle de grande roue $t$ minutes après son passage au point"
               r" le plus bas est $h(t)=30-28\cos\left(\dfrac{\pi}{15}t\right)$ pour $t\in\left[0\,;\,30"
               r"\right]$.", quoi='la hauteur de la nacelle'),
    dict(nom='température', a=12, b=6, T=24, f=r'\theta', unite_t='h', unite=r'\unit{\degree C}',
         intro=r"Un jour de printemps, la température, en degrés Celsius, $t$ heures après 4 h du matin, est"
               r" modélisée par $\theta(t)=12-6\cos\left(\dfrac{\pi}{12}t\right)$ pour"
               r" $t\in\left[0\,;\,24\right]$.", quoi='la température')]


def n14(s):
    a, b, T = s['a'], s['b'], Fr(s['T'])
    w_den = s['T'] // 2  # ω = π / (T/2)
    v = a + Fr(b, 2)
    M_T = r"La période de $t\mapsto\cos\left(\omega t\right)$ est $\dfrac{2\pi}{\omega}$."
    err = {
        0: cases_distinctes(T, [(T / 2, dec(T / 2), M_T + ' Il manque le facteur $2$.', 'Facteur 2'),
                                (Fr(-1), r'\frac{\pi}{' + str(w_den) + '}',
                                 r"C'est le coefficient $\omega$ de $t$ ; la période est $\dfrac{2\pi}"
                                 r"{\omega}$.", 'Coefficient ω'),
                                (Fr(-2), r'2\pi', M_T + r" Ce n'est $2 \pi$ que si $\omega = 1$.", '2π')]),
        1: cases_distinctes(Fr(a + b), [(Fr(a - b), str(a - b), r"C'est le minimum : $-" + str(b)
                                         + r"\cos\left(\omega t\right)$ est maximal quand le cosinus vaut"
                                         r" $-1$.", 'Minimum'),
                                        (Fr(b), str(b), r"N'oublie pas la valeur moyenne $" + str(a)
                                         + r"$.", 'Moyenne oubliée'),
                                        (Fr(a), str(a), r"C'est la valeur moyenne, atteinte quand le cosinus"
                                         r" s'annule.", 'Valeur moyenne')]),
        2: cases_distinctes(T / 2, [(Fr(0), '0', r"En $t = 0$, le cosinus vaut $1$ : c'est le minimum.",
                                     'Minimum'),
                                    (T / 4, dec(T / 4), r"À cet instant, le cosinus s'annule : c'est la"
                                     r" valeur moyenne.", 'Quart de période'),
                                    (T, dec(T), r"Au bout d'une période, on revient au minimum de départ.",
                                     'Période')]),
        3: cases_distinctes(T / 3, [(T / 6, dec(T / 6), r"Ce sont les instants où le cosinus vaut"
                                     r" $\dfrac{1}{2}$ ; ici il doit valoir $-\dfrac{1}{2}$.", 'Signe'),
                                    (T / 4, dec(T / 4), r"À cet instant, le cosinus s'annule : c'est la"
                                     r" valeur moyenne.", 'Quart de période')]),
        4: cases_distinctes(2 * T / 3, [(5 * T / 6, dec(5 * T / 6), r"Ce sont les instants où le cosinus"
                                         r" vaut $\dfrac{1}{2}$ ; ici il doit valoir $-\dfrac{1}{2}$.",
                                         'Signe'),
                                        (T / 2, dec(T / 2), r"C'est l'instant du maximum.", 'Maximum')])}
    att = [dec(T), str(a + b), dec(T / 2), dec(T / 3), dec(2 * T / 3)]
    f, ut = s['f'], r'~\unit{' + s['unite_t'] + '}'
    enonce = (s['intro'] + '\n\n'
              + r"Période du phénomène : $?" + ut + r"$" + '\n\n'
              + "Valeur maximale de " + s['quoi'] + r" : $?~" + s['unite'] + r"$" + '\n\n'
              + r"Elle est atteinte pour $t=?" + ut + r"$" + '\n\n'
              + s['quoi'][0].upper() + s['quoi'][1:] + r" vaut $" + dec(v) + '~' + s['unite']
              + r"$ à deux instants $t_1<t_2$ de $\left[0\,;\," + str(s['T']) + r"\right]$ : $t_1=?"
              + ut + r"$ et $t_2=?" + ut + r"$")
    steps = [
        r"$\omega=\dfrac{\pi}{" + str(w_den) + r"}$ : la période est $\dfrac{2\pi}{\omega}=" + PRIM + '{'
        + dec(T) + r"}$.",
        r"$-1\leqslant\cos\left(\omega t\right)\leqslant1$ : $" + f + r"(t)$ est maximal quand le cosinus"
        r" vaut $-1$, et vaut alors $" + str(a) + '+' + str(b) + '=' + PRIM + '{' + str(a + b) + r"}$.",
        r"$\cos\left(\omega t\right)=-1$ pour $\omega t=\pi$, soit $t=" + PRIM + '{' + dec(T / 2) + r"}$.",
        r"$" + f + r"(t)=" + dec(v) + r"\iff-" + str(b) + r"\cos\left(\omega t\right)=" + dec(Fr(b, 2))
        + r"\iff\cos\left(\omega t\right)=-\dfrac{1}{2}$, et $\omega t\in\left[0\,;\,2\pi\right]$ : $\omega t="
        r"\dfrac{2\pi}{3}$ ou $\dfrac{4\pi}{3}$.",
        r"$t_1=" + PRIM + '{' + dec(T / 3) + r"}$ et $t_2=" + PRIM + '{' + dec(2 * T / 3) + r"}$."]
    var = {'statement': enonce, 'variables': [], 'conditions': [],
           'blanks': [blank_fixe(att[i], err[i]) for i in range(5)], 'correction': {'steps': steps},
           'hint': r"Le maximum est atteint quand $\cos\left(\omega t\right)=-1$."}
    return var, att, err


V14 = [n14(s) for s in SITUATIONS]
ajouter('N14-probleme-phenomene-periodique', modele(
    "Problème : modéliser un phénomène périodique", N_DV, 'TSPE-459', 3,
    [v[0] for v in V14],
    [sp for i, v in enumerate(V14) for sp in specs_cases(i, v[1], v[2])],
    "Marée, grande roue, température g(t) = a − b cos(ωt) : période, maximum, instant du maximum,"
    " instants où g vaut a + b/2 (pièges : 2π/ω, minimum, cos = 1/2 au lieu de −1/2)", delay=240))


# ---------------------------------------------------------------------------------------------
# Écriture
# ---------------------------------------------------------------------------------------------
def sauts(x):
    """« \\n\\n » littéral d'une chaîne brute → saut de ligne (jamais un « \\n » seul : \\neq)."""
    if isinstance(x, str):
        return x.replace('\\n\\n', '\n\n')
    if isinstance(x, list):
        return [sauts(y) for y in x]
    if isinstance(x, dict):
        return {k: sauts(v) for k, v in x.items()}
    return x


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


for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
