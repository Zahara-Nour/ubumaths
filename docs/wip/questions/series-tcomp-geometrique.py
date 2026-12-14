"""Écrit les 10 modèles neufs du chantier series-tcomp-geometrique (Terminale maths complémentaires,
« Prévoir l'attente du premier succès : la loi géométrique ») dans scripts/questions/tcomp-series-geometrique/.

Phase 0 validée par David le 2026-12-14 : docs/wip/series-tcomp-geometrique-progress.md, section « Lot des
modèles : phase 0 », W1 à W10.

Formes : Cours = cartes (`courseCard`) ; Méthodes = choix simple de la démarche, sans calcul, ou étapes à ranger ;
Applications et Problèmes = cases, trois erreurs prévues par case (valeurs fixes, calculées et comparées ici :
aucune erreur n'égale la bonne réponse). Les cases choix n'ont pas d'erreur prévue : le piège de chaque option est
dit dans la correction. Algorithmes = programme Python à écrire, puis lecture d'une simulation. Un coup de pouce
par variation.

Usage : python3 docs/wip/questions/series-tcomp-geometrique.py scripts/questions/tcomp-series-geometrique
"""
import json
import math
import os
import sys

DOSSIER = sys.argv[1]

# ---------------------------------------------------------------------------------------------
# Briques (comme docs/wip/questions/series-tcomp-binomiale.py)
# ---------------------------------------------------------------------------------------------


# Messages d'erreur tels que la résolution les réécrit (sortie « obtenu » de question:specs) : les specs
# attendent cette forme.
REECRIT = {
 "La probabilité d'un échec est $1-p$ : c'est $\\ln(1-p)$ qui doit apparaître, pas $\\ln p$.": "La probabilité d'un échec est $1 - p$ : c'est $\\ln(1-p)$ qui doit apparaître, pas $\\ln p$.",
 "Tu as pris le seuil à l'envers : il faut $(1-p)^n<s$, avec la probabilité donnée.": "Tu as pris le seuil à l'envers : il faut $\\left( 1 - p \\right)^n < s$, avec la probabilité donnée.",
 "C'est la probabilité d'un échec, $1-p$ ; on cherche $p$.": "C'est la probabilité d'un échec, $1 - p$ ; on cherche $p$.",
 "C'est $P(X>m+n)$, calculée depuis le départ. On sait déjà que les $m$ premiers essais ont échoué : la probabilité est conditionnelle, et la loi est sans mémoire.": "C'est $P \\left( X > m + n \\right)$, calculée depuis le départ. On sait déjà que les $m$ premiers essais ont échoué : la probabilité est conditionnelle, et la loi est sans mémoire.",
 "C'est $P(X=6)$, calculée depuis le départ : on sait déjà que les $5$ premiers lancers sont ratés, et la loi est sans mémoire.": "C'est $P \\left( X = 6 \\right)$, calculée depuis le départ : on sait déjà que les $5$ premiers lancers sont ratés, et la loi est sans mémoire.",
 "C'est $P(X>5)$, la probabilité des $5$ échecs déjà subis : ils sont acquis.": "C'est $P \\left( X > 5 \\right)$, la probabilité des $5$ échecs déjà subis : ils sont acquis.",
 "$p^n$ est la probabilité de $n$ succès de suite. Ici, on veut $n$ **échecs** de suite : $(1-p)^n$.": "$p^n$ est la probabilité de $n$ succès de suite. Ici, on veut $n$ **échecs** de suite : $\\left( 1 - p \\right)^n$.",
 "Vérifie l'exposant : pour $\\{X>n\\}$, ce sont $n$ échecs de suite, $(1-p)^n$.": "Vérifie l'exposant : pour $\\{X>n\\}$, ce sont $n$ échecs de suite, $\\left( 1 - p \\right)^n$.",
 "Vérifie l'exposant : pour $\\{X=k\\}$, ce sont $k-1$ échecs, puis un succès : $(1-p)^{k-1}\\,p$.": "Vérifie l'exposant : pour $\\{X=k\\}$, ce sont $k - 1$ échecs, puis un succès : $(1-p)^{k-1}\\,p$.",
 "Tu as échangé $p$ et $1-p$ : les échecs ont la probabilité $1-p$.": "Tu as échangé $p$ et $1 - p$ : les échecs ont la probabilité $1 - p$.",
 "Il manque le succès final : $\\{X=k\\}$, c'est $k-1$ échecs **puis un succès**.": "Il manque le succès final : $\\{X=k\\}$, c'est $k - 1$ échecs **puis un succès**."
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
            assert abs(a - b) > 1e-9, f'{nom} : deux réponses égales ({a})'


def arr3(x):
    """Arrondi à 10^-3, écrit avec un point (réponse attendue) et avec une virgule (specs)."""
    s = f'{round(x + 1e-12, 3):.3f}'.rstrip('0').rstrip('.')
    return s, s.replace('.', '{,}')


def seuil(p, s, sens):
    """Plus petit n tel que (1 − p)^n ⩽ s (sens '<=') ou < s (sens '<')."""
    n = 1
    while not ((1 - p) ** n <= s if sens == '<=' else (1 - p) ** n < s):
        n += 1
    return n


N_GEO = 'Probabilités > Autres lois > loi géométrique'
N_MEM = 'Probabilités > Autres lois > absence de mémoire'

MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


P0 = r'\textcolor{{{color:primary.0}}}{'

# Places dans l'ordre AFFICHÉ, relevées par scripts/questions/ranger-attendus.ts.
ORDRES = {'W4-0': ['4', '0', '1', '2', '3'], 'W4-1': ['4', '0', '1', '2', '3']}

# =============================================================================================
# W1, W2 — Cartes de cours
# =============================================================================================

VERSO_W1 = [
    r"On répète, de façon **identique et indépendante**, une épreuve de Bernoulli de paramètre $p$"
    r" (succès de probabilité $p$), jusqu'au premier succès. Le **rang du premier succès** $X$ suit la"
    r" **loi géométrique de paramètre $p$** ; ses valeurs sont $1$, $2$, $3$, …",
    r"$\{X=k\}$, c'est $k-1$ échecs puis un succès : $P(X=k)=(1-p)^{k-1}\,p$.",
    r"$\{X>k\}$, c'est $k$ échecs de suite : $P(X>k)=(1-p)^k$, et donc $P(X\leqslant k)=1-(1-p)^k$.",
    r"Espérance (admise) : $E(X)=\dfrac{1}{p}$, le nombre moyen d'essais pour obtenir le premier succès.",
    r"Exemple : on lance un dé jusqu'au premier $6$ : $P(X=3)=\left(\dfrac{5}{6}\right)^2\times\dfrac{1}{6}"
    r"=\dfrac{25}{216}$ et $E(X)=6$."]
ajouter('W1-cours-carte-loi-geometrique', modele(
    'Carte de cours : loi géométrique, P(X = k), P(X > k) et espérance', N_GEO, 'TCOMP-364', 1,
    [carte_v("Qu'est-ce que la loi géométrique de paramètre p ? Que valent P(X = k), P(X > k),"
             " P(X ⩽ k) et E(X) ?", VERSO_W1, 'Elle donne le rang du premier succès.'),
     carte_v(r"On lance un dé équilibré jusqu'à obtenir $6$. Quelle est la loi du nombre $X$ de"
             r" lancers ? Que vaut $P(X=3)$ ? Combien de lancers faut-il en moyenne ?", VERSO_W1,
             'Pour finir au troisième lancer : deux échecs, puis un succès.')],
    [], 'Carte de cours : rang du premier succès, valeurs 1, 2, 3, …, P(X = k) = (1 − p)^(k − 1) p,'
    ' P(X > k) = (1 − p)^k, P(X ⩽ k) = 1 − (1 − p)^k, E(X) = 1/p, exemple du dé', cours=True, carte=True))

VERSO_W2 = [
    r"Si $X$ suit une loi géométrique, pour tous entiers naturels $m$ et $n$ :"
    r" $P_{X>m}(X>m+n)=P(X>n)$.",
    r"En mots : savoir qu'on a déjà subi $m$ échecs ne change rien. La probabilité d'attendre encore"
    r" plus de $n$ essais est la même qu'au départ : la loi géométrique est **sans mémoire**.",
    r"Preuve : $P_{X>m}(X>m+n)=\dfrac{P(X>m+n)}{P(X>m)}=\dfrac{(1-p)^{m+n}}{(1-p)^m}=(1-p)^n=P(X>n)$.",
    r"Réciproquement, la loi géométrique est la **seule** loi à valeurs dans $\{1, 2, 3, \ldots\}$ sans"
    r" mémoire.",
    r"Exemple : à la roulette, un numéro « en retard » n'a pas plus de chances de sortir au tour"
    r" suivant."]
ajouter('W2-cours-carte-absence-de-memoire', modele(
    'Carte de cours : absence de mémoire de la loi géométrique', N_MEM, 'TCOMP-294', 1,
    [carte_v("Que dit la propriété d'absence de mémoire d'une loi géométrique ? Pourquoi est-elle"
             " vraie ?", VERSO_W2, 'Écris la probabilité conditionnelle comme un quotient.'),
     carte_v(r"Un joueur a déjà lancé $10$ fois un dé sans obtenir $6$. A-t-il plus de chances"
             r" d'obtenir $6$ au prochain lancer ? Quelle propriété le dit ?", VERSO_W2,
             'Le dé ne se souvient pas des lancers passés.')],
    [], 'Carte de cours : P_{X>m}(X > m + n) = P(X > n), sens en mots, preuve par le quotient, seule loi'
    ' sans mémoire à valeurs dans {1, 2, …}, numéro en retard à la roulette', cours=True, carte=True))

# =============================================================================================
# W3 — Méthode : quel calcul pour cette probabilité ?
# =============================================================================================

O_EQ = r'$(1-p)^{k-1}\,p$'
O_INF = r'$1-(1-p)^k$'
O_SUP = r'$(1-p)^k$'
O_SUPEQ = r'$(1-p)^{k-1}$'
O_MEM = r'$P(X>n)=(1-p)^n$'
O_PK = r'$p^k$'
O_MN = r'$(1-p)^{m+n}$'
H_W3 = "Traduis d'abord l'évènement : combien d'échecs de suite, et faut-il un succès à la fin ?"
INTRO_W3 = (r"$X$ est le rang du premier succès dans une répétition identique et indépendante d'une"
            r" épreuve de succès $p$ : $X$ suit la loi géométrique de paramètre $p$. ")
Q_W3 = '\n\nSans calculer, quelle expression donne cette probabilité ?'
ajouter('W3-methode-quel-calcul-loi-geometrique', modele(
    'Méthode : loi géométrique, quelle expression pour cette probabilité ?', N_GEO, 'TCOMP-298', 2,
    [choix(INTRO_W3 + r'On cherche $P(X=k)$ : le premier succès arrive exactement au $k$-ième essai.'
           + Q_W3, O_EQ, [O_SUP, O_PK, O_INF],
           [r"$\{X=k\}$ : $k-1$ échecs, puis un succès. Les essais sont indépendants : on multiplie,"
            r" $P(X=k)=(1-p)^{k-1}\,p$.",
            r"$p^k$ serait la probabilité de $k$ succès de suite."], H_W3),
     choix(INTRO_W3 + r"On cherche $P(X\leqslant k)$ : le premier succès arrive au plus tard au"
           r" $k$-ième essai." + Q_W3, O_INF, [O_SUP, O_EQ, r'$k\,(1-p)^{k-1}\,p$'],
           [r"Le contraire de $\{X\leqslant k\}$ est $\{X>k\}$ : $k$ échecs de suite, de probabilité"
            r" $(1-p)^k$. Donc $P(X\leqslant k)=1-(1-p)^k$.",
            r"$k\,(1-p)^{k-1}\,p$ n'additionne pas les bonnes probabilités : $P(X=1)$, …, $P(X=k)$"
            r" sont différentes."], H_W3),
     choix(INTRO_W3 + r"On cherche $P(X>k)$ : pas de succès lors des $k$ premiers essais." + Q_W3,
           O_SUP, [O_INF, O_SUPEQ, r'$1-p^k$'],
           [r"$\{X>k\}$, ce sont $k$ échecs de suite : $P(X>k)=(1-p)^k$.",
            r"$1-(1-p)^k$ est la probabilité contraire, $P(X\leqslant k)$."], H_W3),
     choix(INTRO_W3 + r"On cherche $P(X\geqslant k)$ : il faut **au moins** $k$ essais." + Q_W3,
           O_SUPEQ, [O_SUP, O_INF, O_EQ],
           [r"$\{X\geqslant k\}=\{X>k-1\}$ : les $k-1$ premiers essais sont des échecs, d'où"
            r" $P(X\geqslant k)=(1-p)^{k-1}$.",
            r"$(1-p)^k$ est $P(X>k)$ : il manque $P(X=k)$."], H_W3),
     choix(INTRO_W3 + r"On a déjà subi $m$ échecs. On cherche la probabilité de devoir faire encore"
           r" **plus de** $n$ essais, c'est-à-dire $P_{X>m}(X>m+n)$." + Q_W3, O_MEM,
           [O_MN, r'$(1-p)^m$', r'$1-(1-p)^n$'],
           [r"La loi géométrique est sans mémoire : $P_{X>m}(X>m+n)=P(X>n)=(1-p)^n$. Les $m$ échecs"
            r" déjà subis ne comptent plus.",
            r"$(1-p)^{m+n}$ est $P(X>m+n)$, sans la condition « déjà $m$ échecs »."], H_W3)],
    specs_choix(0, 'P(X = k)', ['P(X > k)', 'p^k', 'P(X ⩽ k)'])
    + specs_choix(1, 'P(X ⩽ k)', ['P(X > k)', 'P(X = k)', 'k P(X = k)'])
    + specs_choix(2, 'P(X > k)', ['P(X ⩽ k)', 'exposant k − 1', '1 − p^k'])
    + specs_choix(3, 'P(X ⩾ k)', ['P(X > k)', 'P(X ⩽ k)', 'P(X = k)'])
    + specs_choix(4, 'absence de mémoire', ['(1 − p)^(m + n)', '(1 − p)^m', '1 − (1 − p)^n']),
    'Choisir l\'expression sans calculer : P(X = k), P(X ⩽ k), P(X > k), P(X ⩾ k) et « déjà m échecs,'
    ' encore plus de n » (absence de mémoire)', delay=45))

# =============================================================================================
# W4 — Méthode : justifier qu'une variable suit une loi géométrique (étapes à ranger)
# =============================================================================================

H_W4 = "On décrit d'abord une seule épreuve, puis sa répétition, puis ce que donne X."
ajouter('W4-methode-justifier-loi-geometrique', modele(
    'Méthode : justifier qu\'une variable suit une loi géométrique (étapes)', N_GEO, 'TCOMP-368', 2,
    [ranger(r"On lance un dé équilibré jusqu'à obtenir $6$. $X$ est le nombre de lancers effectués."
            r" Pour justifier la loi de $X$, remets les étapes dans l'ordre.",
            [r"Un lancer est une épreuve à deux issues : succès « $6$ », échec « pas $6$ ».",
             r"La probabilité du succès est $p=\dfrac{1}{6}$.",
             r"Les lancers sont identiques et indépendants, et on les répète jusqu'au premier succès.",
             r"$X$ est le rang du premier succès.",
             r"Donc $X$ suit la loi géométrique de paramètre $\dfrac{1}{6}$."],
            [r"Une épreuve à deux issues, de succès $\dfrac{1}{6}$, répétée de façon identique et"
             r" indépendante jusqu'au premier succès, dont $X$ donne le rang : $X$ suit la loi"
             r" géométrique de paramètre $\dfrac{1}{6}$."], H_W4),
     ranger(r"Une urne contient $2$ boules rouges et $8$ boules blanches. On tire une boule, on note sa"
            r" couleur et on la **remet** ; on recommence jusqu'à tirer une boule rouge. $X$ est le"
            r" nombre de tirages. Pour justifier la loi de $X$, remets les étapes dans l'ordre.",
            [r"Un tirage est une épreuve à deux issues : succès « rouge », échec « blanche ».",
             r"La probabilité du succès est $p=\dfrac{2}{10}=0{,}2$.",
             r"Les tirages se font avec remise : ils sont identiques et indépendants, répétés jusqu'au"
             r" premier succès.",
             r"$X$ est le rang du premier succès.",
             r"Donc $X$ suit la loi géométrique de paramètre $0{,}2$."],
            [r"Avec remise, la composition de l'urne ne change pas : les tirages sont identiques et"
             r" indépendants, et $X$ suit la loi géométrique de paramètre $0{,}2$.",
             r"Sans remise, ce ne serait plus le cas : $X$ ne suivrait pas une loi géométrique."],
            H_W4)],
    specs_ranger(0, ORDRES['W4-0']) + specs_ranger(1, ORDRES['W4-1']),
    'Ranger les étapes : épreuve à deux issues, probabilité du succès, répétition identique et'
    ' indépendante jusqu\'au premier succès, X rang du premier succès, donc X suit une loi géométrique',
    delay=60))

# =============================================================================================
# W5 — Binomiale, géométrique ou aucune ?
# =============================================================================================

L_BIN = 'une loi binomiale'
L_GEO = 'une loi géométrique'
L_AUC = 'ni l\'une ni l\'autre'
H_W5 = "Le nombre d'essais est-il fixé à l'avance ? Que compte X : des succès, ou un rang ?"
Q_W5 = '\n\nQuelle loi suit $X$ ?'
ajouter('W5-application-binomiale-ou-geometrique', modele(
    'Loi binomiale, loi géométrique ou aucune des deux ?', N_GEO, 'TCOMP-368', 2,
    [choix(r"Un joueur tire $20$ fois au but ; il marque à chaque tir avec la probabilité $0{,}7$,"
           r" indépendamment des autres tirs. $X$ est le nombre de buts marqués." + Q_W5, L_BIN,
           [L_GEO, L_AUC],
           [r"Le nombre d'essais est fixé ($20$) et $X$ compte les succès : $X$ suit la loi binomiale"
            r" $\mathcal{B}(20\,;0{,}7)$.",
            r"Une loi géométrique donnerait le **rang** du premier but, pas le nombre de buts."], H_W5),
     choix(r"Un joueur tire au but jusqu'à marquer ; il marque à chaque tir avec la probabilité"
           r" $0{,}7$, indépendamment des autres tirs. $X$ est le nombre de tirs effectués." + Q_W5,
           L_GEO, [L_BIN, L_AUC],
           [r"Les tirs sont identiques et indépendants, répétés jusqu'au premier succès, et $X$ en"
            r" donne le rang : $X$ suit la loi géométrique de paramètre $0{,}7$.",
            r"Ce n'est pas une loi binomiale : le nombre de tirs n'est pas fixé à l'avance."], H_W5),
     choix(r"Une urne contient $3$ boules rouges et $7$ boules noires. On tire une boule **sans la"
           r" remettre**, jusqu'à obtenir une boule rouge. $X$ est le nombre de tirages." + Q_W5,
           L_AUC, [L_GEO, L_BIN],
           [r"Sans remise, la probabilité de tirer rouge change d'un tirage à l'autre : les tirages"
            r" ne sont ni identiques ni indépendants. $X$ ne suit pas une loi géométrique.",
            r"D'ailleurs $X$ vaut au plus $8$ : une loi géométrique prend toutes les valeurs"
            r" $1$, $2$, $3$, …"], H_W5),
     choix(r"On lance un dé équilibré jusqu'à obtenir $6$. $X$ est le nombre de lancers **ratés**"
           r" avant le premier $6$." + Q_W5, L_AUC, [L_GEO, L_BIN],
           [r"Le rang du premier $6$, $Y$, suit la loi géométrique de paramètre $\dfrac{1}{6}$, et"
            r" $X=Y-1$.",
            r"$X$ peut valoir $0$, ce qu'une loi géométrique ne fait pas (ses valeurs commencent à"
            r" $1$) : $X$ ne suit ni une loi géométrique ni une loi binomiale."], H_W5)],
    specs_choix(0, 'binomiale', ['géométrique', 'aucune'])
    + specs_choix(1, 'géométrique', ['binomiale', 'aucune'])
    + specs_choix(2, 'aucune (sans remise)', ['géométrique', 'binomiale'])
    + specs_choix(3, 'aucune (X − 1)', ['géométrique', 'binomiale']),
    'Reconnaître la loi : nombre de succès en n essais (binomiale), rang du premier succès (géométrique),'
    ' tirages sans remise (aucune), nombre d\'échecs avant le premier succès (aucune, c\'est Y − 1)',
    delay=45))

# =============================================================================================
# W6 — Seuil par ln
# =============================================================================================

M_ARR = (r"Ce nombre ne vérifie pas encore l'inégalité : $n$ doit dépasser le quotient des"
         r" logarithmes, on prend l'entier **suivant**. Attention, diviser par $\ln(1-p)<0$ change le"
         r" sens de l'inégalité.")
M_LNP = r"La probabilité d'un échec est $1-p$ : c'est $\ln(1-p)$ qui doit apparaître, pas $\ln p$."
M_COMP = (r"Relis l'évènement : $P(X\leqslant n)\geqslant s$ revient à $P(X>n)\leqslant 1-s$,"
          r" c'est-à-dire $(1-p)^n\leqslant 1-s$.")
M_COMP2 = r"Tu as pris le seuil à l'envers : il faut $(1-p)^n<s$, avec la probabilité donnée."
H_W6 = r"Écris la probabilité avec $(1-p)^n$, puis passe au logarithme."

W6 = [  # (p affiché, p, s, sens, situation, question, n de l'erreur « complément »)
    ('0{,}3', 0.3, 0.05, '<=',
     r"Un joueur réussit un lancer franc avec la probabilité $0{,}3$, les lancers étant"
     r" indépendants. $X$ est le rang du premier lancer réussi : $X$ suit la loi géométrique de"
     r" paramètre $0{,}3$.",
     r"Quel est le plus petit nombre $n$ de lancers tel que $P(X\leqslant n)\geqslant0{,}95$ ?", 0.95),
    ('0{,}1', 0.1, 0.01, '<',
     r"Un ticket à gratter est gagnant avec la probabilité $0{,}1$, les tickets étant indépendants."
     r" $X$ est le rang du premier ticket gagnant : $X$ suit la loi géométrique de paramètre"
     r" $0{,}1$.",
     r"Quel est le plus petit nombre $n$ tel que $P(X>n)<0{,}01$ ?", 0.99),
    (r'\dfrac{1}{6}', 1 / 6, 0.01, '<=',
     r"On lance un dé équilibré jusqu'à obtenir $6$. $X$ est le nombre de lancers : $X$ suit la loi"
     r" géométrique de paramètre $\dfrac{1}{6}$.",
     r"Quel est le plus petit nombre $n$ de lancers tel que $P(X\leqslant n)\geqslant0{,}99$ ?", 0.99),
]
v_w6, s_w6 = [], []
for vi, (pa, p, s, sens, situation, question, s_faux) in enumerate(W6):
    n = seuil(p, s, sens)
    n_lnp = seuil(1 - p, s, sens)          # ln p au lieu de ln(1 − p)
    n_comp = seuil(p, s_faux, sens)        # seuil pris à l'envers
    distinctes(f'W6 v{vi}', n, [n - 1, n_lnp, n_comp])
    q = math.log(s) / math.log(1 - p)
    m_comp = M_COMP if sens == '<=' else M_COMP2
    inegalite = r'\leqslant' if sens == '<=' else '<'
    sd = f'{s}'.replace('.', '{,}')
    v_w6.append(variation(
        situation + '\n\n' + question + '\n\n$n=?$',
        [case(str(n), [erreur(str(n - 1), M_ARR, 'Entier précédent'),
                       erreur(str(n_lnp), M_LNP, 'ln p'),
                       erreur(str(n_comp), m_comp, 'Seuil à l\'envers')])],
        [r"$P(X>n)=(1-" + pa + r")^n$" + (
            r", donc $P(X\leqslant n)\geqslant1-" + sd + r"$ équivaut à $(1-" + pa + r")^n\leqslant"
            + sd + '$.' if sens == '<=' else r" : on résout $(1-" + pa + r")^n<" + sd + '$.'),
         r"La fonction $\ln$ est croissante : $n\ln(1-" + pa + r")" + inegalite + r"\ln" + sd
         + r"$. On divise par $\ln(1-" + pa + r")<0$, ce qui **change le sens** : $n"
         + (r'\geqslant' if sens == '<=' else '>') + r"\dfrac{\ln" + sd + r"}{\ln(1-" + pa
         + r")}\approx" + f'{q:.2f}'.replace('.', '{,}') + '$.',
         r"Le plus petit entier qui convient est $n=" + P0 + str(n) + r"}$."], H_W6))
    s_w6 += [spec('Réponse juste', vi, str(n), 'correct'),
             spec('Entier précédent', vi, str(n - 1), 'incorrect', message=M_ARR),
             spec('ln p', vi, str(n_lnp), 'incorrect', message=M_LNP),
             spec('Seuil à l\'envers', vi, str(n_comp), 'incorrect', message=m_comp)]
ajouter('W6-application-seuil-par-logarithme', modele(
    'Loi géométrique : trouver un seuil avec le logarithme', N_GEO, 'TCOMP-298',
    3, v_w6, s_w6,
    'Seuil par le logarithme : plus petit n tel que P(X ⩽ n) ⩾ s ou P(X > n) < s, (1 − p)^n et'
    ' division par ln(1 − p) < 0 ; lancers francs, tickets, dé', delay=120))

# =============================================================================================
# W7 — Espérance
# =============================================================================================

M_P = r"C'est $p$, la probabilité de succès à chaque essai. Le nombre moyen d'essais est $\dfrac{1}{p}$."
M_1MP = r"$\dfrac{1}{1-p}$ fait intervenir l'échec : l'espérance est $\dfrac{1}{p}$."
M_RATES = r"C'est le nombre moyen d'essais **ratés** avant le succès : il faut compter le succès aussi."
M_E = r"C'est le nombre moyen d'essais. Puisque $E(X)=\dfrac{1}{p}$, on a $p=\dfrac{1}{E(X)}$."
M_1ME = r"C'est la probabilité d'un échec, $1-p$ ; on cherche $p$."
M_ESUP = r"Ne compte pas le succès à part : $E(X)=\dfrac{1}{p}$ inclut déjà le dernier essai."
H_W7 = r"Pour une loi géométrique de paramètre $p$, $E(X)=\dfrac{1}{p}$."

distinctes('W7 v0', 5, [0.2, 1.25, 4])
distinctes('W7 v1', 1 / 8, [8, 7 / 8, 1 / 9])
distinctes('W7 v2 Ana', 4, [0.25, 4 / 3, 3])
distinctes('W7 v2 Bilal', 5, [0.2, 1.25, 4])
CHOIX_W7 = ['Ana', 'Bilal', 'les deux autant']
v_w7 = [
    variation(r"Un archer atteint le centre de la cible avec la probabilité $0{,}2$ à chaque tir, les"
              r" tirs étant indépendants. $X$ est le rang du premier tir au centre."
              '\n\nCombien de tirs lui faut-il en moyenne pour atteindre le centre ?\n\n$E(X)=?$',
              [case('5', [erreur('0.2', M_P, 'p'), erreur(r'\frac{5}{4}', M_1MP, '1/(1 − p)'),
                          erreur('4', M_RATES, '(1 − p)/p')])],
              [r"$X$ suit la loi géométrique de paramètre $0{,}2$, donc $E(X)=\dfrac{1}{0{,}2}=" + P0
               + r"5}$.",
               r"Il faut en moyenne $5$ tirs, le tir réussi compris."], H_W7),
    variation(r"Un joueur de fléchettes vise le centre. Les lancers sont indépendants et réussissent"
              r" tous avec la même probabilité $p$. Il lui faut en moyenne $8$ lancers pour toucher"
              r" le centre une première fois." '\n\nQue vaut $p$ ?\n\n$p=?$',
              [case(r'\frac{1}{8}', [erreur('8', M_E, 'E au lieu de p'),
                                     erreur(r'\frac{7}{8}', M_1ME, '1 − p'),
                                     erreur(r'\frac{1}{9}', M_ESUP, '1/(E + 1)')])],
              [r"Le rang $X$ du premier lancer réussi suit la loi géométrique de paramètre $p$, et"
               r" $E(X)=\dfrac{1}{p}=8$.",
               r"Donc $p=" + P0 + r"\dfrac{1}{8}}=0{,}125$."], H_W7),
    variation(r"Ana et Bilal jouent aux fléchettes. À chaque lancer, Ana touche le centre avec la"
              r" probabilité $0{,}25$, et Bilal avec la probabilité $0{,}2$ ; les lancers sont"
              r" indépendants. Chacun lance jusqu'à toucher le centre."
              '\n\nNombre moyen de lancers d\'Ana : $?$\n\nNombre moyen de lancers de Bilal : $?$'
              '\n\nQui attend le moins, en moyenne, avant de toucher le centre ?'
              '\n\n```choix\n' + ''.join('- ' + c + '\n' for c in CHOIX_W7) + '```',
              [case('4', [erreur('0.25', M_P, 'p'), erreur(r'\frac{4}{3}', M_1MP, '1/(1 − p)'),
                          erreur('3', M_RATES, '(1 − p)/p')]),
               case('5', [erreur('0.2', M_P, 'p'), erreur(r'\frac{5}{4}', M_1MP, '1/(1 − p)'),
                          erreur('4', M_RATES, '(1 − p)/p')]),
               {'expectedAnswer': '0'}],
              [r"Ana : $E(X)=\dfrac{1}{0{,}25}=" + P0 + r"4}$. Bilal : $E(Y)=\dfrac{1}{0{,}2}=" + P0
               + r"5}$.",
               r"Ana attend moins en moyenne : plus $p$ est grand, plus $\dfrac{1}{p}$ est petit."],
              H_W7),
]
s_w7 = [
    spec('Réponse juste', 0, '5', 'correct'),
    spec('p', 0, '0{,}2', 'incorrect', message=M_P),
    spec('1/(1 − p)', 0, r'\frac{5}{4}', 'incorrect', message=M_1MP),
    spec('(1 − p)/p', 0, '4', 'incorrect', message=M_RATES),
    spec('Réponse juste', 1, r'\frac{1}{8}', 'correct'),
    spec('Réponse juste (décimale)', 1, '0{,}125', 'correct'),
    spec('E au lieu de p', 1, '8', 'incorrect', message=M_E),
    spec('1 − p', 1, r'\frac{7}{8}', 'incorrect', message=M_1ME),
    spec('1/(E + 1)', 1, r'\frac{1}{9}', 'incorrect', message=M_ESUP),
    spec('Réponses justes', 2, ['4', '5', '0'], 'correct'),
    spec('p (Ana)', 2, ['0{,}25', '5', '0'], 'incorrect', message=M_P),
    spec('1/(1 − p) (Ana)', 2, [r'\frac{4}{3}', '5', '0'], 'incorrect', message=M_1MP),
    spec('(1 − p)/p (Ana)', 2, ['3', '5', '0'], 'incorrect', message=M_RATES),
    spec('p (Bilal)', 2, ['4', '0{,}2', '0'], 'incorrect', message=M_P),
    spec('(1 − p)/p (Bilal)', 2, ['4', '4', '0'], 'incorrect', message=M_RATES),
    spec('Choix Bilal', 2, ['4', '5', '1'], 'incorrect'),
    spec('Choix autant', 2, ['4', '5', '2'], 'incorrect'),
]
ajouter('W7-application-esperance-loi-geometrique', modele(
    'Loi géométrique : nombre moyen d\'essais et paramètre p', N_GEO, 'TCOMP-365', 2, v_w7, s_w7,
    'Espérance d\'une loi géométrique : E à partir de p, p à partir du nombre moyen d\'essais, lequel de'
    ' deux joueurs attend le moins', delay=60, shared={'blankDefaults': {'acceptDecimal': True}}))

# =============================================================================================
# W8 — Absence de mémoire en situation
# =============================================================================================

M_MN = (r"C'est $P(X>m+n)$, calculée depuis le départ. On sait déjà que les $m$ premiers essais ont"
        r" échoué : la probabilité est conditionnelle, et la loi est sans mémoire.")
M_M = r"C'est la probabilité des échecs déjà subis, qui sont acquis : ils ne comptent plus."
M_COMPL = r"C'est la probabilité contraire : réussir avant d'avoir fait ces essais supplémentaires."
M_P6 = (r"C'est $P(X=6)$, calculée depuis le départ : on sait déjà que les $5$ premiers lancers sont"
        r" ratés, et la loi est sans mémoire.")
M_P5 = r"C'est $P(X>5)$, la probabilité des $5$ échecs déjà subis : ils sont acquis."
M_ECH = r"C'est la probabilité de rater ce lancer, pas de le réussir."
H_W8 = r"La loi géométrique est sans mémoire : $P_{X>m}(X>m+n)=P(X>n)$."

r0 = 0.8 ** 4
r2 = 0.98 ** 10
distinctes('W8 v0', round(r0, 3), [round(0.8 ** 7, 3), round(0.8 ** 3, 3), round(1 - r0, 3)])
distinctes('W8 v1', 1 / 6, [(5 / 6) ** 5 / 6, (5 / 6) ** 5, 5 / 6])
distinctes('W8 v2', round(r2, 3), [round(0.98 ** 40, 3), round(0.98 ** 30, 3), round(1 - r2, 3)])
A0, A0v = arr3(r0)
E01, E01v = arr3(0.8 ** 7)
E02, E02v = arr3(0.8 ** 3)
E03, E03v = arr3(1 - r0)
A2, A2v = arr3(r2)
E21, E21v = arr3(0.98 ** 40)
E22, E22v = arr3(0.98 ** 30)
E23, E23v = arr3(1 - r2)
v_w8 = [
    variation(r"Un archer atteint le centre avec la probabilité $0{,}2$ à chaque tir, les tirs étant"
              r" indépendants. $X$ est le rang du premier tir au centre. Il a déjà raté ses $3$"
              r" premiers tirs." '\n\nQuelle est la probabilité qu\'il lui faille encore **plus de**'
              r' $4$ tirs pour atteindre le centre ? Arrondis à $10^{-3}$.'
              '\n\n$P_{X>3}(X>7)\\approx?$',
              [case(A0, [erreur(E01, M_MN, '(1 − p)^(m + n)'), erreur(E02, M_M, '(1 − p)^m'),
                         erreur(E03, M_COMPL, '1 − (1 − p)^n')])],
              [r"La loi géométrique est sans mémoire : $P_{X>3}(X>3+4)=P(X>4)$.",
               r"$P(X>4)=0{,}8^4\approx" + P0 + A0v + r"}$ : les $3$ tirs ratés ne changent rien."],
              H_W8),
    variation(r"On lance un dé équilibré jusqu'à obtenir $6$. $X$ est le nombre de lancers. Les $5$"
              r" premiers lancers n'ont pas donné $6$." '\n\nQuelle est la probabilité d\'obtenir $6$'
              r' au lancer suivant ? Donne la valeur exacte.' '\n\n$P_{X>5}(X=6)=?$',
              [case(r'\frac{1}{6}', [erreur(r'\left(\frac{5}{6}\right)^{5}\times\frac{1}{6}', M_P6,
                                            'P(X = 6)'),
                                     erreur(r'\left(\frac{5}{6}\right)^{5}', M_P5, 'P(X > 5)'),
                                     erreur(r'\frac{5}{6}', M_ECH, 'Échec')])],
              [r"$P_{X>5}(X=6)=\dfrac{P(X=6)}{P(X>5)}=\dfrac{\left(\frac{5}{6}\right)^5\times\frac{1}{6}}"
               r"{\left(\frac{5}{6}\right)^5}=" + P0 + r"\dfrac{1}{6}}$.",
               r"Le dé n'a pas de mémoire : le sixième lancer a la même probabilité de donner $6$ que"
               r" le premier."], 'Le dé ne se souvient pas des lancers ratés.'),
    variation(r"Chaque jour, un composant électronique tombe en panne avec la probabilité $0{,}02$,"
              r" indépendamment des jours précédents. $X$ est le jour de la panne : $X$ suit la loi"
              r" géométrique de paramètre $0{,}02$. Le composant fonctionne déjà depuis $30$ jours."
              '\n\nQuelle est la probabilité qu\'il fonctionne encore **plus de** $10$ jours ?'
              r' Arrondis à $10^{-3}$.' '\n\n$P_{X>30}(X>40)\\approx?$',
              [case(A2, [erreur(E21, M_MN, '(1 − p)^(m + n)'), erreur(E22, M_M, '(1 − p)^m'),
                         erreur(E23, M_COMPL, '1 − (1 − p)^n')])],
              [r"La loi géométrique est sans mémoire : $P_{X>30}(X>30+10)=P(X>10)$.",
               r"$P(X>10)=0{,}98^{10}\approx" + P0 + A2v + r"}$ : un composant sans usure n'est pas"
               r" « fatigué » après $30$ jours."], H_W8),
]
s_w8 = [
    spec('Réponse juste', 0, A0v, 'correct'),
    spec('(1 − p)^(m + n)', 0, E01v, 'incorrect', message=M_MN),
    spec('(1 − p)^m', 0, E02v, 'incorrect', message=M_M),
    spec('1 − (1 − p)^n', 0, E03v, 'incorrect', message=M_COMPL),
    spec('Réponse juste', 1, r'\frac{1}{6}', 'correct'),
    spec('P(X = 6)', 1, r'\left(\frac{5}{6}\right)^{5}\times\frac{1}{6}', 'incorrect', message=M_P6),
    spec('P(X > 5)', 1, r'\left(\frac{5}{6}\right)^{5}', 'incorrect', message=M_P5),
    spec('Échec', 1, r'\frac{5}{6}', 'incorrect', message=M_ECH),
    spec('Réponse juste', 2, A2v, 'correct'),
    spec('(1 − p)^(m + n)', 2, E21v, 'incorrect', message=M_MN),
    spec('(1 − p)^m', 2, E22v, 'incorrect', message=M_M),
    spec('1 − (1 − p)^n', 2, E23v, 'incorrect', message=M_COMPL),
]
ajouter('W8-application-absence-de-memoire-en-situation', modele(
    'Loi géométrique sans mémoire : déjà m échecs, et ensuite ?', N_MEM, 'TCOMP-301', 2, v_w8, s_w8,
    'Absence de mémoire en situation : déjà m échecs, plus de n essais de plus ; réussir au prochain'
    ' lancer ; composant qui a déjà fonctionné 30 jours', delay=90,
    shared={'blankDefaults': {'acceptDecimal': True}}))

# =============================================================================================
# W9 — Problèmes « temps d'attente »
# =============================================================================================

M_PN = r"$p^n$ est la probabilité de $n$ succès de suite. Ici, on veut $n$ **échecs** de suite : $(1-p)^n$."
M_EXP = r"Vérifie l'exposant : pour $\{X>n\}$, ce sont $n$ échecs de suite, $(1-p)^n$."
M_EXPK = (r"Vérifie l'exposant : pour $\{X=k\}$, ce sont $k-1$ échecs, puis un succès :"
          r" $(1-p)^{k-1}\,p$.")
M_INV = r"Tu as échangé $p$ et $1-p$ : les échecs ont la probabilité $1-p$."
M_OUBLI = r"Il manque le succès final : $\{X=k\}$, c'est $k-1$ échecs **puis un succès**."
M_CONTR = r"C'est la probabilité contraire, $P(X\leqslant n)$."
H_W9 = 'Écris d\'abord la loi de X et son paramètre, puis traduis chaque question en évènement.'
CHOIX_CRUE = [r"Faux : $100$ ans est une durée **moyenne** ; la crue peut revenir dès l'année suivante",
              r"Vrai : en moyenne, une crue a lieu tous les $100$ ans",
              r"Vrai : la probabilité d'une crue est de $0{,}01$ par an, il faut donc $100$ ans"]

# v0 : crue centennale
c_b, c_bv = arr3(0.99 ** 30)
c_e1, c_e1v = arr3(0.99 ** 29)
c_e2, c_e2v = arr3(1 - 0.99 ** 30)
distinctes('W9 v0 a', 100, [0.01, 99, 100 / 99])
distinctes('W9 v0 b', round(0.99 ** 30, 3), [0, round(0.99 ** 29, 3), round(1 - 0.99 ** 30, 3)])
# v1 : appels
a_a, a_av = arr3(0.85 ** 2 * 0.15)
a_e1, a_e1v = arr3(0.85 ** 3 * 0.15)
a_e2, a_e2v = arr3(0.15 ** 2 * 0.85)
a_e3, a_e3v = arr3(0.85 ** 2)
a_b, a_bv = arr3(0.85 ** 5)
a_f1, a_f1v = arr3(0.85 ** 4)
a_f2, a_f2v = arr3(1 - 0.85 ** 5)
distinctes('W9 v1 a', round(0.85 ** 2 * 0.15, 3),
           [round(0.85 ** 3 * 0.15, 3), round(0.15 ** 2 * 0.85, 3), round(0.85 ** 2, 3)])
distinctes('W9 v1 b', round(0.85 ** 5, 3), [0, round(0.85 ** 4, 3), round(1 - 0.85 ** 5, 3)])
# v2 : composant
k_b, k_bv = arr3(0.995 ** 100)
k_e1, k_e1v = arr3(0.995 ** 99)
k_e2, k_e2v = arr3(1 - 0.995 ** 100)
distinctes('W9 v2 a', 200, [0.005, 199, 1 / 0.995])
distinctes('W9 v2 b', round(0.995 ** 100, 3), [0, round(0.995 ** 99, 3), round(1 - 0.995 ** 100, 3)])
M_DUREE = r"C'est $1-p$ : le nombre moyen d'années (ou de jours) est $\dfrac{1}{p}$."

v_w9 = [
    variation(r"Une crue est dite **centennale** quand, chaque année, elle a la probabilité $0{,}01$ de"
              r" se produire, indépendamment des autres années. $X$ est le rang de l'année de la"
              r" prochaine crue (l'année qui vient a le rang $1$)."
              '\n\nNombre moyen d\'années d\'attente : $E(X)=?$'
              '\n\nProbabilité qu\'il n\'y ait aucune crue pendant les $30$ prochaines années, arrondie'
              r' à $10^{-3}$ : $?$'
              '\n\nUne crue centennale vient d\'avoir lieu. « La prochaine n\'aura pas lieu avant'
              ' $100$ ans. » Vrai ou faux ?'
              '\n\n```choix\n' + ''.join('- ' + c + '\n' for c in CHOIX_CRUE) + '```',
              [case('100', [erreur('0.01', M_P, 'p'), erreur('99', M_RATES, '(1 − p)/p'),
                            erreur(r'\frac{100}{99}', M_1MP, '1/(1 − p)')]),
               case(c_b, [erreur('0', M_PN, 'p^n'), erreur(c_e1, M_EXP, 'Exposant n − 1'),
                          erreur(c_e2, M_CONTR, 'Complément')]),
               {'expectedAnswer': '0'}],
              [r"$X$ suit la loi géométrique de paramètre $0{,}01$ : $E(X)=\dfrac{1}{0{,}01}=" + P0
               + r"100}$.",
               r"Aucune crue en $30$ ans : $P(X>30)=0{,}99^{30}\approx" + P0 + c_bv + r"}$.",
               r"$100$ ans est une moyenne, pas une durée certaine : $P(X=1)=0{,}01$, la crue peut"
               r" revenir dès l'année suivante (la loi est sans mémoire)."], H_W9),
    variation(r"Un standard téléphonique reçoit, chaque minute, un appel avec la probabilité $0{,}15$,"
              r" indépendamment des autres minutes. $X$ est le rang de la minute du premier appel."
              r" Arrondis à $10^{-3}$." '\n\nProbabilité que le premier appel arrive à la $3^e$'
              r' minute : $P(X=3)\approx?$'
              '\n\nProbabilité qu\'aucun appel n\'arrive pendant les $5$ premières minutes :'
              r' $P(X>5)\approx?$',
              [case(a_a, [erreur(a_e1, M_EXPK, 'Exposant k'), erreur(a_e2, M_INV, 'p et 1 − p'),
                          erreur(a_e3, M_OUBLI, 'Succès oublié')]),
               case(a_b, [erreur('0', M_PN, 'p^n'), erreur(a_f1, M_EXP, 'Exposant n − 1'),
                          erreur(a_f2, M_CONTR, 'Complément')])],
              [r"$X$ suit la loi géométrique de paramètre $0{,}15$.",
               r"$P(X=3)=0{,}85^2\times0{,}15\approx" + P0 + a_av + r"}$ : deux minutes sans appel,"
               r" puis un appel.",
               r"$P(X>5)=0{,}85^5\approx" + P0 + a_bv + r"}$ : cinq minutes sans appel."], H_W9),
    variation(r"Chaque jour, une ampoule grille avec la probabilité $0{,}005$, indépendamment des jours"
              r" précédents. $X$ est le jour où elle grille."
              '\n\nDurée de vie moyenne, en jours : $E(X)=?$'
              '\n\nProbabilité qu\'elle fonctionne encore après $100$ jours, arrondie à $10^{-3}$ :'
              r' $P(X>100)\approx?$',
              [case('200', [erreur('0.005', M_P, 'p'), erreur('199', M_RATES, '(1 − p)/p'),
                            erreur(r'\frac{200}{199}', M_1MP, '1/(1 − p)')]),
               case(k_b, [erreur('0', M_PN, 'p^n'), erreur(k_e1, M_EXP, 'Exposant n − 1'),
                          erreur(k_e2, M_CONTR, 'Complément')])],
              [r"$X$ suit la loi géométrique de paramètre $0{,}005$ : $E(X)=\dfrac{1}{0{,}005}=" + P0
               + r"200}$ jours.",
               r"$P(X>100)=0{,}995^{100}\approx" + P0 + k_bv + r"}$ : $100$ jours sans panne."], H_W9),
]
s_w9 = [
    spec('Réponses justes', 0, ['100', c_bv, '0'], 'correct'),
    spec('p', 0, ['0{,}01', c_bv, '0'], 'incorrect', message=M_P),
    spec('(1 − p)/p', 0, ['99', c_bv, '0'], 'incorrect', message=M_RATES),
    spec('1/(1 − p)', 0, [r'\frac{100}{99}', c_bv, '0'], 'incorrect', message=M_1MP),
    spec('p^n', 0, ['100', '0', '0'], 'incorrect', message=M_PN),
    spec('Exposant n − 1', 0, ['100', c_e1v, '0'], 'incorrect', message=M_EXP),
    spec('Complément', 0, ['100', c_e2v, '0'], 'incorrect', message=M_CONTR),
    spec('Durée certaine', 0, ['100', c_bv, '1'], 'incorrect'),
    spec('Réponses justes', 1, [a_av, a_bv], 'correct'),
    spec('Exposant k', 1, [a_e1v, a_bv], 'incorrect', message=M_EXPK),
    spec('p et 1 − p', 1, [a_e2v, a_bv], 'incorrect', message=M_INV),
    spec('Succès oublié', 1, [a_e3v, a_bv], 'incorrect', message=M_OUBLI),
    spec('p^n', 1, [a_av, '0'], 'incorrect', message=M_PN),
    spec('Exposant n − 1', 1, [a_av, a_f1v], 'incorrect', message=M_EXP),
    spec('Complément', 1, [a_av, a_f2v], 'incorrect', message=M_CONTR),
    spec('Réponses justes', 2, ['200', k_bv], 'correct'),
    spec('p', 2, ['0{,}005', k_bv], 'incorrect', message=M_P),
    spec('(1 − p)/p', 2, ['199', k_bv], 'incorrect', message=M_RATES),
    spec('1/(1 − p)', 2, [r'\frac{200}{199}', k_bv], 'incorrect', message=M_1MP),
    spec('p^n', 2, ['200', '0'], 'incorrect', message=M_PN),
    spec('Exposant n − 1', 2, ['200', k_e1v], 'incorrect', message=M_EXP),
    spec('Complément', 2, ['200', k_e2v], 'incorrect', message=M_CONTR),
]
ajouter('W9-probleme-temps-d-attente', modele(
    'Problème : temps d\'attente du premier évènement (loi géométrique)', N_GEO, 'TCOMP-368', 3,
    v_w9, s_w9,
    'Temps d\'attente : crue centennale (moyenne de 100 ans, aucune crue en 30 ans, 100 ans n\'est pas'
    ' une durée certaine), premier appel au standard, durée de vie d\'une ampoule', delay=180,
    shared={'blankDefaults': {'acceptDecimal': True}}))

# =============================================================================================
# W10 — Simuler la loi géométrique en Python
# =============================================================================================

PY_W10 = '''```python-a-ecrire
fonction: premier_succes
depart: |
  from random import random

  def premier_succes(p):
      n = 1
      while ...:
          n = n + 1
      return n
solution: |
  from random import random

  def premier_succes(p):
      n = 1
      while random() >= p:
          n = n + 1
      return n
essais: premier_succes(0.5) ; premier_succes(0.2) ; premier_succes(0.9) ; premier_succes(0.1)
exiger: boucle
```'''
PY_MOY = '''```python
from random import random

def premier_succes(p):
    n = 1
    while random() >= p:
        n = n + 1
    return n

def moyenne(p, N):
    S = 0
    for i in range(N):
        S = S + premier_succes(p)
    return S / N
```'''
v_w10 = [
    {'statement': r"Un essai réussit avec la probabilité `p`. En Python, `random()` renvoie un nombre au"
     r" hasard entre $0$ et $1$ : l'essai est réussi quand `random() < p`."
     '\n\nComplète la condition de la boucle pour que `premier_succes(p)` renvoie le rang du premier'
     ' essai réussi (le premier essai a le rang $1$).\n\n' + PY_W10,
     'variables': [],
     'correction': {'steps': [
         r"Tant que l'essai échoue, c'est-à-dire tant que `random() >= p`, on compte un essai de plus :"
         r" `while random() >= p:`.",
         r"Chaque passage dans la condition fait un nouvel essai. La valeur renvoyée suit la loi"
         r" géométrique de paramètre `p`."]},
     'hint': "L'essai échoue quand random() n'est pas inférieur à p."},
    choix(r"On simule la loi géométrique avec les fonctions ci-dessous.\n\n" + PY_MOY
          + '\n\n`moyenne(0.2, 1000)` renvoie `5.043`. Que peut-on en dire ?',
          r"C'est proche de $E(X)=\dfrac{1}{0{,}2}=5$ : la moyenne de nombreuses simulations est"
          r" proche de l'espérance",
          [r"Le programme est faux : il devrait renvoyer exactement $5$",
           r"C'est la probabilité de réussir au cinquième essai",
           r"Un nouvel appel de `moyenne(0.2, 1000)` renverra encore `5.043`"],
          [r"`moyenne(p, N)` fait la moyenne de $N$ rangs de premier succès. Pour $N$ grand, elle est"
           r" proche de l'espérance $E(X)=\dfrac{1}{p}=5$.",
           r"Elle n'est pas exactement $5$ et change d'un appel à l'autre : c'est une simulation."],
          r"Que vaut l'espérance d'une loi géométrique de paramètre $0{,}2$ ?"),
]
v_w10[1]['statement'] = v_w10[1]['statement'].replace('\\n\\n', '\n\n')
ajouter('W10-algorithme-simuler-loi-geometrique', modele(
    'Algorithme : simuler le rang du premier succès en Python', N_GEO, 'TCOMP-293', 2, v_w10,
    [spec('Programme Python (compté juste d\'office)', 0, '', 'correct')]
    + specs_choix(1, 'proche de E(X)', ['exactement 5', 'P(X = 5)', 'même valeur']),
    'Simulation de la loi géométrique : compléter la condition while random() >= p de premier_succes(p),'
    ' puis comparer la moyenne de 1000 simulations à 1/p', delay=120))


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
