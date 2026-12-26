"""Écrit les 13 modèles neufs du chantier series-tcomp-continuite (Terminale maths complémentaires,
« Résoudre f(x) = k sans formule : continuité et variations ») dans scripts/questions/tcomp-series-continuite/.

Phase 0 validée par David le 2026-12-13 : docs/wip/series-tcomp-continuite-progress.md, section « Lot des
modèles : phase 0 », groupes A à H.

Formes (comme le lot series-tcomp-suites) : Cours = cartes (`courseCard`) et vrai/faux (`courseQuestion`) ;
Méthodes = choix simple de la démarche, sans calcul, ou étapes à ranger ; Applications = cases, erreurs
prévues. Un coup de pouce par variation. Aucun ln (vu au ch. 4), aucune forme indéterminée à lever.

Usage : python3 docs/wip/questions/series-tcomp-continuite.py scripts/questions/tcomp-series-continuite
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
         'description': description, 'grades': ['T_COMP'], 'level': level, 'delay': delay,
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





N_ASY = 'Fonctions > Limites de fonctions > asymptotes'
N_LIM = 'Fonctions > Limites de fonctions'
N_VAR = 'Fonctions > Généralités sur les fonctions > variations'
N_ENC = "Fonctions > Continuité > encadrement d'une solution"
N_REC = 'Fonctions > Continuité > fonction réciproque'
N_COMPO = 'Fonctions > Dérivation > fonctions composées'
N_OPS = 'Fonctions > Dérivation > opérations sur les dérivées'
N_ETU = 'Fonctions > Dérivation > variations et extremums'
N_EQ = 'Fonctions > Fonction exponentielle > équations et inéquations'

MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Places dans l'ordre AFFICHÉ, relevées par scripts/questions/ranger-attendus.ts.
ORDRES = {'C1-0': ['3', '0', '1', '2'], 'C1-1': ['3', '0', '1', '2'],
          'H1-0': ['3', '0', '1', '2'], 'H1-1': ['3', '0', '1', '2']}

# =============================================================================================
# A. Limites et asymptotes · Cours
# =============================================================================================

VERSO_A1 = [
    r'**Limite finie à l\'infini.** Si $f(x)$ tend vers un réel $\ell$ quand $x$ tend vers'
    r' $+\infty$ (ou $-\infty$), la droite d\'équation $y=\ell$ est **asymptote horizontale** à'
    r' la courbe de $f$.',
    r'**Limite infinie en un réel.** Si $f(x)$ tend vers $+\infty$ ou $-\infty$ quand $x$ tend'
    r' vers $a$, la droite d\'équation $x=a$ est **asymptote verticale** à la courbe de $f$.',
    r'Exemple : $f(x)=2+\dfrac{1}{x-1}$ tend vers $2$ en $\pm\infty$ (asymptote $y=2$) et vers'
    r' $\pm\infty$ en $1$ (asymptote $x=1$).']
ajouter('A1-cours-carte-limites-et-asymptotes', modele(
    'Cours : asymptote horizontale, asymptote verticale (complémentaires)', N_ASY, 'TCOMP-219', 1,
    [carte_v('Quel lien y a-t-il entre une limite et une asymptote horizontale ? Et une asymptote'
             ' verticale ?', VERSO_A1,
             'Une limite finie se lit sur une droite horizontale ; une limite infinie, sur une'
             ' droite verticale.'),
     carte_v(r'La fonction $f(x)=2+\dfrac{1}{x-1}$ a-t-elle des asymptotes ? Lesquelles ?',
             VERSO_A1, r'Cherche la limite en $\pm\infty$, puis en $1$.')],
    [], 'Carte de cours : limite finie en ±∞ et asymptote horizontale, limite infinie en a et'
    ' asymptote verticale', cours=True, carte=True))

H_A2 = r'Une asymptote horizontale a une équation $y=\ldots$ ; une asymptote verticale, $x=\ldots$.'
ajouter('A2-cours-vrai-faux-asymptotes', modele(
    'Vrai ou faux : limites et asymptotes', N_ASY, 'TCOMP-219', 1,
    [vrai_faux(r'$\displaystyle\lim_{x\to+\infty}f(x)=3$, donc la droite d\'équation $x=3$ est'
               r' asymptote à la courbe de $f$.', False,
               [r'Faux : une limite finie en $+\infty$ donne une asymptote **horizontale**,'
                r' d\'équation $y=3$.'], H_A2),
     vrai_faux(r'$\displaystyle\lim_{x\to2}f(x)=+\infty$, donc la droite d\'équation $x=2$ est'
               r' asymptote à la courbe de $f$.', True,
               [r'Vrai : une limite infinie quand $x$ tend vers $2$ donne une asymptote'
                r' verticale, d\'équation $x=2$.'], H_A2),
     vrai_faux(r'Une courbe ne coupe jamais son asymptote horizontale.', False,
               [r'Faux : $f(x)=1+\dfrac{x}{x^2+1}$ tend vers $1$ en $\pm\infty$ (asymptote'
                r' $y=1$), et pourtant $f(0)=1$ : la courbe coupe la droite $y=1$ en $x=0$.',
                'Une asymptote décrit la courbe à l\'infini, pas partout.'],
               'Une asymptote horizontale ne parle que de ce qui se passe quand x devient très'
               ' grand.')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False),
    'Vrai ou faux : limite finie à l\'infini → asymptote y = ℓ (pas x = ℓ) ; limite infinie en a'
    ' → asymptote x = a ; une courbe peut couper son asymptote horizontale', cours=True))

# =============================================================================================
# B. Calculer des limites · Méthodes
# =============================================================================================

D_REF = r'utiliser directement la limite d\'une fonction de référence'
D_OPS = r'utiliser les opérations sur les limites (somme, produit)'
D_DEN = r'étudier le signe du dénominateur, qui tend vers $0$'
D_EXP = r'utiliser que $\mathrm{e}^{-kt}$ tend vers $0$ quand $t$ tend vers $+\infty$ ($k>0$)'
H_B1 = 'Regarde d\'abord la forme de l\'expression : une seule fonction de référence, une somme,' \
       ' un quotient, une exponentielle de −kt ?'
Q_B1 = 'Sans faire le calcul, quelle démarche choisir pour trouver '
ajouter('B1-methode-calculer-une-limite', modele(
    'Méthode : quelle démarche pour calculer cette limite ?', N_LIM, 'TCOMP-230', 2,
    [choix(Q_B1 + r'$\displaystyle\lim_{x\to-\infty}\mathrm{e}^{x}$ ?', D_REF, [D_OPS, D_DEN, D_EXP],
           [r'$\mathrm{e}^{x}$ est une fonction de référence : sa limite en $-\infty$ se connaît'
            r' ($0$).'], H_B1),
     choix(Q_B1 + r'$\displaystyle\lim_{x\to+\infty}\left(x^3+\sqrt{x}\right)$ ?', D_OPS,
           [D_REF, D_DEN, D_EXP],
           [r'C\'est une somme de deux fonctions de référence qui tendent vers $+\infty$ : la'
            r' somme tend vers $+\infty$.'], H_B1),
     choix(Q_B1 + r'$\displaystyle\lim_{x\to2}\dfrac{5}{x-2}$ pour $x>2$ ?', D_DEN,
           [D_REF, D_OPS, D_EXP],
           [r'Le numérateur vaut $5$ et le dénominateur tend vers $0$ : la limite est infinie, et'
            r' son signe est celui de $x-2$, positif pour $x>2$ ($+\infty$).'], H_B1),
     choix(r'La température d\'un café est $T(t)=20+60\,\mathrm{e}^{-0{,}1t}$ ($t$ en minutes).'
           r' ' + Q_B1 + r'la limite de $T$ en $+\infty$ ?', D_EXP, [D_REF, D_OPS, D_DEN],
           [r'$\mathrm{e}^{-0{,}1t}$ tend vers $0$, donc $T(t)$ tend vers $20$ : le café finit'
            r' à la température de la pièce.'], H_B1)],
    specs_choix(0, 'référence', ['opérations', 'dénominateur', 'e^{−kt}'])
    + specs_choix(1, 'opérations', ['référence', 'dénominateur', 'e^{−kt}'])
    + specs_choix(2, 'dénominateur', ['référence', 'opérations', 'e^{−kt}'])
    + specs_choix(3, 'e^{−kt}', ['référence', 'opérations', 'dénominateur']),
    'Choisir la démarche sans calculer : limite de référence, opérations, dénominateur qui tend vers'
    ' 0, e^(−kt) en contexte', delay=45))

# =============================================================================================
# C. Exploiter le tableau de variation · Méthodes
# =============================================================================================

TAB_C1 = ('\n\n```variation\nvariable: x\ndomain: 0, 3, 6\n\nvariation: f(x)\n'
          '  0: -1, bottom\n  3: 5, top\n  6: 0, bottom\n```\n\n')


def etapes_c1(sens, mot, crochet):
    return [r'Repérer dans le tableau les réels $\alpha$ et $\beta$ tels que $f(\alpha)=f(\beta)=2$'
            r' (un sur chaque intervalle où $f$ est strictement monotone).',
            r'Lire sur quels intervalles $f(x)$ est ' + mot + r' de $2$.',
            r'Écrire l\'ensemble des solutions comme un intervalle ou une réunion d\'intervalles.',
            r'Choisir les crochets : ' + crochet]


C1_LE = etapes_c1('le', 'en dessous', r'fermés en $\alpha$ et $\beta$, car l\'inégalité est large'
                  r' ($f(\alpha)=2$ convient).')
C1_GT = etapes_c1('gt', 'strictement au-dessus', r'ouverts en $\alpha$ et $\beta$, car'
                  r' l\'inégalité est stricte ($f(\alpha)=2$ ne convient pas).')
H_C1 = 'On cherche d\'abord où f vaut exactement 2, puis on regarde de quel côté de 2 elle est.'
ajouter('C1-methode-resoudre-f-inferieur-a-k', modele(
    'Méthode : résoudre f(x) ⩽ k avec le tableau de variation (étapes)', N_VAR, 'TCOMP-234', 2,
    [ranger(r'Voici le tableau de variation d\'une fonction $f$ continue sur $\left[0\,;6\right]$.'
            + TAB_C1 + r'Pour résoudre l\'inéquation $f(x)\leqslant 2$, remets les étapes dans'
            r' l\'ordre.', C1_LE,
            [r'On repère $\alpha\in\left[0\,;3\right]$ et $\beta\in\left[3\,;6\right]$ avec'
             r' $f(\alpha)=f(\beta)=2$ ; $f$ est sous $2$ avant $\alpha$ et après $\beta$.',
             r'$S=\left[0\,;\alpha\right]\cup\left[\beta\,;6\right]$.'], H_C1),
     ranger(r'Voici le tableau de variation d\'une fonction $f$ continue sur $\left[0\,;6\right]$.'
            + TAB_C1 + r'Pour résoudre l\'inéquation $f(x)>2$, remets les étapes dans l\'ordre.',
            C1_GT,
            [r'On repère $\alpha$ et $\beta$ avec $f(\alpha)=f(\beta)=2$ ; $f$ est au-dessus de'
             r' $2$ entre les deux.', r'$S=\left]\alpha\,;\beta\right[$.'], H_C1)],
    specs_ranger(0, ORDRES['C1-0']) + specs_ranger(1, ORDRES['C1-1']),
    'Ranger les étapes : solutions de f(x) = k dans le tableau, côté de k, réunion d\'intervalles,'
    ' crochets (inégalité large ou stricte)', delay=60))

# =============================================================================================
# D. Encadrer une solution · Méthodes
# =============================================================================================

M_BAL, M_DIC, M_NEW = 'la méthode de balayage', 'la méthode de dichotomie', 'la méthode de Newton'
M_TVI = 'le théorème des valeurs intermédiaires seul'
H_D1 = 'Balayage : on avance par petits pas ; dichotomie : on coupe en deux ; Newton : on suit' \
       ' une tangente.'
Q_D1 = r'On cherche une valeur approchée de la solution $\alpha$ de $f(x)=0$, où $f$ est continue' \
       r' et strictement croissante. Quelle méthode est décrite ?' '\n\n'
ajouter('D1-methode-balayage-dichotomie-newton', modele(
    'Méthode : balayage, dichotomie ou Newton ?', N_ENC, 'TCOMP-235', 2,
    [choix(Q_D1 + r'« On calcule $f(x)$ de $0{,}1$ en $0{,}1$ et on repère où le signe change, puis'
           r' on recommence au pas de $0{,}01$ sur l\'intervalle trouvé. »', M_BAL,
           [M_DIC, M_NEW, M_TVI],
           ['On avance à pas réguliers : c\'est le balayage. Chaque passage gagne une décimale.'],
           H_D1),
     choix(Q_D1 + r'« On calcule $f$ au milieu de l\'intervalle et on garde la moitié où $f$'
           r' change de signe ; on recommence. »', M_DIC, [M_BAL, M_NEW, M_TVI],
           ['On coupe l\'intervalle en deux à chaque étape : c\'est la dichotomie. L\'amplitude est'
            ' divisée par 2 à chaque fois.'], H_D1),
     choix(Q_D1 + r'« Depuis un point de la courbe, on suit la tangente jusqu\'à l\'axe des'
           r' abscisses, et on recommence depuis l\'abscisse obtenue. »', M_NEW,
           [M_BAL, M_DIC, M_TVI],
           ['On suit la tangente : c\'est la méthode de Newton, qui demande la dérivée de $f$ et'
            ' converge très vite.'], H_D1)],
    specs_choix(0, 'balayage', ['dichotomie', 'Newton', 'TVI'])
    + specs_choix(1, 'dichotomie', ['balayage', 'Newton', 'TVI'])
    + specs_choix(2, 'Newton', ['balayage', 'dichotomie', 'TVI']),
    'Reconnaître la méthode d\'approximation décrite : balayage, dichotomie, Newton', delay=45))

# =============================================================================================
# E. Fonction réciproque · Cours
# =============================================================================================

VERSO_E1 = [
    r'Si $f$ est **continue et strictement monotone** sur un intervalle $I$, chaque réel $y$ de'
    r' $f(I)$ a un seul antécédent $x$ dans $I$. On définit la **fonction réciproque** $g$ :'
    r' $g(y)=x\iff f(x)=y$.',
    r'Les courbes de $f$ et de $g$ sont **symétriques par rapport à la droite $y=x$** : le point'
    r' $(a\,;b)$ est sur la courbe de $f$ si et seulement si $(b\,;a)$ est sur celle de $g$.',
    r'Exemples : la fonction carré sur $\left[0\,;+\infty\right[$ a pour réciproque la racine'
    r' carrée ; la fonction exponentielle a pour réciproque la fonction logarithme népérien $\ln$.']
ajouter('E1-cours-carte-fonction-reciproque', modele(
    'Cours : la fonction réciproque et sa courbe', N_REC, 'TCOMP-223', 1,
    [carte_v('Qu\'est-ce que la fonction réciproque d\'une fonction continue et strictement'
             ' monotone ? Que dire des deux courbes ?', VERSO_E1,
             'g fait le chemin inverse de f.'),
     carte_v(r'Quelle est la fonction réciproque de $x\mapsto x^2$ sur $\left[0\,;+\infty\right[$ ?'
             r' Et celle de la fonction exponentielle ?', VERSO_E1,
             r'Cherche $x$ tel que $x^2=y$, puis tel que $\mathrm{e}^{x}=y$.')],
    [], 'Carte de cours : réciproque d\'une fonction continue strictement monotone, symétrie par'
    ' rapport à y = x, carré et racine carrée, exp et ln', cours=True, carte=True))

# =============================================================================================
# F. Dériver une composée · Cours et Méthodes
# =============================================================================================

VERSO_F1 = [
    r'$\left(f(ax+b)\right)\'=a\,f\'(ax+b)$ : par exemple $\left((3x-1)^4\right)\'=3\times'
    r' 4(3x-1)^3=12(3x-1)^3$.',
    r'$\left(\mathrm{e}^{u}\right)\'=u\'\,\mathrm{e}^{u}$ : par exemple'
    r' $\left(\mathrm{e}^{x^2}\right)\'=2x\,\mathrm{e}^{x^2}$.',
    r'$\left(u^2\right)\'=2u\'u$ : par exemple $\left((x^2+1)^2\right)\'=2\times 2x(x^2+1)'
    r'=4x(x^2+1)$.']
ajouter('F1-cours-carte-derivees-composees', modele(
    'Cours : dériver f(ax + b), eᵘ et u²', N_COMPO, 'TCOMP-228', 1,
    [carte_v(r'Donne les dérivées de $x\mapsto f(ax+b)$, de $x\mapsto\mathrm{e}^{u(x)}$ et de'
             r' $x\mapsto u(x)^2$.', VERSO_F1,
             'Dans les trois cas, la dérivée de la fonction « intérieure » apparaît en facteur.'),
     carte_v(r'Dérive $(3x-1)^4$, $\mathrm{e}^{x^2}$ et $(x^2+1)^2$.', VERSO_F1,
             'N\'oublie pas le facteur u′ (ou a).')],
    [], 'Carte de cours : (f(ax + b))′ = a f′(ax + b), (eᵘ)′ = u′eᵘ, (u²)′ = 2u′u, avec des'
    ' exemples', cours=True, carte=True))

H_F2 = 'La dérivée de la fonction intérieure apparaît toujours en facteur.'
ajouter('F2-cours-vrai-faux-derivees-composees', modele(
    'Vrai ou faux : dériver une composée', N_COMPO, 'TCOMP-228', 1,
    [vrai_faux(r'La dérivée de $x\mapsto\mathrm{e}^{3x}$ est $x\mapsto\mathrm{e}^{3x}$.', False,
               [r'Faux : $\left(\mathrm{e}^{u}\right)\'=u\'\mathrm{e}^{u}$ avec $u(x)=3x$, donc la'
                r' dérivée est $3\,\mathrm{e}^{3x}$.'], H_F2),
     vrai_faux(r'La dérivée de $x\mapsto(2x+1)^2$ est $x\mapsto 2(2x+1)$.', False,
               [r'Faux : $\left(u^2\right)\'=2u\'u$ avec $u\'(x)=2$, donc la dérivée est'
                r' $2\times2(2x+1)=4(2x+1)$.'], H_F2),
     vrai_faux(r'La dérivée de $x\mapsto\mathrm{e}^{x^2}$ est $x\mapsto 2x\,\mathrm{e}^{x^2}$.',
               True, [r'Vrai : $u(x)=x^2$, $u\'(x)=2x$, et $\left(\mathrm{e}^{u}\right)\'='
                      r'u\'\mathrm{e}^{u}=2x\,\mathrm{e}^{x^2}$.'], H_F2)],
    specs_vf(0, False) + specs_vf(1, False) + specs_vf(2, True),
    'Vrai ou faux : (e^(3x))′ ≠ e^(3x), ((2x + 1)²)′ ≠ 2(2x + 1), (e^(x²))′ = 2x e^(x²)',
    cours=True))

F_AFF = r'$\left(f(ax+b)\right)\'=a\,f\'(ax+b)$'
F_EXP = r'$\left(\mathrm{e}^{u}\right)\'=u\'\,\mathrm{e}^{u}$'
F_CAR = r'$\left(u^2\right)\'=2u\'u$'
F_PRO = r'$(uv)\'=u\'v+uv\'$'
F_QUO = r'$\left(\dfrac{u}{v}\right)\'=\dfrac{u\'v-uv\'}{v^2}$'
H_F3 = 'Regarde l\'opération faite en dernier quand on calcule f(x) : une puissance, une' \
       ' exponentielle, un produit, un quotient ?'
Q_F3 = 'Sans faire le calcul, quelle formule faut-il utiliser en premier pour dériver '


def f3(expr, bonne, autres, steps):
    return choix(Q_F3 + expr + ' ?', bonne, autres, steps, H_F3)


ajouter('F3-methode-quelle-formule-de-derivation', modele(
    'Méthode : quelle formule pour dériver cette fonction (composées) ?', N_OPS, 'TCOMP-229', 2,
    [f3(r'$f(x)=(2x-5)^3$', F_AFF, [F_EXP, F_PRO, F_QUO],
        [r'$f(x)=g(2x-5)$ avec $g(X)=X^3$ : $f\'(x)=2\times3(2x-5)^2=6(2x-5)^2$.']),
     f3(r'$f(x)=\mathrm{e}^{x^2-x}$', F_EXP, [F_AFF, F_CAR, F_PRO],
        [r'$f=\mathrm{e}^{u}$ avec $u(x)=x^2-x$ : $f\'(x)=(2x-1)\,\mathrm{e}^{x^2-x}$.']),
     f3(r'$f(x)=(x^2+3)^2$', F_CAR, [F_AFF, F_EXP, F_QUO],
        [r'$f=u^2$ avec $u(x)=x^2+3$ : $f\'(x)=2\times2x(x^2+3)=4x(x^2+3)$.']),
     f3(r'$f(x)=x\,\mathrm{e}^{x}$', F_PRO, [F_EXP, F_CAR, F_QUO],
        [r'$f=uv$ avec $u(x)=x$ et $v(x)=\mathrm{e}^{x}$ : $f\'(x)=\mathrm{e}^{x}+x\mathrm{e}^{x}'
         r'=(x+1)\mathrm{e}^{x}$.']),
     f3(r'$f(x)=\dfrac{\mathrm{e}^{x}}{x+1}$ (pour $x\neq-1$)', F_QUO, [F_EXP, F_PRO, F_AFF],
        [r'$f=\dfrac{u}{v}$ avec $u(x)=\mathrm{e}^{x}$ et $v(x)=x+1$ :'
         r' $f\'(x)=\dfrac{\mathrm{e}^{x}(x+1)-\mathrm{e}^{x}}{(x+1)^2}=\dfrac{x\,\mathrm{e}^{x}}'
         r'{(x+1)^2}$.'])],
    specs_choix(0, 'f(ax + b)', ['eᵘ', 'produit', 'quotient'])
    + specs_choix(1, 'eᵘ', ['f(ax + b)', 'u²', 'produit'])
    + specs_choix(2, 'u²', ['f(ax + b)', 'eᵘ', 'quotient'])
    + specs_choix(3, 'produit', ['eᵘ', 'u²', 'quotient'])
    + specs_choix(4, 'quotient', ['eᵘ', 'produit', 'f(ax + b)']),
    'Choisir la formule de dérivation sans calculer : f(ax + b), eᵘ, u², produit, quotient',
    delay=45))

# =============================================================================================
# G. Étudier une fonction · Applications
# =============================================================================================


def tableau_g(x0, s1, s2, lim_g, extr, lim_d, haut):
    """Tableau à compléter : x₀, signes de f′, limites, extremum et flèches (cases dans l'ordre
    de gauche à droite : x₀, signe, signe, limite en −∞, flèche, extremum, flèche, limite en +∞)."""
    bas_ou_haut = 'bottom' if not haut else 'top'
    bords = 'top' if not haut else 'bottom'
    return ('\n\n```variation\nvariable: x\ndomain: -inf, ?' + x0 + ', +inf\n\n'
            'sign: f\'(x)\n  -inf,' + x0 + ': ?' + s1 + '\n  ' + x0 + ': z\n  ' + x0
            + ',+inf: ?' + s2 + '\n\nvariation: f(x)\n  -inf: ?' + lim_g + ', ' + bords + '\n  '
            + x0 + ': ?' + extr + ', ' + bas_ou_haut + '\n  +inf: ?' + lim_d + ', ' + bords
            + '\n  -inf,' + x0 + ': ?flèche\n  ' + x0 + ',+inf: ?flèche\n```')


CASES_G = 8
H_G1 = r'Factorise $f\'(x)$ et cherche où elle change de signe ; pour les limites, une exponentielle' \
       r' $\mathrm{e}^{-X}$ tend vers $0$ quand $X$ tend vers $+\infty$.'
EXPR_G1 = r'\mathrm{e}^{x{{eval:-a;+}}}+\mathrm{e}^{ {{a}}-x}'
EXPR_G2 = r'{{c}}+{{k}}\,\mathrm{e}^{-\left(x{{eval:-a;+}}\right)^{2}}'
EXPR_G3 = r'{{c}}+\dfrac{ {{k}} }{x^{2}+1}'


def blanks_g(err_extr):
    b = [case('') for _ in range(CASES_G)]
    b[5] = case('', err_extr)
    return b


ajouter('G1-application-tableau-de-variation-complet', modele(
    'Dresser le tableau de variation complet, limites comprises (sans ln)', N_ETU, 'TCOMP-231', 2,
    [variation(r'Soit $f$ la fonction définie sur $\mathbb{R}$ par $f(x)=' + EXPR_G1 + r'$.'
               '\n\nÉtudie le signe de $f\'(x)$, puis complète le tableau de variation de $f$,'
               ' limites comprises.' + tableau_g('{{a}}', '-', '+', '+inf', '2', '+inf', False),
               blanks_g([erreur('1', r'En $x={{a}}$, les deux exponentielles valent'
                                     r' $\mathrm{e}^{0}=1$ : $f({{a}})=1+1$.', 'Une seule'
                                     ' exponentielle')]),
               [r'$f\'(x)=\mathrm{e}^{x{{eval:-a;+}}}-\mathrm{e}^{ {{a}}-x}$ ; $f\'(x)>0\iff'
                r'\mathrm{e}^{x{{eval:-a;+}}}>\mathrm{e}^{ {{a}}-x}\iff x{{eval:-a;+}}>{{a}}-x'
                r'\iff x>{{a}}$ : $f$ décroît puis croît, minimum'
                r' $f({{a}})=\textcolor{{{color:primary.0}}}{2}$.',
                r'En $+\infty$ comme en $-\infty$, l\'une des deux exponentielles tend vers'
                r' $+\infty$ et l\'autre vers $0$ : $f(x)$ tend vers'
                r' $\textcolor{{{color:primary.0}}}{+\infty}$.'],
               H_G1, [var('a', '-3..3')], ['a != 0']),
     variation(r'Soit $f$ la fonction définie sur $\mathbb{R}$ par $f(x)=' + EXPR_G2 + r'$.'
               '\n\nÉtudie le signe de $f\'(x)$, puis complète le tableau de variation de $f$,'
               ' limites comprises.' + tableau_g('{{a}}', '+', '-', '{{c}}', '{{eval:c+k}}',
                                                  '{{c}}', True),
               blanks_g([erreur('{{k}}', r'$f({{a}})={{c}}+{{k}}\,\mathrm{e}^{0}$ : n\'oublie pas'
                                         r' la constante ${{c}}$.', 'Constante oubliée')]),
               [r'$f\'(x)={{k}}\times\left(-2(x{{eval:-a;+}})\right)\mathrm{e}^{-\left(x'
                r'{{eval:-a;+}}\right)^{2}}$ ; l\'exponentielle est positive, donc $f\'(x)$ a le'
                r' signe de $-(x{{eval:-a;+}})$ : positive avant ${{a}}$, négative après.',
                r'Maximum $f({{a}})={{c}}+{{k}}=\textcolor{{{color:primary.0}}}{ {{eval:c+k}} }$.',
                r'En $\pm\infty$, $\left(x{{eval:-a;+}}\right)^2$ tend vers $+\infty$, donc'
                r' $\mathrm{e}^{-\left(x{{eval:-a;+}}\right)^{2}}$ tend vers $0$ : $f(x)$ tend vers'
                r' $\textcolor{{{color:primary.0}}}{ {{c}} }$.'],
               H_G1, [var('a', '-3..3'), var('c', '1..4'), var('k', '2..5')], ['a != 0']),
     variation(r'Soit $f$ la fonction définie sur $\mathbb{R}$ par $f(x)=' + EXPR_G3 + r'$.'
               '\n\nÉtudie le signe de $f\'(x)$, puis complète le tableau de variation de $f$,'
               ' limites comprises.' + tableau_g('0', '+', '-', '{{c}}', '{{eval:c+k}}', '{{c}}',
                                                  True),
               blanks_g([erreur('{{k}}', r'$f(0)={{c}}+\dfrac{ {{k}} }{0+1}$ : n\'oublie pas la'
                                         r' constante ${{c}}$.', 'Constante oubliée')]),
               [r'$f\'(x)=-\dfrac{ {{eval:2*k}}x}{\left(x^2+1\right)^2}$ a le signe de $-x$ :'
                r' positive avant $0$, négative après.',
                r'Maximum $f(0)={{c}}+{{k}}=\textcolor{{{color:primary.0}}}{ {{eval:c+k}} }$.',
                r'En $\pm\infty$, $x^2+1$ tend vers $+\infty$, donc $\dfrac{ {{k}} }{x^2+1}$ tend'
                r' vers $0$ : $f(x)$ tend vers $\textcolor{{{color:primary.0}}}{ {{c}} }$.'],
               r'Dérive $\dfrac{1}{v}$ : $\left(\dfrac{1}{v}\right)\'=-\dfrac{v\'}{v^2}$.',
               [var('c', '1..4'), var('k', '2..6')])],
    [spec('e^{x−1} + e^{1−x}', 0, ['1', '-', '+', '+\\infty', '↘', '2', '↗', '+\\infty'],
          'correct', {'a': 1}),
     spec('Une seule exponentielle en a', 0,
          ['1', '-', '+', '+\\infty', '↘', '1', '↗', '+\\infty'], 'incorrect', {'a': 1},
          message=r'En $x = 1$, les deux exponentielles valent $\mathrm{e}^{0}=1$ : $f\left( 1 \right) = 1 + 1$.'),
     spec('Limite 0 en −∞', 0, ['1', '-', '+', '0', '↘', '2', '↗', '+\\infty'], 'incorrect',
          {'a': 1}),
     spec('3 + 2e^{−(x+2)²}', 1, ['-2', '+', '-', '3', '↗', '5', '↘', '3'], 'correct',
          {'a': -2, 'c': 3, 'k': 2}),
     spec('Signes échangés', 1, ['-2', '-', '+', '3', '↗', '5', '↘', '3'], 'incorrect',
          {'a': -2, 'c': 3, 'k': 2}),
     spec('Constante oubliée', 1, ['-2', '+', '-', '3', '↗', '2', '↘', '3'], 'incorrect',
          {'a': -2, 'c': 3, 'k': 2},
          message=r'$f(-2)=3+2\,\mathrm{e}^{0}$ : n\'oublie pas la constante $3$.'),
     spec('1 + 4/(x² + 1)', 2, ['0', '+', '-', '1', '↗', '5', '↘', '1'], 'correct',
          {'c': 1, 'k': 4}),
     spec('Limite +∞', 2, ['0', '+', '-', '+\\infty', '↗', '5', '↘', '+\\infty'], 'incorrect',
          {'c': 1, 'k': 4})],
    'Tableau de variation complet (x₀, signes de f′, limites, extremum, flèches) de e^(x − a) +'
    ' e^(a − x), c + k e^(−(x − a)²), c + k/(x² + 1) : aucune forme indéterminée, sans ln',
    delay=180))

# =============================================================================================
# H. Équations et inéquations avec exp
# =============================================================================================

H_H1 = 'Commence par écrire chaque membre sous la forme d\'une seule exponentielle.'
ajouter('H1-methode-resoudre-avec-l-equation-fonctionnelle', modele(
    'Méthode : résoudre avec l\'équation fonctionnelle de l\'exponentielle (étapes)', N_EQ,
    'TCOMP-237', 2,
    [ranger(r'On veut résoudre l\'équation $\mathrm{e}^{2x}\times\mathrm{e}^{3}=\mathrm{e}^{x+1}$.'
            r' Remets les étapes dans l\'ordre.',
            [r'Regrouper le membre de gauche avec $\mathrm{e}^{a}\times\mathrm{e}^{b}=\mathrm{e}^{a+b}$'
             r' : $\mathrm{e}^{2x+3}$.',
             r'Écrire l\'équation sous la forme $\mathrm{e}^{A}=\mathrm{e}^{B}$ :'
             r' $\mathrm{e}^{2x+3}=\mathrm{e}^{x+1}$.',
             r'Utiliser $\mathrm{e}^{A}=\mathrm{e}^{B}\iff A=B$ : $2x+3=x+1$.',
             r'Résoudre l\'équation du premier degré : $x=-2$.'],
            [r'$\mathrm{e}^{2x+3}=\mathrm{e}^{x+1}\iff 2x+3=x+1\iff x=-2$.'], H_H1),
     ranger(r'On veut résoudre l\'inéquation $\dfrac{\mathrm{e}^{x}}{\mathrm{e}^{1-x}}\leqslant'
            r'\mathrm{e}^{3}$. Remets les étapes dans l\'ordre.',
            [r'Regrouper le membre de gauche avec $\dfrac{\mathrm{e}^{a}}{\mathrm{e}^{b}}='
             r'\mathrm{e}^{a-b}$ : $\mathrm{e}^{2x-1}$.',
             r'Écrire l\'inéquation sous la forme $\mathrm{e}^{A}\leqslant\mathrm{e}^{B}$ :'
             r' $\mathrm{e}^{2x-1}\leqslant\mathrm{e}^{3}$.',
             r'Utiliser $\mathrm{e}^{A}\leqslant\mathrm{e}^{B}\iff A\leqslant B$ (exp est'
             r' strictement croissante) : $2x-1\leqslant 3$.',
             r'Résoudre et écrire l\'ensemble des solutions : $S=\left]-\infty\,;2\right]$.'],
            [r'$\mathrm{e}^{2x-1}\leqslant\mathrm{e}^{3}\iff 2x-1\leqslant3\iff x\leqslant2$.'],
            H_H1)],
    specs_ranger(0, ORDRES['H1-0']) + specs_ranger(1, ORDRES['H1-1']),
    'Ranger les étapes : regrouper avec l\'équation fonctionnelle, e^A = e^B (ou ⩽), comparer les'
    ' exposants, résoudre', delay=60))

H_H2 = 'Écris chaque membre sous la forme d\'une seule exponentielle, puis compare les exposants.'
ajouter('H2-application-equation-apres-transformation', modele(
    'Résoudre une équation exponentielle après transformation', N_EQ, 'TCOMP-237', 2,
    [variation(r'Résous dans $\mathbb{R}$ l\'équation $\mathrm{e}^{2x}\times\mathrm{e}^{ {{a}} }='
               r'\mathrm{e}^{x{{b;+}}}$.' '\n\n$x=?$',
               [case('{{eval:b-a}}', [erreur('{{eval:b+a}}', r'$\mathrm{e}^{2x}\times\mathrm{e}^{'
                                             r' {{a}} }=\mathrm{e}^{2x{{a;+}}}$ : vérifie le signe'
                                             r' en passant ${{a}}$ de l\'autre côté.',
                                             'Signe de a')])],
               [r'$\mathrm{e}^{2x}\times\mathrm{e}^{ {{a}} }=\mathrm{e}^{2x{{a;+}}}$, donc'
                r' l\'équation s\'écrit $\mathrm{e}^{2x{{a;+}}}=\mathrm{e}^{x{{b;+}}}$.',
                r'$2x{{a;+}}=x{{b;+}}\iff x=\textcolor{{{color:primary.0}}}{ {{eval:b-a}} }$.'],
               H_H2, [var('a', '1..6;±'), var('b', '1..6;±')], ['a != b']),
     variation(r'Résous dans $\mathbb{R}$ l\'équation $\dfrac{\mathrm{e}^{x}}{\mathrm{e}^{ {{c}}-x}}='
               r'\mathrm{e}^{ {{d}} }$.' '\n\n$x=?$',
               [dict(case('{{eval:(c+d)/2}}', [erreur('{{eval:d-c}}', r'$\dfrac{\mathrm{e}^{x}}'
                                              r'{\mathrm{e}^{ {{c}}-x}}=\mathrm{e}^{x-({{c}}-x)}'
                                              r'=\mathrm{e}^{2x-{{c}}}$ : le $-x$ change de signe.',
                                              'x oublié au dénominateur')]),
                     acceptDecimal=True)],
               [r'$\dfrac{\mathrm{e}^{x}}{\mathrm{e}^{ {{c}}-x}}=\mathrm{e}^{x-({{c}}-x)}='
                r'\mathrm{e}^{2x-{{c}}}$.',
                r'$2x-{{c}}={{d}}\iff x=\textcolor{{{color:primary.0}}}{ {{eval:(c+d)/2}} }$.'],
               H_H2, [var('c', '1..7'), var('d', '1..7')], []),
     variation(r'Résous dans $\mathbb{R}$ l\'équation $\left(\mathrm{e}^{x}\right)^{ {{n}} }='
               r'\mathrm{e}^{x{{b;+}}}$.' '\n\n$x=?$',
               [dict(case('{{eval:b/(n-1)}}', [erreur('{{b}}', r'$\left(\mathrm{e}^{x}\right)^{'
                                              r' {{n}} }=\mathrm{e}^{ {{n}}x}$, pas'
                                              r' $\mathrm{e}^{x}$.', 'Puissance oubliée')]),
                     acceptDecimal=True)],
               [r'$\left(\mathrm{e}^{x}\right)^{ {{n}} }=\mathrm{e}^{ {{n}}x}$, donc'
                r' ${{n}}x=x{{b;+}}$.',
                r'${{eval:n-1}}x={{b}}\iff x=\textcolor{{{color:primary.0}}}{ {{eval:b/(n-1)}} }$.'],
               H_H2, [var('n', '2..4'), var('b', '1..9;±')], [])],
    [spec('e^{2x}e^{3} = e^{x+5} : x = 2', 0, ['2'], 'correct', {'a': 3, 'b': 5}),
     spec('Signe de a', 0, ['8'], 'incorrect', {'a': 3, 'b': 5},
          message=r'$\mathrm{e}^{2x}\times\mathrm{e}^{ 3 }=\mathrm{e}^{2x+3}$ : vérifie le signe en passant $3$ de l\'autre côté.'),
     spec('e^x/e^{3−x} = e^4 : x = 7/2', 1, ['\\frac{7}{2}'], 'correct', {'c': 3, 'd': 4}),
     spec('décimal 3,5 accepté', 1, ['3{,}5'], 'correct', {'c': 3, 'd': 4}),
     spec('x oublié au dénominateur', 1, ['1'], 'incorrect', {'c': 3, 'd': 4},
          message=r'$\dfrac{\mathrm{e}^{x}}{\mathrm{e}^{ 3-x}}=\mathrm{e}^{x-(3-x)}=\mathrm{e}^{2x-3}$ : le $-x$ change de signe.'),
     spec('(e^x)^3 = e^{x+4} : x = 2', 2, ['2'], 'correct', {'n': 3, 'b': 4}),
     spec('Puissance oubliée', 2, ['4'], 'incorrect', {'n': 3, 'b': 4},
          message=r'$\left(\mathrm{e}^{x}\right)^{ 3 }=\mathrm{e}^{ 3x}$, pas $\mathrm{e}^{x}$.')],
    'Équation e^(2x)·e^a = e^(x+b), e^x/e^(c−x) = e^d, (e^x)^n = e^(x+b) : regrouper avec'
    ' l\'équation fonctionnelle, puis comparer les exposants (sans ln)', delay=90))

ajouter('H3-application-inequation-apres-transformation', modele(
    'Résoudre une inéquation exponentielle après transformation', N_EQ, 'TCOMP-344', 2,
    [variation(r'Résous dans $\mathbb{R}$ l\'inéquation $\mathrm{e}^{3x}\times\mathrm{e}^{-{{a}}}'
               r'\geqslant\mathrm{e}^{x{{b;+}}}$.' '\n\nL\'ensemble des solutions est $S=?$.',
               [case(r'[{{eval:(a+b)/2}};+\infty[')],
               [r'$\mathrm{e}^{3x}\times\mathrm{e}^{-{{a}}}=\mathrm{e}^{3x-{{a}}}$ ; exp est'
                r' strictement croissante : $3x-{{a}}\geqslant x{{b;+}}\iff 2x\geqslant'
                r' {{eval:a+b}}$.',
                r'$S=\textcolor{{{color:primary.0}}}{\left[{{eval:(a+b)/2}}\,;+\infty\right[}$.'],
               H_H2, [var('a', '1..6'), var('b', '1..6;±')], ['a+b != 0']),
     variation(r'Résous dans $\mathbb{R}$ l\'inéquation $\dfrac{\mathrm{e}^{x}}{\mathrm{e}^{ {{c}}-x}}'
               r'<1$.' '\n\nL\'ensemble des solutions est $S=?$.',
               [case(r']-\infty;{{eval:c/2}}[')],
               [r'$1=\mathrm{e}^{0}$ et $\dfrac{\mathrm{e}^{x}}{\mathrm{e}^{ {{c}}-x}}='
                r'\mathrm{e}^{2x{{eval:-c;+}}}$ : $2x{{eval:-c;+}}<0\iff x<\dfrac{ {{c}} }{2}$.',
                r'$S=\textcolor{{{color:primary.0}}}{\left]-\infty\,;{{eval:c/2}}\right[}$.'],
               r'Écris $1$ sous la forme $\mathrm{e}^{0}$.', [var('c', '1..7;±')], [])],
    [spec('e^{3x}e^{−2} ⩾ e^{x+4} : [3 ; +∞[', 0, ['[3;+\\infty['], 'correct',
          {'a': 2, 'b': 4}),
     spec('Mauvais sens', 0, [']-\\infty;3]'], 'incorrect', {'a': 2, 'b': 4}),
     spec('Borne exclue à tort', 0, [']3;+\\infty['], 'incorrect', {'a': 2, 'b': 4}),
     spec('e^x/e^{3−x} < 1 : ]−∞ ; 3/2[', 1, [']-\\infty;\\frac{3}{2}['], 'correct', {'c': 3}),
     spec('Borne incluse à tort', 1, [']-\\infty;\\frac{3}{2}]'], 'incorrect', {'c': 3}),
     spec('Mauvais sens', 1, [']\\frac{3}{2};+\\infty['], 'incorrect', {'c': 3})],
    'Inéquation e^(3x)·e^(−a) ⩾ e^(x+b), e^x/e^(c−x) < 1 : regrouper, comparer les exposants'
    ' (exp croissante), intervalle (sans ln)', delay=90,
    shared={'blankDefaults': {'answerKind': 'intervalles'}}))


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
