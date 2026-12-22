"""Écrit les 20 modèles neufs du chantier series-tcomp-ajustement (Terminale maths complémentaires,
« Chercher une loi dans un nuage de points : l'ajustement ») dans scripts/questions/tcomp-series-ajustement/.

Phase 0 validée par David le 2026-12-13 : docs/archive/wip/series-tcomp-ajustement-progress.md, section « Lot des
modèles : phase 0 », N1 à N20. Écart à la phase 0 : N16 est tagué TCOMP-323 (changement de variable), pas
TCOMP-328 : un point doit être sur le nœud du modèle ou sur sa notion (migration-rangement.ts).

Formes : Cours = cartes (`courseCard`) et choix ; Méthodes = choix simple de la démarche, sans calcul, ou
étapes à ranger ; Problèmes = cases, trois erreurs prévues par case. Un coup de pouce par variation.

Usage : python3 docs/wip/questions/series-tcomp-ajustement.py scripts/questions/tcomp-series-ajustement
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




N_NUAGE = 'Statistiques > Statistique à deux variables > nuage de points'
N_G = 'Statistiques > Statistique à deux variables > point moyen'
N_AJ = 'Statistiques > Statistique à deux variables > ajustement affine'
N_R = 'Statistiques > Statistique à deux variables > coefficient de corrélation'
N_CV = 'Statistiques > Statistique à deux variables > changement de variable'
N_DEC = 'Statistiques > Indicateurs > déciles et rapport interdécile'

MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Places dans l'ordre AFFICHÉ, relevées par scripts/questions/ranger-attendus.ts.
ORDRES = {'N9-0': ['3', '0', '1', '2'], 'N9-1': ['3', '0', '1', '2'],
          'N15-0': ['4', '0', '1', '2', '3'], 'N15-1': ['4', '0', '1', '2', '3'],
          'N18-0': ['3', '0', '1', '2'], 'N18-1': ['3', '0', '1', '2']}

XB = r'\overline{x}'
YB = r'\overline{y}'
PREC1 = {'type': 'decimal', 'digits': 1}

# =============================================================================================
# Partie 1 · Nuage de points et corrélation
# =============================================================================================

NUAGE_N1 = ('\n\n```nuage\nnom x: heures de révision\nnom y: note\n'
            'x: 1 ; 2 ; 3 ; 4 ; 5 ; 6\ny: 7 ; 9 ; 10 ; 12 ; 13 ; 16\ntaille: petite\n'
            'description: Nuage de six points presque alignés : la note monte avec les heures de'
            ' révision.\n```')
VERSO_N1 = [
    r'Une série statistique à deux variables donne, pour chaque individu, deux valeurs $x_i$ et'
    r' $y_i$. Le **nuage de points** est l\'ensemble des points $M_i\left(x_i\,;y_i\right)$ dans un'
    r' repère.',
    r'Sa **forme** renseigne sur la liaison : points répartis au hasard → pas de liaison ; forme'
    r' allongée → liaison entre $x$ et $y$.',
    r'Points **presque alignés** → un ajustement affine $y=ax+b$ est envisageable. Forme **courbe**'
    r' → pas d\'ajustement affine direct (on pourra changer de variable).' + NUAGE_N1]
ajouter('N1-cours-carte-nuage-de-points', modele(
    'Cours : le nuage de points d\'une série à deux variables (carte)', N_NUAGE, 'TCOMP-319', 1,
    [carte_v(r'Qu\'est-ce que le nuage de points d\'une série statistique à deux variables ?',
             VERSO_N1, r'Un point par individu : une coordonnée pour chaque variable.'),
     carte_v(r'Que peut-on lire sur la forme d\'un nuage de points ?', VERSO_N1,
             r'Pense aux points presque alignés, et aux formes courbes.')],
    [], 'Carte de cours : nuage de points Mᵢ(xᵢ ; yᵢ), forme allongée → liaison, points presque'
    ' alignés → ajustement affine envisageable, forme courbe → non', cours=True, carte=True))

VERSO_N2 = [
    r'Le **point moyen** du nuage est le point $G\left(' + XB + r'\,;' + YB + r'\right)$, où $' + XB
    + r'$ est la moyenne des $x_i$ et $' + YB + r'$ la moyenne des $y_i$.',
    r'$' + XB + r'=\dfrac{x_1+x_2+\cdots+x_n}{n}$ et $' + YB + r'=\dfrac{y_1+y_2+\cdots+y_n}{n}$.',
    r'$G$ n\'est **pas forcément** un point du nuage.',
    r'La droite des moindres carrés **passe par $G$**.']
ajouter('N2-cours-carte-point-moyen', modele(
    'Cours : le point moyen d\'un nuage (carte)', N_G, 'TCOMP-320', 1,
    [carte_v(r'Qu\'est-ce que le point moyen $G$ d\'un nuage de points ? Comment le calcule-t-on ?',
             VERSO_N2, r'Une moyenne pour chaque variable.'),
     carte_v(r'Le point moyen est-il un point du nuage ? Quelle droite passe par lui ?', VERSO_N2,
             r'Pense à la droite d\'ajustement.')],
    [], 'Carte de cours : G(x̄ ; ȳ), moyennes des xᵢ et des yᵢ, G pas forcément dans le nuage, la'
    ' droite des moindres carrés passe par G', cours=True, carte=True))

H_N3 = r'$G$ a pour coordonnées les deux moyennes, dans l\'ordre $(x\,;y)$.'
ajouter('N3-cours-point-moyen', modele(
    'Cours : point moyen d\'un nuage (choix)', N_G, 'TCOMP-320', 1,
    [choix(r'Quelles sont les coordonnées du point moyen $G$ d\'un nuage de points'
           r' $M_i\left(x_i\,;y_i\right)$ ?',
           r'$\left(' + XB + r'\,;' + YB + r'\right)$',
           [r'$\left(' + YB + r'\,;' + XB + r'\right)$',
            r'celles du point du milieu du tableau',
            r'$\left(x_1+\cdots+x_n\,;y_1+\cdots+y_n\right)$'],
           [r'$G\left(' + XB + r'\,;' + YB + r'\right)$ : abscisse = moyenne des $x_i$, ordonnée ='
            r' moyenne des $y_i$.'], H_N3),
     choix(r'Le point moyen $G$ est-il un point du nuage ?',
           r'Pas forcément', [r'Toujours', r'Jamais', r'Seulement si le nombre de points est impair'],
           [r'$G$ peut être l\'un des points (par hasard), mais en général il n\'en est aucun.'],
           r'Prends le nuage $(1\,;1)$, $(3\,;5)$ : où est $G$ ?'),
     choix(r'Par quel point passe toujours la droite des moindres carrés ?',
           r'Le point moyen $G$', [r'L\'origine du repère', r'Le premier point du nuage',
                                   r'Le point le plus haut du nuage'],
           [r'La droite des moindres carrés passe par $G\left(' + XB + r'\,;' + YB + r'\right)$ :'
            r' $' + YB + r'=a' + XB + r'+b$.'], r'C\'est le point « au centre » du nuage.')],
    specs_choix(0, '(x̄ ; ȳ)', ['(ȳ ; x̄)', 'milieu du tableau', 'sommes'])
    + specs_choix(1, 'pas forcément', ['toujours', 'jamais', 'n impair'])
    + specs_choix(2, 'G', ['origine', 'premier point', 'point le plus haut']),
    'Choix : coordonnées de G (x̄ ; ȳ), G pas forcément dans le nuage, la droite des moindres'
    ' carrés passe par G', cours=True, delay=30))

VERSO_N4 = [
    r'Le **coefficient de corrélation linéaire** $r$ mesure à quel point les points du nuage sont'
    r' proches d\'une droite. On le lit à la calculatrice ou au tableur.',
    r'$-1\leqslant r\leqslant 1$. Son **signe** est celui de la liaison : $r>0$, $y$ augmente avec'
    r' $x$ ; $r<0$, $y$ diminue quand $x$ augmente.',
    r'$|r|$ **proche de 1** → points presque alignés, un ajustement affine est pertinent. $r$'
    r' **proche de 0** → pas de liaison affine.',
    r'**Corrélation n\'est pas causalité** : une forte corrélation ne prouve pas que $x$ cause $y$ ;'
    r' un troisième facteur peut agir sur les deux.']
ajouter('N4-cours-carte-coefficient-de-correlation', modele(
    'Cours : le coefficient de corrélation (carte)', N_R, 'TCOMP-322', 1,
    [carte_v(r'Que mesure le coefficient de corrélation $r$ ? Entre quelles valeurs est-il ?',
             VERSO_N4, r'Pense à l\'alignement des points.'),
     carte_v(r'Une forte corrélation entre $x$ et $y$ prouve-t-elle que $x$ cause $y$ ?', VERSO_N4,
             r'Pense à un troisième facteur.')],
    [], 'Carte de cours : −1 ⩽ r ⩽ 1, signe = sens de la liaison, |r| proche de 1 → ajustement affine'
    ' pertinent, r proche de 0 → pas de liaison affine, corrélation n\'est pas causalité', cours=True,
    carte=True))

H_N5 = r'$r$ dit si les points sont proches d\'une droite, et dans quel sens elle va.'
ajouter('N5-cours-coefficient-de-correlation', modele(
    'Cours : coefficient de corrélation (choix)', N_R, 'TCOMP-322', 1,
    [choix(r'Entre quelles valeurs le coefficient de corrélation $r$ est-il toujours compris ?',
           r'$-1\leqslant r\leqslant 1$', [r'$0\leqslant r\leqslant 1$',
                                           r'$r$ peut prendre toute valeur réelle',
                                           r'$-100\leqslant r\leqslant 100$'],
           [r'$r$ est toujours entre $-1$ et $1$ ; son signe dit le sens de la liaison.'], H_N5),
     choix(r'Pour une série, la calculatrice donne $r\approx-0{,}98$. Que peut-on dire ?',
           r'Les points sont presque alignés, et $y$ diminue quand $x$ augmente',
           [r'Il n\'y a aucune liaison entre $x$ et $y$', r'La liaison entre $x$ et $y$ est faible',
            r'Les points sont presque alignés, et $y$ augmente avec $x$'],
           [r'$|r|\approx0{,}98$ est proche de $1$ : liaison affine forte ; $r<0$ : $y$ diminue'
            r' quand $x$ augmente.'], H_N5),
     choix(r'Entre deux variables $x$ et $y$, on trouve $r\approx0{,}95$. Peut-on en conclure que'
           r' $x$ est la cause des variations de $y$ ?',
           r'Non : un troisième facteur peut agir à la fois sur $x$ et sur $y$',
           [r'Oui, car $r$ est proche de $1$', r'Oui, dès que $r>0{,}9$', r'Oui, dès que $r>0$'],
           [r'Corrélation n\'est pas causalité : $r$ mesure un alignement, pas une cause.'],
           r'Les ventes de glaces et les coups de soleil sont très corrélés : l\'un cause-t-il'
           r' l\'autre ?')],
    specs_choix(0, '[−1 ; 1]', ['[0 ; 1]', 'ℝ', '[−100 ; 100]'])
    + specs_choix(1, 'forte, décroissante', ['aucune', 'faible', 'forte, croissante'])
    + specs_choix(2, 'non', ['oui r proche de 1', 'oui r > 0,9', 'oui r > 0']),
    'Choix : −1 ⩽ r ⩽ 1, lecture de r ≈ −0,98, corrélation n\'est pas causalité', cours=True,
    delay=30))

H_N6 = r'Cherche une cause qui ferait varier les deux grandeurs en même temps.'
Q_N6 = 'Que peut-on conclure ?'
F_N6_BONNE = r'La liaison est forte, mais elle ne prouve pas une cause : {cache} agit sur les deux'
ajouter('N6-probleme-correlation-et-causalite', modele(
    'Problème : corrélation ou causalité ?', N_R, 'TCOMP-322', 3,
    [choix(r'Sur les jours d\'un été, on relève le nombre de glaces vendues sur une plage ($x$) et le'
           r' nombre de noyades ($y$). On trouve $r\approx0{,}9$. ' + Q_N6,
           F_N6_BONNE.format(cache='la chaleur'),
           [r'Manger une glace augmente le risque de noyade',
            r'Les noyades font vendre des glaces', r'Il n\'y a pas de liaison entre $x$ et $y$'],
           [r'$r\approx0{,}9$ : forte liaison affine. Mais les jours chauds, on vend plus de glaces'
            r' **et** on se baigne plus : la chaleur explique les deux.'], H_N6),
     choix(r'Dans une école primaire, on relève la pointure ($x$) et le score à un test de lecture'
           r' ($y$) de chaque élève. On trouve $r\approx0{,}85$. ' + Q_N6,
           F_N6_BONNE.format(cache='l\'âge des élèves'),
           [r'Avoir de grands pieds aide à lire', r'Lire fait grandir les pieds',
            r'Il n\'y a pas de liaison entre $x$ et $y$'],
           [r'Les élèves plus âgés ont de plus grands pieds **et** lisent mieux : l\'âge explique'
            r' la liaison.'], H_N6),
     choix(r'Sur des incendies, on relève le nombre de pompiers envoyés ($x$) et le montant des'
           r' dégâts ($y$). On trouve $r\approx0{,}8$. ' + Q_N6,
           F_N6_BONNE.format(cache='la taille de l\'incendie'),
           [r'Les pompiers causent les dégâts', r'Il faudrait envoyer moins de pompiers',
            r'Il n\'y a pas de liaison entre $x$ et $y$'],
           [r'Un grand incendie fait plus de dégâts **et** demande plus de pompiers : sa taille'
            r' explique la liaison.'], H_N6)],
    specs_choix(0, 'facteur caché : chaleur', ['glace → noyade', 'noyade → glace', 'pas de liaison'])
    + specs_choix(1, 'facteur caché : âge', ['pieds → lecture', 'lecture → pieds', 'pas de liaison'])
    + specs_choix(2, 'facteur caché : taille', ['pompiers → dégâts', 'moins de pompiers',
                                                'pas de liaison']),
    'Corrélation et causalité : glaces et noyades (chaleur), pointure et lecture (âge), pompiers et'
    ' dégâts (taille de l\'incendie)', delay=45))

# =============================================================================================
# Partie 2 · Ajuster un nuage
# =============================================================================================

NUAGE_N7 = ('\n\n```nuage\nx: 1 ; 2 ; 3 ; 4 ; 5 ; 6\ny: 3 ; 5 ; 6 ; 9 ; 10 ; 12\n'
            'ajustement: affine\nindicateurs: point moyen ; équation\ntaille: petite\n'
            'description: Nuage de six points et sa droite des moindres carrés, qui passe par le'
            ' point moyen G.\n```')
VERSO_N7 = [
    r'La **droite des moindres carrés** (ou droite de régression de $y$ en $x$) est la droite'
    r' $y=ax+b$ qui rend **minimale** la somme des carrés des écarts verticaux'
    r' $S=\left(y_1-ax_1-b\right)^{2}+\cdots+\left(y_n-ax_n-b\right)^{2}$.',
    r'Elle passe par le point moyen $G\left(' + XB + r'\,;' + YB + r'\right)$, donc $b=' + YB
    + r'-a' + XB + r'$.',
    r'$a=\dfrac{\left(x_1-' + XB + r'\right)\left(y_1-' + YB + r'\right)+\cdots+\left(x_n-' + XB
    + r'\right)\left(y_n-' + YB + r'\right)}{\left(x_1-' + XB + r'\right)^{2}+\cdots+\left(x_n-' + XB
    + r'\right)^{2}}$ ; en pratique, $a$ et $b$ se lisent à la calculatrice ou au tableur.'
    + NUAGE_N7]
ajouter('N7-cours-carte-droite-des-moindres-carres', modele(
    'Cours : la droite des moindres carrés (carte)', N_AJ, 'TCOMP-321', 1,
    [carte_v(r'Qu\'est-ce que la droite des moindres carrés d\'un nuage de points ?', VERSO_N7,
             r'Pense aux écarts verticaux entre les points et la droite.'),
     carte_v(r'Comment obtenir $a$ et $b$ dans l\'équation $y=ax+b$ de la droite des moindres'
             r' carrés ?', VERSO_N7, r'La droite passe par le point moyen.')],
    [], 'Carte de cours : droite y = ax + b qui rend minimale la somme des carrés des écarts'
    ' verticaux, passe par G, b = ȳ − a x̄, a par la formule ou à la calculatrice', cours=True,
    carte=True))

H_N8 = r'Pense aux écarts verticaux $y_i-\left(ax_i+b\right)$, et au point moyen.'
ajouter('N8-cours-moindres-carres', modele(
    'Cours : la droite des moindres carrés (choix)', N_AJ, 'TCOMP-321', 1,
    [choix(r'Que rend minimale la droite des moindres carrés $y=ax+b$ ?',
           r'La somme des carrés des écarts verticaux $y_i-\left(ax_i+b\right)$',
           [r'La somme des distances des points aux axes',
            r'La somme des carrés des écarts horizontaux',
            r'Le nombre de points qui ne sont pas sur la droite'],
           [r'On minimise $S=\left(y_1-ax_1-b\right)^{2}+\cdots+\left(y_n-ax_n-b\right)^{2}$ :'
            r' écarts **verticaux**, au carré.'], H_N8),
     choix(r'Par quel point passe la droite des moindres carrés ?',
           r'$G\left(' + XB + r'\,;' + YB + r'\right)$',
           [r'$O(0\,;0)$', r'$\left(x_1\,;y_1\right)$', r'$\left(' + YB + r'\,;' + XB + r'\right)$'],
           [r'La droite des moindres carrés passe par le point moyen $G\left(' + XB + r'\,;' + YB
            + r'\right)$.'], H_N8),
     choix(r'La droite des moindres carrés a pour équation $y=ax+b$. Que vaut $b$ ?',
           r'$b=' + YB + r'-a' + XB + r'$',
           [r'$b=' + XB + r'-a' + YB + r'$', r'$b=' + YB + r'+a' + XB + r'$',
            r'$b=\dfrac{' + YB + r'}{' + XB + r'}$'],
           [r'$G$ est sur la droite : $' + YB + r'=a' + XB + r'+b$, donc $b=' + YB + r'-a' + XB
            + r'$.'], r'Écris que $G$ est sur la droite.')],
    specs_choix(0, 'écarts verticaux au carré', ['distances aux axes', 'écarts horizontaux',
                                                 'nombre de points'])
    + specs_choix(1, 'G', ['origine', 'premier point', '(ȳ ; x̄)'])
    + specs_choix(2, 'ȳ − a x̄', ['x̄ − a ȳ', 'ȳ + a x̄', 'ȳ / x̄']),
    'Choix : la droite des moindres carrés minimise la somme des carrés des écarts verticaux, passe'
    ' par G, b = ȳ − a x̄', cours=True, delay=30))

H_N9 = r'On commence toujours par le point moyen $G\left(' + XB + r'\,;' + YB + r'\right)$.'
ajouter('N9-methode-droite-des-moindres-carres', modele(
    'Méthode : trouver la droite des moindres carrés (étapes)', N_AJ, 'TCOMP-327', 2,
    [ranger(r'On veut l\'équation $y=ax+b$ de la droite des moindres carrés d\'une série, **par le'
            r' calcul**. Remets les étapes dans l\'ordre.',
            [r'Calculer les moyennes $' + XB + r'$ et $' + YB + r'$.',
             r'Calculer $a$ par la formule, avec les écarts $x_i-' + XB + r'$ et $y_i-' + YB + r'$.',
             r'Calculer $b=' + YB + r'-a' + XB + r'$.',
             r'Écrire l\'équation $y=ax+b$.'],
            [r'$' + XB + r'$ et $' + YB + r'$ d\'abord (la formule de $a$ les utilise), puis $a$,'
             r' puis $b=' + YB + r'-a' + XB + r'$.'], H_N9),
     ranger(r'La calculatrice a donné le coefficient $a$ de la droite des moindres carrés $y=ax+b$,'
            r' mais pas $b$. Remets les étapes dans l\'ordre pour trouver $b$.',
            [r'Calculer les moyennes $' + XB + r'$ et $' + YB + r'$.',
             r'Écrire que $G\left(' + XB + r'\,;' + YB + r'\right)$ est sur la droite : $' + YB
             + r'=a' + XB + r'+b$.',
             r'En déduire $b=' + YB + r'-a' + XB + r'$.',
             r'Écrire l\'équation $y=ax+b$.'],
            [r'La droite passe par $G$ : $' + YB + r'=a' + XB + r'+b$ donne $b$.'], H_N9)],
    specs_ranger(0, ORDRES['N9-0']) + specs_ranger(1, ORDRES['N9-1']),
    'Ranger les étapes : moyennes, a par la formule (ou lu à la calculatrice), b = ȳ − a x̄ (G sur'
    ' la droite), équation', delay=60))

VERSO_N10 = [
    r'Une fois l\'ajustement $y=ax+b$ trouvé, on s\'en sert pour **estimer**.',
    r'**Interpoler** : estimer une valeur à l\'intérieur de l\'intervalle des valeurs observées.'
    r' **Extrapoler** : estimer au-delà ; c\'est moins sûr, la tendance peut ne pas durer.',
    r'$y$ pour un $x$ donné : remplacer $x$ dans $ax+b$. $x$ pour un $y$ donné : résoudre'
    r' $ax+b=y$ (ou une inéquation, pour un seuil).',
    r'Quand $x$ est le **rang** d\'une année, calculer d\'abord le rang de l\'année cherchée, et'
    r' revenir à l\'année à la fin.']
ajouter('N10-cours-carte-interpoler-extrapoler', modele(
    'Cours : interpoler et extrapoler avec un ajustement (carte)', N_AJ, 'TCOMP-324', 1,
    [carte_v(r'Que veut dire interpoler ? extrapoler ? Lequel est le plus risqué ?', VERSO_N10,
             r'À l\'intérieur ou au-delà des valeurs observées ?'),
     carte_v(r'Avec l\'ajustement $y=ax+b$, comment estimer $y$ pour un $x$ donné ? Et $x$ pour un'
             r' $y$ donné ?', VERSO_N10, r'Remplacer, ou résoudre.')],
    [], 'Carte de cours : interpoler (dans l\'intervalle observé), extrapoler (au-delà, moins sûr),'
    ' y pour x donné, x pour y donné, rang d\'une année', cours=True, carte=True))

H_N11 = r'Repère ce qu\'on connaît ($x$, $y$ ou $z$) et ce qu\'on cherche.'
Q_N11 = r'Sans faire le calcul, quelle démarche suivre ?'
D_RANG = r'Calculer le rang $x$ de l\'année, puis remplacer $x$ dans $ax+b$'
D_RESOUDRE = r'Résoudre l\'inéquation $ax+b>y_0$, puis revenir du rang à l\'année'
D_Z = r'Calculer $z=ax+b$, puis $y=\mathrm{e}^{z}$'
D_ANNEE = r'Remplacer $x$ par l\'année elle-même dans $ax+b$'
ajouter('N11-methode-quelle-demarche-pour-estimer', modele(
    'Méthode : quelle démarche pour estimer avec un ajustement ?', N_AJ, 'TCOMP-328', 2,
    [choix(r'L\'ajustement $y=ax+b$ a été obtenu avec $x$ le rang de l\'année ($x=1$ pour 2015).'
           r' On veut estimer $y$ en 2030. ' + Q_N11, D_RANG, [D_ANNEE, D_RESOUDRE, D_Z],
           [r'2030 a pour rang $x=2030-2015+1=16$ ; on calcule $16a+b$.'], H_N11),
     choix(r'L\'ajustement $y=ax+b$ a été obtenu avec $x$ le rang de l\'année ($x=1$ pour 2015).'
           r' On veut l\'année à partir de laquelle $y$ dépasse $y_0$. ' + Q_N11, D_RESOUDRE,
           [D_RANG, D_ANNEE, D_Z],
           [r'On résout $ax+b>y_0$ ; on prend le plus petit rang entier qui convient, puis l\'année'
            r' correspondante.'], H_N11),
     choix(r'Le nuage a une allure exponentielle : on a posé $z=\ln y$ et obtenu l\'ajustement'
           r' $z=ax+b$. On veut estimer $y$ pour une valeur de $x$. ' + Q_N11, D_Z,
           [D_RANG, D_ANNEE, D_RESOUDRE],
           [r'L\'ajustement donne $z$ ; comme $z=\ln y$, on revient à $y$ par $y=\mathrm{e}^{z}$.'],
           H_N11)],
    specs_choix(0, 'rang puis remplacer', ['année', 'résoudre', 'z puis exp'])
    + specs_choix(1, 'résoudre', ['rang', 'année', 'z puis exp'])
    + specs_choix(2, 'z puis exp', ['rang', 'année', 'résoudre']),
    'Choisir la démarche sans calculer : estimer y en une année (rang), trouver l\'année d\'un seuil'
    ' (inéquation), estimer y avec z = ln y (exponentielle)', delay=45))

# --- N12 : extrapoler avec un ajustement affine ---------------------------------------------

Q_N12 = ('\n\nEstime {quoi1} en ${{Y}}$.\n\n$?$\n\n'
         'À partir de quelle année {quoi2} ?\n\n$?$')
H_N12 = r'Calcule d\'abord le rang de l\'année : $x=\text{année}-{{A0}}+1$.'


def n12_cases(val, val_dec, val_an, val_swap, an):
    """val : valeur juste ; val_dec : rang décalé ; val_an : année au lieu du rang ; val_swap : a et b
    échangés ; an : (année juste, rang, année − 1, année + 1)."""
    juste_an, rang, an_moins, an_plus = an
    return [case(val, [erreur(val_dec, r'Le rang de l\'année ${{A0}}$ est $1$ : le rang de ${{Y}}$'
                              r' est ${{Y}}-{{A0}}+1$.', 'Rang décalé'),
                       erreur(val_an, r'Dans l\'ajustement, $x$ est le **rang** de l\'année, pas'
                              r' l\'année elle-même.', 'Année au lieu du rang'),
                       erreur(val_swap, r'Dans $y=ax+b$, $a$ multiplie $x$ : vérifie quel nombre'
                              r' multiplie le rang.', 'a et b échangés')]),
            case(juste_an, [erreur(rang, r'Tu as trouvé le **rang** : reviens à l\'année, avec le'
                                   r' rang $1$ pour ${{A0}}$.', 'Rang au lieu de l\'année'),
                            erreur(an_moins, r'Le rang trouvé n\'est pas entier : on prend l\'entier'
                                   r' **au-dessus**, sinon le seuil n\'est pas encore franchi.',
                                   'Arrondi au-dessous'),
                            erreur(an_plus, r'Le rang $1$ correspond à ${{A0}}$ : l\'année de rang'
                                   r' $n$ est ${{A0}}+n-1$.', 'Rang décalé')])]


AN_N12 = ('{{eval:A0+n-1}}', '{{n}}', '{{eval:A0+n-2}}', '{{eval:A0+n}}')
ajouter('N12-probleme-extrapoler-avec-un-ajustement', modele(
    'Problème : extrapoler avec un ajustement affine', N_AJ, 'TCOMP-328', 3,
    [variation(r'Les émissions de CO₂ d\'une région, en millions de tonnes, ont été relevées chaque'
               r' année depuis ${{A0}}$ (rang $x=1$). La calculatrice donne la droite d\'ajustement'
               r' $y=-{{eval:A/10;d}}x+{{b}}$, où $x$ est le rang de l\'année.'
               + Q_N12.format(quoi1='les émissions',
                              quoi2='les émissions passent-elles sous ${{S}}$ millions de tonnes'),
               n12_cases('{{eval:b-A*(Y-A0+1)/10;d}}', '{{eval:b-A*(Y-A0)/10;d}}',
                         '{{eval:b-A*Y/10;d}}', '{{eval:b*(Y-A0+1)-A/10;d}}', AN_N12),
               [r'${{Y}}$ a pour rang $x={{Y}}-{{A0}}+1={{eval:Y-A0+1}}$ :'
                r' $y=-{{eval:A/10;d}}\times{{eval:Y-A0+1}}+{{b}}=\textcolor{{{color:primary.0}}}{'
                r'{{eval:b-A*(Y-A0+1)/10;d}}}$ millions de tonnes.',
                r'$-{{eval:A/10;d}}x+{{b}}<{{S}}\iff x>\dfrac{ {{b}}-{{S}} }{ {{eval:A/10;d}} }\approx'
                r'{{eval:q;a2}}$ : le premier rang entier est $n={{n}}$.',
                r'Année : ${{A0}}+{{n}}-1=\textcolor{{{color:primary.0}}}{ {{eval:A0+n-1}} }$.'],
               H_N12,
               [var('A0', '2014|2015|2016'), var('Y', '2030|2032|2035'), var('A', '12|15|18'),
                var('b', '70..80'), var('S', '40|45|50'), var('q', 'eval:10*(b-S)/A'),
                var('n', 'eval:floor(q)+1')],
               ['abs(q-round(q)) > 0.001', 'q > 10']),
     variation(r'Le loyer moyen d\'une ville, en euros par m², a été relevé chaque année depuis'
               r' ${{A0}}$ (rang $x=1$). La calculatrice donne la droite d\'ajustement'
               r' $y={{eval:A/10;d}}x+{{b}}$, où $x$ est le rang de l\'année.'
               + Q_N12.format(quoi1='le loyer moyen',
                              quoi2='le loyer moyen dépasse-t-il ${{S}}$ € par m²'),
               n12_cases('{{eval:b+A*(Y-A0+1)/10;d}}', '{{eval:b+A*(Y-A0)/10;d}}',
                         '{{eval:b+A*Y/10;d}}', '{{eval:b*(Y-A0+1)+A/10;d}}', AN_N12),
               [r'${{Y}}$ a pour rang $x={{Y}}-{{A0}}+1={{eval:Y-A0+1}}$ :'
                r' $y={{eval:A/10;d}}\times{{eval:Y-A0+1}}+{{b}}=\textcolor{{{color:primary.0}}}{'
                r'{{eval:b+A*(Y-A0+1)/10;d}}}$ € par m².',
                r'${{eval:A/10;d}}x+{{b}}>{{S}}\iff x>\dfrac{ {{S}}-{{b}} }{ {{eval:A/10;d}} }\approx'
                r'{{eval:q;a2}}$ : le premier rang entier est $n={{n}}$.',
                r'Année : ${{A0}}+{{n}}-1=\textcolor{{{color:primary.0}}}{ {{eval:A0+n-1}} }$.'],
               H_N12,
               [var('A0', '2015|2016|2017'), var('Y', '2030|2032'), var('A', '3|4|5'),
                var('b', '10|11'), var('S', '17|18'), var('q', 'eval:10*(S-b)/A'),
                var('n', 'eval:floor(q)+1')],
               ['abs(q-round(q)) > 0.001', 'q > 10']),
     variation(r'Le nombre d\'abonnés d\'un club, en milliers, a été relevé chaque année depuis'
               r' ${{A0}}$ (rang $x=1$). La calculatrice donne la droite d\'ajustement'
               r' $y={{A}}x+{{b}}$, où $x$ est le rang de l\'année.'
               + Q_N12.format(quoi1='le nombre d\'abonnés, en milliers,',
                              quoi2='le club dépasse-t-il ${{S}}$ milliers d\'abonnés'),
               n12_cases('{{eval:A*(Y-A0+1)+b}}', '{{eval:A*(Y-A0)+b}}', '{{eval:A*Y+b}}',
                         '{{eval:b*(Y-A0+1)+A}}', AN_N12),
               [r'${{Y}}$ a pour rang $x={{Y}}-{{A0}}+1={{eval:Y-A0+1}}$ :'
                r' $y={{A}}\times{{eval:Y-A0+1}}+{{b}}=\textcolor{{{color:primary.0}}}{'
                r'{{eval:A*(Y-A0+1)+b}}}$ milliers d\'abonnés.',
                r'${{A}}x+{{b}}>{{S}}\iff x>\dfrac{ {{S}}-{{b}} }{ {{A}} }\approx{{eval:q;a2}}$ : le'
                r' premier rang entier est $n={{n}}$.',
                r'Année : ${{A0}}+{{n}}-1=\textcolor{{{color:primary.0}}}{ {{eval:A0+n-1}} }$.'],
               H_N12,
               [var('A0', '2016|2018|2019'), var('Y', '2028|2030'), var('A', '12..18'),
                var('b', '20..40'), var('S', '300|350'), var('q', 'eval:(S-b)/A'),
                var('n', 'eval:floor(q)+1')],
               ['abs(q-round(q)) > 0.001', 'q > 10'])],
    [spec('CO₂ y = −1,5x + 75, 2015, 2030 : 51 ; sous 45 en 2035', 0, ['51', '2035'], 'correct',
          {'A0': 2015, 'Y': 2030, 'A': 15, 'b': 75, 'S': 45, 'q': 20, 'n': 21}),
     spec('Loyer y = 0,4x + 10, 2016, 2030 : 16 ; au-dessus de 17 en 2033', 1, ['16', '2033'],
          'correct', {'A0': 2016, 'Y': 2030, 'A': 4, 'b': 10, 'S': 17, 'q': 17.5, 'n': 18}),
     spec('Rang décalé (case 1)', 1, ['15{,}6', '2033'], 'incorrect',
          {'A0': 2016, 'Y': 2030, 'A': 4, 'b': 10, 'S': 17, 'q': 17.5, 'n': 18}),
     spec('Arrondi au-dessous (case 2)', 1, ['16', '2032'], 'incorrect',
          {'A0': 2016, 'Y': 2030, 'A': 4, 'b': 10, 'S': 17, 'q': 17.5, 'n': 18}),
     spec('Année au lieu du rang (case 1)', 1, ['822', '2033'], 'incorrect', {'A0': 2016, 'Y': 2030, 'A': 4, 'b': 10, 'S': 17, 'q': 17.5, 'n': 18}),
     spec('a et b échangés (case 1)', 1, ['150{,}4', '2033'], 'incorrect', {'A0': 2016, 'Y': 2030, 'A': 4, 'b': 10, 'S': 17, 'q': 17.5, 'n': 18}),
     spec("Rang au lieu de l'année (case 2)", 1, ['16', '18'], 'incorrect', {'A0': 2016, 'Y': 2030, 'A': 4, 'b': 10, 'S': 17, 'q': 17.5, 'n': 18}),
     spec('Rang décalé (case 2)', 1, ['16', '2034'], 'incorrect', {'A0': 2016, 'Y': 2030, 'A': 4, 'b': 10, 'S': 17, 'q': 17.5, 'n': 18}),
     spec('Abonnés y = 15x + 30, 2018, 2028 : 195 ; au-dessus de 300 en 2036', 2, ['195', '2036'],
          'correct', {'A0': 2018, 'Y': 2028, 'A': 15, 'b': 30, 'S': 300, 'q': 18, 'n': 19}),
     spec('Rang au lieu de l\'année', 2, ['195', '19'], 'incorrect',
          {'A0': 2018, 'Y': 2028, 'A': 15, 'b': 30, 'S': 300, 'q': 18, 'n': 19})],
    'Extrapoler avec y = ax + b (x rang de l\'année) : valeur d\'une année future, première année'
    ' où un seuil est franchi ; émissions de CO₂, loyer, abonnés', delay=150))

VERSO_N13 = [
    r'Quand le nuage $\left(x_i\,;y_i\right)$ a une **allure exponentielle**, on pose'
    r' $z_i=\ln y_i$ (les $y_i$ sont strictement positifs).',
    r'Si le nuage $\left(x_i\,;z_i\right)$ est presque aligné, on fait l\'ajustement affine'
    r' $z=ax+b$.',
    r'On revient à $y$ : $y=\mathrm{e}^{z}=\mathrm{e}^{ax+b}=\mathrm{e}^{b}\times\mathrm{e}^{ax}$,'
    r' de la forme $y=k\,\mathrm{e}^{ax}$ avec $k=\mathrm{e}^{b}$.',
    r'D\'autres changements de variable existent, selon l\'allure du nuage : $t=x^{2}$, $z=\dfrac{1}'
    r'{y}$…']
ajouter('N13-cours-carte-changement-de-variable', modele(
    'Cours : ajustement par changement de variable z = ln y (carte)', N_CV, 'TCOMP-323', 1,
    [carte_v(r'Un nuage de points a une allure exponentielle. Comment se ramener à un ajustement'
             r' affine ?', VERSO_N13, r'Le logarithme transforme une exponentielle en droite.'),
     carte_v(r'On a posé $z=\ln y$ et obtenu $z=ax+b$. Comment exprimer $y$ en fonction de $x$ ?',
             VERSO_N13, r'$z=\ln y$ donne $y=\mathrm{e}^{z}$.')],
    [], 'Carte de cours : allure exponentielle → z = ln y, ajustement z = ax + b, y = eᵇ·eᵃˣ = k eᵃˣ,'
    ' autres changements (t = x², z = 1/y)', cours=True, carte=True))

H_N14 = r'$z=\ln y$ équivaut à $y=\mathrm{e}^{z}$.'
ajouter('N14-cours-changement-de-variable', modele(
    'Cours : changement de variable z = ln y (choix)', N_CV, 'TCOMP-323', 1,
    [choix(r'On a posé $z=\ln y$ et obtenu l\'ajustement $z=ax+b$. Quelle est alors l\'expression de'
           r' $y$ ?', r'$y=\mathrm{e}^{b}\times\mathrm{e}^{ax}$',
           [r'$y=\mathrm{e}^{ax}+\mathrm{e}^{b}$', r'$y=\ln(ax+b)$', r'$y=a\,\mathrm{e}^{x}+b$'],
           [r'$y=\mathrm{e}^{z}=\mathrm{e}^{ax+b}=\mathrm{e}^{b}\times\mathrm{e}^{ax}$.'], H_N14),
     choix(r'Un nuage de points a une allure exponentielle (les $y_i$ croissent de plus en plus'
           r' vite). Quel changement de variable permet un ajustement affine ?', r'$z=\ln y$',
           [r'$z=\mathrm{e}^{y}$', r'$t=x^{2}$', r'$z=\dfrac{1}{y}$'],
           [r'Si $y\approx k\,\mathrm{e}^{ax}$, alors $\ln y\approx ax+\ln k$ : le nuage'
            r' $\left(x_i\,;\ln y_i\right)$ est presque aligné.'],
           r'Quelle fonction transforme une exponentielle en fonction affine ?')],
    specs_choix(0, 'eᵇ·eᵃˣ', ['eᵃˣ + eᵇ', 'ln(ax + b)', 'a eˣ + b'])
    + specs_choix(1, 'z = ln y', ['z = eʸ', 't = x²', 'z = 1/y']),
    'Choix : z = ln y et z = ax + b donnent y = eᵇ·eᵃˣ ; changement de variable pour une allure'
    ' exponentielle', cours=True, delay=30))

H_N15 = r'On transforme d\'abord les $y_i$, on ajuste, puis on revient à $y$.'
ETAPES_N15 = [r'Calculer $z_i=\ln y_i$ pour chaque valeur.',
              r'Vérifier que le nuage $\left(x_i\,;z_i\right)$ est presque aligné.',
              r'Obtenir l\'ajustement affine $z=ax+b$ à la calculatrice.',
              r'Revenir à $y$ : $y=\mathrm{e}^{b}\times\mathrm{e}^{ax}$.']
ajouter('N15-methode-ajustement-exponentiel', modele(
    'Méthode : ajustement exponentiel par z = ln y (étapes)', N_CV, 'TCOMP-323', 2,
    [ranger(r'Un nuage a une allure exponentielle. On veut **estimer** $y$ pour $x=12$. Remets les'
            r' étapes dans l\'ordre.',
            ETAPES_N15 + [r'Calculer $y$ pour $x=12$.'],
            [r'$z=\ln y$, vérification, ajustement $z=ax+b$, retour à $y$, puis estimation.'],
            H_N15),
     ranger(r'Un nuage a une allure exponentielle. On veut savoir à partir de quel $x$ la valeur'
            r' $y$ **dépasse** $1000$. Remets les étapes dans l\'ordre.',
            ETAPES_N15 + [r'Résoudre $\mathrm{e}^{b}\times\mathrm{e}^{ax}>1000$.'],
            [r'$z=\ln y$, vérification, ajustement $z=ax+b$, retour à $y$, puis inéquation.'],
            H_N15)],
    specs_ranger(0, ORDRES['N15-0']) + specs_ranger(1, ORDRES['N15-1']),
    'Ranger les étapes : z = ln y, nuage (x ; z) aligné, ajustement z = ax + b, y = eᵇ·eᵃˣ, puis'
    ' estimation ou seuil', delay=60))

# --- N16 : ajustement exponentiel en contexte -----------------------------------------------

Q_N16 = ('\n\nOn en déduit un ajustement de la forme $y=k\\,\\mathrm{{e}}^{{ {a}x}}$. Donne $k$'
         ' arrondi au dixième.\n\n$k\\approx ?$\n\nAvec cette valeur de $k$, estime {quoi}, arrondi'
         ' à l\'unité.\n\n$?$')
H_N16 = r'$z=\ln y$ donne $y=\mathrm{e}^{z}=\mathrm{e}^{ax+b}=\mathrm{e}^{b}\,\mathrm{e}^{ax}$.'


def n16_cases():
    return [dict(case('{{eval:k;a1}}',
                      [erreur('{{eval:B/10;d}}', r'$b$ est le logarithme de $k$ : $k=\mathrm{e}^{b}$.',
                              'k = b'),
                       erreur('{{eval:round(ln(B/10),1);a1}}', r'On revient de $z=\ln y$ à $y$ par'
                              r' l\'exponentielle : $k=\mathrm{e}^{b}$, pas $\ln b$.', 'k = ln b'),
                       erreur('{{eval:round(exp(a),1);a1}}', r'$k$ vient de $b$, le terme constant :'
                              r' $k=\mathrm{e}^{b}$.', 'k = e puissance a')]), precision=PREC1),
            case('{{eval:round(k*exp(a*x0),0)}}',
                 [erreur('{{eval:round(a*x0+B/10,0)}}', r'$ax+b$ donne $z=\ln y$ : il reste à revenir'
                         r' à $y$.', 'z au lieu de y'),
                  erreur('{{eval:round(exp(a*x0),0)}}', r'N\'oublie pas le facteur $k$ devant'
                         r' l\'exponentielle.', 'k oublié'),
                  erreur('{{eval:round(k*x0*a,0)}}', r'Dans $k\,\mathrm{e}^{ax}$, l\'exponentielle ne'
                         r' disparaît pas : calcule $\mathrm{e}^{ax}$.', 'Exponentielle oubliée')])]


C_N16 = ['round(k*exp(a*x0),0) != round(a*x0+B/10,0)', 'round(k*exp(a*x0),0) != round(exp(a*x0),0)',
         'round(k*exp(a*x0),0) != round(k*x0*a,0)']
ajouter('N16-probleme-ajustement-exponentiel', modele(
    'Problème : ajustement exponentiel en contexte (z = ln y)', N_CV, 'TCOMP-323', 3,
    [variation(r'On compte les noyaux radioactifs $y$ (en milliers) d\'un échantillon au bout de $x$'
               r' jours. Le nuage $\left(x_i\,;z_i\right)$, où $z_i=\ln y_i$, est presque aligné ; la'
               r' calculatrice donne $z=-{{eval:A/100;d}}x+{{eval:B/10;d}}$.'
               + Q_N16.format(a='-{{eval:A/100;d}}',
                              quoi=r'le nombre de noyaux, en milliers, au bout de ${{x0}}$ jours'),
               n16_cases(),
               [r'$y=\mathrm{e}^{z}=\mathrm{e}^{ {{eval:B/10;d}} }\times\mathrm{e}^{-{{eval:A/100;d}}x}$,'
                r' donc $k=\mathrm{e}^{ {{eval:B/10;d}} }\approx\textcolor{{{color:primary.0}}}{'
                r'{{eval:k;a1}}}$.',
                r'$y\approx{{eval:k;a1}}\times\mathrm{e}^{-{{eval:A/100;d}}\times{{x0}}}\approx'
                r'\textcolor{{{color:primary.0}}}{ {{eval:round(k*exp(a*x0),0)}} }$ milliers de noyaux.'],
               H_N16,
               [var('A', '10..20'), var('B', '45..48'), var('x0', '10|12|15'),
                var('a', 'eval:-A/100'), var('k', 'eval:round(exp(B/10),1)')], C_N16),
     variation(r'Après une injection, on mesure la concentration $y$ d\'un médicament dans le sang'
               r' (en mg/L) au bout de $x$ heures. Le nuage $\left(x_i\,;z_i\right)$, où'
               r' $z_i=\ln y_i$, est presque aligné ; la calculatrice donne'
               r' $z=-{{eval:A/100;d}}x+{{eval:B/10;d}}$.'
               + Q_N16.format(a='-{{eval:A/100;d}}',
                              quoi=r'la concentration, en mg/L, au bout de ${{x0}}$ heures'),
               n16_cases(),
               [r'$y=\mathrm{e}^{z}=\mathrm{e}^{ {{eval:B/10;d}} }\times\mathrm{e}^{-{{eval:A/100;d}}x}$,'
                r' donc $k=\mathrm{e}^{ {{eval:B/10;d}} }\approx\textcolor{{{color:primary.0}}}{'
                r'{{eval:k;a1}}}$.',
                r'$y\approx{{eval:k;a1}}\times\mathrm{e}^{-{{eval:A/100;d}}\times{{x0}}}\approx'
                r'\textcolor{{{color:primary.0}}}{ {{eval:round(k*exp(a*x0),0)}} }$ mg/L.'],
               H_N16,
               [var('A', '15..30'), var('B', '32..36'), var('x0', '4|5|6'),
                var('a', 'eval:-A/100'), var('k', 'eval:round(exp(B/10),1)')], C_N16),
     variation(r'Le nombre de transistors $y$ (en millions) des processeurs d\'une marque a été relevé'
               r' selon le rang $x$ de l\'année de sortie. Le nuage $\left(x_i\,;z_i\right)$, où'
               r' $z_i=\ln y_i$, est presque aligné ; la calculatrice donne'
               r' $z={{eval:A/100;d}}x+{{eval:B/10;d}}$.'
               + Q_N16.format(a='{{eval:A/100;d}}',
                              quoi=r'le nombre de transistors, en millions, pour le rang ${{x0}}$'),
               n16_cases(),
               [r'$y=\mathrm{e}^{z}=\mathrm{e}^{ {{eval:B/10;d}} }\times\mathrm{e}^{ {{eval:A/100;d}}x}$,'
                r' donc $k=\mathrm{e}^{ {{eval:B/10;d}} }\approx\textcolor{{{color:primary.0}}}{'
                r'{{eval:k;a1}}}$.',
                r'$y\approx{{eval:k;a1}}\times\mathrm{e}^{ {{eval:A/100;d}}\times{{x0}}}\approx'
                r'\textcolor{{{color:primary.0}}}{ {{eval:round(k*exp(a*x0),0)}} }$ millions.'],
               H_N16,
               [var('A', '30..40'), var('B', '10..15'), var('x0', '10|12'),
                var('a', 'eval:A/100'), var('k', 'eval:round(exp(B/10),1)')], C_N16)],
    [spec('Noyaux z = −0,15x + 4,6, x = 10 : k ≈ 99,5 ; 22', 0, ['99{,}5', '22'], 'correct',
          {'A': 15, 'B': 46, 'x0': 10, 'a': -0.15, 'k': 99.5}),
     spec('k = b', 0, ['4{,}6', '22'], 'incorrect',
          {'A': 15, 'B': 46, 'x0': 10, 'a': -0.15, 'k': 99.5}),
     spec('z au lieu de y', 0, ['99{,}5', '3'], 'incorrect',
          {'A': 15, 'B': 46, 'x0': 10, 'a': -0.15, 'k': 99.5}),
     spec('k = ln b', 0, ['1{,}5', '22'], 'incorrect', {'A': 15, 'B': 46, 'x0': 10, 'a': -0.15, 'k': 99.5}),
     spec('k = e puissance a', 0, ['0{,}9', '22'], 'incorrect', {'A': 15, 'B': 46, 'x0': 10, 'a': -0.15, 'k': 99.5}),
     spec('k oublié', 0, ['99{,}5', '0'], 'incorrect', {'A': 15, 'B': 46, 'x0': 10, 'a': -0.15, 'k': 99.5}),
     spec('Exponentielle oubliée', 0, ['99{,}5', '-149'], 'incorrect', {'A': 15, 'B': 46, 'x0': 10, 'a': -0.15, 'k': 99.5}),
     spec('Médicament z = −0,2x + 3,4, x = 5 : k ≈ 30 ; 11', 1, ['30{,}0', '11'], 'correct',
          {'A': 20, 'B': 34, 'x0': 5, 'a': -0.2, 'k': 30}),
     spec('Transistors z = 0,35x + 1,2, x = 10 : k ≈ 3,3 ; 109', 2, ['3{,}3', '109'], 'correct',
          {'A': 35, 'B': 12, 'x0': 10, 'a': 0.35, 'k': 3.3}),
     spec('k oublié', 2, ['3{,}3', '33'], 'incorrect',
          {'A': 35, 'B': 12, 'x0': 10, 'a': 0.35, 'k': 3.3})],
    'Ajustement exponentiel z = ln y = ax + b : k = eᵇ au dixième, puis estimation k·eᵃˣ à l\'unité ;'
    ' désintégration, médicament, transistors', delay=150))

# =============================================================================================
# Partie 3 · Mesurer les inégalités
# =============================================================================================

VERSO_N17 = [
    r'Le **premier décile** $D_1$ est la plus petite valeur de la série telle qu\'au moins $10\,\%$'
    r' des valeurs lui soient inférieures ou égales. Le **neuvième décile** $D_9$ : de même avec'
    r' $90\,\%$.',
    r'Série rangée dans l\'ordre croissant, de $n$ valeurs : $D_1$ est la valeur de rang'
    r' $\dfrac{n}{10}$ (arrondi à l\'entier égal ou juste au-dessus) ; $D_9$, celle de rang'
    r' $\dfrac{9n}{10}$ (de même).',
    r'Même idée que les quartiles $Q_1$ ($25\,\%$) et $Q_3$ ($75\,\%$). Sur un polygone des'
    r' fréquences cumulées croissantes, $D_1$ et $D_9$ se lisent en face de $0{,}1$ et de $0{,}9$.']
ajouter('N17-cours-carte-deciles', modele(
    'Cours : les déciles D₁ et D₉ (carte)', N_DEC, 'TCOMP-202', 1,
    [carte_v(r'Que sont le premier décile $D_1$ et le neuvième décile $D_9$ d\'une série ?',
             VERSO_N17, r'Pense aux quartiles, avec $10\,\%$ et $90\,\%$.'),
     carte_v(r'Comment trouver $D_1$ dans une série rangée de $n$ valeurs ?', VERSO_N17,
             r'Calcule $\dfrac{n}{10}$.')],
    [], 'Carte de cours : D₁ (au moins 10 % des valeurs inférieures ou égales), D₉ (90 %), rang n/10'
    ' arrondi au-dessus, lecture sur les fréquences cumulées', cours=True, carte=True))

H_N18 = r'Pour un décile, on travaille toujours sur des valeurs **rangées**.'
ajouter('N18-methode-trouver-un-decile', modele(
    'Méthode : trouver un décile (étapes)', N_DEC, 'TCOMP-202', 2,
    [ranger(r'On veut le premier décile $D_1$ d\'une série de $n=45$ valeurs. Remets les étapes dans'
            r' l\'ordre.',
            [r'Ranger les valeurs dans l\'ordre croissant.',
             r'Calculer $\dfrac{n}{10}=4{,}5$.',
             r'Prendre l\'entier égal ou juste au-dessus : le rang $5$.',
             r'Lire la valeur de rang $5$ : c\'est $D_1$.'],
            [r'On range, on calcule $\dfrac{45}{10}=4{,}5$, on prend le rang $5$ : $D_1$ est la'
             r' $5^{\text{e}}$ valeur.'], H_N18),
     ranger(r'Les salaires d\'une entreprise sont donnés par classes. On veut le neuvième décile $D_9$.'
            r' Remets les étapes dans l\'ordre.',
            [r'Calculer les fréquences cumulées croissantes.',
             r'Tracer le polygone des fréquences cumulées croissantes.',
             r'Repérer la fréquence cumulée $0{,}9$ sur l\'axe des ordonnées.',
             r'Lire l\'abscisse du point du polygone d\'ordonnée $0{,}9$ : c\'est $D_9$.'],
            [r'Fréquences cumulées, polygone, puis lecture de l\'abscisse en face de $0{,}9$.'],
            r'$D_9$ : $90\,\%$ des salaires lui sont inférieurs ou égaux.')],
    specs_ranger(0, ORDRES['N18-0']) + specs_ranger(1, ORDRES['N18-1']),
    'Ranger les étapes : D₁ d\'une série (ranger, n/10, entier au-dessus, lire) ; D₉ sur les'
    ' fréquences cumulées (polygone, 0,9, abscisse)', delay=60))

VERSO_N19 = [
    r'Le **rapport interdécile** est $\dfrac{D_9}{D_1}$.',
    r'Pour des revenus : il dit combien de fois le seuil des $10\,\%$ les plus aisés dépasse le seuil'
    r' des $10\,\%$ les plus modestes.',
    r'Plus il est **grand**, plus la répartition est **inégale**. Il n\'a pas d\'unité.',
    r'Exemple : $D_1=1\,200$ € et $D_9=3\,600$ € donnent $\dfrac{D_9}{D_1}=3$.']
ajouter('N19-cours-carte-rapport-interdecile', modele(
    'Cours : le rapport interdécile (carte)', N_DEC, 'TCOMP-331', 1,
    [carte_v(r'Qu\'est-ce que le rapport interdécile d\'une série ? Que mesure-t-il ?', VERSO_N19,
             r'Un quotient de deux déciles.'),
     carte_v(r'Deux pays ont des rapports interdéciles de $3$ et de $5$. Lequel a la répartition des'
             r' revenus la plus inégale ?', VERSO_N19, r'Plus le rapport est grand…')],
    [], 'Carte de cours : rapport interdécile D₉/D₁, seuil des 10 % les plus aisés sur celui des 10 %'
    ' les plus modestes, plus grand = plus inégal, sans unité', cours=True, carte=True))

# --- N20 : comparer deux répartitions ---------------------------------------------------------

H_N20 = r'Le rapport interdécile est $\dfrac{D_9}{D_1}$ ; le plus grand dit la répartition la plus' \
        r' inégale.'


def n20_case(d1, me, d9):
    r = '{{eval:round(' + d9 + '/' + d1 + ',1);a1}}'
    return dict(case(r, [erreur('{{eval:round(' + d1 + '/' + d9 + ',1);a1}}', r'Le rapport interdécile'
                                r' est $D_9$ divisé par $D_1$, pas l\'inverse.', 'D₁ / D₉'),
                         erreur('{{eval:' + d9 + '-' + d1 + '}}', r'On divise les deux déciles, on ne'
                                r' les soustrait pas.', 'Différence'),
                         erreur('{{eval:round(' + d9 + '/' + me + ',1);a1}}', r'On divise $D_9$ par'
                                r' $D_1$, pas par la médiane.', 'D₉ / médiane')]), precision=PREC1)


def n20_table(a, b, an, bn, unite):
    """an, bn : en-têtes des colonnes."""
    return ('\n\n| | ' + an + ' | ' + bn + ' |\n|---|---|---|\n'
            '| $D_1$ (' + unite + ') | ${{' + a + '1}}$ | ${{' + b + '1}}$ |\n'
            '| Médiane (' + unite + ') | ${{' + a + 'm}}$ | ${{' + b + 'm}}$ |\n'
            '| $D_9$ (' + unite + ') | ${{' + a + '9}}$ | ${{' + b + '9}}$ |')


def n20_choix(an, bn, juste):
    bloc = ('\n\n```choix\nmelanger: non\n- ' + an + '\n- ' + bn
            + '\n- Les deux sont aussi inégales\n```')
    return bloc, {'expectedAnswer': juste}


V_N20 = [var('a1', '1200|1300|1400'), var('am', '1800|1900|2000'), var('a9', '3200|3300|3400|3500|3600|3700|3800'),
         var('b1', '1100|1200'), var('bm', '2000|2100|2200'), var('b9', '4600|4800|5000|5200|5400')]
C_N20 = ['round(a9/a1,1) != round(a9/am,1)', 'round(b9/b1,1) != round(b9/bm,1)',
         'round(b9/b1,1) > round(a9/a1,1) + 0.5']


def n20(contexte, cols, unite, juste_b, ordre):
    """cols : (en-tête, « de … », choix) par colonne ; ordre : (x, y) = variables de la 1re et de la 2e
    colonne ; juste_b : la plus inégale est la 2e."""
    x, y = ordre
    (ta, an, ca), (tb, bn, cb) = cols
    bloc, cas = n20_choix(ca, cb, '1' if juste_b else '0')
    cases = [n20_case(x + '1', x + 'm', x + '9'), n20_case(y + '1', y + 'm', y + '9'), cas]
    return variation(
        contexte + n20_table(x, y, ta, tb, unite)
        + '\n\nCalcule le rapport interdécile ' + an + ', arrondi au dixième.\n\n$?$'
        '\n\nCalcule le rapport interdécile ' + bn + ', arrondi au dixième.\n\n$?$'
        '\n\nQuelle répartition est la plus inégale ?' + bloc,
        cases,
        [r'Rapport ' + an + r' : $\dfrac{ {{' + x + r'9}} }{ {{' + x + r'1}} }\approx'
         r'\textcolor{{{color:primary.0}}}{ {{eval:round(' + x + '9/' + x + '1,1);a1}} }$.',
         r'Rapport ' + bn + r' : $\dfrac{ {{' + y + r'9}} }{ {{' + y + r'1}} }\approx'
         r'\textcolor{{{color:primary.0}}}{ {{eval:round(' + y + '9/' + y + '1,1);a1}} }$.',
         r'Le plus grand rapport est celui ' + (bn if juste_b else an) + r' : sa répartition'
         r' est la plus inégale.'],
        H_N20, V_N20, C_N20)


ajouter('N20-probleme-comparer-deux-repartitions', modele(
    'Problème : comparer deux répartitions par le rapport interdécile', N_DEC, 'TCOMP-331', 3,
    [n20(r'On a relevé les salaires mensuels nets de deux entreprises.',
         (('Entreprise A', 'de l\'entreprise A', 'L\'entreprise A'),
          ('Entreprise B', 'de l\'entreprise B', 'L\'entreprise B')), '€', True, ('a', 'b')),
     n20(r'On a relevé les revenus mensuels des ménages d\'un pays à deux dates, en euros de 2025.',
         (('2025', 'de 2025', 'Celle de 2025'), ('1995', 'de 1995', 'Celle de 1995')),
         '€', False, ('b', 'a')),
     n20(r'On a relevé les revenus mensuels des ménages de deux régions.',
         (('Région Nord', 'de la région Nord', 'La région Nord'),
          ('Région Sud', 'de la région Sud', 'La région Sud')), '€', True, ('a', 'b'))],
    [spec('Entreprises : 3600/1200 = 3 ; 5000/1200 ≈ 4,2 ; B', 0, ['3{,}0', '4{,}2', '1'], 'correct',
          {'a1': 1200, 'am': 1800, 'a9': 3600, 'b1': 1200, 'bm': 2000, 'b9': 5000}),
     spec('D₁ / D₉', 0, ['0{,}3', '4{,}2', '1'], 'incorrect',
          {'a1': 1200, 'am': 1800, 'a9': 3600, 'b1': 1200, 'bm': 2000, 'b9': 5000}),
     spec('Différence', 0, ['3{,}0', '3800', '1'], 'incorrect',
          {'a1': 1200, 'am': 1800, 'a9': 3600, 'b1': 1200, 'bm': 2000, 'b9': 5000}),
     spec('Mauvais choix', 0, ['3{,}0', '4{,}2', '0'], 'incorrect',
          {'a1': 1200, 'am': 1800, 'a9': 3600, 'b1': 1200, 'bm': 2000, 'b9': 5000}),
     spec('D₉ / médiane (case 1)', 0, ['2{,}0', '4{,}2', '1'], 'incorrect', {'a1': 1200, 'am': 1800, 'a9': 3600, 'b1': 1200, 'bm': 2000, 'b9': 5000}),
     spec('D₁ / D₉ (case 2)', 0, ['3{,}0', '0{,}2', '1'], 'incorrect', {'a1': 1200, 'am': 1800, 'a9': 3600, 'b1': 1200, 'bm': 2000, 'b9': 5000}),
     spec('Différence (case 2)', 0, ['3{,}0', '3800', '1'], 'incorrect', {'a1': 1200, 'am': 1800, 'a9': 3600, 'b1': 1200, 'bm': 2000, 'b9': 5000}),
     spec('D₉ / médiane (case 2)', 0, ['3{,}0', '2{,}5', '1'], 'incorrect', {'a1': 1200, 'am': 1800, 'a9': 3600, 'b1': 1200, 'bm': 2000, 'b9': 5000}),
     spec('Pays : 2025 plus inégal', 1, ['4{,}2', '3{,}0', '0'], 'correct',
          {'a1': 1200, 'am': 1800, 'a9': 3600, 'b1': 1200, 'bm': 2000, 'b9': 5000}),
     spec('Régions : B plus inégale', 2, ['3{,}0', '4{,}2', '1'], 'correct',
          {'a1': 1200, 'am': 1800, 'a9': 3600, 'b1': 1200, 'bm': 2000, 'b9': 5000}),
     spec('D₉ / médiane', 2, ['2{,}0', '4{,}2', '1'], 'incorrect',
          {'a1': 1200, 'am': 1800, 'a9': 3600, 'b1': 1200, 'bm': 2000, 'b9': 5000})],
    'Comparer deux répartitions : rapports interdéciles D₉/D₁ au dixième, puis la plus inégale ;'
    ' salaires de deux entreprises, revenus d\'un pays à deux dates, deux régions', delay=150))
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
