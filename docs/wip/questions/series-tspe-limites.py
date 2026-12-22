"""Écrit les 16 modèles neufs du chantier series-tspe-limites (Terminale spécialité,
« Limites de fonctions ») dans scripts/questions/tspe-series-limites/.

Phase 0 validée par David le 2026-12-13 : docs/wip/series-tspe-limites-progress.md, section
« Lot des modèles : phase 0 », groupes A à I.

Formes (comme le lot series-tspe-denombrement) :
- Cours (A à E, G, H) : marqueur « question de cours » (`options.courseQuestion`) ; case choix
  mélangée, la bonne proposition écrite en premier (index 0) ; vrai/faux en `melanger: non`
  (Vrai = 0, Faux = 1). Les cartes à retourner sont des modèles à part (`courseCard`).
- Méthodes (F) : choix simple de la démarche, jamais de calcul ; étapes à ranger (```ranger,
  `signe: aucun`, ordre affiché relevé par scripts/questions/ranger-attendus.ts).
- Problèmes (I) : une case (la limite, erreurs prévues) puis un choix (ce qu'elle signifie).
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement : chaque modèle sous le nœud de sa série ; son point est sur ce nœud ou sur sa notion
« Limites de fonctions » (relevé en prod le 2026-12-13). D1 porte TSPE-403 : TSPE-399 est sur le
nœud « opérations ».

Pièges : pas de variable `e` (Euler) ; messages d'erreurs prévues recopiés sous la forme que donne
`question:specs`.

Usage : python3 docs/wip/questions/series-tspe-limites.py scripts/questions/tspe-series-limites
"""
import json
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
         'description': description, 'grades': ['T_SPE'], 'level': level, 'delay': delay,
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


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


ORDRES = {}

N_LIM = 'Fonctions > Limites de fonctions'
N_PT = N_LIM + ' > limite en un point'
N_ASY = N_LIM + ' > asymptotes'
N_USU = N_LIM + ' > limites usuelles'
N_OPE = N_LIM + ' > opérations'
N_FI = N_LIM + ' > formes indéterminées'
N_CMP = N_LIM + ' > comparaison et encadrement'
N_CC = N_LIM + ' > croissances comparées'

PRIM = r'\textcolor{{{color:primary.0}}}'
LIM_P = r'\displaystyle\lim_{x\to+\infty}'
LIM_M = r'\displaystyle\lim_{x\to-\infty}'


# =============================================================================================
# A. Limite en l'infini · Cours
# =============================================================================================

# A1 — carte, TSPE-397
VERSO_A1 = [
    r'**Limite finie** : $' + LIM_P + r'f(x)=\ell$ signifie que $f(x)$ est aussi proche de $\ell$'
    r' qu\'on veut dès que $x$ est assez grand : tout intervalle ouvert contenant $\ell$ contient'
    r' toutes les valeurs $f(x)$ pour $x$ assez grand.',
    r'**Limite infinie** : $' + LIM_P + r'f(x)=+\infty$ signifie que $f(x)$ est aussi grand qu\'on'
    r' veut dès que $x$ est assez grand : tout intervalle $\left]A\,;+\infty\right[$ contient'
    r' toutes les valeurs $f(x)$ pour $x$ assez grand. De même pour $-\infty$, et en $-\infty$.',
    r'Si $' + LIM_P + r'f(x)=\ell$ (ou en $-\infty$), la droite d\'équation $y=\ell$ est'
    r' **asymptote horizontale** à la courbe de $f$.']
ajouter('A1-cours-carte-limite-en-l-infini', modele(
    'Cours : limite d\'une fonction en plus ou moins l\'infini', N_LIM, 'TSPE-397', 1,
    [carte_v('Que signifie $' + LIM_P + r'f(x)=\ell$ ? et $' + LIM_P + r'f(x)=+\infty$ ?',
             VERSO_A1, 'Que fait $f(x)$ quand $x$ devient très grand ?'),
     carte_v('Une fonction $f$ a une limite finie $\\ell$ en $+\\infty$. Que peut-on dire de sa'
             ' courbe ?', VERSO_A1, 'Pense à une droite dont la courbe se rapproche.')],
    [], 'Carte de cours : limite finie ou infinie en plus ou moins l\'infini, asymptote horizontale',
    cours=True, carte=True))

# A2 — vrai ou faux, TSPE-572
H_A2 = 'Cherche un exemple parmi les fonctions que tu connais : carré, inverse, racine, cosinus…'
ajouter('A2-cours-vrai-faux-limite-en-l-infini', modele(
    'Cours : vrai ou faux sur la limite d\'une fonction à l\'infini', N_LIM, 'TSPE-572', 1,
    [vrai_faux('Une fonction croissante sur $\\mathbb{R}$ a forcément pour limite $+\\infty$ en'
               ' $+\\infty$.', False,
               [r'La fonction $x\mapsto -\mathrm{e}^{-x}$ est croissante sur $\mathbb{R}$, et'
                r' sa limite en $+\infty$ est $0$.',
                r'Une fonction croissante peut se rapprocher d\'une valeur sans jamais la dépasser.'],
               H_A2),
     vrai_faux('Une fonction peut n\'avoir aucune limite en $+\\infty$.', True,
               [r'La fonction cosinus oscille entre $-1$ et $1$ sans se rapprocher d\'aucune'
                r' valeur : elle n\'a pas de limite en $+\infty$.'], H_A2),
     vrai_faux('La courbe d\'une fonction peut couper son asymptote horizontale.', True,
               [r'La fonction $x\mapsto\dfrac{\sin x}{x}$ tend vers $0$ en $+\infty$ : la'
                r' droite $y=0$ est asymptote, et la courbe la coupe en chaque multiple de $\pi$.',
                r'Une asymptote dit seulement que la courbe s\'en rapproche quand $x$ devient très'
                r' grand.'], H_A2)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True),
    'Vrai ou faux : fonction croissante et limite, fonction sans limite, courbe qui coupe son'
    ' asymptote', cours=True, delay=45))


# =============================================================================================
# B. Limite en un point · Cours
# =============================================================================================

# B1 — carte, TSPE-573
VERSO_B1 = [
    r'$\displaystyle\lim_{x\to a}f(x)=+\infty$ signifie que $f(x)$ est aussi grand qu\'on veut dès'
    r' que $x$ est assez proche de $a$. De même pour $-\infty$, ou pour une limite finie $\ell$.',
    r'**À droite** : $x\to a$ avec $x>a$ ; **à gauche** : $x\to a$ avec $x<a$. On écrit aussi'
    r' $\displaystyle\lim_{\substack{x\to a\\x>a}}f(x)$.',
    r'Si la limite de $f$ en $a$ (à droite ou à gauche) est $+\infty$ ou $-\infty$, la droite'
    r' d\'équation $x=a$ est **asymptote verticale** à la courbe de $f$.']
ajouter('B1-cours-carte-limite-en-un-point', modele(
    'Cours : limite d\'une fonction en un point, à gauche et à droite', N_PT, 'TSPE-573', 1,
    [carte_v(r'Que signifie $\displaystyle\lim_{\substack{x\to a\\x>a}}f(x)=+\infty$ ?',
             VERSO_B1, 'Lis « $x$ tend vers $a$ avec $x>a$ » : de quel côté de $a$ est $x$ ?'),
     carte_v('La limite de $f$ en $a$ est infinie. Que peut-on dire de sa courbe ?', VERSO_B1,
             'Pense à une droite verticale.')],
    [], 'Carte de cours : limite en un point, à gauche et à droite, asymptote verticale',
    cours=True, carte=True))

# B2 — vrai ou faux, TSPE-573
H_B2 = 'Pense à la fonction inverse $x\\mapsto\\dfrac{1}{x}$ près de $0$.'
ajouter('B2-cours-vrai-faux-limite-en-un-point', modele(
    'Cours : vrai ou faux sur la limite en un point', N_PT, 'TSPE-573', 1,
    [vrai_faux(r'« $x\to 2$ avec $x>2$ » se lit « $x$ tend vers $2$ par la droite ».', True,
               [r'Les nombres $x>2$ sont à droite de $2$ sur la droite des réels :'
                r' $2{,}1$ ; $2{,}01$ ; $2{,}001$…'], H_B2),
     vrai_faux(r'Si $f$ a pour limite $+\infty$ à droite en $a$ et $-\infty$ à gauche en $a$,'
               r' alors $f$ a une limite en $a$.', False,
               [r'Les deux limites sont différentes : $f$ n\'a pas de limite en $a$. On donne'
                r' alors la limite à gauche et la limite à droite.'], H_B2),
     vrai_faux(r'La fonction inverse $x\mapsto\dfrac{1}{x}$ a une limite en $0$.', False,
               [r'À droite, $\dfrac{1}{x}$ tend vers $+\infty$ ; à gauche, vers $-\infty$.',
                r'Les deux limites sont différentes : il n\'y a pas de limite en $0$, mais une'
                r' asymptote verticale $x=0$.'], H_B2)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False),
    'Vrai ou faux : limite à droite, limites à gauche et à droite différentes, fonction inverse en 0',
    cours=True, delay=45))


# =============================================================================================
# C. Asymptotes · Cours
# =============================================================================================

# C1 — carte, TSPE-398
VERSO_C1 = [
    r'Si $' + LIM_P + r'f(x)=b$ ou $' + LIM_M + r'f(x)=b$, la droite d\'équation $y=b$ est'
    r' **asymptote horizontale** à la courbe de $f$.',
    r'Si la limite de $f$ en $a$ (à gauche ou à droite) est $+\infty$ ou $-\infty$, la droite'
    r' d\'équation $x=a$ est **asymptote verticale** à la courbe de $f$.',
    r'Une limite **finie** en l\'infini donne une asymptote horizontale ; une limite **infinie** en'
    r' un point donne une asymptote verticale.']
ajouter('C1-cours-carte-asymptotes', modele(
    'Cours : asymptotes parallèles aux axes', N_ASY, 'TSPE-398', 1,
    [carte_v('Quelle limite donne une asymptote horizontale ? une asymptote verticale ?',
             VERSO_C1, 'Une asymptote horizontale a une équation $y=\\ldots$, une verticale'
             ' $x=\\ldots$.'),
     carte_v('Quelle est l\'équation d\'une asymptote horizontale ? d\'une asymptote verticale ?',
             VERSO_C1, 'Horizontale : $y$ fixé ; verticale : $x$ fixé.')],
    [], 'Carte de cours : asymptote horizontale (limite finie en l\'infini), asymptote verticale'
    ' (limite infinie en un point)', cours=True, carte=True))

# C2 — quelle asymptote ?, TSPE-398
H_C2 = 'La limite est-elle prise en un point ou en l\'infini ? Est-elle finie ou infinie ?'
ajouter('C2-cours-quelle-asymptote', modele(
    'Cours : quelle asymptote donne cette limite', N_ASY, 'TSPE-398', 1,
    [choix(r'On sait que $\displaystyle\lim_{\substack{x\to{{a}}\\x>{{a}}}}f(x)=+\infty$. Que peut-on'
           r' dire de la courbe de $f$ ?',
           r'La droite d\'équation $x={{a}}$ est asymptote verticale.',
           [r'La droite d\'équation $y={{a}}$ est asymptote horizontale.',
            r'La droite d\'équation $y=x$ est asymptote.',
            r'La courbe n\'a pas d\'asymptote : la limite est infinie.'],
           [r'La limite est infinie quand $x$ tend vers le **nombre** ${{a}}$.',
            r'La droite d\'équation $' + PRIM + r'{x={{a}}}$ est asymptote verticale à la courbe.'],
           H_C2, [var('a', '-5..5')], ['a!=0']),
     choix(r'On sait que $\displaystyle\lim_{x\to {{s}}\infty}f(x)={{b}}$. Que peut-on dire de'
           r' la courbe de $f$ ?',
           r'La droite d\'équation $y={{b}}$ est asymptote horizontale.',
           [r'La droite d\'équation $x={{b}}$ est asymptote verticale.',
            r'La courbe n\'a pas d\'asymptote : la limite est finie.',
            r'La droite d\'équation $y={{b}}x$ est asymptote.'],
           [r'La limite est **finie**, égale à ${{b}}$, quand $x$ tend vers l\'infini.',
            r'La droite d\'équation $' + PRIM + r'{y={{b}}}$ est asymptote horizontale à la courbe.'],
           H_C2, [var('s', '+|-'), var('b', '-5..5')], ['b!=0'])],
    specs_choix(0, 'x = a verticale', ['y = a', 'y = x', 'pas d\'asymptote'], {'a': 3})
    + specs_choix(1, 'y = b horizontale', ['x = b', 'pas d\'asymptote', 'y = bx'],
                  {'s': '+', 'b': 2}),
    'Une limite infinie en un point donne une asymptote verticale, une limite finie en l\'infini'
    ' une asymptote horizontale', cours=True, delay=45))


# =============================================================================================
# D. Limites des fonctions de référence · Cours
# =============================================================================================

# D1 — carte, TSPE-403
VERSO_D1 = [
    r'Pour $n\geqslant1$ entier : $' + LIM_P + r'x^n=+\infty$ ; $' + LIM_M + r'x^n=+\infty$ si $n$'
    r' est pair, $-\infty$ si $n$ est impair.',
    r'$\displaystyle\lim_{x\to\pm\infty}\dfrac{1}{x^n}=0$ ;'
    r' $\displaystyle\lim_{\substack{x\to0\\x>0}}\dfrac{1}{x^n}=+\infty$ ; à gauche de $0$ :'
    r' $+\infty$ si $n$ est pair, $-\infty$ si $n$ est impair.',
    r'$' + LIM_P + r'\sqrt{x}=+\infty$ ; $' + LIM_P + r'\mathrm{e}^x=+\infty$ et $' + LIM_M
    + r'\mathrm{e}^x=0$.']
ajouter('D1-cours-carte-limites-des-fonctions-de-reference', modele(
    'Cours : limites des fonctions de référence', N_USU, 'TSPE-403', 1,
    [carte_v(r'Donne les limites de $x^n$ et de $\dfrac{1}{x^n}$ en $+\infty$ et en $-\infty$.',
             VERSO_D1, 'La parité de $n$ compte en $-\\infty$.'),
     carte_v(r'Donne les limites de $\sqrt{x}$ en $+\infty$, de $\mathrm{e}^x$ en $+\infty$ et en'
             r' $-\infty$, de $\dfrac{1}{x}$ en $0$.', VERSO_D1,
             'Imagine la courbe de chaque fonction.')],
    [], 'Carte de cours : limites des puissances, des inverses de puissances, de la racine carrée'
    ' et de l\'exponentielle', cours=True, carte=True))


# =============================================================================================
# E. Opérations sur les limites · Cours
# =============================================================================================

# E1 — carte, TSPE-401
VERSO_E1 = [
    r'**Somme** : $\ell+\ell\'$ ; une limite finie plus $+\infty$ donne $+\infty$ ;'
    r' $+\infty+(+\infty)=+\infty$ ; « $+\infty-\infty$ » est une forme indéterminée.',
    r'**Produit** : $\ell\times\ell\'$ ; $\ell\neq0$ fois $\pm\infty$ donne $\pm\infty$ (règle des'
    r' signes) ; $\infty\times\infty=\infty$ ; « $0\times\infty$ » est une forme indéterminée.',
    r'**Quotient** : $\dfrac{\ell}{\ell\'}$ si $\ell\'\neq0$ ; $\dfrac{\ell}{\pm\infty}=0$ ;'
    r' $\dfrac{\ell\neq0}{0}$ donne $\pm\infty$ (signe du dénominateur) ; « $\dfrac{\infty}{\infty}$ »'
    r' et « $\dfrac{0}{0}$ » sont des formes indéterminées.',
    r'Forme indéterminée : les opérations ne concluent pas, il faut transformer l\'écriture.']
ajouter('E1-cours-carte-operations-sur-les-limites', modele(
    'Cours : opérations sur les limites et formes indéterminées', N_OPE, 'TSPE-401', 1,
    [carte_v('Quelles sont les quatre formes indéterminées ?', VERSO_E1,
             'Une dans la somme, une dans le produit, deux dans le quotient.'),
     carte_v('Limite d\'une somme, d\'un produit, d\'un quotient : que retenir ?', VERSO_E1,
             'L\'infini l\'emporte sur une limite finie, sauf dans les formes indéterminées.')],
    [], 'Carte de cours : limites d\'une somme, d\'un produit, d\'un quotient ; les quatre formes'
    ' indéterminées', cours=True, carte=True))


# =============================================================================================
# F. Formes indéterminées · Méthodes
# =============================================================================================

# F1 — quelle méthode ?, TSPE-583
M_OP = 'opérations sur les limites, directement'
M_TP = 'factoriser par le terme prépondérant'
M_CC = 'utiliser les croissances comparées'
M_EN = 'encadrer, puis théorème des gendarmes'
M_QC = 'multiplier par la quantité conjuguée'
H_F1 = 'Cherche d\'abord la limite de chaque morceau : y a-t-il une forme indéterminée, et de quel type ?'


def f1(expr, en, bonne, steps):
    autres = [m for m in [M_OP, M_TP, M_CC, M_EN, M_QC] if m != bonne]
    return choix('On cherche la limite en $' + en + '$ de $f(x)=' + expr + '$. Quelle méthode'
                 ' choisir ? (On ne calcule pas la limite.)', bonne, autres, steps, H_F1)


ajouter('F1-methode-quelle-methode-pour-cette-limite', modele(
    'Méthode : quelle méthode pour calculer cette limite', N_FI, 'TSPE-583', 2,
    [f1(r'x^2+\dfrac{1}{x}', '+\\infty', M_OP,
        [r'$x^2\to+\infty$ et $\dfrac{1}{x}\to0$ : pas de forme indéterminée.',
         r'Les opérations concluent directement : **la somme tend vers $+\infty$**.']),
     f1(r'3x^3-5x^2+1', '+\\infty', M_TP,
        [r'$3x^3\to+\infty$ et $-5x^2\to-\infty$ : forme « $\infty-\infty$ ».',
         r'Pour un polynôme, on **factorise par le terme de plus haut degré**'
         r' : $3x^3\left(1-\dfrac{5}{3x}+\dfrac{1}{3x^3}\right)$.']),
     f1(r'x^2\mathrm{e}^{-x}', '+\\infty', M_CC,
        [r'$x^2\to+\infty$ et $\mathrm{e}^{-x}\to0$ : forme « $\infty\times0$ ».',
         r'Un produit de puissance et d\'exponentielle : **croissances comparées**, $\dfrac{x^2}{\mathrm{e}^{x}}\to0$.']),
     f1(r'\dfrac{\cos x}{x}', '+\\infty', M_EN,
        [r'$\cos x$ n\'a pas de limite : les opérations ne s\'appliquent pas.',
         r'Mais $\cos x$ est **borné** : on **encadre**'
         r' $-\dfrac{1}{x}\leqslant\dfrac{\cos x}{x}\leqslant\dfrac{1}{x}$ pour $x>0$.']),
     f1(r'\sqrt{x+1}-\sqrt{x}', '+\\infty', M_QC,
        [r'Forme « $\infty-\infty$ » avec deux racines carrées.',
         r'On **multiplie par la quantité conjuguée** $\sqrt{x+1}+\sqrt{x}$ :'
         r' $f(x)=\dfrac{1}{\sqrt{x+1}+\sqrt{x}}$.'])],
    specs_choix(0, 'opérations', ['terme prépondérant', 'croissances comparées', 'encadrement',
                                  'quantité conjuguée'])
    + specs_choix(1, 'terme prépondérant', ['opérations', 'croissances comparées', 'encadrement',
                                            'quantité conjuguée'])
    + specs_choix(2, 'croissances comparées', ['opérations', 'terme prépondérant', 'encadrement',
                                               'quantité conjuguée'])
    + specs_choix(3, 'encadrement', ['opérations', 'terme prépondérant', 'croissances comparées',
                                     'quantité conjuguée'])
    + specs_choix(4, 'quantité conjuguée', ['opérations', 'terme prépondérant',
                                            'croissances comparées', 'encadrement']),
    'Choisir la méthode pour une limite : opérations, terme prépondérant, croissances comparées,'
    ' encadrement, quantité conjuguée', delay=45))

# F2 — par quoi factoriser ?, TSPE-583
H_F2 = 'Quel terme grandit le plus vite quand $x$ tend vers $+\\infty$ ?'
ajouter('F2-methode-par-quoi-factoriser', modele(
    'Méthode : par quoi factoriser pour lever une forme indéterminée', N_FI, 'TSPE-583', 2,
    [choix(r'Pour la limite en $+\infty$ de $f(x)=4x^3-7x^2+x$ (forme « $\infty-\infty$ »), par'
           r' quoi factoriser ?',
           r'par $x^3$, le terme de plus haut degré',
           [r'par $x$, le terme de plus bas degré', r'par $x^2$', r'par $4$, le coefficient'],
           [r'Le terme de plus haut degré l\'emporte : $f(x)=x^3\left(4-\dfrac{7}{x}+\dfrac{1}{x^2}'
            r'\right)$.',
            r'La parenthèse tend vers $4$ : on conclut avec $' + PRIM + r'{x^3}$.'], H_F2),
     choix(r'Pour la limite en $+\infty$ de $f(x)=\dfrac{2x^2+3}{5x^2-x}$ (forme'
           r' « $\dfrac{\infty}{\infty}$ »), que factoriser ?',
           r'le numérateur par $x^2$ et le dénominateur par $x^2$',
           [r'seulement le numérateur par $x^2$', r'le numérateur par $2$ et le dénominateur par $5$',
            r'le numérateur et le dénominateur par $x$'],
           [r'Chacun par son terme de plus haut degré : $f(x)=\dfrac{x^2\left(2+\frac{3}{x^2}\right)}'
            r'{x^2\left(5-\frac{1}{x}\right)}$.',
            r'On **simplifie par $x^2$** : il reste un quotient sans forme'
            r' indéterminée.'], H_F2),
     choix(r'Pour la limite en $+\infty$ de $f(x)=\mathrm{e}^{x}-x^2$ (forme « $\infty-\infty$ »),'
           r' par quoi factoriser ?',
           r'par $\mathrm{e}^{x}$',
           [r'par $x^2$', r'par $x$', r'on ne peut pas factoriser'],
           [r'$\mathrm{e}^{x}$ l\'emporte sur toute puissance de $x$ : $f(x)=\mathrm{e}^{x}'
            r'\left(1-\dfrac{x^2}{\mathrm{e}^{x}}\right)$.',
            r'Par croissances comparées, la parenthèse tend vers $1$ : on factorise par $' + PRIM
            + r'{\mathrm{e}^{x}}$.'], H_F2)],
    specs_choix(0, 'x³', ['x', 'x²', '4'])
    + specs_choix(1, 'x² en haut et en bas', ['numérateur seul', '2 et 5', 'par x'])
    + specs_choix(2, 'eˣ', ['x²', 'x', 'impossible']),
    'Terme prépondérant : factoriser un polynôme, un quotient de polynômes, une somme avec'
    ' l\'exponentielle', delay=45))

# F3 — encadrement : ranger les étapes, TSPE-582
ORDRES['F3-0'] = ['3', '0', '1', '2']
ORDRES['F3-1'] = ['3', '0', '1', '2']
ajouter('F3-methode-encadrement-ranger-les-etapes', modele(
    'Méthode : les étapes d\'un calcul de limite par encadrement', N_FI, 'TSPE-582', 2,
    [ranger(r'On cherche $' + LIM_P + r'\dfrac{\cos x}{x^2}$. Remets les étapes dans l\'ordre.',
            [r'Pour tout réel $x$, $-1\leqslant\cos x\leqslant1$.',
             r'Pour $x>0$, on divise par $x^2>0$ : $-\dfrac{1}{x^2}\leqslant\dfrac{\cos x}{x^2}'
             r'\leqslant\dfrac{1}{x^2}$.',
             r'$' + LIM_P + r'\left(-\dfrac{1}{x^2}\right)=0$ et $' + LIM_P + r'\dfrac{1}{x^2}=0$.',
             r'Par le théorème des gendarmes, $' + LIM_P + r'\dfrac{\cos x}{x^2}=0$.'],
            ['On part de l\'encadrement connu de $\\cos x$, on le transforme, puis on conclut.',
             'Diviser par $x^2>0$ ne change pas le sens des inégalités.'],
            'Commence par ce que l\'on sait de $\\cos x$ ; finis par le théorème.'),
     ranger(r'On cherche $' + LIM_P + r'\left(x+\sin x\right)$. Remets les étapes dans l\'ordre.',
            [r'Pour tout réel $x$, $\sin x\geqslant-1$.',
             r'On ajoute $x$ : $x+\sin x\geqslant x-1$.',
             r'$' + LIM_P + r'(x-1)=+\infty$.',
             r'Par comparaison, $' + LIM_P + r'\left(x+\sin x\right)=+\infty$.'],
            ['On minore $\\sin x$, puis l\'expression entière, par quelque chose qui tend vers'
             ' $+\\infty$.',
             'Le théorème de comparaison conclut.'],
            'Commence par ce que l\'on sait de $\\sin x$ ; finis par le théorème.')],
    specs_ranger(0, ORDRES['F3-0']) + specs_ranger(1, ORDRES['F3-1']),
    'Étapes à ranger : limite par encadrement (gendarmes) et par minoration (comparaison)',
    delay=60))


# =============================================================================================
# G. Limites par comparaison · Cours
# =============================================================================================

# G1 — carte, TSPE-400
VERSO_G1 = [
    r'**Comparaison** : si $f(x)\geqslant g(x)$ pour $x$ assez grand et $' + LIM_P
    + r'g(x)=+\infty$, alors $' + LIM_P + r'f(x)=+\infty$.',
    r'Si $f(x)\leqslant g(x)$ pour $x$ assez grand et $' + LIM_P + r'g(x)=-\infty$, alors $'
    + LIM_P + r'f(x)=-\infty$.',
    r'**Gendarmes** : si $g(x)\leqslant f(x)\leqslant h(x)$ pour $x$ assez grand et si $g$ et $h$'
    r' ont la même limite finie $\ell$ en $+\infty$, alors $' + LIM_P + r'f(x)=\ell$.',
    r'Ces théorèmes valent aussi en $-\infty$ et en un point $a$.']
ajouter('G1-cours-carte-comparaison-et-gendarmes', modele(
    'Cours : théorèmes de comparaison et des gendarmes pour les fonctions', N_CMP, 'TSPE-400', 1,
    [carte_v('Énonce les théorèmes de comparaison et le théorème des gendarmes pour les fonctions.',
             VERSO_G1, 'Une fonction plus grande qu\'une fonction qui tend vers $+\\infty$…'),
     carte_v('$g(x)\\leqslant f(x)\\leqslant h(x)$ et $g$, $h$ tendent vers $\\ell$ en $+\\infty$.'
             ' Que conclure ?', VERSO_G1, 'La fonction $f$ est coincée entre deux gendarmes.')],
    [], 'Carte de cours : théorèmes de comparaison et des gendarmes pour les fonctions',
    cours=True, carte=True))


# =============================================================================================
# H. Croissances comparées · Cours
# =============================================================================================

# H1 — carte, TSPE-405
VERSO_H1 = [
    r'Pour tout entier $n\geqslant1$ :',
    r'$' + LIM_P + r'\dfrac{\mathrm{e}^x}{x^n}=+\infty$ ; $' + LIM_P
    + r'x^n\mathrm{e}^{-x}=0$ ; $' + LIM_M + r'x^n\mathrm{e}^x=0$.',
    r'En $+\infty$, l\'exponentielle **l\'emporte** sur toute puissance de $x$ : elle lève les'
    r' formes indéterminées « $\dfrac{\infty}{\infty}$ » et « $0\times\infty$ » de ces écritures.']
ajouter('H1-cours-carte-croissances-comparees', modele(
    'Cours : croissances comparées de l\'exponentielle et des puissances', N_CC, 'TSPE-405', 1,
    [carte_v(r'Donne $' + LIM_P + r'\dfrac{\mathrm{e}^x}{x^n}$, $' + LIM_P + r'x^n\mathrm{e}^{-x}$'
             r' et $' + LIM_M + r'x^n\mathrm{e}^x$.', VERSO_H1,
             'Qui l\'emporte, l\'exponentielle ou la puissance ?'),
     carte_v('Que veut dire « l\'exponentielle l\'emporte sur les puissances » ?', VERSO_H1,
             'Compare $\\mathrm{e}^x$ et $x^{10}$ pour $x$ très grand.')],
    [], 'Carte de cours : croissances comparées de l\'exponentielle et des puissances en plus et'
    ' moins l\'infini', cours=True, carte=True))

# H2 — choisir la limite, TSPE-580
H_H2 = 'Quand une exponentielle et une puissance s\'affrontent, c\'est l\'exponentielle qui l\'emporte.'
ajouter('H2-cours-croissances-comparees-choisir-la-limite', modele(
    'Cours : choisir une limite par croissances comparées', N_CC, 'TSPE-580', 1,
    [choix(r'Quelle est la limite de $\dfrac{x^{ {{n}} }}{\mathrm{e}^x}$ en $+\infty$ ?',
           r'$0$', [r'$+\infty$', r'$1$', r'C\'est une forme indéterminée : pas de limite.'],
           [r'Forme « $\dfrac{\infty}{\infty}$ », levée par croissances comparées :'
            r' $\dfrac{\mathrm{e}^x}{x^{ {{n}} }}\to+\infty$.',
            r'Donc son inverse $\dfrac{x^{ {{n}} }}{\mathrm{e}^x}$ tend vers $' + PRIM + r'{0}$.'],
           H_H2, [var('n', '2..6')]),
     choix(r'Quelle est la limite de $x\mathrm{e}^x$ en $-\infty$ ?',
           r'$0$', [r'$-\infty$', r'$+\infty$', r'C\'est une forme indéterminée : pas de limite.'],
           [r'$x\to-\infty$ et $\mathrm{e}^x\to0$ : forme « $\infty\times0$ ».',
            r'Par croissances comparées, $' + LIM_M + r'x\mathrm{e}^x=' + PRIM + r'{0}$.'], H_H2),
     choix(r'Quelle est la limite de $\dfrac{\mathrm{e}^x}{x}$ en $+\infty$ ?',
           r'$+\infty$', [r'$0$', r'$1$', r'C\'est une forme indéterminée : pas de limite.'],
           [r'Forme « $\dfrac{\infty}{\infty}$ ».',
            r'Par croissances comparées, l\'exponentielle l\'emporte : $' + LIM_P
            + r'\dfrac{\mathrm{e}^x}{x}=' + PRIM + r'{+\infty}$.'], H_H2)],
    specs_choix(0, '0', ['+∞', '1', 'forme indéterminée'], {'n': 3})
    + specs_choix(1, '0', ['−∞', '+∞', 'forme indéterminée'])
    + specs_choix(2, '+∞', ['0', '1', 'forme indéterminée']),
    'Croissances comparées : limites de x^n/eˣ en +∞, de x eˣ en −∞, de eˣ/x en +∞', cours=True,
    delay=45))


# =============================================================================================
# I. Comportement à long terme · Problèmes, TSPE-581
# =============================================================================================

# I1 — croissance logistique
M_I1_DEPART = 'C\'est la valeur au départ, pour $t = 0$ ; la question porte sur $t$ très grand.'
M_I1_ZERO = ('Le terme en $\\mathrm{e}^{-kt}$ tend vers $0$, donc le dénominateur tend vers $1$ :'
             ' la limite n\'est pas $0$.')
M_I1_INF = ('Le dénominateur tend vers $1$ : la quantité se stabilise, elle ne grandit pas sans'
            ' fin.')
ajouter('I1-probleme-croissance-logistique', modele(
    'Limite en contexte : croissance logistique', N_LIM, 'TSPE-581', 2,
    [variation(r'On introduit des poissons dans un lac. Leur nombre, en milliers, au bout de $t$'
               r' années est modélisé par $N(t)=\dfrac{ {{a}} }{1+{{b}}\,\mathrm{e}^{-{{eval:k/10;d}}t}}$.'
               '\n\nDétermine la limite de $N$ en $+\\infty$.\n\n'
               r'$\displaystyle\lim_{t\to+\infty}N(t)=?$'
               '\n\nQue signifie ce résultat ?\n\n```choix\n'
               r'- À long terme, la population se stabilise vers ${{a}}$ milliers de poissons : le lac'
               r' ne peut pas en nourrir davantage.' '\n'
               r'- La population finit par disparaître.' '\n'
               r'- La population grandit sans limite.' '\n'
               r'- La population reste égale à sa valeur de départ.' '\n```',
               [case('{{a}}', [erreur('{{eval:a/(1+b)}}', M_I1_DEPART, 'Valeur au départ'),
                               erreur('0', M_I1_ZERO, 'Limite 0'),
                               erreur('+\\infty', M_I1_INF, 'Limite +∞')]),
                case('0')],
               [r'Quand $t\to+\infty$, $-{{eval:k/10;d}}t\to-\infty$, donc'
                r' $\mathrm{e}^{-{{eval:k/10;d}}t}\to0$ et le dénominateur tend vers $1$.',
                r'$\displaystyle\lim_{t\to+\infty}N(t)=' + PRIM + r'{ {{a}} }$ : la population se'
                r' stabilise vers ${{a}}$ milliers de poissons.'],
               'Que devient $\\mathrm{e}^{-kt}$ quand $t$ devient très grand ?',
               [var('a', '10..30'), var('b', '4|9|19'), var('k', '3..8')]),
     variation(r'Une rumeur se répand dans un lycée. La proportion d\'élèves qui la connaissent au'
               r' bout de $t$ heures est $p(t)=\dfrac{1}{1+{{b}}\,\mathrm{e}^{-{{eval:k/10;d}}t}}$.'
               '\n\nDétermine la limite de $p$ en $+\\infty$.\n\n'
               r'$\displaystyle\lim_{t\to+\infty}p(t)=?$'
               '\n\nQue signifie ce résultat ?\n\n```choix\n'
               r'- À long terme, presque tous les élèves connaissent la rumeur.' '\n'
               r'- À long terme, plus personne ne connaît la rumeur.' '\n'
               r'- La proportion d\'élèves qui la connaissent dépasse $1$.' '\n'
               r'- La proportion reste égale à sa valeur de départ.' '\n```',
               [case('1', [erreur('{{eval:1/(1+b)}}', M_I1_DEPART, 'Valeur au départ'),
                           erreur('0', M_I1_ZERO, 'Limite 0'),
                           erreur('+\\infty', M_I1_INF, 'Limite +∞')]),
                case('0')],
               [r'Quand $t\to+\infty$, $\mathrm{e}^{-{{eval:k/10;d}}t}\to0$, donc le dénominateur'
                r' tend vers $1$.',
                r'$\displaystyle\lim_{t\to+\infty}p(t)=' + PRIM + r'{1}$ : à long terme, presque'
                r' tous les élèves connaissent la rumeur.'],
               'Que devient $\\mathrm{e}^{-kt}$ quand $t$ devient très grand ?',
               [var('b', '9|19|49|99'), var('k', '3..8')])],
    [spec('v0 : a = 20 → 20', 0, ['20', '0'], 'correct', {'a': 20, 'b': 4, 'k': 5}),
     spec('Erreur : valeur au départ', 0, ['4', '0'], 'incorrect', {'a': 20, 'b': 4, 'k': 5},
          M_I1_DEPART),
     spec('Erreur : limite 0', 0, ['0', '0'], 'incorrect', {'a': 20, 'b': 4, 'k': 5}, M_I1_ZERO),
     spec('Erreur : sens faux', 0, ['20', '2'], 'incorrect', {'a': 20, 'b': 4, 'k': 5}),
     spec('v1 : → 1', 1, ['1', '0'], 'correct', {'b': 9, 'k': 5}),
     spec('Erreur : valeur au départ', 1, ['0,1', '0'], 'incorrect', {'b': 9, 'k': 5},
          M_I1_DEPART),
     spec('Erreur : limite +∞', 1, ['+\\infty', '0'], 'incorrect', {'b': 9, 'k': 5}, M_I1_INF),
     spec('Erreur : sens faux', 1, ['1', '1'], 'incorrect', {'b': 9, 'k': 5})],
    'Limite en +∞ d\'un modèle logistique (population, rumeur) et ce qu\'elle signifie',
    delay=90))

# I2 — vitesse limite, charge d'un condensateur
M_I2_DEPART = 'C\'est la valeur au départ, pour $t = 0$ ; la question porte sur $t$ très grand.'
M_I2_INF = ('Le terme en $\\mathrm{e}^{-kt}$ tend vers $0$ : la grandeur se stabilise, elle ne'
            ' grandit pas sans fin.')
M_I2_K = ('$k$ dit à quelle vitesse on s\'approche de la limite, pas la limite elle-même :'
          ' $1-\\mathrm{e}^{-kt}$ tend vers $1$.')
ajouter('I2-probleme-vitesse-limite', modele(
    'Limite en contexte : vitesse limite et charge d\'un condensateur', N_LIM, 'TSPE-581', 2,
    [variation(r'On lâche une bille sans vitesse dans un tube rempli d\'huile. Sa vitesse, en centimètres'
               r' par seconde, $t$ secondes plus tard est $v(t)={{V}}\left(1-\mathrm{e}^{-{{eval:k/10;d}}t}\right)$.'
               '\n\nDétermine la limite de $v$ en $+\\infty$.\n\n'
               r'$\displaystyle\lim_{t\to+\infty}v(t)=?$'
               '\n\nQue dit l\'asymptote d\'équation $y={{V}}$ à la courbe de $v$ ?\n\n```choix\n'
               r'- La vitesse se rapproche de ${{V}}~\unit{cm/s}$ : c\'est la vitesse limite de la'
               r' chute.' '\n'
               r'- La vitesse atteint ${{V}}~\unit{cm/s}$ au bout de ${{V}}$ secondes.' '\n'
               r'- La vitesse dépasse ${{V}}~\unit{cm/s}$ puis redescend.' '\n'
               r'- La vitesse augmente sans limite.' '\n```',
               [case('{{V}}', [erreur('0', M_I2_DEPART, 'Valeur au départ'),
                               erreur('+\\infty', M_I2_INF, 'Limite +∞'),
                               erreur('{{eval:V*k/10}}', M_I2_K, 'Produit par k')]),
                case('0')],
               [r'Quand $t\to+\infty$, $\mathrm{e}^{-{{eval:k/10;d}}t}\to0$, donc'
                r' $1-\mathrm{e}^{-{{eval:k/10;d}}t}\to1$.',
                r'$\displaystyle\lim_{t\to+\infty}v(t)=' + PRIM + r'{ {{V}} }$ : la vitesse se'
                r' rapproche de ${{V}}~\unit{cm/s}$ sans l\'atteindre ; la droite $y={{V}}$ est'
                r' asymptote à la courbe.'],
               'Que devient $\\mathrm{e}^{-kt}$ quand $t$ devient très grand ?',
               [var('V', '4..7'), var('k', '5..9')]),
     variation(r'Un condensateur se charge à travers une résistance. La tension à ses bornes, en'
               r' volts, au bout de $t$ millisecondes est $u(t)={{E}}\left(1-\mathrm{e}^{-{{eval:k/10;d}}t}'
               r'\right)$.'
               '\n\nDétermine la limite de $u$ en $+\\infty$.\n\n'
               r'$\displaystyle\lim_{t\to+\infty}u(t)=?$'
               '\n\nQue dit l\'asymptote d\'équation $y={{E}}$ à la courbe de $u$ ?\n\n```choix\n'
               r'- La tension se rapproche de ${{E}}~\unit{V}$ : le condensateur est presque'
               r' chargé au bout d\'un long moment.' '\n'
               r'- La tension vaut ${{E}}~\unit{V}$ dès le début de la charge.' '\n'
               r'- La tension dépasse ${{E}}~\unit{V}$ puis redescend.' '\n'
               r'- La tension augmente sans limite.' '\n```',
               [case('{{E}}', [erreur('0', M_I2_DEPART, 'Valeur au départ'),
                               erreur('+\\infty', M_I2_INF, 'Limite +∞'),
                               erreur('{{eval:E*k/10}}', M_I2_K, 'Produit par k')]),
                case('0')],
               [r'Quand $t\to+\infty$, $\mathrm{e}^{-{{eval:k/10;d}}t}\to0$, donc'
                r' $1-\mathrm{e}^{-{{eval:k/10;d}}t}\to1$.',
                r'$\displaystyle\lim_{t\to+\infty}u(t)=' + PRIM + r'{ {{E}} }$ : la tension se'
                r' rapproche de ${{E}}~\unit{V}$ ; la droite $y={{E}}$ est asymptote à la courbe.'],
               'Que devient $\\mathrm{e}^{-kt}$ quand $t$ devient très grand ?',
               [var('E', '5|6|9|12'), var('k', '2..8')])],
    [spec('v0 : V = 5 → 5', 0, ['5', '0'], 'correct', {'V': 5, 'k': 6}),
     spec('Erreur : valeur au départ', 0, ['0', '0'], 'incorrect', {'V': 5, 'k': 6}, M_I2_DEPART),
     spec('Erreur : limite +∞', 0, ['+\\infty', '0'], 'incorrect', {'V': 5, 'k': 6}, M_I2_INF),
     spec('Erreur : sens faux', 0, ['5', '1'], 'incorrect', {'V': 5, 'k': 6}),
     spec('v1 : E = 12 → 12', 1, ['12', '0'], 'correct', {'E': 12, 'k': 5}),
     spec('Erreur : produit par k', 1, ['6', '0'], 'incorrect', {'E': 12, 'k': 5}, M_I2_K),
     spec('Erreur : sens faux', 1, ['12', '3'], 'incorrect', {'E': 12, 'k': 5})],
    'Limite en +∞ d\'une grandeur qui se stabilise (vitesse limite, charge d\'un condensateur) et'
    ' ce que dit l\'asymptote', delay=90))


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
