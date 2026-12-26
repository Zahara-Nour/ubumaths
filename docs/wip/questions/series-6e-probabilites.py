"""Écrit les 30 modèles neufs du chantier series-6e-probabilites (6e, « Mesurer la chance : données et
probabilités ») dans scripts/questions/6e-series-probabilites/.

Phase 0 validée par David le 2026-12-15 : docs/wip/series-6e-probabilites-progress.md, section
« Lot des modèles : phase 0 », groupes A à G.

Formes (comme le lot series-6e-durees) :
- Cours : cartes à retourner (`courseCard`, modèles à part, non évaluables) et vrai/faux à 4 variations
  (`melanger: non`, Vrai = 0, Faux = 1), marqueur `courseQuestion`.
- Méthodes : choix simple de la démarche, sans calcul (bonne proposition écrite en premier, index 0),
  ou étapes à ranger (ordre affiché relevé par scripts/questions/ranger-attendus.ts).
- Application A1 et Problèmes P1 à P6 : cases à saisie, erreurs prévues par case, vérifiées sur tous
  les tirages (verifier_plages, valeurs comparées en fractions exactes).
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement : A (lecture, automatisme sans point de 6e) sous « Statistiques > Représenter des données »,
point CM2-108, niveaux CM2 et 6 ; B sous la même notion, 6-182 ; C et D sous « … > tableaux », 6-184 et
6-185 ; E, F, G sous « Probabilités > Expériences aléatoires > probabilité simple | équiprobabilité |
fréquences », 6-186, 6-187, 6-188.

Usage : python3 docs/wip/questions/series-6e-probabilites.py scripts/questions/6e-series-probabilites
"""
import json
import os
import sys
from fractions import Fraction as F

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_DON = 'Statistiques > Représenter des données'
N_TAB = 'Statistiques > Représenter des données > tableaux'
N_SIMPLE = 'Probabilités > Expériences aléatoires > probabilité simple'
N_EQUI = 'Probabilités > Expériences aléatoires > équiprobabilité'
N_FREQ = 'Probabilités > Expériences aléatoires > fréquences'
FRACTIONS_LIBRES = {'constraints': {'reducedFractions': 'off'}}


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-6e-durees)
# ---------------------------------------------------------------------------------------------

def spec(desc, vi, answers, status, variables=None, message=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in (variables or {}).items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def modele(title, point, noeud, variations, specs, description, cours=False, carte=False,
           delay=30, grades=None, options=None):
    opts = dict(options or {})
    if cours:
        opts['courseQuestion'] = True
    if carte:
        opts['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': grades or ['6'], 'level': 1, 'delay': delay,
         'status': 'draft'}
    if opts:
        m['options'] = opts
    m.update({'shared': {}, 'variations': variations, 'testSpecs': specs})
    return m


def carte_v(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def tirage(v, variables, conditions):
    if variables:
        v['variables'] = [{'name': n, 'expression': e} for n, e in variables]
    if conditions:
        v['conditions'] = conditions
    return v


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0'}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def ranger(enonce, etapes, steps, hint, variables=None, conditions=None):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def saisies(enonce, cases, steps, hint, variables=None, conditions=None):
    """Cases à saisie : `cases` = [(réponse attendue, [erreurs prévues])] ou
    [(réponse, [erreurs], réglages de la case)]."""
    blanks = []
    for c in cases:
        b = {'expectedAnswer': c[0], 'expectedErrors': c[1]}
        if len(c) > 2:
            b.update(c[2])
        blanks.append(b)
    return tirage({'statement': enonce, 'variables': [], 'conditions': [], 'blanks': blanks,
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_ranger(vi, juste, variables=None):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct', variables),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect',
                variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


def specs_cases(vi, variables, justes, erreurs_par_case):
    """Une spec `incorrect` par erreur prévue : la case fautive, les autres justes."""
    out = [spec('Réponses justes : ' + ', '.join(str(j) for j in justes), vi,
                [str(j) for j in justes], 'correct', variables)]
    for i, erreurs in enumerate(erreurs_par_case):
        for valeur, message in erreurs:
            reponses = [str(j) for j in justes]
            reponses[i] = str(valeur)
            out.append(spec(f'Case {i + 1}, erreur prévue : ' + message, vi, reponses,
                            'incorrect', variables, message))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


PRIM = r'\textcolor{{{color:primary.0}}}'


def P(x):
    return PRIM + '{' + x + '}'


def fr(n, d):
    return r'\dfrac{' + n + '}{' + d + '}'


# Ordres affichés des étapes à ranger (ranger-attendus.ts, specs à variables fixées).
ORDRE_M2 = ['4', '0', '1', '2', '3']
ORDRE_M5 = ['3', '0', '1', '2']


# =============================================================================================
# A. Lire un tableau, un diagramme ou une courbe (CM2-108, niveaux CM2 et 6)
# =============================================================================================

VERSO_C1 = [
    r'On lit d\'abord le **titre**, puis les **en-têtes** du tableau ou les **axes** du graphique,'
    r' avec leurs **unités**.',
    r'Une **graduation** vaut l\'écart entre deux nombres écrits, divisé par le nombre'
    r' d\'intervalles entre eux : de $0$ à $200$ en $4$ intervalles, une graduation vaut $50$.',
    r'**Diagramme en barres** : la hauteur d\'une barre se lit sur l\'axe **vertical**.',
    r'**Diagramme circulaire** : le disque entier représente le **total** ; un demi-disque, la'
    r' moitié ($50~\%$) ; un quart de disque, $25~\%$.',
    r'**Courbe** : on part de la valeur sur l\'axe horizontal, on monte jusqu\'à la courbe, puis on'
    r' lit sur l\'axe vertical.']
ajouter('A-C1-cours-carte-lire-tableau-diagramme-courbe', modele(
    'Cours : lire un tableau, un diagramme, une courbe', 'CM2-108', N_DON,
    [carte_v('Comment lire une valeur dans un tableau, sur un diagramme en barres, un diagramme'
             ' circulaire ou une courbe ?', VERSO_C1,
             'Commence toujours par le titre et les axes.')],
    [], 'Carte de cours : titre, axes, unités ; pas de la graduation ; barres, disque, courbe',
    cours=True, carte=True, grades=['CM2', '6']))

ajouter('A-C2-vrai-faux-lire-tableau-diagramme-courbe', modele(
    'Vrai ou faux : lire un tableau, un diagramme, une courbe', 'CM2-108', N_DON,
    [vrai_faux('Dans un diagramme circulaire qui présente les réponses des élèves interrogés, le'
               ' disque entier représente tous ces élèves.', True,
               [r'Le disque entier représente le **total** : ici, tous les élèves interrogés.',
                r'Chaque part représente une partie de ce total.'],
               'Que représente le disque entier ?'),
     vrai_faux('Un axe va de $0$ à $1\\,000$ et compte $10$ intervalles égaux : une graduation vaut'
               ' $10$.', False,
               [r'Une graduation vaut $1\,000 \div 10 = 100$.',
                r'On divise l\'écart entre les nombres écrits par le nombre d\'intervalles.'],
               'Partage $1\\,000$ en $10$ intervalles égaux.'),
     vrai_faux('Un quart de disque représente $25~\\%$ du total.', True,
               [r'Le disque entier, c\'est $100~\%$ ; un quart : $100 \div 4 = 25~\%$.'],
               'Le disque entier, c\'est $100~\\%$.'),
     vrai_faux('Dans un diagramme en barres vertical, la hauteur d\'une barre se lit sur l\'axe'
               ' horizontal.', False,
               [r'L\'axe horizontal porte les catégories (les mois, les sports…).',
                r'La hauteur d\'une barre se lit sur l\'axe **vertical**.'],
               'Sur quel axe sont écrits les nombres ?')],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : disque = total, pas d\'une graduation, quart = 25 %, hauteur d\'une barre',
    cours=True, grades=['CM2', '6']))

M1_STEPS = [r'Entre $0$ et ${{w}}$, il y a ${{k}}$ intervalles égaux.',
            r'Une graduation vaut donc ${{w}} \div {{k}} = ' + P('{{eval:w/k}}') + '$.',
            r'On compte les **intervalles**, pas les traits : il y a un trait de plus que'
            r' d\'intervalles.']
M1_PIEGES = ['On divise ${{w}}$ par ${{eval:k+1}}$, le nombre de traits.',
             'Chaque graduation vaut $1$.',
             'Chaque graduation vaut ${{w}}$, le premier nombre écrit.']
ajouter('A-M1-methode-pas-d-une-graduation', modele(
    'Méthode : trouver le pas d\'une graduation', 'CM2-108', N_DON,
    [choix('Sur l\'axe vertical d\'un diagramme en barres, les deux premiers nombres écrits sont $0$'
           ' et ${{w}}$. Entre eux, il y a ${{k}}$ intervalles égaux. Comment trouver ce que vaut'
           ' une graduation ?',
           'On divise ${{w}}$ par ${{k}}$, le nombre d\'intervalles.', M1_PIEGES, M1_STEPS,
           'Combien d\'intervalles faut-il pour aller de $0$ à ${{w}}$ ?',
           [('k', '2|4|5'), ('m', '1|5|10|50'), ('w', 'eval:k*m*10')]),
     choix('Sur l\'axe vertical d\'une courbe des températures, les deux premiers nombres écrits'
           ' sont $0$ et ${{w}}$. Entre eux, il y a ${{k}}$ intervalles égaux. Comment trouver ce que'
           ' vaut une graduation ?',
           'On divise ${{w}}$ par ${{k}}$, le nombre d\'intervalles.', M1_PIEGES, M1_STEPS,
           'Combien d\'intervalles faut-il pour aller de $0$ à ${{w}}$ ?',
           [('k', '2|4|5'), ('w', 'eval:5*k')])],
    specs_choix(0, '÷ intervalles', ['÷ traits', '1', 'premier nombre'], {'k': 4, 'm': 5, 'w': 200})
    + specs_choix(1, '÷ intervalles', ['÷ traits', '1', 'premier nombre'], {'k': 5, 'w': 25}),
    'Choix de la démarche : pas d\'une graduation = écart ÷ nombre d\'intervalles (pièges : traits,'
    ' 1, premier nombre écrit)', delay=30, grades=['CM2', '6']))


# =============================================================================================
# B. Mener une enquête (6-182)
# =============================================================================================

VERSO_C3 = [
    r'**1.** Poser une **question précise**, dont la réponse se compte ou se mesure.',
    r'**2.** Choisir **qui interroger** : assez de personnes, de tous les groupes concernés, pas'
    r' seulement ses amis.',
    r'**3.** **Recueillir** les réponses, ou faire les mesures.',
    r'**4.** Les **ranger dans un tableau**, puis les **représenter** (diagramme, courbe).',
    r'**5.** **Conclure** : répondre à la question posée.']
ajouter('B-C3-cours-carte-etapes-d-une-enquete', modele(
    'Cours : les étapes d\'une enquête', '6-182', N_DON,
    [carte_v('Quelles sont les étapes d\'une enquête, de la question à la conclusion ?', VERSO_C3,
             'Que fait-on avant d\'interroger ? Et après ?')],
    [], 'Carte de cours : question précise, qui interroger, recueillir, tableau, représenter,'
    ' conclure', cours=True, carte=True))

ajouter('B-C4-vrai-faux-mener-une-enquete', modele(
    'Vrai ou faux : mener une enquête', '6-182', N_DON,
    [vrai_faux('Pour connaître l\'avis des élèves du collège, il suffit d\'interroger ses amis.',
               False,
               [r'Ses amis ont souvent les mêmes goûts : leurs réponses ne disent pas l\'avis de tout'
                r' le collège.',
                r'Il faut interroger assez d\'élèves, dans toutes les classes.'],
               'Tes amis pensent-ils comme tout le collège ?'),
     vrai_faux('On range les réponses dans un tableau avant de les représenter par un diagramme.',
               True,
               [r'Le tableau donne l\'effectif de chaque réponse ; le diagramme se construit à partir'
                r' de ces effectifs.'],
               'De quoi a-t-on besoin pour tracer les barres ?'),
     vrai_faux('La question « Aimes-tu le sport ? » permet de savoir combien d\'heures de sport les'
               ' élèves font par semaine.', False,
               [r'On répond par oui ou par non : la réponse ne donne aucun nombre d\'heures.',
                r'Il faut demander : « Combien d\'heures de sport fais-tu par semaine ? »'],
               'Quelles réponses peut-on donner à cette question ?'),
     vrai_faux('Une enquête se termine par une conclusion qui répond à la question posée.', True,
               [r'On mène l\'enquête pour répondre à une question : la conclusion y répond, à l\'aide'
                r' du tableau ou du diagramme.'],
               'Pourquoi mène-t-on une enquête ?')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : interroger ses amis, tableau avant diagramme, question vague, conclusion',
    cours=True))

SUJETS = ('{{if:s==0|le sport préféré des élèves de 6e|{{if:s==1|le temps passé devant un écran'
          ' chaque soir|le moyen de transport des élèves le matin}}}}')
ajouter('B-M2-methode-etapes-d-une-enquete', modele(
    'Méthode : ranger les étapes d\'une enquête', '6-182', N_DON,
    [ranger('La classe mène une enquête sur ' + SUJETS + '. Range les étapes dans l\'ordre.',
            ['Poser une question précise.', 'Choisir les élèves à interroger.',
             'Recueillir les réponses.', 'Ranger les réponses dans un tableau.',
             'Conclure en répondant à la question.'],
            [r'On fixe d\'abord la **question**, puis **qui** interroger.',
             r'On **recueille** les réponses, on les **range** dans un tableau, et on **conclut**.'],
            'Que faut-il savoir avant d\'interroger qui que ce soit ?', [('s', '0..2')])],
    specs_ranger(0, ORDRE_M2, {'s': 1}),
    'Étapes à ranger : question, qui interroger, recueillir, tableau, conclure', delay=45))

M3_STEPS_COMMUNS = r'Une bonne question est **précise** : sa réponse se compte ou se mesure.'
ajouter('B-M3-methode-quelle-question-poser', modele(
    'Méthode : quelle question poser dans une enquête ?', '6-182', N_DON,
    [choix('On veut savoir combien d\'heures dorment les élèves de 6e. Quelle question poser ?',
           '« À quelle heure te couches-tu et à quelle heure te lèves-tu, un jour d\'école ? »',
           ['« Dors-tu bien ? »', '« Tu dors au moins $10$ heures, n\'est-ce pas ? »',
            '« Quel est ton animal préféré ? »'],
           [M3_STEPS_COMMUNS,
            r'« Dors-tu bien ? » est trop vague ; la deuxième question souffle la réponse ; la'
            r' dernière parle d\'autre chose.'],
           'Avec quelle réponse peut-on calculer un nombre d\'heures ?'),
     choix('On veut savoir comment les élèves viennent au collège. Quelle question poser ?',
           '« Quel moyen de transport utilises-tu le plus souvent pour venir au collège ? »',
           ['« Aimes-tu venir au collège ? »', '« Tu viens en voiture, comme tout le monde ? »',
            '« À quelle heure commencent les cours ? »'],
           [M3_STEPS_COMMUNS,
            r'La bonne question donne une réponse par élève (à pied, vélo, bus…), qu\'on peut'
            r' compter.'],
           'Quelle question donne une réponse qu\'on peut ranger dans un tableau ?'),
     choix('On veut savoir combien de livres les élèves lisent pendant les vacances. Quelle'
           ' question poser ?',
           '« Combien de livres as-tu lus pendant les dernières vacances ? »',
           ['« Aimes-tu lire ? »', '« Tu lis beaucoup, j\'espère ? »',
            '« Quel est le titre de ton livre préféré ? »'],
           [M3_STEPS_COMMUNS,
            r'La bonne question donne un nombre de livres par élève.'],
           'Quelle question donne un nombre de livres ?')],
    specs_choix(0, 'question précise', ['vague', 'souffle la réponse', 'hors sujet'])
    + specs_choix(1, 'question précise', ['vague', 'souffle la réponse', 'hors sujet'])
    + specs_choix(2, 'question précise', ['vague', 'souffle la réponse', 'hors sujet']),
    'Choix de la question d\'enquête : précise, à réponse comptable (pièges : vague, qui souffle'
    ' la réponse, hors sujet)', delay=45))

ajouter('B-M4-methode-qui-interroger', modele(
    'Méthode : qui interroger dans une enquête ?', '6-182', N_DON,
    [choix('On veut connaître le plat préféré des élèves du collège, pour le menu de fête de la'
           ' cantine. Qui interroger ?',
           'Des élèves de toutes les classes, de la 6e à la 3e, assez nombreux.',
           ['Ses trois meilleurs amis.', 'Les professeurs du collège.',
            'Les élèves d\'une seule classe de 3e.'],
           [r'On veut l\'avis de **tous les élèves** : on interroge des élèves de toutes les classes,'
            r' et assez nombreux.',
            r'Trois amis, c\'est trop peu ; les professeurs ne sont pas des élèves ; une seule'
            r' classe ne représente pas tout le collège.'],
           'De qui veut-on connaître l\'avis ?'),
     choix('On veut connaître le temps de trajet des élèves de 6e pour venir au collège. Qui'
           ' interroger ?',
           'Des élèves de toutes les classes de 6e, assez nombreux.',
           ['Ses trois meilleurs amis.', 'Les parents qui attendent devant le collège.',
            'Les élèves d\'une seule classe de 4e.'],
           [r'On s\'intéresse aux élèves de **6e** : on interroge des élèves de toutes les classes de'
            r' 6e, assez nombreux.',
            r'Les élèves de 4e ne sont pas concernés ; trois amis, c\'est trop peu.'],
           'Quels élèves sont concernés par la question ?')],
    specs_choix(0, 'toutes les classes', ['trois amis', 'professeurs', 'une classe de 3e'])
    + specs_choix(1, 'toutes les classes de 6e', ['trois amis', 'parents', 'une classe de 4e']),
    'Choix des personnes à interroger : toutes les classes concernées, assez nombreux (pièges :'
    ' amis, adultes, une seule classe d\'un autre niveau)', delay=45))


# =============================================================================================
# C. Construire un tableau (6-184)
# =============================================================================================

VERSO_C5 = [
    r'Une **ligne** (ou une colonne) par **catégorie** : football, natation, danse…',
    r'L\'**effectif** d\'une catégorie, c\'est le nombre de fois où elle apparaît dans les réponses.',
    r'La case **Total** est la somme des effectifs : elle est égale au **nombre de réponses**. Si'
    r' elle ne tombe pas juste, on recompte.',
    r'Pour des mesures (pluie, température), on écrit l\'**unité** une seule fois, dans l\'en-tête :'
    r' « Pluie (mm) ».',
    r'Pour compter sans oubli ni doublon, on **barre** chaque réponse comptée.']
ajouter('C-C5-cours-carte-presenter-des-donnees', modele(
    'Cours : présenter des données dans un tableau', '6-184', N_TAB,
    [carte_v('Comment ranger les réponses d\'une enquête, ou des mesures, dans un tableau ?',
             VERSO_C5, 'Une ligne par catégorie, et une case de plus en bas.')],
    [], 'Carte de cours : catégories, effectifs, total = nombre de réponses, unité dans l\'en-tête,'
    ' barrer en comptant', cours=True, carte=True))

ajouter('C-C6-vrai-faux-presenter-des-donnees', modele(
    'Vrai ou faux : présenter des données dans un tableau', '6-184', N_TAB,
    [vrai_faux('Dans un tableau d\'effectifs, le total est égal au nombre de personnes'
               ' interrogées.', True,
               [r'Chaque personne a donné une réponse, comptée une fois : la somme des effectifs est'
                r' le nombre de personnes.'],
               'Combien de fois chaque personne est-elle comptée ?'),
     vrai_faux('Dans un tableau de mesures, on peut écrire l\'unité une seule fois, dans'
               ' l\'en-tête.', True,
               [r'L\'en-tête « Pluie (mm) » dit que toutes les mesures de la colonne sont en'
                r' millimètres.'],
               'Où lit-on l\'unité d\'une colonne ?'),
     vrai_faux('L\'effectif d\'une catégorie, c\'est le nombre de catégories du tableau.', False,
               [r'L\'effectif d\'une catégorie, c\'est le nombre de fois où **cette** catégorie'
                r' apparaît dans les réponses.'],
               'Que compte-t-on pour le football ?'),
     vrai_faux('On a interrogé $25$ élèves et le total du tableau est $24$ : ce n\'est pas grave, on'
               ' garde le tableau.', False,
               [r'Il manque une réponse : on a oublié de compter un élève.',
                r'On recompte avant d\'utiliser le tableau.'],
               'Combien de réponses le tableau devrait-il compter ?')],
    specs_vf(0, True) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, False),
    'Vrai ou faux : total = nombre de personnes, unité dans l\'en-tête, effectif, total faux',
    cours=True))

ajouter('C-M5-methode-ranger-des-reponses', modele(
    'Méthode : ranger des réponses dans un tableau', '6-184', N_TAB,
    [ranger('On a la liste des réponses de ${{n}}$ élèves à une enquête sur ' + SUJETS + '. Range'
            ' les étapes pour construire le tableau.',
            ['Lister les réponses possibles : une ligne par catégorie.',
             'Compter chaque catégorie en barrant les réponses comptées.',
             'Écrire les effectifs dans le tableau.',
             'Vérifier que le total est égal à ${{n}}$.'],
            [r'On prépare d\'abord les **lignes** du tableau, puis on **compte** en barrant.',
             r'On écrit les **effectifs**, et on **vérifie** le total : ${{n}}$ réponses.'],
            'Que faut-il préparer avant de compter ?', [('s', '0..2'), ('n', '20..30')])],
    specs_ranger(0, ORDRE_M5, {'s': 0, 'n': 24}),
    'Étapes à ranger : catégories, compter en barrant, effectifs, vérifier le total', delay=45))

ajouter('C-M6-methode-le-total-ne-tombe-pas-juste', modele(
    'Méthode : le total ne tombe pas juste', '6-184', N_TAB,
    [choix('On a interrogé ${{n}}$ élèves. Le tableau des effectifs donne un total de'
           ' ${{eval:n-1}}$. Que faire ?',
           'Recompter : une réponse a été oubliée.',
           ['Ajouter $1$ à une case pour tomber juste.', 'Garder le tableau, l\'écart est petit.',
            'Enlever une catégorie du tableau.'],
           [r'Le total doit être égal au nombre d\'élèves, ${{n}}$ : il manque une réponse.',
            r'On recompte en barrant chaque réponse ; changer une case au hasard fausserait le'
            r' tableau.'],
           'Combien de réponses le tableau devrait-il compter ?', [('n', '20..30')]),
     choix('On a interrogé ${{n}}$ élèves. Le tableau des effectifs donne un total de'
           ' ${{eval:n+1}}$. Que faire ?',
           'Recompter : une réponse a été comptée deux fois.',
           ['Retirer $1$ à une case pour tomber juste.', 'Garder le tableau, l\'écart est petit.',
            'Enlever une catégorie du tableau.'],
           [r'Le total doit être égal au nombre d\'élèves, ${{n}}$ : une réponse est comptée deux'
            r' fois.',
            r'On recompte en barrant chaque réponse ; changer une case au hasard fausserait le'
            r' tableau.'],
           'Combien de réponses le tableau devrait-il compter ?', [('n', '20..30')])],
    specs_choix(0, 'recompter', ['changer une case', 'garder', 'enlever une catégorie'], {'n': 25})
    + specs_choix(1, 'recompter', ['changer une case', 'garder', 'enlever une catégorie'],
                  {'n': 25}),
    'Choix de la démarche quand le total ne tombe pas juste : recompter (pièges : changer une'
    ' case, garder, enlever une catégorie)', delay=30))


# =============================================================================================
# D. Filtrer les données d'un tableau (6-185)
# =============================================================================================

ajouter('D-M7-methode-filtrer-selon-un-critere', modele(
    'Méthode : filtrer selon un critère', '6-185', N_TAB,
    [choix('Un tableau donne, pour cinq villes, la température moyenne et la pluie tombée en'
           ' juillet. On cherche les villes où il est tombé plus de ${{q}}~\\unit{mm}$ de pluie.'
           ' Que fait-on ?',
           'On regarde la colonne « Pluie » et on garde chaque ville dont la valeur dépasse'
           ' ${{q}}$.',
           ['On garde seulement la ville où il a le plus plu.',
            'On regarde la colonne « Température » et on garde les valeurs qui dépassent ${{q}}$.',
            'On garde les villes dont la valeur est inférieure à ${{q}}$.'],
           [r'Le critère porte sur la **pluie** : on lit la colonne « Pluie », ligne par ligne.',
            r'On garde **toutes** les villes qui vérifient le critère, pas seulement la plus'
            r' grande.'],
           'Quelle colonne parle de la pluie ?', [('q', '30|40|50|60')]),
     choix('Un tableau donne, pour cinq forfaits de téléphone, le prix par mois et les données'
           ' comprises. On cherche les forfaits qui coûtent moins de ${{b}}~\\unit{€}$ par mois. Que'
           ' fait-on ?',
           'On regarde la colonne « Prix » et on garde chaque forfait dont le prix est inférieur à'
           ' ${{b}}$.',
           ['On garde seulement le forfait le moins cher.',
            'On regarde la colonne « Données » et on garde les valeurs inférieures à ${{b}}$.',
            'On garde les forfaits dont le prix dépasse ${{b}}$.'],
           [r'Le critère porte sur le **prix** : on lit la colonne « Prix », ligne par ligne.',
            r'On garde **tous** les forfaits qui vérifient le critère.'],
           'Quelle colonne parle du prix ?', [('b', '15|20|25')])],
    specs_choix(0, 'colonne du critère', ['le plus grand', 'autre colonne', 'sens inverse'],
                {'q': 40})
    + specs_choix(1, 'colonne du critère', ['le moins cher', 'autre colonne', 'sens inverse'],
                  {'b': 20}),
    'Choix de la démarche du filtre : colonne du critère, garder toutes les lignes qui le'
    ' vérifient (pièges : la plus grande, l\'autre colonne, le sens inverse)', delay=30))

ajouter('D-M8-methode-filtrer-selon-deux-criteres', modele(
    'Méthode : filtrer selon deux critères', '6-185', N_TAB,
    [choix('Sami cherche un forfait de téléphone qui coûte moins de ${{b}}~\\unit{€}$ par mois'
           ' **et** qui donne au moins ${{h}}~\\unit{Go}$. Quels forfaits peut-il choisir ?',
           'Ceux qui vérifient les deux critères à la fois.',
           ['Ceux qui vérifient au moins un des deux critères.',
            'Ceux qui coûtent moins de ${{b}}~\\unit{€}$, sans regarder les données.',
            'Le moins cher de tous les forfaits.'],
           [r'« **et** » : un forfait convient seulement s\'il vérifie le prix **et** les données.',
            r'On filtre d\'abord selon le prix, puis, parmi ceux qui restent, selon les données.'],
           'Que veut dire le mot « et » dans la phrase ?', [('b', '15|20|25'), ('h', '50|60|80')])],
    specs_choix(0, 'les deux critères', ['un des deux', 'le premier seulement', 'le moins cher'],
                {'b': 20, 'h': 60}),
    'Choix de la démarche du filtre à deux critères : garder les lignes qui vérifient les deux'
    ' (pièges : un des deux, le premier seulement, le moins cher)', delay=30))

# P1 — choisir une sortie : données fixes, vérifiées dans verifier_plages().
P1_DONNEES = [
    (15, 10, 2, [('Accrobranche', 18, 3, 10), ('Bowling', 9, 2, 6), ('Escalade', 14, 2, 12),
                 ('Karting', 22, 1, 14), ('Mini-golf', 7, 1, 5), ('Laser game', 12, 1, 8)]),
    (20, 8, 3, [('Piscine', 6, 2, 4), ('Équitation', 25, 2, 7), ('Paddle', 16, 3, 8),
                ('Cinéma', 9, 3, 6), ('Parc aventure', 20, 4, 7), ('Escape game', 18, 1, 10)])]


def p1_compte(budget, age, temps, lignes, strict=False, age_envers=False, prix_seul=False):
    n = 0
    for _, prix, duree, amin in lignes:
        if strict:
            ok = prix < budget and duree < temps and amin < age
        elif prix_seul:
            ok = prix <= budget
        elif age_envers:
            ok = prix <= budget and duree <= temps and amin >= age
        else:
            ok = prix <= budget and duree <= temps and amin <= age
        n += ok
    return n


P1_PRIX = 'Tu n\'as regardé que le prix : chaque activité doit aussi respecter l\'âge et la durée.'
P1_AGE = ('Tu as lu l\'âge minimum à l\'envers : l\'activité convient si le plus jeune a **au moins**'
          ' l\'âge minimum.')
P1_STRICT = ('« Au plus » veut dire « inférieur ou égal » : une activité qui coûte exactement le'
             ' budget, ou qui dure exactement le temps, convient.')


def p1_variation(budget, age, temps, lignes):
    tab = '| Activité | Prix (€) | Durée (h) | Âge min. |\n|---|---|---|---|\n'
    tab += ''.join(f'| {a} | ${p}$ | ${d}$ | ${m}$ |\n' for a, p, d, m in lignes)
    bons = [a for a, p, d, m in lignes if p <= budget and d <= temps and m <= age]
    juste = p1_compte(budget, age, temps, lignes)
    errs = [(p1_compte(budget, age, temps, lignes, prix_seul=True), P1_PRIX, 'prix seul'),
            (p1_compte(budget, age, temps, lignes, age_envers=True), P1_AGE, 'âge à l\'envers'),
            (p1_compte(budget, age, temps, lignes, strict=True), P1_STRICT, '« au plus » strict')]
    v = saisies(
        'Une famille choisit une sortie pour le week-end. Elle veut dépenser **au plus**'
        f' ${budget}~\\unit{{€}}$ par personne ; le plus jeune enfant a ${age}$ ans ; la sortie'
        f' doit durer **au plus** ${temps}~\\unit{{h}}$. Le prix est donné par personne ; « Âge min. »'
        ' est l\'âge minimum, en années.\n\n' + tab + '\nCombien d\'activités'
        ' conviennent ? $?$ activités',
        [(str(juste), [E(str(v), m, l) for v, m, l in errs])],
        [f'On garde les activités à ${budget}~\\unit{{€}}$ ou moins, de ${temps}~\\unit{{h}}$ ou'
         f' moins, et dont l\'âge minimum est ${age}$ ans ou moins.',
         'Conviennent : ' + ', '.join(bons) + f'. Il y en a ${P(str(juste))}$.'],
        'Barre une activité dès qu\'un des trois critères n\'est pas respecté.')
    return v, juste, errs


P1V = [p1_variation(*d) for d in P1_DONNEES]
ajouter('D-P1-probleme-choisir-une-sortie', modele(
    'Problème : choisir une sortie', '6-185', N_TAB, [v for v, _, _ in P1V],
    sum((specs_cases(i, {}, [j], [[(e[0], e[1]) for e in errs]])
         for i, (_, j, errs) in enumerate(P1V)), []),
    'Filtrer un tableau de six activités selon trois critères (prix, âge, durée) et compter'
    ' (erreurs prévues : prix seul, âge à l\'envers, « au plus » strict)', delay=90))

P2_TRAJETS = [('A', '7 h 10', '9 h 05', 32), ('B', '7 h 45', '9 h 40', 18),
              ('C', '8 h 05', '9 h 25', 27), ('D', '6 h 50', '9 h 15', 24)]
P2_HEURE = 'Le trajet le moins cher arrive après $9~\\unit{h}~30$ : il ne convient pas.'
P2_UN = 'C\'est le prix pour une personne : multiplie par le nombre de personnes.'
P2_PREMIER = ('Ce trajet arrive à l\'heure, mais ce n\'est pas le moins cher de ceux qui arrivent à'
              ' l\'heure.')
ajouter('D-P2-probleme-le-trajet-le-moins-cher-a-l-heure', modele(
    'Problème : le trajet le moins cher qui arrive à l\'heure', '6-185', N_TAB,
    [saisies('${{n}}$ amis doivent arriver à la gare de Pontaval **au plus tard** à'
             ' $9~\\unit{h}~30$. Voici les trajets possibles.\n\n'
             'Le prix est donné par personne.\n\n| Trajet | Départ | Arrivée | Prix (€) |\n|---|---|---|---|\n'
             + ''.join(f'| {t} | ${d.replace(" h ", "~" + chr(92) + "unit{h}~")}$ |'
                       f' ${a.replace(" h ", "~" + chr(92) + "unit{h}~")}$ | ${p}$ |\n'
                       for t, d, a, p in P2_TRAJETS)
             + '\nIls prennent le trajet le moins cher qui arrive à l\'heure. Combien'
             ' payent-ils en tout ? $?~\\unit{€}$',
             [('{{eval:24*n}}', [E('{{eval:18*n}}', P2_HEURE, 'moins cher sans le critère'),
                                 E('24', P2_UN, 'prix pour une personne'),
                                 E('{{eval:32*n}}', P2_PREMIER, 'premier trajet à l\'heure')])],
             [r'Arrivent à l\'heure (au plus tard $9~\unit{h}~30$) : A, C et D. Le trajet B arrive à'
              r' $9~\unit{h}~40$, trop tard.',
              r'Le moins cher des trois est D, à $24~\unit{€}$ par personne.',
              r'Pour ${{n}}$ personnes : ${{n}} \times 24 = ' + P('{{eval:24*n}}') + r'~\unit{€}$.'],
             'Barre d\'abord les trajets qui arrivent trop tard.', [('n', '2..6')])],
    specs_cases(0, {'n': 4}, [96], [[(72, P2_HEURE), (24, P2_UN), (128, P2_PREMIER)]]),
    'Filtrer des trajets selon l\'heure d\'arrivée, choisir le moins cher, calculer pour n'
    ' personnes (erreurs prévues : sans le critère, une personne, premier trajet à l\'heure)',
    delay=90))


# =============================================================================================
# E. Une probabilité, de 0 à 1 (6-186)
# =============================================================================================

VERSO_C7 = [
    r'Une **probabilité** est un nombre de $0$ à $1$ : jamais plus de $1$, jamais moins de $0$.',
    r'Un évènement **impossible** a une probabilité de $0$ ; un évènement **certain**, de $1$.',
    r'Une chance sur deux : $\dfrac{1}{2} = 0{,}5 = 50~\%$.',
    r'Plus la probabilité est proche de $1$, plus l\'évènement a de chances d\'arriver.',
    r'Elle s\'écrit en fraction, en décimal ou en pourcentage : $\dfrac{3}{4} = 0{,}75 = 75~\%$.']
ajouter('E-C7-cours-carte-probabilite-de-0-a-1', modele(
    'Cours : une probabilité est un nombre de 0 à 1', '6-186', N_SIMPLE,
    [carte_v('Quelles valeurs une probabilité peut-elle prendre ? Que vaut celle d\'un évènement'
             ' impossible ? D\'un évènement certain ?', VERSO_C7,
             'Pense à « aucune chance » et à « à coup sûr ».')],
    [], 'Carte de cours : probabilité de 0 à 1, impossible 0, certain 1, une chance sur deux,'
    ' écritures', cours=True, carte=True))

ajouter('E-C8-vrai-faux-probabilite-de-0-a-1', modele(
    'Vrai ou faux : une probabilité, de 0 à 1', '6-186', N_SIMPLE,
    [vrai_faux('Une probabilité peut valoir $1{,}5$.', False,
               [r'Une probabilité est toujours comprise entre $0$ et $1$.',
                r'$1{,}5$ est plus grand que $1$ : ce n\'est pas une probabilité.'],
               'Quelle est la plus grande valeur possible ?'),
     vrai_faux('Un évènement impossible a une probabilité de $0$.', True,
               [r'Un évènement impossible n\'a aucune chance d\'arriver : sa probabilité est $0$.'],
               'Combien de chances a-t-il d\'arriver ?'),
     vrai_faux('$\\dfrac{3}{4}$, $0{,}75$ et $75~\\%$ sont la même probabilité.', True,
               [r'$\dfrac{3}{4} = 3 \div 4 = 0{,}75$, et $0{,}75 = \dfrac{75}{100} = 75~\%$.'],
               'Calcule $3 \\div 4$.'),
     vrai_faux('Un évènement de probabilité $0{,}9$ a moins de chances d\'arriver qu\'un évènement'
               ' de probabilité $0{,}3$.', False,
               [r'$0{,}9$ est plus proche de $1$ que $0{,}3$ : l\'évènement de probabilité $0{,}9$ a'
                r' **plus** de chances d\'arriver.'],
               'Lequel des deux nombres est le plus proche de $1$ ?')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True) + specs_vf(3, False),
    'Vrai ou faux : 1,5, impossible = 0, 3/4 = 0,75 = 75 %, comparer deux probabilités',
    cours=True))


# =============================================================================================
# F. Calculer une probabilité (6-187)
# =============================================================================================

VERSO_C9 = [
    r'On peut calculer une probabilité ainsi quand toutes les issues ont **autant de chances** :'
    r' dé équilibré, boules pareilles au toucher, roue aux parts égales.',
    r'$a$ chances sur $b$ : la probabilité est $\dfrac{a}{b}$ (« $a$ sur $b$ »).',
    r'$$\text{probabilité} = \dfrac{\text{nombre d\'issues favorables}}{\text{nombre total'
    r' d\'issues}}$$',
    r'Avec un dé équilibré à $6$ faces, obtenir un nombre pair : $3$ issues sur $6$, probabilité'
    r' $\dfrac{3}{6} = \dfrac{1}{2}$.',
    r'En décimal ou en pourcentage : $\dfrac{1}{4} = 0{,}25 = 25~\%$.']
ajouter('F-C9-cours-carte-calculer-une-probabilite', modele(
    'Cours : calculer une probabilité', '6-187', N_EQUI,
    [carte_v('Quand et comment calcule-t-on une probabilité à partir de « $a$ chances sur $b$ » ?',
             VERSO_C9, 'Compte les issues favorables, puis toutes les issues.')],
    [], 'Carte de cours : issues de même chance, a chances sur b → a/b, exemple du dé, écritures',
    cours=True, carte=True))

ajouter('F-C10-vrai-faux-calculer-une-probabilite', modele(
    'Vrai ou faux : calculer une probabilité', '6-187', N_EQUI,
    [vrai_faux('$3$ chances sur $4$, c\'est une probabilité de $\\dfrac{3}{4}$.', True,
               [r'$a$ chances sur $b$ donnent la probabilité $\dfrac{a}{b}$.'],
               'Comment s\'écrit « $3$ sur $4$ » ?'),
     vrai_faux('Avec un dé truqué à $6$ faces, chaque face a une probabilité de $\\dfrac{1}{6}$.',
               False,
               [r'Un dé truqué favorise certaines faces : elles n\'ont pas toutes autant de chances.',
                r'On ne peut pas dire $\dfrac{1}{6}$ pour chaque face.'],
               'Les faces d\'un dé truqué ont-elles autant de chances ?'),
     vrai_faux('Sur une roue partagée en parts de tailles différentes, chaque part a autant de'
               ' chances d\'être montrée par la flèche.', False,
               [r'Une grande part a plus de chances qu\'une petite : les issues n\'ont pas autant de'
                r' chances.'],
               'Une grande part et une petite ont-elles la même chance ?'),
     vrai_faux('Une probabilité de $\\dfrac{2}{5}$ est égale à $40~\\%$.', True,
               [r'$\dfrac{2}{5} = \dfrac{40}{100} = 40~\%$.'],
               'Écris $\\dfrac{2}{5}$ avec le dénominateur $100$.')],
    specs_vf(0, True) + specs_vf(1, False) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : a chances sur b, dé truqué, roue aux parts inégales, 2/5 = 40 %', cours=True))

M9_PIEGES = ['Le nombre total d\'issues divisé par le nombre d\'issues favorables.',
             'Le nombre d\'issues favorables divisé par le nombre d\'issues défavorables.',
             '$1$ divisé par le nombre d\'issues favorables.']
ajouter('F-M9-methode-que-divise-t-on', modele(
    'Méthode : calculer une probabilité, que divise-t-on ?', '6-187', N_EQUI,
    [choix('On lance un dé équilibré à ${{a}}$ faces, numérotées de $1$ à ${{a}}$. Pour calculer la'
           ' probabilité d\'obtenir un nombre {{if:k==0|pair|plus grand que $2$}}, que calcule-t-on'
           ' ?',
           'Le nombre d\'issues favorables divisé par le nombre total d\'issues.', M9_PIEGES,
           [r'Les ${{a}}$ faces ont autant de chances : on compte les issues **favorables**, puis on'
            r' divise par le nombre **total** d\'issues, ${{a}}$.'],
           'Combien de faces y a-t-il en tout ?', [('a', '6|8|10|12'), ('k', '0..1')]),
     choix('Un sac contient ${{r}}$ boules rouges et ${{b}}$ boules bleues, pareilles au toucher. On'
           ' tire une boule. Pour calculer la probabilité de tirer une boule rouge, que'
           ' calcule-t-on ?',
           'Le nombre d\'issues favorables divisé par le nombre total d\'issues.', M9_PIEGES,
           [r'Chaque boule a autant de chances : il y a ${{r}}$ issues favorables sur ${{eval:r+b}}$.',
            r'On calcule donc ${{r}} \div {{eval:r+b}}$, pas ${{r}} \div {{b}}$.'],
           'Combien de boules y a-t-il en tout ?', [('r', '2..7'), ('b', '2..7')])],
    specs_choix(0, 'favorables ÷ total', ['total ÷ favorables', 'favorables ÷ défavorables',
                                          '1 ÷ favorables'], {'a': 6, 'k': 0})
    + specs_choix(1, 'favorables ÷ total', ['total ÷ favorables', 'favorables ÷ défavorables',
                                            '1 ÷ favorables'], {'r': 3, 'b': 5}),
    'Choix du calcul : issues favorables ÷ total (pièges : à l\'envers, défavorables, 1 ÷'
    ' favorables)', delay=30))

M10_PIEGES = ['Oui : les issues ont toutes autant de chances.',
              'Non : les issues n\'ont pas toutes autant de chances.',
              'On ne peut jamais calculer une probabilité.']
ajouter('F-M10-methode-autant-de-chances', modele(
    'Méthode : les issues ont-elles autant de chances ?', '6-187', N_EQUI,
    [tirage({'statement': 'Une roue est partagée en ${{n}}$ parts **égales**, numérotées de $1$ à'
             ' ${{n}}$. Peut-on dire que chaque numéro a une probabilité de $\\dfrac{1}{ {{n}} }$'
             ' ?\n\n```choix\nmelanger: non\n- ' + '\n- '.join(M10_PIEGES) + '\n```',
             'variables': [], 'conditions': [], 'blanks': [{'expectedAnswer': '0'}],
             'correction': {'steps': [r'Les parts sont égales : chaque numéro a autant de chances.',
                                      r'Chaque numéro a donc une probabilité de'
                                      r' $\dfrac{1}{ {{n}} }$.']},
             'hint': 'Les parts ont-elles la même taille ?'}, [('n', '4|5|6|8')], None),
     tirage({'statement': 'Une roue est partagée en $4$ parts : une grande part bleue, qui couvre'
             ' la moitié de la roue, et trois petites parts. Peut-on dire que chaque part a une'
             ' probabilité de $\\dfrac{1}{4}$ ?\n\n```choix\nmelanger: non\n- '
             + '\n- '.join(M10_PIEGES) + '\n```',
             'variables': [], 'conditions': [], 'blanks': [{'expectedAnswer': '1'}],
             'correction': {'steps': [r'La grande part couvre la moitié de la roue : elle a plus de'
                                      r' chances que les petites.',
                                      r'Les issues n\'ont pas autant de chances : on ne peut pas'
                                      r' dire $\dfrac{1}{4}$ (la part bleue a une chance sur deux).']},
             'hint': 'Les parts ont-elles la même taille ?'}, None, None),
     tirage({'statement': 'On lance deux dés et on ajoute les deux nombres. Les sommes possibles'
             ' vont de $2$ à $12$ : il y en a $11$. Peut-on dire que chaque somme a une probabilité'
             ' de $\\dfrac{1}{11}$ ?\n\n```choix\nmelanger: non\n- ' + '\n- '.join(M10_PIEGES)
             + '\n```',
             'variables': [], 'conditions': [], 'blanks': [{'expectedAnswer': '1'}],
             'correction': {'steps': [r'La somme $2$ ne s\'obtient que par $1 + 1$ ; la somme $7$'
                                      r' s\'obtient par $1 + 6$, $2 + 5$, $3 + 4$, $4 + 3$, $5 + 2$'
                                      r' et $6 + 1$.',
                                      r'La somme $7$ sort bien plus souvent : les sommes n\'ont pas'
                                      r' autant de chances.']},
             'hint': 'De combien de façons obtient-on $2$ ? Et $7$ ?'}, None, None)],
    [spec('Parts égales : oui', 0, '0', 'correct', {'n': 6}),
     spec('Erreur : non', 0, '1', 'incorrect', {'n': 6}),
     spec('Erreur : jamais', 0, '2', 'incorrect', {'n': 6}),
     spec('Parts inégales : non', 1, '1', 'correct'),
     spec('Erreur : oui', 1, '0', 'incorrect'),
     spec('Erreur : jamais', 1, '2', 'incorrect'),
     spec('Somme de deux dés : non', 2, '1', 'correct'),
     spec('Erreur : oui', 2, '0', 'incorrect'),
     spec('Erreur : jamais', 2, '2', 'incorrect')],
    'Choix : peut-on calculer a/b ? Roue aux parts égales (oui), inégales (non), somme de deux dés'
    ' (non)', delay=30))

# P3 — on ajoute des boules
P3_TOTAL = 'Tu as ajouté les boules aux rouges, mais pas au total : le sac contient aussi ces boules.'
P3_ANCIEN = 'C\'est la probabilité **avant** d\'ajouter les boules.'
P3_ROUGES = 'Les boules ajoutées sont rouges : ajoute-les aussi au nombre de boules rouges.'
ajouter('F-P3-probleme-on-ajoute-des-boules', modele(
    'Problème : on ajoute des boules', '6-187', N_EQUI,
    [saisies('Un sac contient ${{r}}$ boules rouges et ${{b}}$ boules bleues, pareilles au toucher.'
             ' Léa ajoute ${{k}}$ boules rouges dans le sac, puis tire une boule au hasard.\n\n'
             'Quelle est la probabilité qu\'elle tire une boule rouge ? $?$',
             [(fr('{{eval:r+k}}', '{{eval:r+b+k}}'),
               [E(fr('{{eval:r+k}}', '{{eval:r+b}}'), P3_TOTAL, 'ajoutées aux rouges seulement'),
                E(fr('{{r}}', '{{eval:r+b}}'), P3_ANCIEN, 'ancienne probabilité'),
                E(fr('{{r}}', '{{eval:r+b+k}}'), P3_ROUGES, 'ajoutées au total seulement')])],
             [r'Après l\'ajout, il y a ${{r}} + {{k}} = {{eval:r+k}}$ boules rouges et ${{eval:r+k}}'
              r' + {{b}} = {{eval:r+b+k}}$ boules en tout.',
              r'Toutes ont autant de chances : la probabilité est ' + '$' + P(fr('{{eval:r+k}}',
                                                                                    '{{eval:r+b+k}}'))
              + '$.'],
             'Compte les boules du sac **après** l\'ajout.',
             [('r', '2..6'), ('b', '2..8'), ('k', '1..5')])],
    specs_cases(0, {'r': 3, 'b': 5, 'k': 2}, [fr('5', '10')],
                [[(fr('5', '8'), P3_TOTAL), (fr('3', '8'), P3_ANCIEN), (fr('3', '10'), P3_ROUGES)]]),
    'Probabilité après un ajout de boules (erreurs prévues : total oublié, ancienne probabilité,'
    ' rouges oubliées)', delay=60, options=FRACTIONS_LIBRES))

# P4 — la roue de la kermesse
P4_G = '« Ne pas perdre », c\'est gagner un lot **ou** rejouer : compte aussi les parts « rejoue ».'
P4_PERDRE = 'C\'est la probabilité de **perdre**. On cherche celle de **ne pas** perdre.'
P4_SUR = 'Divise par le nombre **total** de parts, pas par le nombre de parts « perdu ».'
ajouter('F-P4-probleme-la-roue-de-la-kermesse', modele(
    'Problème : la roue de la kermesse', '6-187', N_EQUI,
    [saisies('À la kermesse, une roue est partagée en ${{n}}$ parts égales : ${{g}}$ parts « gagné'
             ' un lot », ${{s}}$ parts « rejoue » et les autres « perdu ». On fait tourner la roue'
             ' une fois.\n\nQuelle est la probabilité de **ne pas** perdre ? $?$',
             [(fr('{{eval:g+s}}', '{{n}}'),
               [E(fr('{{g}}', '{{n}}'), P4_G, 'gagné seulement'),
                E(fr('{{eval:n-g-s}}', '{{n}}'), P4_PERDRE, 'probabilité de perdre'),
                E(fr('{{eval:g+s}}', '{{eval:n-g-s}}'), P4_SUR, 'sur les parts perdues')])],
             [r'Ne pas perdre : « gagné un lot » ou « rejoue », soit ${{g}} + {{s}} = {{eval:g+s}}$'
              r' parts sur ${{n}}$.',
              r'Les parts sont égales : la probabilité est $' + P(fr('{{eval:g+s}}', '{{n}}')) + '$.'],
             'Quelles parts font « ne pas perdre » ?',
             [('n', '8|10|12'), ('g', '1..3'), ('s', '1..3')], ['n-g-s>=2', 'g+s!=n-g-s', 'g!=n-g-s'])],
    specs_cases(0, {'n': 10, 'g': 2, 's': 1}, [fr('3', '10')],
                [[(fr('2', '10'), P4_G), (fr('7', '10'), P4_PERDRE), (fr('3', '7'), P4_SUR)]]),
    'Probabilité de ne pas perdre à une roue (erreurs prévues : gagné seulement, perdre, sur les'
    ' parts perdues)', delay=60, options=FRACTIONS_LIBRES))

# P5 — quel sac choisir ?
P5_BLEUES = 'Tu as divisé par le nombre de boules bleues : divise par le nombre **total** de boules.'
P5_AUTRE = ('C\'est la probabilité dans l\'autre sac. Il a plus de boules rouges, mais aussi bien plus'
            ' de boules en tout : compare les probabilités.')
P5_DEUX = 'Ne divise que par le nombre de boules du sac choisi, pas des deux sacs réunis.'
ajouter('F-P5-probleme-quel-sac-choisir', modele(
    'Problème : quel sac choisir ?', '6-187', N_EQUI,
    [saisies('Le sac A contient ${{t}}$ boules, dont ${{a}}$ rouges. Le sac B contient ${{u}}$'
             ' boules, dont ${{c}}$ rouges. Toutes les boules sont pareilles au toucher. Tom gagne'
             ' s\'il tire une boule rouge : il choisit le sac où il a le plus de chances.\n\n'
             'Quelle est la probabilité de tirer une boule rouge dans ce sac ? $?$',
             [(fr('{{a}}', '{{t}}'),
               [E(fr('{{a}}', '{{eval:t-a}}'), P5_BLEUES, 'rouges sur bleues'),
                E(fr('{{c}}', '{{u}}'), P5_AUTRE, 'l\'autre sac'),
                E(fr('{{a}}', '{{eval:t+u}}'), P5_DEUX, 'sur les deux sacs')])],
             [r'Sac A : $\dfrac{ {{a}} }{ {{t}} }$ ; sac B : $\dfrac{ {{c}} }{ {{u}} }$.',
              r'Même dénominateur : $\dfrac{ {{a}} }{ {{t}} } = \dfrac{ {{eval:a*m}} }{ {{u}} }$, et'
              r' ${{eval:a*m}} > {{c}}$.',
              r'Tom choisit le sac A, qui a moins de boules rouges mais plus de chances : la'
              r' probabilité est $' + P(fr('{{a}}', '{{t}}')) + '$.'],
             'Écris les deux probabilités avec le même dénominateur.',
             [('t', '4..8'), ('a', '2..7'), ('m', '2..3'), ('u', 'eval:m*t'), ('c', '3..20')],
             ['a<t', 'c>a', 'c<a*m', 'c<u', '2*a!=t'])],
    specs_cases(0, {'t': 5, 'a': 3, 'm': 2, 'u': 10, 'c': 5}, [fr('3', '5')],
                [[(fr('3', '2'), P5_BLEUES), (fr('5', '10'), P5_AUTRE), (fr('3', '15'), P5_DEUX)]]),
    'Comparer deux sacs puis donner la meilleure probabilité (erreurs prévues : rouges sur bleues,'
    ' l\'autre sac, sur les deux sacs)', delay=90, options=FRACTIONS_LIBRES))


# =============================================================================================
# G. Fréquence et probabilité (6-188)
# =============================================================================================

VERSO_C11 = [
    r'La **fréquence** d\'une issue : $\dfrac{\text{nombre de fois où elle est sortie}}{\text{nombre'
    r' de lancers}}$.',
    r'Sur **peu** de lancers, la fréquence peut être loin de la probabilité : sur $10$ lancers'
    r' d\'une pièce, on peut avoir $7$ fois pile.',
    r'Quand on répète l\'expérience un **grand nombre** de fois, la fréquence se rapproche de la'
    r' probabilité : sur $10\,000$ lancers, pile sort environ $5\,000$ fois.',
    r'Le hasard n\'a pas de mémoire : après $5$ piles de suite, pile et face ont toujours une'
    r' chance sur deux.']
ajouter('G-C11-cours-carte-frequence-et-probabilite', modele(
    'Cours : fréquence et probabilité', '6-188', N_FREQ,
    [carte_v('Qu\'est-ce que la fréquence d\'une issue ? Que devient-elle quand on répète'
             ' l\'expérience un très grand nombre de fois ?', VERSO_C11,
             'Pense à une pièce lancée $10$ fois, puis $10\\,000$ fois.')],
    [], 'Carte de cours : fréquence = fois ÷ lancers ; peu de lancers ; grand nombre ; le hasard n\'a'
    ' pas de mémoire', cours=True, carte=True))

ajouter('G-C12-vrai-faux-frequence-et-probabilite', modele(
    'Vrai ou faux : fréquence et probabilité', '6-188', N_FREQ,
    [vrai_faux('Si on lance $10$ fois une pièce équilibrée, on obtient toujours $5$ fois pile.',
               False,
               [r'Sur peu de lancers, le hasard peut donner $3$, $6$ ou $8$ piles.',
                r'La probabilité $\dfrac{1}{2}$ ne dit pas ce qui arrive sur $10$ lancers.'],
               'As-tu déjà eu trois piles de suite ?'),
     vrai_faux('Si on lance $10\\,000$ fois une pièce équilibrée, la fréquence de pile est proche'
               ' de $0{,}5$.', True,
               [r'Sur un grand nombre de lancers, la fréquence se rapproche de la probabilité,'
                r' $\dfrac{1}{2} = 0{,}5$.'],
               'Que devient la fréquence quand on lance très souvent ?'),
     vrai_faux('Une pièce équilibrée vient de tomber $5$ fois de suite sur pile : au lancer'
               ' suivant, face a plus de chances.', False,
               [r'La pièce ne se souvient pas des lancers d\'avant : pile et face ont toujours une'
                r' chance sur deux.'],
               'La pièce se souvient-elle des lancers d\'avant ?'),
     vrai_faux('La fréquence d\'une issue, c\'est le nombre de fois où elle est sortie divisé par le'
               ' nombre de lancers.', True,
               [r'Sur $20$ lancers, $5$ fois le $6$ : la fréquence du $6$ est'
                r' $\dfrac{5}{20} = 0{,}25$.'],
               'Pense à un exemple : $5$ fois sur $20$ lancers.')],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False) + specs_vf(3, True),
    'Vrai ou faux : 10 lancers, 10 000 lancers, pas de mémoire, définition de la fréquence',
    cours=True))

M11_OPTIONS = ['On ne peut pas conclure : il y a trop peu de lancers.',
               'Rien ne montre qu\'il est truqué : la fréquence est proche de $\\dfrac{1}{6}$.',
               'Il est sans doute truqué : sur autant de lancers, la fréquence est loin de'
               ' $\\dfrac{1}{6}$.']


def m11(lancers, frequence, bonne, steps, variables=None):
    return tirage({'statement': f'On lance un dé à $6$ faces ${lancers}$ fois. La fréquence du $6$'
                   f' est ${frequence}$. Le dé est-il truqué ?\n\n```choix\nmelanger: non\n- '
                   + '\n- '.join(M11_OPTIONS) + '\n```',
                   'variables': [], 'conditions': [], 'blanks': [{'expectedAnswer': str(bonne)}],
                   'correction': {'steps': [r'Pour un dé équilibré, la probabilité du $6$ est'
                                            r' $\dfrac{1}{6}$, environ $0{,}17$.'] + steps},
                   'hint': 'Combien de lancers ? Et la fréquence est-elle loin de $0{,}17$ ?'},
                  variables, None)


ajouter('G-M11-methode-le-de-est-il-truque', modele(
    'Méthode : le dé est-il truqué ?', '6-188', N_FREQ,
    [m11('20', '0{,}3', 0, [r'Sur $20$ lancers seulement, la fréquence peut être loin de la'
                            r' probabilité par simple hasard : on ne peut pas conclure.']),
     m11('6\\,000', '0{,}{{f}}', 1, [r'Sur $6\,000$ lancers, la fréquence est proche de la'
                                     r' probabilité : elle l\'est ici, rien ne montre que le dé est'
                                     r' truqué.'], [('f', '16|17|18')]),
     m11('6\\,000', '0{,}{{f}}', 2, [r'Sur $6\,000$ lancers, la fréquence devrait être proche de'
                                     r' $0{,}17$ ; ici, elle en est loin : le dé est sans doute'
                                     r' truqué.'], [('f', '28|30|32|35')])],
    [spec('Peu de lancers : on ne peut pas conclure', 0, '0', 'correct'),
     spec('Erreur : rien ne montre', 0, '1', 'incorrect'),
     spec('Erreur : truqué', 0, '2', 'incorrect'),
     spec('Fréquence proche : rien ne montre', 1, '1', 'correct', {'f': 17}),
     spec('Erreur : trop peu de lancers', 1, '0', 'incorrect', {'f': 17}),
     spec('Erreur : truqué', 1, '2', 'incorrect', {'f': 17}),
     spec('Fréquence loin : truqué', 2, '2', 'correct', {'f': 30}),
     spec('Erreur : trop peu de lancers', 2, '0', 'incorrect', {'f': 30}),
     spec('Erreur : rien ne montre', 2, '1', 'incorrect', {'f': 30})],
    'Choix de la conclusion : peu de lancers, fréquence proche ou loin de 1/6 sur 6 000 lancers',
    delay=45))

# A1 — comparer une fréquence à la probabilité
A_INV = 'Tu as divisé à l\'envers : la fréquence, c\'est le nombre de fois **divisé par** le nombre de lancers.'
A_FOIS = 'C\'est le nombre de fois. La fréquence, c\'est ce nombre divisé par le nombre de lancers.'
A_FACES = 'Divise par le nombre de **lancers**, pas par le nombre de faces.'
A_FREQ = 'C\'est la fréquence observée. La probabilité ne dépend pas des lancers : elle se calcule avec les faces.'
A_UNSUR = 'La probabilité ne dépend pas du nombre de fois où l\'issue est sortie.'
A_MOINS = 'Compte toutes les faces : chacune a autant de chances.'
DEC = {'acceptDecimal': True}
ajouter('G-A1-comparer-frequence-et-probabilite', modele(
    'Comparer une fréquence à la probabilité', '6-188', N_FREQ,
    [saisies('On lance un dé équilibré à $6$ faces ${{N}}$ fois. Le ${{f}}$ sort ${{c}}$ fois.\n\n'
             '- Fréquence du ${{f}}$ : $?$\n- Probabilité d\'obtenir le ${{f}}$ : $?$',
             [('{{eval:c/N;d}}', [E(fr('{{N}}', '{{c}}'), A_INV, 'lancers ÷ fois'),
                                  E('{{c}}', A_FOIS, 'nombre de fois'),
                                  E(fr('{{c}}', '6'), A_FACES, 'fois ÷ faces')], DEC),
              (fr('1', '6'), [E('{{eval:c/N;d}}', A_FREQ, 'fréquence recopiée'),
                              E(fr('1', '{{c}}'), A_UNSUR, '1 ÷ nombre de fois'),
                              E(fr('1', '5'), A_MOINS, '1 ÷ 5')], DEC)],
             [r'Fréquence : $\dfrac{ {{c}} }{ {{N}} } = ' + P('{{eval:c/N;d}}') + '$.',
              r'Probabilité : le dé est équilibré, $1$ issue sur $6$ : $' + P(fr('1', '6')) + r'$,'
              r' environ $0{,}17$.',
              r'Sur ${{N}}$ lancers seulement, la fréquence peut s\'écarter de la probabilité.'],
             'La fréquence se calcule avec les lancers, la probabilité avec les faces.',
             [('N', '20|50|100'), ('f', '1..6'), ('c', '2..19')],
             ['c<N', 'c!=5', 'c!=6', '5*c!=N', '2*c!=N', 'c*c!=N']),
     saisies('On lance une pièce équilibrée ${{N}}$ fois. Elle tombe ${{c}}$ fois sur pile.\n\n'
             '- Fréquence de pile : $?$\n- Probabilité d\'obtenir pile : $?$',
             [('{{eval:c/N;d}}', [E(fr('{{N}}', '{{c}}'), A_INV, 'lancers ÷ fois'),
                                  E('{{c}}', A_FOIS, 'nombre de fois'),
                                  E(fr('{{c}}', '2'), A_FACES, 'fois ÷ faces')], DEC),
              (fr('1', '2'), [E('{{eval:c/N;d}}', A_FREQ, 'fréquence recopiée'),
                              E(fr('1', '{{c}}'), A_UNSUR, '1 ÷ nombre de fois'),
                              E('1', A_MOINS, '1 ÷ 1')], DEC)],
             [r'Fréquence : $\dfrac{ {{c}} }{ {{N}} } = ' + P('{{eval:c/N;d}}') + '$.',
              r'Probabilité : pile ou face, $1$ issue sur $2$ : $' + P(fr('1', '2')) + '$.',
              r'Sur ${{N}}$ lancers seulement, la fréquence peut s\'écarter de $0{,}5$.'],
             'La fréquence se calcule avec les lancers, la probabilité avec les faces.',
             [('N', '10|20|50'), ('c', '3..40')], ['c<N', '2*c!=N', 'c!=2', 'c*c!=N', 'c*c!=2*N'])],
    specs_cases(0, {'N': 20, 'f': 6, 'c': 7}, ['0,35', fr('1', '6')],
                [[(fr('20', '7'), A_INV), (7, A_FOIS), (fr('7', '6'), A_FACES)],
                 [('0,35', A_FREQ), (fr('1', '7'), A_UNSUR), (fr('1', '5'), A_MOINS)]])
    + specs_cases(1, {'N': 20, 'c': 13}, ['0,65', fr('1', '2')],
                  [[(fr('20', '13'), A_INV), (13, A_FOIS), (fr('13', '2'), A_FACES)],
                   [('0,65', A_FREQ), (fr('1', '13'), A_UNSUR), (1, A_MOINS)]]),
    'Fréquence observée et probabilité, dé et pièce (erreurs prévues : division à l\'envers, nombre'
    ' de fois, faces ; fréquence recopiée, 1 ÷ fois, 1 ÷ 5 ou 1)', delay=60))

# P6 — le dé de la classe : 600 lancers, le 6 sort k = 6j fois.
P6_FOIS = 'C\'est le nombre de fois. La fréquence, c\'est ce nombre divisé par le nombre de lancers, $600$.'
P6_SIX = 'Divise par le nombre de **lancers** ($600$), pas par le nombre de faces.'
P6_PROBA = 'C\'est la probabilité pour un dé équilibré. On demande la fréquence **observée**.'
ajouter('G-P6-probleme-le-de-de-la-classe', modele(
    'Problème : le dé de la classe', '6-188', N_FREQ,
    [saisies('Les élèves d\'une classe ont lancé le même dé $600$ fois. Voici leurs résultats.\n\n'
             '| Face | Nombre de fois |\n|---|---|\n| $1$ | ${{x1}}$ |\n| $2$ | ${{x2}}$ |\n'
             '| $3$ | ${{x3}}$ |\n| $4$ | ${{x4}}$ |\n| $5$ | ${{x5}}$ |\n| $6$ | ${{k}}$ |\n\n'
             'Quelle est la fréquence du $6$, en nombre décimal ? $?$',
             [('{{eval:k/600;d}}', [E('{{k}}', P6_FOIS, 'effectif recopié'),
                                    E('{{eval:k/6}}', P6_SIX, 'effectif ÷ 6'),
                                    E('0{,}17', P6_PROBA, 'probabilité 1/6 arrondie')], DEC)],
             [r'Fréquence du $6$ : $\dfrac{ {{k}} }{600} = ' + P('{{eval:k/600;d}}') + '$.',
              r'Pour un dé équilibré, la probabilité du $6$ est $\dfrac{1}{6}$, environ $0{,}17$.',
              r'Sur $600$ lancers, ${{eval:k/600;d}}$ est loin de $0{,}17$ : ce dé est sans doute'
              r' truqué.'],
             'Combien de lancers en tout ?',
             [('j', '25..35'), ('k', 'eval:6*j'), ('x1', '70..100'), ('x2', '70..100'),
              ('x3', '70..100'), ('x4', '70..100'), ('x5', 'eval:600-k-x1-x2-x3-x4')],
             ['x5>=70', 'x5<=100'])],
    specs_cases(0, {'j': 30, 'k': 180, 'x1': 80, 'x2': 90, 'x3': 85, 'x4': 75, 'x5': 90}, ['0,3'],
                [[(180, P6_FOIS), (30, P6_SIX), ('0,17', P6_PROBA)]]),
    'Fréquence d\'une face sur 600 lancers, lue dans un tableau, comparée à 1/6 (erreurs prévues :'
    ' effectif, effectif ÷ 6, 0,17)', delay=60))


# ---------------------------------------------------------------------------------------------
# Vérification des plages, sur tous les tirages : par case, réponse et erreurs distinctes en
# valeur (fractions exactes), et positives.
# ---------------------------------------------------------------------------------------------


def controle(nom, cases, n):
    for i, cs in enumerate(cases):
        vals = [F(c) for c in cs]
        assert len(set(vals)) == len(vals), (nom, i, cs)
        assert min(vals) >= 0, (nom, 'négatif', i, cs)
    return n + 1


def verifier_plages():
    n = 0
    R = range
    for v, juste, errs in P1V:
        n = controle('P1', [[juste] + [e[0] for e in errs]], n)
    for k in R(2, 7):
        n = controle('P2', [[24 * k, 18 * k, 24, 32 * k]], n)
    for r in R(2, 7):
        for b in R(2, 9):
            for k in R(1, 6):
                n = controle('P3', [[F(r + k, r + b + k), F(r + k, r + b), F(r, r + b),
                                     F(r, r + b + k)]], n)
    for N in (8, 10, 12):
        for g in R(1, 4):
            for s in R(1, 4):
                p = N - g - s
                if p >= 2 and g + s != p and g != p:
                    n = controle('P4', [[F(g + s, N), F(g, N), F(p, N), F(g + s, p)]], n)
    for t in R(4, 9):
        for a in R(2, 8):
            for m in R(2, 4):
                u = m * t
                for c in R(3, 21):
                    if a < t and c > a and c < a * m and c < u and 2 * a != t:
                        n = controle('P5', [[F(a, t), F(a, t - a), F(c, u), F(a, t + u)]], n)
    for N in (20, 50, 100):
        for c in R(2, 20):
            if c < N and c not in (5, 6) and 5 * c != N and 2 * c != N and c * c != N:
                n = controle('A1v1', [[F(c, N), F(N, c), c, F(c, 6)],
                                      [F(1, 6), F(c, N), F(1, c), F(1, 5)]], n)
    for N in (10, 20, 50):
        for c in R(3, 41):
            if c < N and 2 * c != N and c != 2 and c * c != N and c * c != 2 * N:
                n = controle('A1v2', [[F(c, N), F(N, c), c, F(c, 2)],
                                      [F(1, 2), F(c, N), F(1, c), 1]], n)
    for j in R(25, 36):
        k = 6 * j
        n = controle('P6', [[F(k, 600), k, F(k, 6), F(17, 100)]], n)
    print('plages vérifiées :', n, 'tirages')


def sans_barre(x):
    """`\\'` des chaînes brutes → apostrophe simple."""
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


verifier_plages()
for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
