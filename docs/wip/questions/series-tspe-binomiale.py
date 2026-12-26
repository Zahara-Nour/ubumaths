"""Écrit les 9 modèles neufs du chantier series-tspe-binomiale (Terminale spécialité, « Loi binomiale ») dans
scripts/questions/tspe-series-binomiale/.

Phase 0 validée par David le 2026-12-14 : docs/archive/wip/series-tspe-binomiale-progress.md, section « Lot des modèles :
phase 0 », N1 à N9.

Formes : Cours = cartes (`courseCard`) et vrai/faux ; Méthodes = choix simple de la démarche, sans calcul ;
Problèmes = cases, trois erreurs prévues par case, puis un choix. Les cases choix et vrai/faux n'ont pas d'erreur
prévue : le piège de chaque option est dit dans la correction. Un coup de pouce par variation.

Usage : python3 docs/wip/questions/series-tspe-binomiale.py scripts/questions/tspe-series-binomiale
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

# ---------------------------------------------------------------------------------------------
# Briques (comme docs/wip/questions/series-tcomp-binomiale.py)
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


N_EI = 'Probabilités > Probabilités conditionnelles > épreuves indépendantes successives'
N_PC = 'Probabilités > Probabilités conditionnelles'
N_BER = 'Probabilités > Loi binomiale > schéma de Bernoulli'
N_EXPR = 'Probabilités > Loi binomiale > expression de la loi'
N_IF = 'Probabilités > Loi binomiale > intervalle de fluctuation'

MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


P0 = r'\textcolor{{{color:primary.0}}}{'

# =============================================================================================
# Partie 1 — Successions d'épreuves
# =============================================================================================

VERSO_N1 = [
    r'Une **succession de $n$ épreuves indépendantes** : le résultat d\'une épreuve ne change pas les'
    r' probabilités des suivantes (lancers de dés ou de pièces, tirages **avec remise**).',
    r'Une issue est une **liste** $(x_1, x_2, \ldots, x_n)$ : l\'univers est le produit cartésien'
    r' $\Omega_1\times\Omega_2\times\cdots\times\Omega_n$.',
    r'La probabilité d\'une liste est le **produit** des probabilités de ses composantes :'
    r' $P\big((x_1, \ldots, x_n)\big)=P(x_1)\times P(x_2)\times\cdots\times P(x_n)$.',
    r'Exemple : on lance un dé puis une pièce équilibrés : $P\big((6, \text{pile})\big)='
    r'\dfrac{1}{6}\times\dfrac{1}{2}=\dfrac{1}{12}$.']
ajouter('N1-cours-carte-succession-epreuves-independantes', modele(
    'Cours : succession d\'épreuves indépendantes', N_EI, 'TSPE-501', 1,
    [carte_v('Qu\'est-ce qu\'une succession d\'épreuves indépendantes ? Quel est son univers ? Comment'
             ' calcule-t-on la probabilité d\'une issue ?', VERSO_N1,
             'Une issue est une liste de résultats.'),
     carte_v(r'On lance un dé équilibré puis une pièce équilibrée. Quelle est la probabilité de'
             r' l\'issue $(6, \text{pile})$ ? Pourquoi ?', VERSO_N1,
             'Le dé ne change rien à la pièce.')],
    [], 'Carte de cours : épreuves indépendantes, univers produit cartésien, probabilité d\'une liste'
    ' = produit des probabilités, exemple dé puis pièce', cours=True, carte=True))

H_N2 = 'Une issue est une liste ; des épreuves sont indépendantes si chacune se déroule de la même façon' \
    ' quel que soit le résultat des autres.'
ajouter('N2-cours-vrai-faux-epreuves-independantes', modele(
    'Épreuves indépendantes : vrai ou faux ?', N_EI, 'TSPE-612', 1,
    [vrai_faux(r'On lance un dé à six faces, puis une pièce. L\'univers de cette succession est le'
               r' produit cartésien $\{1, 2, 3, 4, 5, 6\}\times\{\text{P}, \text{F}\}$, qui a $12$'
               r' issues.', True,
               [r'Une issue est un couple (numéro, côté) : $6\times2=12$ couples.'], H_N2),
     vrai_faux(r'Une urne contient $3$ boules rouges et $2$ boules noires. On tire une boule, **sans la'
               r' remettre**, puis une deuxième. Ces deux tirages sont des épreuves indépendantes.',
               False,
               [r'Sans remise, la composition de l\'urne change : la probabilité de tirer rouge au'
                r' second tirage dépend du premier ($\dfrac{2}{4}$ ou $\dfrac{3}{4}$). Les tirages ne'
                r' sont pas indépendants.'], H_N2),
     vrai_faux(r'On lance trois fois une pièce équilibrée. La probabilité de l\'issue'
               r' $(\text{P}, \text{F}, \text{P})$ est $\dfrac{1}{8}$.', True,
               [r'Les lancers sont indépendants : $\dfrac{1}{2}\times\dfrac{1}{2}\times\dfrac{1}{2}='
                r'\dfrac{1}{8}$. On multiplie, on n\'ajoute pas.'], H_N2),
     vrai_faux(r'On lance deux fois un dé à six faces. L\'univers'
               r' $\{1, \ldots, 6\}\times\{1, \ldots, 6\}$ a $12$ issues.', False,
               [r'Le produit cartésien de deux ensembles de $6$ éléments a $6\times6=36$ couples, pas'
                r' $6+6=12$.'], H_N2)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : univers produit cartésien (12 issues, 36 et non 12), tirages sans remise non'
    ' indépendants, probabilité d\'une liste = produit', cours=True, delay=30))

O_PROD = r'le produit le long du chemin : $P(A)\times P_A(B)$'
O_TOT = (r'la formule des probabilités totales : $P(A)\times P_A(B)+P(\overline{A})\times'
         r' P_{\overline{A}}(B)$')
O_QUOT = r'le quotient $\dfrac{P(A\cap B)}{P(B)}$'
O_SOMME = r'la somme $P(A)+P_A(B)$'
O_LUE = r'aucun calcul : c\'est $P_A(B)$, lue sur l\'arbre'
H_N3 = 'Repère d\'abord ce que l\'on cherche : une intersection, une probabilité « seule », une' \
    ' probabilité sachant, une liste de résultats ?'
Q_N3 = 'Sans faire le calcul, quelle formule donne '
ajouter('N3-methode-quel-calcul-succession', modele(
    'Méthode : quel calcul pour une succession d\'épreuves ?', N_PC, 'TSPE-507', 2,
    [choix(r'Une épreuve donne $A$ ou $\overline{A}$, puis une seconde donne $B$ ou $\overline{B}$. On'
           r' connaît $P(A)$ et $P_A(B)$.' '\n\n' + Q_N3 + r'$P(A\cap B)$ ?', O_PROD,
           [O_TOT, O_QUOT, O_SOMME],
           [r'$A\cap B$ est **un** chemin de l\'arbre : on multiplie les probabilités le long de ce'
            r' chemin, $P(A\cap B)=P(A)\times P_A(B)$.',
            r'La formule des probabilités totales donnerait $P(B)$, qui additionne **deux** chemins.'],
           H_N3),
     choix(r'Une épreuve donne $A$ ou $\overline{A}$, puis une seconde donne $B$ ou $\overline{B}$. On'
           r' connaît $P(A)$, $P_A(B)$ et $P_{\overline{A}}(B)$.' '\n\n' + Q_N3 + r'$P(B)$ ?', O_TOT,
           [O_PROD, O_QUOT, r'la somme $P_A(B)+P_{\overline{A}}(B)$'],
           [r'$B$ est atteint par deux chemins, $A\cap B$ et $\overline{A}\cap B$ : on additionne'
            r' leurs probabilités.',
            r'$P_A(B)+P_{\overline{A}}(B)$ oublie les poids $P(A)$ et $P(\overline{A})$ des premières'
            r' branches.'], H_N3),
     choix(r'Une épreuve donne $A$ ou $\overline{A}$, puis une seconde donne $B$ ou $\overline{B}$. On'
           r' a déjà calculé $P(A\cap B)$ et $P(B)$.' '\n\n' + Q_N3 + r'$P_B(A)$ ?', O_QUOT,
           [O_LUE, O_PROD, O_TOT],
           [r'Par définition, $P_B(A)=\dfrac{P(A\cap B)}{P(B)}$.',
            r'L\'arbre donne $P_A(B)$, pas $P_B(A)$ : ce n\'est pas la même probabilité.'], H_N3),
     choix(r'On lance trois fois un dé équilibré.' '\n\n' + Q_N3 + r'la probabilité d\'obtenir'
           r' $6$, puis $6$, puis un numéro différent de $6$ ?',
           r'le produit $\dfrac{1}{6}\times\dfrac{1}{6}\times\dfrac{5}{6}$',
           [r'la somme $\dfrac{1}{6}+\dfrac{1}{6}+\dfrac{5}{6}$',
            r'la formule des probabilités totales',
            r'$\dfrac{1}{216}$ : il y a $216$ listes et c\'en est une'],
           [r'Les lancers sont indépendants : la probabilité de la liste $(6, 6, \overline{6})$ est le'
            r' produit des probabilités de ses composantes.',
            r'Les $216$ listes ne sont pas équiprobables quand on regroupe « différent de $6$ » :'
            r' cette issue en contient $5$.'], H_N3)],
    specs_choix(0, 'produit', ['totales', 'quotient', 'somme'])
    + specs_choix(1, 'totales', ['produit', 'quotient', 'somme des conditionnelles'])
    + specs_choix(2, 'quotient', ['lue', 'produit', 'totales'])
    + specs_choix(3, 'produit indépendant', ['somme', 'totales', '1/216']),
    'Choisir la formule sans calculer : P(A ∩ B) produit, P(B) probabilités totales, P_B(A) quotient,'
    ' liste de résultats indépendants = produit', delay=45))

VERSO_N4 = [
    r'Quand une épreuve **dépend** de la précédente (tirages sans remise, choix d\'une urne puis'
    r' tirage…), on représente la succession par un **arbre pondéré** : sur la seconde branche, on'
    r' écrit la probabilité **conditionnelle** $P_A(B)$.',
    r'La somme des probabilités des branches qui partent d\'un même nœud vaut $1$.',
    r'**Produit** : la probabilité d\'un chemin est le produit des probabilités de ses branches,'
    r' $P(A\cap B)=P(A)\times P_A(B)$.',
    r'**Probabilités totales** : si $A$ et $\overline{A}$ partagent l\'univers,'
    r' $P(B)=P(A\cap B)+P(\overline{A}\cap B)=P(A)P_A(B)+P(\overline{A})P_{\overline{A}}(B)$.']
ajouter('N4-cours-carte-epreuves-quelconques', modele(
    'Cours : succession de deux ou trois épreuves quelconques', N_EI, 'TSPE-615', 1,
    [carte_v('Comment représente-t-on une succession d\'épreuves qui ne sont pas indépendantes ? Comment'
             ' calcule-t-on la probabilité d\'un chemin, puis d\'un événement atteint par plusieurs'
             ' chemins ?', VERSO_N4, 'Pense à l\'arbre pondéré.'),
     carte_v(r'On tire deux boules sans remise. Que met-on sur les branches du second tirage ?'
             r' Comment obtient-on $P(B)$, où $B$ est « la seconde boule est rouge » ?', VERSO_N4,
             'Le second tirage dépend du premier.')],
    [], 'Carte de cours : arbre pondéré d\'épreuves non indépendantes, probabilités conditionnelles sur'
    ' les branches, produit le long d\'un chemin, probabilités totales', cours=True, carte=True))

# =============================================================================================
# Partie 2 — Schéma de Bernoulli et loi binomiale
# =============================================================================================

VERSO_N5 = [
    r'Une **épreuve de Bernoulli** a deux issues : le succès, de probabilité $p$, et l\'échec, de'
    r' probabilité $1-p$.',
    r'La variable qui vaut $1$ en cas de succès et $0$ sinon suit la **loi de Bernoulli de'
    r' paramètre $p$** : $P(X=1)=p$, $P(X=0)=1-p$.',
    r'Un **schéma de Bernoulli** de paramètres $n$ et $p$ est la répétition de $n$ épreuves de'
    r' Bernoulli **identiques et indépendantes**, de même paramètre $p$.',
    r'Exemple : lancer $10$ fois un dé et noter à chaque fois « $6$ » ou « pas $6$ » est un schéma'
    r' de Bernoulli de paramètres $10$ et $\dfrac{1}{6}$.']
ajouter('N5-cours-carte-schema-de-bernoulli', modele(
    'Cours : épreuve, loi et schéma de Bernoulli', N_BER, 'TSPE-503', 1,
    [carte_v('Qu\'est-ce qu\'une épreuve de Bernoulli, la loi de Bernoulli de paramètre p, un schéma de'
             ' Bernoulli de paramètres n et p ?', VERSO_N5, 'Deux issues seulement : succès ou échec.'),
     carte_v(r'On lance $10$ fois un dé équilibré et on regarde à chaque lancer si l\'on obtient $6$.'
             r' Pourquoi est-ce un schéma de Bernoulli ? De quels paramètres ?', VERSO_N5,
             'Une épreuve à deux issues, répétée à l\'identique.')],
    [], 'Carte de cours : épreuve de Bernoulli, loi de Bernoulli de paramètre p, schéma de Bernoulli'
    ' (n épreuves identiques et indépendantes), exemple du dé', cours=True, carte=True))

VERSO_N6 = [
    r'Dans un schéma de Bernoulli de paramètres $n$ et $p$, le **nombre de succès** $X$ suit la'
    r' **loi binomiale** $\mathcal{B}(n\,;p)$ : il prend les valeurs $0$, $1$, …, $n$.',
    r'Pour $k$ de $0$ à $n$ : $P(X=k)=\dbinom{n}{k}p^k(1-p)^{n-k}$.',
    r'$\dbinom{n}{k}$ compte les chemins de l\'arbre qui ont exactement $k$ succès ; chacun a la'
    r' probabilité $p^k(1-p)^{n-k}$ ($k$ succès et $n-k$ échecs).',
    r'Exemple : $X\sim\mathcal{B}(4\,;0{,}5)$, $P(X=2)=\dbinom{4}{2}\times0{,}5^2\times0{,}5^2='
    r'\dfrac{6}{16}=0{,}375$.']
ajouter('N6-cours-carte-loi-binomiale', modele(
    'Cours : la loi binomiale B(n ; p) et ses probabilités', N_EXPR, 'TSPE-614', 1,
    [carte_v(r'Que compte une variable de loi $\mathcal{B}(n\,;p)$ ? Que vaut $P(X=k)$ ?', VERSO_N6,
             'Elle compte des succès.'),
     carte_v(r'Pourquoi $P(X=k)=\dbinom{n}{k}p^k(1-p)^{n-k}$ ? D\'où vient le coefficient'
             r' $\dbinom{n}{k}$ ?', VERSO_N6,
             r'Compte les chemins à $k$ succès, puis la probabilité d\'un de ces chemins.')],
    [], 'Carte de cours : X ~ B(n ; p) compte les succès, P(X = k) = (n k) p^k (1 − p)^(n − k), sens'
    ' du coefficient binomial, exemple B(4 ; 0,5)', cours=True, carte=True))

H_N7 = r'$X$ ne prend que des valeurs entières : « $X<5$ », c\'est « $X\leqslant4$ ».'
INTRO_N7 = r'$X$ suit la loi binomiale $\mathcal{B}(20\,;0{,}3)$. '
ajouter('N7-cours-vrai-faux-probabilites-cumulees', modele(
    'Probabilités cumulées d\'une loi binomiale : vrai ou faux ?', N_EXPR, 'TSPE-619', 1,
    [vrai_faux(INTRO_N7 + r'$P(X<5)=P(X\leqslant4)$.', True,
               [r'$X$ est entier : $X<5$ signifie $X\in\{0, 1, 2, 3, 4\}$, c\'est-à-dire'
                r' $X\leqslant4$.'], H_N7),
     vrai_faux(INTRO_N7 + r'$P(X\geqslant5)=1-P(X\leqslant5)$.', False,
               [r'Le contraire de $X\geqslant5$ est $X\leqslant4$ : $P(X\geqslant5)=1-P(X\leqslant4)$.',
                r'Avec $1-P(X\leqslant5)$, on retire aussi $P(X=5)$, qui fait partie de'
                r' l\'événement.'], H_N7),
     vrai_faux(INTRO_N7 + r'$P(X>5)=1-P(X\leqslant5)$.', True,
               [r'Le contraire de $X>5$ est $X\leqslant5$.'], H_N7),
     vrai_faux(INTRO_N7 + r'$P(3\leqslant X\leqslant7)=P(X\leqslant7)-P(X\leqslant3)$.', False,
               [r'$P(X\leqslant7)-P(X\leqslant3)$ retire aussi $P(X=3)$ : c\'est $P(4\leqslant X'
                r'\leqslant7)$.',
                r'$P(3\leqslant X\leqslant7)=P(X\leqslant7)-P(X\leqslant2)$.'], H_N7)],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : P(X < k) = P(X ⩽ k − 1), P(X ⩾ k) = 1 − P(X ⩽ k − 1) (et non k), P(X > k)'
    ' = 1 − P(X ⩽ k), P(a ⩽ X ⩽ b) = P(X ⩽ b) − P(X ⩽ a − 1)', cours=True, delay=30))

D_INEQ = (r'résoudre l\'inéquation $1-(1-p)^n\geqslant0{,}99$ d\'inconnue $n$ (logarithme, ou'
          r' table de valeurs de $n$)')
D_CUM = (r'calculer les probabilités cumulées $P(X\leqslant k)$ pour $k=0, 1, 2, \ldots$ et prendre'
         r' le premier $k$ où elle atteint $0{,}95$')
D_INT = (r'chercher le plus petit $a$ tel que $P(X\leqslant a)>0{,}025$, puis le plus petit $b$ tel'
         r' que $P(X\leqslant b)\geqslant0{,}975$')
D_MAX = r'calculer $P(X=k)$ pour chaque $k$ et prendre le $k$ où elle est la plus grande'
D_UN = r'calculer $P(X=k)$ seulement, pour le $k$ cherché'
H_N8 = 'Que cherche-t-on : un nombre d\'épreuves n, une valeur k, ou un intervalle [a ; b] ?'
Q_N8 = '\n\nSans faire le calcul, quelle démarche faut-il suivre ?'
ajouter('N8-methode-quelle-demarche-seuil-intervalle', modele(
    'Méthode : seuil ou intervalle, quelle démarche pour une loi binomiale ?', N_IF, 'TSPE-511', 2,
    [choix(r'Un tireur atteint sa cible avec la probabilité $p=0{,}2$ à chaque tir, les tirs étant'
           r' indépendants. Combien de tirs faut-il au minimum pour atteindre la cible **au moins une'
           r' fois** avec une probabilité d\'au moins $0{,}99$ ?' + Q_N8, D_INEQ,
           [D_CUM, D_INT, D_MAX],
           [r'L\'inconnue est le nombre $n$ de tirs. « Au moins une fois » a pour contraire'
            r' « jamais » : $P(X\geqslant1)=1-0{,}8^n$, et on résout $1-0{,}8^n\geqslant0{,}99$.'],
           H_N8),
     choix(r'Une boutique reçoit $60$ clients par jour ; chacun achète un article avec la probabilité'
           r' $0{,}3$, indépendamment des autres. Le nombre $X$ d\'articles demandés suit la loi'
           r' $\mathcal{B}(60\,;0{,}3)$. Quel stock minimal prévoir pour satisfaire toute la demande'
           r' avec une probabilité d\'au moins $0{,}95$ ?' + Q_N8, D_CUM,
           [D_INEQ, D_INT, D_UN],
           [r'On cherche le plus petit $k$ tel que $P(X\leqslant k)\geqslant0{,}95$ : la table des'
            r' probabilités cumulées (calculatrice ou programme) le donne.'], H_N8),
     choix(r'On lance $100$ fois une pièce et on compte le nombre $X$ de « pile ». Si la pièce est'
           r' équilibrée, $X$ suit la loi $\mathcal{B}(100\,;0{,}5)$. On veut un intervalle $[a\,;b]$'
           r' qui contienne $X$ avec une probabilité d\'au moins $0{,}95$, en laissant au plus'
           r' $0{,}025$ de chaque côté.' + Q_N8, D_INT,
           [D_CUM, D_INEQ, D_MAX],
           [r'On laisse au plus $0{,}025$ sous $a$ et au plus $0{,}025$ au-dessus de $b$ :'
            r' $P(X\leqslant a-1)\leqslant0{,}025<P(X\leqslant a)$ et $P(X\leqslant b)\geqslant'
            r'0{,}975$, avec $b$ le plus petit possible.'], H_N8)],
    specs_choix(0, 'inéquation en n', ['cumulées', 'intervalle', 'maximum'])
    + specs_choix(1, 'cumulées', ['inéquation', 'intervalle', 'P(X = k) seul'])
    + specs_choix(2, 'intervalle', ['cumulées', 'inéquation', 'maximum']),
    'Choisir la démarche sans calculer : plus petit n tel que P(X ⩾ 1) ⩾ 0,99 (inéquation), plus petit k'
    ' tel que P(X ⩽ k) ⩾ 0,95 (probabilités cumulées), intervalle [a ; b] à 0,025 de chaque côté',
    delay=45))

# N9 — comparer deux probabilités de nombres de succès
M_COMPL = 'C\'est la probabilité de ne **jamais** réussir : « au moins un » est son contraire.'
M_ADD = 'On ne peut pas ajouter les probabilités des lancers : les événements ne sont pas' \
    ' incompatibles. Passe par le contraire, « aucun ».'
M_COEF = 'C\'est la probabilité d\'**un seul** chemin : il faut la multiplier par le nombre de chemins,' \
    ' le coefficient binomial.'
M_PK = 'Il manque les échecs : chaque chemin à k succès a aussi n − k échecs, de probabilité 1 − p.'
M_CUM = 'C\'est la probabilité d\'avoir **au plus** ce nombre de succès, pas exactement ce nombre.'
CHOIX_V1 = ['le jeu A', 'le jeu B', r'les deux autant, car $\dfrac{4}{6}=\dfrac{24}{36}$']
CHOIX_V2 = ['Ana', 'Bilal', 'les deux autant : chacun doit réussir la moitié de ses épreuves']
H_N9 = 'Pour chaque situation, nomme la loi binomiale, puis écris la probabilité cherchée.'
ajouter('N9-probleme-comparer-deux-probabilites-binomiales', modele(
    'Problème : comparer deux probabilités de nombres de succès', N_EXPR, 'TSPE-509', 3,
    [variation(r'Au XVIIe siècle, le chevalier de Méré pariait sur deux jeux de dés équilibrés :'
               '\n\n- jeu A : obtenir au moins un $6$ en lançant $4$ fois un dé ;'
               '\n- jeu B : obtenir au moins un double $6$ en lançant $24$ fois deux dés.'
               '\n\nDonne les probabilités de gagner, arrondies à $10^{-3}$.'
               '\n\nJeu A : $?$\n\nJeu B : $?$\n\nQuel jeu est le plus favorable ?'
               '\n\n```choix\n' + ''.join('- ' + c + '\n' for c in CHOIX_V1) + '```',
               [case('0.518', [erreur('0.482', M_COMPL, 'Complément oublié'),
                               erreur('0.667', M_ADD, 'Probabilités ajoutées'),
                               erreur('0.001', r'$\left( \frac{1}{6} \right)^{4}$ est la probabilité'
                                      r' d\'obtenir $6$ aux **quatre** lancers.', 'Que des 6')]),
                case('0.491', [erreur('0.509', M_COMPL, 'Complément oublié'),
                               erreur('0.667', M_ADD, 'Probabilités ajoutées'),
                               erreur('0.028', r'C\'est la probabilité d\'un double $6$ en **un'
                                      r'** lancer des deux dés.', 'Un seul lancer')]),
                {'expectedAnswer': '0'}],
               [r'Jeu A : le nombre de $6$ suit la loi $\mathcal{B}\left(4\,;\dfrac{1}{6}\right)$ ;'
                r' $P(X\geqslant1)=1-P(X=0)=1-\left(\dfrac{5}{6}\right)^4\approx' + P0 + r'0{,}518}$.',
                r'Jeu B : le nombre de doubles $6$ suit la loi'
                r' $\mathcal{B}\left(24\,;\dfrac{1}{36}\right)$ ; $P(Y\geqslant1)=1-\left('
                r'\dfrac{35}{36}\right)^{24}\approx' + P0 + r'0{,}491}$.',
                r'Le jeu A est plus favorable (et il donne plus d\'une chance sur deux) ; le calcul'
                r' « $\dfrac{4}{6}=\dfrac{24}{36}$ » est faux, car on ne peut pas ajouter les'
                r' probabilités des lancers.'], H_N9),
     variation(r'Deux joueurs s\'affrontent.' '\n\n- Ana tire $4$ fois au but, et marque à chaque tir'
               r' avec la probabilité $0{,}6$ ; elle gagne si elle marque **exactement** $2$ buts.'
               '\n- Bilal lance $8$ fois une pièce équilibrée ; il gagne s\'il obtient **exactement**'
               ' $4$ fois « pile ».'
               '\n\nLes tirs, comme les lancers, sont indépendants. Donne les probabilités de gagner,'
               r' arrondies à $10^{-3}$.' '\n\nAna : $?$\n\nBilal : $?$\n\nQui a le plus de chances de'
               ' gagner ?'
               '\n\n```choix\n' + ''.join('- ' + c + '\n' for c in CHOIX_V2) + '```',
               [case('0.346', [erreur('0.058', M_COEF, 'Coefficient oublié'),
                               erreur('0.36', M_PK, 'p^k seul'),
                               erreur('0.525', M_CUM, 'P(X ⩽ k)')]),
                case('0.273', [erreur('0.004', M_COEF, 'Coefficient oublié'),
                               erreur('0.063', M_PK, 'p^k seul'),
                               erreur('0.637', M_CUM, 'P(X ⩽ k)')]),
                {'expectedAnswer': '0'}],
               [r'Ana : $X\sim\mathcal{B}(4\,;0{,}6)$, $P(X=2)=\dbinom{4}{2}\times0{,}6^2\times0{,}4^2='
                r'6\times0{,}36\times0{,}16\approx' + P0 + r'0{,}346}$.',
                r'Bilal : $Y\sim\mathcal{B}(8\,;0{,}5)$, $P(Y=4)=\dbinom{8}{4}\times0{,}5^8='
                r'\dfrac{70}{256}\approx' + P0 + r'0{,}273}$.',
                r'Ana a plus de chances : réussir « la moitié » n\'a pas la même probabilité selon le'
                r' nombre d\'épreuves et le paramètre.'], H_N9)],
    [spec('Réponses justes', 0, ['0{,}518', '0{,}491', '0'], 'correct'),
     spec('Complément oublié (A)', 0, ['0{,}482', '0{,}491', '0'], 'incorrect', message=M_COMPL),
     spec('Probabilités ajoutées (A)', 0, ['0{,}667', '0{,}491', '0'], 'incorrect', message=M_ADD),
     spec('Que des 6 (A)', 0, ['0{,}001', '0{,}491', '0'], 'incorrect'),
     spec('Complément oublié (B)', 0, ['0{,}518', '0{,}509', '0'], 'incorrect', message=M_COMPL),
     spec('Probabilités ajoutées (B)', 0, ['0{,}518', '0{,}667', '0'], 'incorrect', message=M_ADD),
     spec('Un seul lancer (B)', 0, ['0{,}518', '0{,}028', '0'], 'incorrect'),
     spec('Choix B', 0, ['0{,}518', '0{,}491', '1'], 'incorrect'),
     spec('Choix égalité', 0, ['0{,}518', '0{,}491', '2'], 'incorrect'),
     spec('Réponses justes', 1, ['0{,}346', '0{,}273', '0'], 'correct'),
     spec('Coefficient oublié (Ana)', 1, ['0{,}058', '0{,}273', '0'], 'incorrect', message=M_COEF),
     spec('p^k seul (Ana)', 1, ['0{,}36', '0{,}273', '0'], 'incorrect', message=M_PK),
     spec('P(X ⩽ k) (Ana)', 1, ['0{,}525', '0{,}273', '0'], 'incorrect', message=M_CUM),
     spec('Coefficient oublié (Bilal)', 1, ['0{,}346', '0{,}004', '0'], 'incorrect', message=M_COEF),
     spec('p^k seul (Bilal)', 1, ['0{,}346', '0{,}063', '0'], 'incorrect', message=M_PK),
     spec('P(X ⩽ k) (Bilal)', 1, ['0{,}346', '0{,}637', '0'], 'incorrect', message=M_CUM),
     spec('Choix Bilal', 1, ['0{,}346', '0{,}273', '1'], 'incorrect')],
    'Comparer deux probabilités de nombres de succès : chevalier de Méré (au moins un 6 en 4 lancers,'
    ' au moins un double 6 en 24), 2 succès sur 4 à p = 0,6 contre 4 sur 8 à p = 0,5', delay=180,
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
