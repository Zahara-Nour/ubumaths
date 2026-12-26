"""Écrit les 14 modèles neufs du chantier series-tspe-grands-nombres (Terminale spécialité, « Dompter le hasard à
grande échelle : la loi des grands nombres ») dans scripts/questions/tspe-series-grands-nombres/.

Phase 0 validée par David le 2026-12-15 : docs/wip/series-tspe-grands-nombres-progress.md, section « Lot des
modèles : phase 0 », N1 à N14.

Formes : Cours = cartes (`courseCard`) et vrai/faux ; Méthodes = choix simple de la démarche, sans calcul ;
Problèmes = cases, trois erreurs prévues par case. Les cases choix et vrai/faux n'ont pas d'erreur prévue : le piège
de chaque option est dit dans la correction. Un coup de pouce par variation.

Usage : python3 docs/wip/questions/series-tspe-grands-nombres.py scripts/questions/tspe-series-grands-nombres
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'

# ---------------------------------------------------------------------------------------------
# Briques (comme docs/wip/questions/series-tspe-binomiale.py)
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


def specs_vf(vi, vrai):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct'),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect')]


def fr(x):
    """Réponse d'élève écrite à la française pour les specs : 2.9 → 2{,}9."""
    return x.replace('.', '{,}')


def specs_cases(vi, justes, erreurs_par_case):
    """Une spec juste, puis une spec par erreur prévue, les autres cases restant justes."""
    out = [spec('Réponses justes', vi, [fr(j) for j in justes], 'correct')]
    for i, erreurs in enumerate(erreurs_par_case):
        for e in erreurs:
            reponses = [fr(j) for j in justes]
            reponses[i] = fr(e['answer'])
            out.append(spec(e['label'] + ' (case ' + str(i + 1) + ')', vi, reponses, 'incorrect',
                            message=e['message']))
    return out


N_SOM = "Probabilités > Sommes et concentration > espérance et variance d'une somme"
N_EVB = 'Probabilités > Loi binomiale > espérance et variance'
N_ECH = 'Probabilités > Sommes et concentration > échantillons'
N_BT = 'Probabilités > Sommes et concentration > Bienaymé-Tchebychev'
N_CONC = 'Probabilités > Sommes et concentration > inégalité de concentration'
N_LGN = 'Probabilités > Sommes et concentration > loi des grands nombres'

MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


P0 = r'\textcolor{{{color:primary.0}}}{'
DEC = {'blankDefaults': {'acceptDecimal': True}}

# =============================================================================================
# Partie 1 — Sommes de variables aléatoires
# =============================================================================================

VERSO_N1 = [
    r'Si $X$ et $Y$ sont deux variables aléatoires sur le même univers, $X+Y$ est la variable qui, à'
    r' chaque issue, associe la somme des valeurs de $X$ et de $Y$.',
    r'**Linéarité de l\'espérance** : $E(X+Y)=E(X)+E(Y)$ et, pour tout réel $a$, $E(aX)=aE(X)$.',
    r'Ces égalités sont vraies **toujours**, même si $X$ et $Y$ ne sont pas indépendantes.',
    r'Exemple : on lance deux dés équilibrés, $X$ et $Y$ sont leurs numéros ; $E(X+Y)=3{,}5+3{,}5=7$,'
    r' sans écrire la loi de la somme.']
ajouter('N1-cours-carte-somme-linearite-esperance', modele(
    "Cours : somme de variables aléatoires et linéarité de l'espérance (carte)", N_SOM, 'TSPE-519', 1,
    [carte_v(r'Qu\'est-ce que la variable $X+Y$ ? Que valent $E(X+Y)$ et $E(aX)$ ? Faut-il une hypothèse'
             r' sur $X$ et $Y$ ?', VERSO_N1, 'Pense à la linéarité.'),
     carte_v(r'On lance deux dés équilibrés. Comment obtenir l\'espérance de la somme des numéros sans'
             r' écrire sa loi ?', VERSO_N1, 'L\'espérance d\'une somme est la somme des espérances.')],
    [], "Carte de cours : variable X + Y, E(X + Y) = E(X) + E(Y), E(aX) = aE(X), sans hypothèse"
    " d'indépendance, exemple de deux dés", cours=True, carte=True))

O_LIN = r'la linéarité de l\'espérance : $E(X+Y)=E(X)+E(Y)$'
O_VIND = r'l\'additivité de la variance : $V(X+Y)=V(X)+V(Y)$'
O_NC = (r'aucune des deux formules ne s\'applique telle quelle : $X$ et $Y$ ne sont pas indépendantes,'
        r' il faut d\'abord la loi de $X+Y$')
O_BER = (r'écrire $X$ comme une somme de variables de Bernoulli, puis utiliser la linéarité de'
         r' l\'espérance')
O_A2 = r'la propriété $V(aX+b)=a^2V(X)$'
O_AV = r'la propriété $V(aX+b)=aV(X)+b$'
O_LOI = r'écrire d\'abord la loi de $X+Y$, valeur par valeur'
H_N2 = 'Une espérance de somme se calcule toujours terme à terme ; une variance de somme, seulement si les' \
    ' variables sont indépendantes.'
Q_N2 = '\n\nSans faire le calcul, quelle propriété faut-il utiliser ?'
ajouter('N2-methode-propriete-esperance-variance-somme', modele(
    "Méthode : quelle propriété pour l'espérance ou la variance d'une somme ?", N_SOM, 'TSPE-525', 2,
    [choix(r'Lina joue à deux jeux. Son gain au premier est $X$, son gain au second est $Y$ ; on connaît'
           r' $E(X)$ et $E(Y)$, mais on ne sait pas si les deux jeux sont indépendants. On veut'
           r' l\'espérance de son gain total $X+Y$.' + Q_N2, O_LIN,
           [r'aucune : il faudrait savoir que $X$ et $Y$ sont indépendantes', O_VIND, O_LOI],
           [r'$E(X+Y)=E(X)+E(Y)$ est vraie **sans** hypothèse d\'indépendance : on conclut tout de suite.',
            r'Écrire la loi de $X+Y$ serait possible, mais long, et ici impossible sans plus de données.'],
           H_N2),
     choix(r'On lance $10$ fois une pièce. $X$ est le nombre de « pile », $Y$ le nombre de « face ». On'
           r' connaît $V(X)$ et $V(Y)$, et on veut $V(X+Y)$.' + Q_N2, O_NC,
           [O_VIND, O_LIN, r'la propriété $V(X+Y)=V(X)\times V(Y)$'],
           [r'$X$ et $Y$ ne sont pas indépendantes : $Y=10-X$. L\'additivité de la variance ne vaut que'
            r' pour des variables indépendantes.',
            r'Ici, $X+Y=10$ quel que soit le résultat : $V(X+Y)=0$, alors que $V(X)+V(Y)=5$.'], H_N2),
     choix(r'On tire $8$ fois une boule, avec remise, dans une urne qui contient une proportion $p$ de'
           r' boules rouges. $X$ est le nombre de boules rouges tirées. On veut $E(X)$ sans écrire la loi'
           r' de $X$.' + Q_N2, O_BER,
           [r'calculer $P(X=k)$ pour $k$ de $0$ à $8$, puis la somme des $kP(X=k)$', O_VIND,
            r'la propriété $E(aX)=aE(X)$ avec $a=8$'],
           [r'$X=X_1+\cdots+X_8$, où $X_i$ vaut $1$ si le $i$-ème tirage donne une boule rouge : $E(X_i)=p$,'
            r' donc $E(X)=8p$.',
            r'Le calcul par la loi aboutit aussi, mais c\'est justement ce qu\'on veut éviter.'], H_N2),
     choix(r'On connaît la variance $V(X)$ du nombre $X$ de clients d\'une boutique en une heure. Chaque'
           r' client dépense $3$ euros, et la boutique paie $5$ euros de frais : le bénéfice est'
           r' $B=3X-5$. On veut $V(B)$.' + Q_N2, O_A2,
           [O_AV, O_LIN, r'la propriété $V(aX+b)=aV(X)$'],
           [r'Ajouter une constante ne change pas la dispersion, et multiplier par $a$ multiplie la'
            r' variance par $a^2$ : $V(3X-5)=9V(X)$.'], H_N2)],
    specs_choix(0, 'linéarité', ['indépendance exigée', 'variance', 'loi d\'abord'])
    + specs_choix(1, 'pas indépendantes', ['additivité', 'linéarité', 'produit'])
    + specs_choix(2, 'somme de Bernoulli', ['loi', 'variance', 'E(aX)'])
    + specs_choix(3, 'a²V(X)', ['aV(X) + b', 'linéarité', 'aV(X)']),
    "Choisir la propriété sans calculer : linéarité de l'espérance sans hypothèse, variance d'une somme"
    " de variables non indépendantes, somme de variables de Bernoulli, V(aX + b) = a²V(X)", delay=45))

VERSO_N3 = [
    r'Si $X$ et $Y$ sont **indépendantes** : $V(X+Y)=V(X)+V(Y)$.',
    r'Sans l\'indépendance, cette égalité peut être fausse (si $Y=-X$, $V(X+Y)=0$).',
    r'Pour tous réels $a$ et $b$ : $V(aX+b)=a^2V(X)$ et $\sigma(aX+b)=|a|\,\sigma(X)$.',
    r'Ce sont les **variances** qui s\'ajoutent, pas les écarts types :'
    r' $\sigma(X+Y)=\sqrt{V(X)+V(Y)}$, en général différent de $\sigma(X)+\sigma(Y)$.']
ajouter('N3-cours-carte-variance-somme-independantes', modele(
    "Cours : variance d'une somme de variables indépendantes (carte)", N_SOM, 'TSPE-520', 1,
    [carte_v(r'Que vaut $V(X+Y)$ ? Sous quelle hypothèse ? Que valent $V(aX+b)$ et $\sigma(aX+b)$ ?',
             VERSO_N3, 'Une hypothèse est indispensable pour la somme.'),
     carte_v(r'$X$ et $Y$ sont indépendantes, d\'écarts types $3$ et $4$. Pourquoi $\sigma(X+Y)$ ne vaut-il'
             r' pas $7$ ?', VERSO_N3, 'Qu\'est-ce qui s\'ajoute : les variances ou les écarts types ?')],
    [], "Carte de cours : V(X + Y) = V(X) + V(Y) pour X, Y indépendantes, V(aX + b) = a²V(X),"
    " σ(aX + b) = |a|σ(X), les écarts types ne s'ajoutent pas", cours=True, carte=True))

# N4 — espérance et écart type d'un total
M4_N = r'C\'est l\'espérance d\'**une** partie. Le gain total est une somme de $20$ gains.'
M4_EQ = 'Les gains ne sont pas équiprobables : chaque valeur se pondère par sa probabilité.'
M4_SIGNE = r'La perte de $1$ euro compte négativement : $-1\times0{,}6$.'
M4_SIG_ADD = r'Les écarts types ne s\'ajoutent pas : ce sont les variances qui s\'ajoutent.'
M4_RAC = r'C\'est la variance du gain total. L\'écart type est sa racine carrée.'
M4_SIG_N = r'C\'est l\'écart type d\'**une** partie.'
E4_0 = [[erreur('0.5', M4_N, 'n oublié'), erreur('40', M4_EQ, 'Valeurs équiprobables'),
         erreur('34', M4_SIGNE, 'Perte comptée en gain')],
        [erreur('40.25', M4_SIG_ADD, 'Écarts types additionnés'), erreur('81', M4_RAC, 'Racine oubliée'),
         erreur('2.01', M4_SIG_N, 'n oublié')]]

M4_PROBA = r'La pièce ne donne $4$ points qu\'une fois sur deux : son espérance est $4\times0{,}5$.'
M4_PIECE = 'Le score compte aussi la pièce.'
M4_MILIEU = r'L\'espérance du dé est la moyenne $\dfrac{1+2+\cdots+6}{6}$, pas $3$.'
M4_RAC2 = r'C\'est la variance du score. L\'écart type est sa racine carrée.'
M4_DE = r'C\'est l\'écart type du dé seul : la pièce ajoute sa variance.'
E4_1 = [[erreur('7.5', M4_PROBA, 'Probabilité oubliée'), erreur('3.5', M4_PIECE, 'Pièce oubliée'),
         erreur('5', M4_MILIEU, 'Espérance du dé fausse')],
        [erreur('3.71', M4_SIG_ADD, 'Écarts types additionnés'), erreur('6.92', M4_RAC2, 'Racine oubliée'),
         erreur('1.71', M4_DE, 'Pièce oubliée')]]

M4_JOUR = r'C\'est le temps d\'**une** journée. La semaine en compte $5$.'
M4_ALLER = r'Il manque les retours : chaque jour compte un aller **et** un retour.'
M4_DIX = r'Un trajet ne dure pas $65$ minutes : $65$ est la durée de l\'aller et du retour ensemble.'
M4_RAC3 = r'C\'est la variance du temps total. L\'écart type est sa racine carrée.'
M4_SJOUR = r'C\'est l\'écart type d\'**une** journée.'
E4_2 = [[erreur('65', M4_JOUR, 'Une journée'), erreur('125', M4_ALLER, 'Retours oubliés'),
         erreur('650', M4_DIX, 'Dix trajets de 65 min')],
        [erreur('35', M4_SIG_ADD, 'Écarts types additionnés'), erreur('125', M4_RAC3, 'Racine oubliée'),
         erreur('5', M4_SJOUR, 'Une journée')]]
H_N4 = 'Espérance : la linéarité. Écart type : additionne les variances (variables indépendantes), puis prends' \
    ' la racine.'
ajouter('N4-probleme-esperance-ecart-type-total', modele(
    "Problème : espérance et écart type d'un total de variables indépendantes", N_SOM, 'TSPE-527', 3,
    [variation(r'À un jeu, le gain $G$ d\'une partie, en euros, suit la loi :'
               '\n\n| $g$ | $-1$ | $2$ | $5$ |\n| --- | --- | --- | --- |\n'
               r'| $P(G=g)$ | $0{,}6$ | $0{,}3$ | $0{,}1$ |'
               '\n\nOn admet que $V(G)=4{,}05$. Max joue $20$ parties indépendantes ; $T$ est son gain'
               ' total.\n\n$E(T)=?$\n\n$\\sigma(T)=?$ (arrondi au centième)',
               [case('10', E4_0[0]), case('9', E4_0[1])],
               [r'$E(G)=-1\times0{,}6+2\times0{,}3+5\times0{,}1=0{,}5$, et $T=G_1+\cdots+G_{20}$ :'
                r' $E(T)=20\times0{,}5=' + P0 + r'10}$.',
                r'Les parties sont indépendantes : $V(T)=20\times4{,}05=81$, donc $\sigma(T)=\sqrt{81}='
                + P0 + r'9}$.',
                r'Ce n\'est pas $20\,\sigma(G)\approx40{,}25$ : les écarts types ne s\'ajoutent pas.'],
               H_N4),
     variation(r'On lance un dé équilibré et une pièce équilibrée. Le score $S$ est le numéro du dé, plus'
               r' $4$ points si la pièce tombe sur « pile ». On admet que la variance du numéro du dé est'
               r' $\dfrac{35}{12}$.'
               '\n\n$E(S)=?$\n\n$\\sigma(S)=?$ (arrondi au centième)',
               [case('5.5', E4_1[0]), case('2.63', E4_1[1])],
               [r'$S=D+P$, où $D$ est le numéro du dé et $P$ vaut $4$ ou $0$ avec la probabilité $0{,}5$ :'
                r' $E(D)=3{,}5$, $E(P)=2$, $E(S)=' + P0 + r'5{,}5}$.',
                r'$V(P)=0{,}5\times(4-2)^2+0{,}5\times(0-2)^2=4$. $D$ et $P$ sont indépendantes :'
                r' $V(S)=\dfrac{35}{12}+4\approx6{,}92$.',
                r'$\sigma(S)=\sqrt{V(S)}\approx' + P0 + r'2{,}63}$.'],
               H_N4),
     variation(r'Chaque jour, Inès fait un aller et un retour. La durée d\'un aller, en minutes, a pour'
               r' espérance $25$ et pour écart type $3$ ; la durée d\'un retour a pour espérance $40$ et'
               r' pour écart type $4$. Toutes les durées sont indépendantes. $W$ est le temps total de'
               r' trajet sur $5$ jours.'
               '\n\n$E(W)=?$\n\n$\\sigma(W)=?$ (arrondi au centième)',
               [case('325', E4_2[0]), case('11.18', E4_2[1])],
               [r'$W$ est la somme de $5$ allers et $5$ retours : $E(W)=5\times25+5\times40=' + P0
                + r'325}$.',
                r'Les durées sont indépendantes : $V(W)=5\times3^2+5\times4^2=125$.',
                r'$\sigma(W)=\sqrt{125}\approx' + P0 + r'11{,}18}$.'],
               H_N4)],
    specs_cases(0, ['10', '9'], E4_0) + specs_cases(1, ['5.5', '2.63'], E4_1)
    + specs_cases(2, ['325', '11.18'], E4_2),
    "Espérance et écart type d'un total de variables indépendantes : 20 parties d'un jeu, score dé + pièce,"
    " temps de trajet d'une semaine ; les variances s'ajoutent, pas les écarts types", delay=180, shared=DEC))

VERSO_N5 = [
    r'Si $X$ suit la loi $\mathcal{B}(n\,;p)$, $X=X_1+X_2+\cdots+X_n$, où $X_i$ vaut $1$ si la $i$-ème'
    r' épreuve est un succès et $0$ sinon : les $X_i$ sont des variables de Bernoulli **indépendantes**.',
    r'$E(X_i)=p$ et $V(X_i)=p(1-p)$.',
    r'Par linéarité : $E(X)=np$. Par indépendance : $V(X)=np(1-p)$, d\'où $\sigma(X)=\sqrt{np(1-p)}$.',
    r'Exemple : $X\sim\mathcal{B}(100\,;0{,}3)$ : $E(X)=30$, $V(X)=21$, $\sigma(X)=\sqrt{21}\approx4{,}58$.']
ajouter('N5-cours-carte-esperance-variance-binomiale', modele(
    'Cours : espérance et variance de la loi binomiale (carte)', N_EVB, 'TSPE-621', 1,
    [carte_v(r'Que valent l\'espérance, la variance et l\'écart type d\'une variable de loi'
             r' $\mathcal{B}(n\,;p)$ ?', VERSO_N5, 'Une somme de n variables de Bernoulli.'),
     carte_v(r'Pourquoi une variable de loi $\mathcal{B}(n\,;p)$ a-t-elle pour espérance $np$ et pour'
             r' variance $np(1-p)$ ?', VERSO_N5, 'Écris X comme une somme de variables de Bernoulli.')],
    [], 'Carte de cours : X ~ B(n ; p) somme de n variables de Bernoulli indépendantes, E(X) = np,'
    ' V(X) = np(1 − p), σ(X) = √(np(1 − p)), exemple B(100 ; 0,3)', cours=True, carte=True))

# N6 — binomiale et transformation affine
M6_X = 'C\'est l\'espérance du nombre de succès. La question porte sur la variable transformée.'
M6_B = 'La constante de la transformation manque.'
M6_A = 'Le coefficient de la transformation manque : il multiplie l\'espérance du nombre de succès.'
M6_SX = 'C\'est l\'écart type du nombre de succès : il faut le multiplier par la valeur absolue du coefficient.'
M6_V = 'C\'est la variance. L\'écart type est sa racine carrée.'
M6_RAC = 'La racine carrée porte sur la variance du nombre de succès, avant de multiplier par le coefficient.'
E6_0 = [[erreur('5', M6_X, 'Transformation oubliée'), erreur('7.5', M6_B, 'b oublié'),
         erreur('-5', M6_A, 'a oublié')],
        [erreur('1.94', M6_SX, 'a oublié'), erreur('8.44', M6_V, 'Variance'),
         erreur('5.63', M6_RAC, 'Racine oubliée')]]
E6_1 = [[erreur('2', M6_X, 'Transformation oubliée'), erreur('24', M6_B, 'b oublié'),
         erreur('32', M6_A, 'a oublié')],
        [erreur('1.39', M6_SX, 'a oublié'), erreur('276.48', M6_V, 'Variance'),
         erreur('23.04', M6_RAC, 'Racine oubliée')]]
M6_PRES = 'Ce sont les passagers **absents** qui sont remboursés, pas les présents.'
M6_ABS = r'C\'est le nombre moyen d\'absents : chacun est remboursé $50$ euros.'
M6_NP1 = r'Le facteur $1 - p$ manque dans la variance du nombre de passagers présents.'
E6_2 = [[erreur('180', M6_X, 'Transformation oubliée'), erreur('9000', M6_PRES, 'Présents remboursés'),
         erreur('20', M6_ABS, 'Absents sans le montant')],
        [erreur('4.24', M6_SX, 'a oublié'), erreur('900', M6_RAC, 'Racine oubliée'),
         erreur('670.82', M6_NP1, '1 − p oublié')]]
H_N6 = r'Écris la variable demandée sous la forme $aX+b$, avec $X$ de loi binomiale : $E(aX+b)=aE(X)+b$ et' \
    r' $\sigma(aX+b)=|a|\,\sigma(X)$.'
ajouter('N6-probleme-binomiale-transformation-affine', modele(
    'Problème : loi binomiale et transformation affine', N_EVB, 'TSPE-522', 3,
    [variation(r'Un QCM a $20$ questions, avec $4$ réponses proposées dont une seule juste. Une bonne réponse'
               r' rapporte $1$ point, une mauvaise en retire $0{,}5$. Léo répond au hasard à chaque'
               r' question ; $X$ est son nombre de bonnes réponses et $N=1{,}5X-10$ est sa note.'
               '\n\n$E(N)=?$\n\n$\\sigma(N)=?$ (arrondi au centième)',
               [case('-2.5', E6_0[0]), case('2.9', E6_0[1])],
               [r'$X\sim\mathcal{B}(20\,;0{,}25)$ : $E(X)=5$ et $V(X)=20\times0{,}25\times0{,}75=3{,}75$.',
                r'$N=X-0{,}5(20-X)=1{,}5X-10$, donc $E(N)=1{,}5\times5-10=' + P0 + r'-2{,}5}$.',
                r'$\sigma(N)=1{,}5\,\sigma(X)=1{,}5\sqrt{3{,}75}\approx' + P0 + r'2{,}90}$.'], H_N6),
     variation(r'Une machine produit des pièces, défectueuses avec la probabilité $0{,}04$, indépendamment'
               r' les unes des autres. Dans un lot de $50$ pièces, $X$ est le nombre de pièces'
               r' défectueuses. Reprendre une pièce défectueuse coûte $12$ euros, et contrôler le lot coûte'
               r' $30$ euros : le coût du lot est $C=12X+30$.'
               '\n\n$E(C)=?$\n\n$\\sigma(C)=?$ (arrondi au centième)',
               [case('54', E6_1[0]), case('16.63', E6_1[1])],
               [r'$X\sim\mathcal{B}(50\,;0{,}04)$ : $E(X)=2$ et $V(X)=50\times0{,}04\times0{,}96=1{,}92$.',
                r'$E(C)=12\times2+30=' + P0 + r'54}$.',
                r'$\sigma(C)=12\sqrt{1{,}92}\approx' + P0 + r'16{,}63}$.'], H_N6),
     variation(r'Une compagnie vend $200$ billets pour un vol. Chaque passager se présente avec la'
               r' probabilité $0{,}9$, indépendamment des autres ; $X$ est le nombre de passagers présents.'
               r' La compagnie rembourse $50$ euros à chaque passager absent : le montant remboursé est'
               r' $R=50(200-X)$.'
               '\n\n$E(R)=?$\n\n$\\sigma(R)=?$ (arrondi au centième)',
               [case('1000', E6_2[0]), case('212.13', E6_2[1])],
               [r'$X\sim\mathcal{B}(200\,;0{,}9)$ : $E(X)=180$ et $V(X)=200\times0{,}9\times0{,}1=18$.',
                r'$R=-50X+10\,000$, donc $E(R)=-50\times180+10\,000=' + P0 + r'1\,000}$.',
                r'$\sigma(R)=|-50|\,\sigma(X)=50\sqrt{18}\approx' + P0 + r'212{,}13}$.'], H_N6)],
    specs_cases(0, ['-2.5', '2.9'], E6_0) + specs_cases(1, ['54', '16.63'], E6_1)
    + specs_cases(2, ['1000', '212.13'], E6_2),
    'Loi binomiale et transformation affine aX + b : note d\'un QCM noté +1 / −0,5, coût d\'un lot de pièces'
    ' défectueuses, remboursement des passagers absents ; E(aX + b) et σ(aX + b) = |a|σ(X)', delay=180,
    shared=DEC))

VERSO_N7 = [
    r'Un **échantillon de taille $n$** d\'une loi de probabilité est une liste $(X_1, \ldots, X_n)$ de'
    r' variables aléatoires **indépendantes** qui suivent **toutes cette loi** (d\'espérance $\mu$, de'
    r' variance $V$).',
    r'Somme : $S_n=X_1+\cdots+X_n$, avec $E(S_n)=n\mu$ et $V(S_n)=nV$.',
    r'Moyenne : $M_n=\dfrac{S_n}{n}$, avec $E(M_n)=\mu$, $V(M_n)=\dfrac{V}{n}$ et'
    r' $\sigma(M_n)=\dfrac{\sigma}{\sqrt{n}}$.',
    r'Plus $n$ est grand, moins la moyenne se disperse autour de $\mu$.']
ajouter('N7-cours-carte-echantillon-somme-moyenne', modele(
    'Cours : échantillon de taille n, somme et moyenne (carte)', N_ECH, 'TSPE-622', 1,
    [carte_v(r'Qu\'est-ce qu\'un échantillon de taille $n$ d\'une loi ? Que valent l\'espérance et la variance'
             r' de sa somme $S_n$ et de sa moyenne $M_n$ ?', VERSO_N7,
             'Des variables indépendantes, de même loi.'),
     carte_v(r'Pourquoi la moyenne $M_n$ d\'un échantillon se disperse-t-elle moins quand $n$ grandit ?',
             VERSO_N7, r'Calcule $V(M_n)$.')],
    [], 'Carte de cours : échantillon de taille n (variables indépendantes de même loi), E(Sₙ) = nμ,'
    ' V(Sₙ) = nV, E(Mₙ) = μ, V(Mₙ) = V/n, σ(Mₙ) = σ/√n', cours=True, carte=True))

H_N8 = r'$M_n=\dfrac{S_n}{n}$ : diviser par $n$ divise l\'espérance par $n$, et la variance par $n^2$.'
INTRO_N8 = r'$(X_1, \ldots, X_n)$ est un échantillon d\'une loi d\'espérance $\mu$ et de variance $V$ ;' \
    r' $S_n$ est sa somme et $M_n$ sa moyenne. '
ajouter('N8-cours-vrai-faux-somme-moyenne-echantillon', modele(
    "Cours : vrai ou faux sur la somme et la moyenne d'un échantillon", N_ECH, 'TSPE-523', 1,
    [vrai_faux(INTRO_N8 + r'$V(M_n)=\dfrac{V}{n^2}$.', False,
               [r'$V(S_n)=nV$, et $V\left(\dfrac{S_n}{n}\right)=\dfrac{1}{n^2}V(S_n)=\dfrac{nV}{n^2}='
                r'\dfrac{V}{n}$.',
                r'$\dfrac{V}{n^2}$ oublie que la variance de la somme est déjà $nV$.'], H_N8),
     vrai_faux(INTRO_N8 + r'$\sigma(M_n)=\dfrac{\sigma}{\sqrt{n}}$, où $\sigma=\sqrt{V}$.', True,
               [r'$\sigma(M_n)=\sqrt{\dfrac{V}{n}}=\dfrac{\sqrt{V}}{\sqrt{n}}=\dfrac{\sigma}{\sqrt{n}}$.'],
               H_N8),
     vrai_faux(INTRO_N8 + r'Plus $n$ est grand, plus l\'espérance de $M_n$ est grande.', False,
               [r'$E(M_n)=\dfrac{n\mu}{n}=\mu$ ne dépend pas de $n$. C\'est la **variance** de $M_n$ qui'
                r' change : elle diminue quand $n$ grandit.'], H_N8),
     vrai_faux(INTRO_N8 + r'Les variables $X_1, \ldots, X_n$ sont indépendantes et suivent toutes la même'
               r' loi.', True,
               [r'C\'est la définition d\'un échantillon de taille $n$ d\'une loi.'], H_N8)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : V(Mₙ) = V/n (et non V/n²), σ(Mₙ) = σ/√n, E(Mₙ) = μ ne dépend pas de n, définition'
    " d'un échantillon", cours=True))

# =============================================================================================
# Partie 2 — Concentration, loi des grands nombres
# =============================================================================================

VERSO_N9 = [
    r'Si $X$ a pour espérance $\mu$ et pour variance $V$, alors pour tout réel $\delta>0$ :'
    r' $P\big(|X-\mu|\geqslant\delta\big)\leqslant\dfrac{V}{\delta^2}$.',
    r'Avec $\delta=k\sigma$ : $P\big(|X-\mu|\geqslant k\sigma\big)\leqslant\dfrac{1}{k^2}$. Par'
    r' exemple, $X$ s\'écarte de $\mu$ d\'au moins $2\sigma$ avec une probabilité au plus $\dfrac{1}{4}$.',
    r'Elle vaut pour **toute** loi : c\'est un majorant, souvent loin de la vraie probabilité (pour une loi'
    r' binomiale de grand $n$, l\'écart de $2\sigma$ a une probabilité proche de $0{,}05$).']
ajouter('N9-cours-carte-bienayme-tchebychev', modele(
    "Cours : l'inégalité de Bienaymé-Tchebychev (carte)", N_BT, 'TSPE-530', 1,
    [carte_v(r'Énonce l\'inégalité de Bienaymé-Tchebychev. Que devient-elle pour $\delta=k\sigma$ ?',
             VERSO_N9, 'Elle majore la probabilité de s\'écarter de l\'espérance.'),
     carte_v(r'Que dit l\'inégalité de Bienaymé-Tchebychev d\'un écart d\'au moins $2\sigma$ à l\'espérance ?'
             r' Ce majorant est-il précis ?', VERSO_N9, r'Remplace $\delta$ par $2\sigma$.')],
    [], 'Carte de cours : P(|X − μ| ⩾ δ) ⩽ V/δ², forme kσ (⩽ 1/k²), majorant valable pour toute loi mais'
    ' peu précis', cours=True, carte=True))

H_N10 = r'L\'inégalité dit : $P\big(|X-\mu|\geqslant\delta\big)\leqslant\dfrac{V(X)}{\delta^2}$, pour tout' \
    r' $\delta>0$.'
INTRO_N10 = r'$X$ est une variable aléatoire d\'espérance $\mu$ et de variance $V$. '
ajouter('N10-cours-vrai-faux-bienayme-tchebychev', modele(
    "Cours : vrai ou faux sur l'inégalité de Bienaymé-Tchebychev", N_BT, 'TSPE-530', 1,
    [vrai_faux(INTRO_N10 + r'L\'inégalité de Bienaymé-Tchebychev donne la valeur de'
               r' $P\big(|X-\mu|\geqslant\delta\big)$.', False,
               [r'Elle n\'en donne qu\'un **majorant**, $\dfrac{V}{\delta^2}$ ; la vraie probabilité est'
                r' souvent bien plus petite.'], H_N10),
     vrai_faux(INTRO_N10 + r'L\'inégalité de Bienaymé-Tchebychev s\'applique pour tout réel $\delta>0$.',
               True, [r'Oui, pour tout $\delta>0$, quelle que soit la loi de $X$.'], H_N10),
     vrai_faux(INTRO_N10 + r'Pour tout $\delta>0$,'
               r' $P\big(|X-\mu|<\delta\big)\geqslant1-\dfrac{V}{\delta^2}$.', True,
               [r'L\'événement $|X-\mu|<\delta$ est le contraire de $|X-\mu|\geqslant\delta$ :'
                r' $P\big(|X-\mu|<\delta\big)=1-P\big(|X-\mu|\geqslant\delta\big)\geqslant1-'
                r'\dfrac{V}{\delta^2}$.'], H_N10),
     vrai_faux(r'$X$ a pour variance $V=9$. Pour $\delta=2$, l\'inégalité de Bienaymé-Tchebychev n\'apprend'
               r' rien sur $P\big(|X-\mu|\geqslant2\big)$.', True,
               [r'Le majorant vaut $\dfrac{9}{4}=2{,}25$ : une probabilité est toujours inférieure à $1$,'
                r' l\'inégalité ne dit donc rien de plus.'], H_N10)],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, True),
    'Vrai ou faux : Bienaymé-Tchebychev donne un majorant (pas la valeur), vaut pour tout δ > 0, forme'
    ' minorée par le contraire, majorant supérieur à 1 inutile', cours=True))

VERSO_N11 = [
    r'$M_n$ est la moyenne d\'un échantillon de taille $n$ d\'une loi d\'espérance $\mu$ et de variance $V$.'
    r' Pour tout réel $\delta>0$ : $P\big(|M_n-\mu|\geqslant\delta\big)\leqslant\dfrac{V}{n\delta^2}$.',
    r'C\'est l\'inégalité de Bienaymé-Tchebychev appliquée à $M_n$, dont la variance est $\dfrac{V}{n}$.',
    r'**Taille d\'échantillon** : pour que cette probabilité soit au plus $\alpha$, il suffit que'
    r' $\dfrac{V}{n\delta^2}\leqslant\alpha$, c\'est-à-dire $n\geqslant\dfrac{V}{\alpha\delta^2}$.']
ajouter('N11-cours-carte-inegalite-de-concentration', modele(
    "Cours : l'inégalité de concentration (carte)", N_CONC, 'TSPE-531', 1,
    [carte_v(r'Énonce l\'inégalité de concentration pour la moyenne $M_n$ d\'un échantillon. D\'où vient-elle ?',
             VERSO_N11, 'Bienaymé-Tchebychev, appliquée à la moyenne.'),
     carte_v(r'Comment l\'inégalité de concentration permet-elle de choisir la taille $n$ d\'un échantillon ?',
             VERSO_N11, r'Le majorant doit être au plus le risque $\alpha$.')],
    [], 'Carte de cours : P(|Mₙ − μ| ⩾ δ) ⩽ V/(nδ²), Bienaymé-Tchebychev appliquée à Mₙ, taille'
    ' d\'échantillon n ⩾ V/(αδ²)', cours=True, carte=True))

D_BT = r'appliquer l\'inégalité de Bienaymé-Tchebychev à $X$'
D_CONC = r'appliquer l\'inégalité de concentration à la moyenne $M_n$'
D_N = (r'résoudre l\'inéquation $\dfrac{V}{n\delta^2}\leqslant\alpha$ d\'inconnue $n$ et prendre le'
       r' plus petit entier qui convient')
D_CONTR = (r'passer à l\'événement contraire, majorer sa probabilité par l\'inégalité de concentration,'
           r' puis retrancher de $1$')
D_LGN = r'invoquer la loi des grands nombres, qui donne la probabilité cherchée'
D_EXACT = r'calculer la probabilité exacte avec la loi binomiale'
H_N12 = 'Une seule variable, ou la moyenne d\'un échantillon ? Cherche-t-on une probabilité, ou une taille n ?'
Q_N12 = '\n\nSans faire le calcul, quelle démarche faut-il suivre ?'
ajouter('N12-methode-bienayme-tchebychev-ou-concentration', modele(
    'Méthode : Bienaymé-Tchebychev ou concentration, quelle démarche ?', N_CONC, 'TSPE-533', 2,
    [choix(r'Le nombre $X$ de visiteurs d\'un musée en une journée a pour espérance $400$ et pour variance'
           r' $900$ ; on ne connaît pas sa loi. On veut majorer la probabilité que $X$ s\'écarte de $400$'
           r' d\'au moins $100$.' + Q_N12, D_BT, [D_CONC, D_LGN, D_EXACT],
           [r'Il s\'agit d\'**une** variable dont on connaît l\'espérance et la variance : Bienaymé-Tchebychev'
            r' donne $P\big(|X-400|\geqslant100\big)\leqslant\dfrac{900}{100^2}$.',
            r'La loi de $X$ est inconnue : aucun calcul exact n\'est possible.'], H_N12),
     choix(r'On mesure $50$ fois, de façon indépendante, la durée d\'un trajet, de variance $16$. On veut'
           r' majorer la probabilité que la **moyenne** des $50$ mesures s\'écarte de l\'espérance d\'au'
           r' moins $1$ minute.' + Q_N12, D_CONC, [D_BT, D_N, D_LGN],
           [r'La moyenne d\'un échantillon de taille $50$ : $P\big(|M_{50}-\mu|\geqslant1\big)\leqslant'
            r'\dfrac{16}{50\times1^2}$.',
            r'Appliquer Bienaymé-Tchebychev à une seule mesure ne dit rien de la moyenne.'], H_N12),
     choix(r'Un fabricant veut estimer la proportion de pièces défectueuses par la fréquence observée sur un'
           r' échantillon. Il veut que la fréquence s\'écarte de la proportion de moins de $0{,}02$, avec un'
           r' risque d\'au plus $5\,\%$. Il cherche combien de pièces contrôler.' + Q_N12, D_N,
           [D_CONC, D_BT, D_EXACT],
           [r'L\'inconnue est la taille $n$ : on impose au majorant de l\'inégalité de concentration d\'être'
            r' au plus $0{,}05$, et on résout en $n$.'], H_N12),
     choix(r'$M_n$ est la moyenne d\'un échantillon de taille $n=200$, de variance $V=4$. On veut **minorer**'
           r' la probabilité $P\big(|M_n-\mu|<0{,}5\big)$.' + Q_N12, D_CONTR, [D_CONC, D_N, D_LGN],
           [r'L\'inégalité majore $P\big(|M_n-\mu|\geqslant0{,}5\big)$, la probabilité du contraire :'
            r' $P\big(|M_n-\mu|<0{,}5\big)\geqslant1-\dfrac{4}{200\times0{,}5^2}$.',
            r'L\'appliquer telle quelle donnerait un majorant de l\'autre événement.'], H_N12)],
    specs_choix(0, 'Bienaymé-Tchebychev', ['concentration', 'loi des grands nombres', 'exacte'])
    + specs_choix(1, 'concentration', ['BT', 'taille n', 'loi des grands nombres'])
    + specs_choix(2, 'taille n', ['concentration', 'BT', 'exacte'])
    + specs_choix(3, 'contraire', ['concentration seule', 'taille n', 'loi des grands nombres']),
    'Choisir la démarche sans calculer : Bienaymé-Tchebychev pour une variable, concentration pour une'
    ' moyenne, résoudre en n pour une taille d\'échantillon, passer au contraire pour minorer', delay=45))

# N13 — taille d'échantillon, précision
M13_DEF = r'$n$ doit **dépasser** la borne : on arrondit à l\'entier supérieur.'
M13_D = r'Dans l\'inégalité de concentration, $\delta$ est **au carré**.'
M13_CONF = r'Le risque $\alpha$ est la probabilité de l\'écart ; $1 - \alpha$ est celle de la précision.'
M13_SIG = r'L\'inégalité fait intervenir la **variance**, pas l\'écart type.'
E13_0 = [erreur('3555', M13_DEF, 'Arrondi par défaut'), erreur('107', M13_D, 'δ non au carré'),
         erreur('188', M13_CONF, 'α et 1 − α confondus')]
E13_1 = [erreur('2222', M13_DEF, 'Arrondi par défaut'), erreur('1334', M13_D, 'δ non au carré'),
         erreur('556', M13_SIG, 'σ au lieu de V')]
M13_RAC = r'C\'est $\delta^2$ : il reste à prendre la racine carrée.'
M13_ALPHA = r'Le risque $\alpha$ manque : on résout $\dfrac{V}{n\delta^2}=\alpha$.'
M13_ALPHA_HAUT = r'$\alpha$ est au dénominateur : $\delta^2=\dfrac{V}{n\alpha}$.'
E13_2 = [erreur('0.01', M13_RAC, 'Racine oubliée'), erreur('0.02', M13_ALPHA, 'α oublié'),
         erreur('0.004', M13_ALPHA_HAUT, 'α au numérateur')]
H_N13 = r'Inégalité de concentration : $P\big(|M_n-\mu|\geqslant\delta\big)\leqslant\dfrac{V}{n\delta^2}$.' \
    r' Impose $\dfrac{V}{n\delta^2}\leqslant\alpha$.'
ajouter('N13-probleme-taille-echantillon-contexte', modele(
    "Problème : taille d'échantillon en contexte", N_CONC, 'TSPE-533', 3,
    [variation(r'Une usine produit $20\,\%$ de pièces à retoucher. On contrôle $n$ pièces, de façon'
               r' indépendante, et $M_n$ est la fréquence des pièces à retoucher : c\'est la moyenne d\'un'
               r' échantillon de la loi de Bernoulli de paramètre $0{,}2$.'
               '\n\nQuelle est la plus petite valeur de $n$ pour laquelle l\'inégalité de concentration'
               r' garantit $P\big(|M_n-0{,}2|\geqslant0{,}03\big)\leqslant0{,}05$ ?'
               '\n\n$n=?$',
               [case('3556', E13_0)],
               [r'La loi de Bernoulli de paramètre $0{,}2$ a pour variance $V=0{,}2\times0{,}8=0{,}16$.',
                r'On veut $\dfrac{0{,}16}{n\times0{,}03^2}\leqslant0{,}05$, soit'
                r' $n\geqslant\dfrac{0{,}16}{0{,}05\times0{,}0009}\approx3\,555{,}6$.',
                r'Le plus petit entier qui convient est $n=' + P0 + r'3\,556}$.'], H_N13),
     variation(r'Le temps d\'attente à un guichet, en minutes, a un écart type de $4$. On relève $n$ temps'
               r' d\'attente indépendants et on note $M_n$ leur moyenne.'
               '\n\nQuelle est la plus petite valeur de $n$ pour laquelle l\'inégalité de concentration'
               r' garantit que $M_n$ s\'écarte de l\'espérance d\'au moins $0{,}6$ minute avec une'
               r' probabilité d\'au plus $0{,}02$ ?'
               '\n\n$n=?$',
               [case('2223', E13_1)],
               [r'La variance est $V=4^2=16$.',
                r'On veut $\dfrac{16}{n\times0{,}6^2}\leqslant0{,}02$, soit'
                r' $n\geqslant\dfrac{16}{0{,}02\times0{,}36}\approx2\,222{,}2$.',
                r'Le plus petit entier qui convient est $n=' + P0 + r'2\,223}$.'], H_N13),
     variation(r'On lance $625$ fois une pièce équilibrée ; $M$ est la fréquence de « pile », moyenne d\'un'
               r' échantillon de la loi de Bernoulli de paramètre $0{,}5$ (variance $0{,}25$).'
               '\n\nQuel est le plus petit réel $\\delta>0$ pour lequel l\'inégalité de concentration'
               r' garantit $P\big(|M-0{,}5|\geqslant\delta\big)\leqslant0{,}04$ ?'
               '\n\n$\\delta=?$',
               [case('0.1', E13_2)],
               [r'On veut $\dfrac{0{,}25}{625\,\delta^2}\leqslant0{,}04$, soit $\delta^2\geqslant'
                r'\dfrac{0{,}25}{625\times0{,}04}=0{,}01$.',
                r'Donc $\delta\geqslant\sqrt{0{,}01}$ : le plus petit est $\delta=' + P0 + r'0{,}1}$.'],
               H_N13)],
    specs_cases(0, ['3556'], [E13_0]) + specs_cases(1, ['2223'], [E13_1])
    + specs_cases(2, ['0.1'], [E13_2]),
    "Taille d'échantillon par l'inégalité de concentration : contrôle de fabrication (p = 0,2), temps"
    " d'attente (σ = 4), précision δ garantie pour n = 625", delay=180, shared=DEC))

VERSO_N14 = [
    r'$M_n$ est la moyenne d\'un échantillon de taille $n$ d\'une loi d\'espérance $\mu$. Pour tout réel'
    r' $\delta>0$ : $\displaystyle\lim_{n\to+\infty}P\big(|M_n-\mu|\geqslant\delta\big)=0$.',
    r'Elle découle de l\'inégalité de concentration : $\dfrac{V}{n\delta^2}$ tend vers $0$.',
    r'Pour un événement de probabilité $p$, la **fréquence** observée sur $n$ répétitions indépendantes'
    r' se rapproche de $p$ quand $n$ grandit.',
    r'Ce n\'est pas « $M_n=\mu$ pour $n$ grand » : un écart reste possible, mais de moins en moins'
    r' probable.']
ajouter('N14-cours-carte-loi-des-grands-nombres', modele(
    'Cours : la loi des grands nombres (carte)', N_LGN, 'TSPE-532', 1,
    [carte_v(r'Énonce la loi des grands nombres pour la moyenne $M_n$ d\'un échantillon.', VERSO_N14,
             'Une probabilité qui tend vers 0.'),
     carte_v(r'On lance une pièce équilibrée un très grand nombre de fois. Que dit la loi des grands nombres'
             r' de la fréquence de « pile » ? Que ne dit-elle pas ?', VERSO_N14,
             'Une fréquence est une moyenne de variables de Bernoulli.')],
    [], 'Carte de cours : P(|Mₙ − μ| ⩾ δ) tend vers 0, conséquence de l\'inégalité de concentration,'
    ' fréquence et probabilité, ce que la loi ne dit pas', cours=True, carte=True))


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
