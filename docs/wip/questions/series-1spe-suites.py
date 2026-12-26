"""Écrit les modèles neufs du chantier series-1spe-suites dans scripts/questions/1spe-series-suites/.

Phase 0 : docs/archive/wip/series-1spe-suites-progress.md, section « Lot des modèles : phase 0 », validée par
David le 2026-12-05 (« je valide ») : 24 modèles (A à F, n° 1 à 24 ; B9b né de la coupe de B9).

- Marqueur « question de cours » (`options.courseQuestion`) sur les Cours et les Méthodes ; les cartes
  portent en plus `options.courseCard` (non évaluables, modèles à part).
- Case choix mélangée : la bonne proposition écrite en premier (index 0). Vrai/faux en
  `melanger: non` (Vrai = 0, Faux = 1). Étapes à ranger : ```ranger, `signe: aucun`, étapes écrites
  dans le bon ordre ; réponses des specs = places dans l'ordre AFFICHÉ (ranger-attendus.ts).
- Cases : erreurs prévues (3 par case), chacune avec sa spec `incorrect` qui nomme le message.
- Un coup de pouce par variation, qui ne donne jamais la réponse.

Écarts à la phase 0 (dits à David) : n° 12 et 17 en choix (pas en case à compléter : une case de
texte « premier + dernier » se juge mal) et rangés sous 1SPE-226 / 1SPE-227 (les bornes de 215 / 218
s'arrêtent à 1 + 2 + ⋯ + n et 1 + q + ⋯ + qⁿ) ; n° 18 à valeurs entières (pas d'arrondi) ; n° 24 :
2 cases, puis une variation « de combien B dépasse A » au lieu du choix.

Usage : python3 docs/wip/questions/series-1spe-suites.py scripts/questions/1spe-series-suites
"""
import json
import os
import subprocess
import sys

DOSSIER = sys.argv[1]

GEN = 'Suites > Généralités sur les suites'
R_211 = {'noeud': GEN + ' > explicite ou par récurrence', 'point': '1SPE-211'}
R_375 = {'noeud': GEN + ' > explicite ou par récurrence', 'point': '1SPE-375'}
R_370 = {'noeud': GEN, 'point': '1SPE-370'}
R_219 = {'noeud': GEN + ' > sens de variation', 'point': '1SPE-219'}
R_220 = {'noeud': 'Suites > Limites de suites > définition', 'point': '1SPE-220'}
R_231 = {'noeud': 'Suites > Limites de suites > définition', 'point': '1SPE-231'}
R_213 = {'noeud': 'Suites > Suites arithmétiques > définition', 'point': '1SPE-213'}
R_371 = {'noeud': 'Suites > Suites arithmétiques > terme général', 'point': '1SPE-371'}
R_226 = {'noeud': 'Suites > Suites arithmétiques > somme des termes', 'point': '1SPE-226'}
R_216 = {'noeud': 'Suites > Suites géométriques > définition', 'point': '1SPE-216'}
R_373 = {'noeud': 'Suites > Suites géométriques > terme général', 'point': '1SPE-373'}
R_227 = {'noeud': 'Suites > Suites géométriques > somme des termes', 'point': '1SPE-227'}
R_379 = {'noeud': "Suites > Modèles d'évolution", 'point': '1SPE-379'}
R_230 = {'noeud': "Suites > Modèles d'évolution", 'point': '1SPE-230'}
R_237 = {'noeud': "Suites > Modèles d'évolution > seuil", 'point': '1SPE-237'}

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques
# ---------------------------------------------------------------------------------------------


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def spec(desc, vi, answers, status, variables=None, message=None):
    expected = {'status': status}
    if message is not None:
        expected['expectedErrorMessage'] = message
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': expected}


def modele(title, description, variations, specs, rangement, level=1, delay=60, cours=True,
           carte=False):
    m = {'rangement': rangement, 'title': title, 'description': description,
         'grades': ['1_SPE'], 'level': level, 'delay': delay, 'status': 'draft', 'shared': {},
         'variations': variations, 'testSpecs': specs}
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    if options:
        m['options'] = options
    return m


def carte(recto, verso, hint):
    return {'statement': recto, 'variables': [], 'correction': {'steps': verso}, 'hint': hint}


def choix(enonce, bonne, autres, steps, hint, variables=None, conditions=None):
    """Case choix mélangée : la bonne réponse est écrite en premier (index 0)."""
    bloc = '\n\n```choix\n' + ''.join('- ' + l + '\n' for l in [bonne] + autres) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [],
            'conditions': conditions or [], 'blanks': [{'expectedAnswer': '0'}],
            'correction': {'steps': steps}, 'hint': hint}


def vrai_faux(affirmation, vrai, steps, hint, variables=None):
    return {'statement': affirmation + VRAI_FAUX, 'variables': variables or [],
            'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
            'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]}, 'hint': hint}


def ranger(enonce, etapes, steps, hint, variables=None):
    bloc = '\n\n```ranger\nsigne: aucun\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return {'statement': enonce + bloc, 'variables': variables or [], 'conditions': [],
            'correction': {'steps': steps}, 'hint': hint}


def variation(statement, variables, blanks, steps, hint, conditions=None):
    return {'statement': statement, 'variables': variables, 'conditions': conditions or [],
            'blanks': blanks, 'correction': {'steps': steps}, 'hint': hint}


def erreur(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def case(attendue, erreurs, precision=None):
    c = {'expectedAnswer': attendue, 'expectedErrors': erreurs}
    if precision is not None:
        c['precision'] = {'type': 'decimal', 'digits': precision}
    return c


def specs_choix(vi, n, variables=None, juste='Bonne réponse'):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k in range(1, n):
        out.append(spec('Erreur : proposition ' + str(k), vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_ranger(vi, juste, variables=None):
    """`juste` = places dans l'ordre affiché sous ces variables (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec('Étapes dans l\'ordre', vi, juste, 'correct', variables),
           spec('Erreur : deuxième et troisième étapes échangées', vi, faux_un, 'incorrect',
                variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


def ecrire(nom, m):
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


# Places des étapes à ranger dans l'ordre AFFICHÉ, sous le tirage fixe des specs (variables
# vides), relevées par scripts/questions/ranger-attendus.ts.
ORDRES = json.loads('{"3-1":["3","0","1","2"],"5-0":["3","0","1","2"],"5-1":["3","0","1","2"],"22-0":["3","0","1","2"],"22-1":["3","0","1","2"]}')


def ordre(cle, n=4):
    return ORDRES.get(cle, [str(k) for k in range(n)])


# =============================================================================================
# A. Généralités · Modes de génération · Méthodes
# =============================================================================================

# 1 — calculer un terme lointain (1SPE-211)
a1 = [
    choix('La suite $(u_n)$ est définie, pour tout entier naturel $n$, par $u_n={{a}}n^2-{{b}}n$. '
          'On veut calculer $u_{100}$. Sans faire le calcul : comment s\'y prendre ?',
          'On remplace $n$ par $100$ dans la formule.',
          ['On calcule $u_0$, $u_1$, $u_2$, …, jusqu\'à $u_{100}$.',
           'On calcule $u_{99}$, puis on lui ajoute $1$.',
           'On ne peut pas : il manque le premier terme.'],
          ['La suite est définie **explicitement** : $u_n$ s\'obtient directement à partir de $n$.',
           'Il suffit donc de remplacer $n$ par $100$ : inutile de calculer les termes précédents.'],
          'La formule donne-t-elle $u_n$ à partir de $n$, ou à partir du terme précédent ?',
          [var('a', '2..5'), var('b', '1..9')]),
    choix('La suite $(u_n)$ est définie par $u_0={{a}}$ et, pour tout entier naturel $n$, '
          '$u_{n+1}=2u_n-{{b}}$. On veut calculer $u_{100}$. Sans faire le calcul : comment s\'y '
          'prendre ?',
          'On calcule les termes de proche en proche, avec un programme ou un tableur.',
          ['On remplace $n$ par $100$ dans $2u_n-{{b}}$.',
           'On calcule $2\\times100-{{b}}$.',
           'On calcule $u_{99}$ en remplaçant $n$ par $99$.'],
          ['La suite est définie **par récurrence** : chaque terme se calcule à partir du '
           'précédent.',
           'Pour atteindre $u_{100}$, il faut passer par $u_1$, $u_2$, …, $u_{99}$ : un programme '
           'ou un tableur fait ces $100$ calculs.'],
          'Que faut-il connaître pour calculer $u_{n+1}$ avec cette relation ?',
          [var('a', '1..5'), var('b', '1..9')]),
    choix('La suite $(u_n)$ est définie par $u_0={{a}}$ et, pour tout entier naturel $n$, '
          '$u_{n+1}=u_n^2-{{b}}$. On veut calculer $u_3$. Sans faire le calcul : dans quel ordre ?',
          'On calcule $u_1$, puis $u_2$, puis $u_3$.',
          ['On calcule directement $3^2-{{b}}$.',
           'On calcule $u_0^2-{{b}}$ : c\'est $u_3$.',
           'On calcule $u_2$ en premier, puis on en déduit $u_1$ et $u_3$.'],
          ['Chaque terme se calcule à partir du précédent : $u_1$ à partir de $u_0$, $u_2$ à partir '
           'de $u_1$, $u_3$ à partir de $u_2$.',
           '$u_0^2-{{b}}$, c\'est $u_1$, pas $u_3$.'],
          'Remplace $n$ par $0$ dans la relation : quel terme obtiens-tu ?',
          [var('a', '1..3'), var('b', '1..4')]),
]
a1s = specs_choix(0, 4, {'a': 3, 'b': 2}) + specs_choix(1, 4, {'a': 2, 'b': 3}) \
    + specs_choix(2, 4, {'a': 2, 'b': 1})
ecrire('01-methode-calculer-un-terme-lointain', modele(
    'Méthode : calculer un terme éloigné d\'une suite',
    'Choisir la démarche sans calculer : formule explicite → remplacer n ; récurrence → de proche '
    'en proche.',
    a1, a1s, R_211))

# 2 — traduire un énoncé : récurrence ou explicite ? (1SPE-375)
FORMES = ['une relation de récurrence, qui donne $u_{n+1}$ à partir de $u_n$',
          'une formule explicite, qui donne $u_n$ à partir de $n$']
a2 = [
    choix('Léa a ${{a}}~\\unit{€}$ dans sa tirelire. Chaque mois, elle y ajoute ${{r}}~\\unit{€}$. '
          'On note $u_n$ la somme dans la tirelire au bout de $n$ mois.\n\nQuelle écriture '
          'l\'énoncé donne-t-il **directement** ?',
          FORMES[0],
          [FORMES[1],
           'aucune : il faut d\'abord calculer les premiers termes',
           'une formule qui donne $n$ à partir de $u_n$'],
          ['L\'énoncé dit ce qui change **d\'un mois au suivant** : on ajoute ${{r}}$.',
           'Il donne donc directement $u_{n+1}=u_n+{{r}}$, avec $u_0={{a}}$ : une relation de '
           'récurrence.'],
          'L\'énoncé décrit-il le passage d\'un mois au suivant, ou la somme au bout de $n$ mois ?',
          [var('a', '20..80'), var('r', '5..15')]),
    choix('Une agence loue une voiture ${{f}}~\\unit{€}$ la journée, plus $0{,}{{k}}~\\unit{€}$ par '
          'kilomètre parcouru. On note $u_n$ le prix d\'une journée de location avec $n$ '
          'kilomètres parcourus.\n\nQuelle écriture l\'énoncé donne-t-il **directement** ?',
          FORMES[1],
          [FORMES[0],
           'aucune : il faut d\'abord calculer les premiers termes',
           'une formule qui donne $n$ à partir de $u_n$'],
          ['L\'énoncé donne le prix pour $n$ kilomètres : $u_n={{f}}+0{,}{{k}}\\,n$.',
           'C\'est une formule explicite : $u_n$ s\'obtient directement à partir de $n$.'],
          'L\'énoncé dit-il comment passer d\'un terme au suivant, ou combien vaut $u_n$ pour '
          '$n$ kilomètres ?',
          [var('f', '30..60'), var('k', '15..35')]),
    choix('Un lac contient ${{p}}$ poissons. Chaque année, ${{t}}\\,\\%$ des poissons meurent, puis '
          'on en introduit ${{m}}$. On note $u_n$ le nombre de poissons au bout de $n$ années.\n\n'
          'Quelle écriture l\'énoncé donne-t-il **directement** ?',
          FORMES[0],
          [FORMES[1],
           'aucune : il faut d\'abord calculer les premiers termes',
           'une formule qui donne $n$ à partir de $u_n$'],
          ['L\'énoncé décrit ce qui se passe **d\'une année à la suivante** : on retire '
           '${{t}}\\,\\%$, puis on ajoute ${{m}}$.',
           'Il donne donc $u_{n+1}=\\left(1-\\dfrac{ {{t}} }{100}\\right)u_n+{{m}}$ : une relation '
           'de récurrence.'],
          'Repère, dans l\'énoncé, les mots « chaque année » : que décrivent-ils ?',
          [var('p', '1000|1500|2000|3000'), var('t', '5..20'), var('m', '100|150|200')]),
]
a2s = specs_choix(0, 4, {'a': 50, 'r': 10}) + specs_choix(1, 4, {'f': 40, 'k': 20}) \
    + specs_choix(2, 4, {'p': 2000, 't': 10, 'm': 150})
ecrire('02-methode-traduire-un-enonce', modele(
    'Méthode : relation de récurrence ou formule explicite ?',
    'Choisir la forme que donne un énoncé : ce qui change d\'un terme au suivant → récurrence ; '
    'la valeur au rang n → explicite.',
    a2, a2s, R_375))

# 3 — suite définie par un motif (1SPE-370)
a3 = [
    choix('Des carrés d\'allumettes sont accolés en rangée : $4$ allumettes pour un carré, $7$ '
          'pour deux, $10$ pour trois. On note $u_n$ le nombre d\'allumettes pour $n$ carrés.\n\n'
          'On compte les allumettes qu\'on **ajoute** pour passer d\'une étape à la suivante. '
          'Qu\'obtient-on ainsi ?',
          'une relation de récurrence : $u_{n+1}=u_n+3$',
          ['une formule explicite : $u_n=3n+1$',
           'une formule explicite : $u_n=4n$',
           'une relation de récurrence : $u_{n+1}=u_n+4$'],
          ['Pour passer de $n$ à $n+1$ carrés, on ajoute $3$ allumettes : on relie $u_{n+1}$ à '
           '$u_n$, c\'est une relation de récurrence.',
           'La formule $u_n=3n+1$ est juste, mais on l\'obtient en comptant les allumettes de '
           'l\'étape $n$, pas ce qu\'on ajoute.'],
          'Compter ce qu\'on ajoute relie deux étapes qui se suivent : quelle forme cela donne-t-il ?'),
    ranger('Un motif est construit étape par étape. Remets dans l\'ordre les étapes pour trouver la '
           '**formule explicite** du nombre $u_n$ d\'éléments à l\'étape $n$.',
           ['Compter les éléments des premières étapes.',
            'Repérer ce qui s\'ajoute, ou comment le motif est fait, à chaque étape.',
            'Écrire $u_n$ en fonction de $n$.',
            'Vérifier la formule sur une étape déjà comptée.'],
           ['On part des premiers comptages, on repère la régularité, on l\'écrit avec $n$, puis on '
            'contrôle la formule sur une étape connue.'],
           'Par quoi commencer, et par quoi finir pour être sûr de sa formule ?'),
]
a3s = specs_choix(0, 4) + specs_ranger(1, ordre('3-1'))
ecrire('03-methode-suite-definie-par-un-motif', modele(
    'Méthode : suite définie par un motif',
    'Ce qu\'on ajoute d\'une étape à la suivante donne une récurrence ; étapes à ranger pour la '
    'formule explicite.',
    a3, a3s, R_370))

# =============================================================================================
# B. Généralités · Sens de variation
# =============================================================================================

# 4 — définition d'une suite croissante (1SPE-219)
b4 = [
    choix('Une suite $(u_n)$ est **croissante** lorsque…',
          'pour tout entier naturel $n$, $u_{n+1}\\geqslant u_n$',
          ['pour tout entier naturel $n$, $u_{n+1}\\geqslant u_0$',
           'il existe un entier naturel $n$ tel que $u_{n+1}\\geqslant u_n$',
           'pour tout entier naturel $n$, $u_n\\geqslant0$'],
          ['Chaque terme est supérieur ou égal au précédent : $u_{n+1}\\geqslant u_n$ pour **tout** '
           '$n$.',
           'Une seule comparaison (« il existe ») ne suffit pas, et comparer à $u_0$ seulement non '
           'plus : $1$, $3$, $2$, $4$, … est toujours au-dessus de $u_0$ sans être croissante.'],
          'Que compare-t-on : chaque terme au premier, ou chaque terme au précédent ?'),
    choix('Une suite $(u_n)$ est **décroissante** lorsque…',
          'pour tout entier naturel $n$, $u_{n+1}\\leqslant u_n$',
          ['pour tout entier naturel $n$, $u_{n+1}\\leqslant u_0$',
           'il existe un entier naturel $n$ tel que $u_{n+1}\\leqslant u_n$',
           'pour tout entier naturel $n$, $u_n\\leqslant0$'],
          ['Chaque terme est inférieur ou égal au précédent : $u_{n+1}\\leqslant u_n$ pour **tout** '
           '$n$.'],
          'La comparaison doit-elle valoir pour un seul $n$, ou pour tous ?'),
    choix('Une suite $(u_n)$ est **strictement croissante** lorsque…',
          'pour tout entier naturel $n$, $u_{n+1}>u_n$',
          ['pour tout entier naturel $n$, $u_{n+1}\\geqslant u_n$',
           '$u_1>u_0$',
           'pour tout entier naturel $n$, $u_n>0$'],
          ['« Strictement » : chaque terme est **strictement** supérieur au précédent, '
           '$u_{n+1}>u_n$ pour tout $n$.',
           'Avec $u_{n+1}\\geqslant u_n$, la suite est croissante, mais elle peut être constante.'],
          'Que change le mot « strictement » dans l\'inégalité ?'),
]
b4s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('04-cours-definition-suite-croissante', modele(
    'Cours : définition d\'une suite croissante, décroissante',
    'Choisir la définition : pour tout n, uₙ₊₁ ≥ uₙ (pièges : comparer à u₀, « il existe », '
    'signe des termes).',
    b4, b4s, R_219, delay=30))

# 5 — étudier le sens de variation (étapes) (1SPE-219)
b5 = [
    ranger('Remets dans l\'ordre les étapes pour étudier le sens de variation d\'une suite $(u_n)$ '
           'par la **différence**.',
           ['Exprimer $u_{n+1}-u_n$ en fonction de $n$.',
            'Réduire cette expression.',
            'Étudier son signe pour tout entier naturel $n$.',
            'Conclure : positive, la suite est croissante ; négative, elle est décroissante.'],
           ['On calcule la différence, on la simplifie pour lire son signe, puis on conclut.'],
           'La conclusion dépend du signe de quelle quantité ?'),
    ranger('Remets dans l\'ordre les étapes pour étudier le sens de variation d\'une suite $(u_n)$ '
           'par le **quotient**.',
           ['Vérifier que, pour tout entier naturel $n$, $u_n>0$.',
            'Exprimer $\\dfrac{u_{n+1}}{u_n}$ en fonction de $n$ et le simplifier.',
            'Comparer ce quotient à $1$.',
            'Conclure : supérieur à $1$, la suite est croissante ; inférieur à $1$, elle est '
            'décroissante.'],
           ['On ne compare le quotient à $1$ que si les termes sont strictement positifs : c\'est '
            'la première chose à vérifier.'],
           'Pour qu\'un quotient supérieur à $1$ donne $u_{n+1}>u_n$, quel doit être le signe de '
           '$u_n$ ?'),
]
b5s = specs_ranger(0, ordre('5-0')) + specs_ranger(1, ordre('5-1'))
ecrire('05-methode-sens-de-variation-etapes', modele(
    'Méthode : étudier le sens de variation (étapes)',
    'Ranger les étapes : par la différence, par le quotient (termes strictement positifs d\'abord).',
    b5, b5s, R_219))

# 6 — sens de variation par la fonction associée (1SPE-219)
SENS = ['croissante', 'décroissante', 'ni croissante ni décroissante',
        'on ne peut pas conclure avec ces informations']
b6 = [
    choix('Pour tout entier naturel $n$, $u_n=f(n)$, où $f$ est une fonction dérivable sur '
          '$[0\\,;+\\infty[$ telle que $f\'(x)=\\dfrac{ {{a}} }{(x+1)^2}$.\n\nQuel est le sens de '
          'variation de la suite $(u_n)$ ?',
          SENS[0], [SENS[1], SENS[2], SENS[3]],
          ['Pour tout $x\\geqslant0$, $f\'(x)>0$ : $f$ est croissante sur $[0\\,;+\\infty[$.',
           'Comme $u_n=f(n)$, la suite $(u_n)$ est **croissante**.'],
          'Quel est le signe de $f\'(x)$ ? Que dit-il des variations de $f$ ?',
          [var('a', '2..9')]),
    choix('Pour tout entier naturel $n$, $u_n=f(n)$, où $f$ est une fonction dérivable sur '
          '$[0\\,;+\\infty[$ telle que $f\'(x)=-x^2-{{c}}$.\n\nQuel est le sens de variation de la '
          'suite $(u_n)$ ?',
          SENS[1], [SENS[0], SENS[2], SENS[3]],
          ['Pour tout $x\\geqslant0$, $f\'(x)=-x^2-{{c}}<0$ : $f$ est décroissante sur '
           '$[0\\,;+\\infty[$.',
           'Comme $u_n=f(n)$, la suite $(u_n)$ est **décroissante**.'],
          'Quel est le signe de $-x^2-{{c}}$ ?',
          [var('c', '1..9')]),
    choix('La suite $(u_n)$ est définie, pour tout entier naturel $n$, par '
          '$u_n=\\dfrac{1}{n+{{c}}}$.\n\nQuel est le sens de variation de la suite $(u_n)$ ?',
          SENS[1], [SENS[0], SENS[2], SENS[3]],
          ['$u_n=f(n)$ avec $f(x)=\\dfrac{1}{x+{{c}}}$.',
           'Quand $x$ augmente, $x+{{c}}$ augmente et reste positif, donc son inverse diminue : $f$ '
           'est décroissante sur $[0\\,;+\\infty[$, et la suite $(u_n)$ est **décroissante**.'],
          'Écris $u_n=f(n)$ : que fait $f$ quand $x$ augmente ?',
          [var('c', '1..9')]),
]
b6s = specs_choix(0, 4, {'a': 3}) + specs_choix(1, 4, {'c': 2}) + specs_choix(2, 4, {'c': 3})
ecrire('06-sens-de-variation-par-la-fonction-associee', modele(
    'Sens de variation d\'une suite par la fonction associée',
    'uₙ = f(n) : les variations de f (signe de f′, fonction de référence) donnent celles de la suite.',
    b6, b6s, R_219, cours=False))

# =============================================================================================
# C. Généralités · Notion de limite
# =============================================================================================

# 7 — carte « tend vers +∞ », « converge vers ℓ » (1SPE-220)
c7 = [
    carte('Que signifie : « la suite $(u_n)$ tend vers $+\\infty$ » ?',
          ['Les termes $u_n$ deviennent aussi grands qu\'on veut, et le restent, dès que $n$ est '
           'assez grand.',
           'On note $\\lim\\limits_{n\\to+\\infty}u_n=+\\infty$. Exemple : $u_n=n^2$.'],
          'Pense à ce que deviennent les termes quand $n$ devient très grand.'),
    carte('Que signifie : « la suite $(u_n)$ converge vers le réel $\\ell$ » ?',
          ['Les termes $u_n$ se rapprochent autant qu\'on veut de $\\ell$, et en restent proches, '
           'dès que $n$ est assez grand.',
           'On note $\\lim\\limits_{n\\to+\\infty}u_n=\\ell$. Exemple : $u_n=\\dfrac{1}{n+1}$ '
           'converge vers $0$.'],
          'Pense à la distance entre $u_n$ et $\\ell$ quand $n$ devient très grand.'),
]
ecrire('07-carte-limite-d-une-suite', modele(
    'Cours : tend vers +∞, converge vers ℓ',
    'Carte de cours : le sens de « tend vers +∞ » et de « converge vers ℓ ».',
    c7, [], R_220, delay=30, carte=True))

# 8 — conjecturer une limite d'après des valeurs (1SPE-231)
LIM = ['$+\\infty$', '$-\\infty$', '$0$', 'la suite n\'a pas de limite']
c8 = [
    choix('À la calculatrice, on a obtenu quelques termes d\'une suite $(u_n)$.\n\n'
          '| $n$ | $u_n$ |\n|---|---|\n| $10$ | ${{eval:10^2-a*10}}$ |\n'
          '| $100$ | ${{eval:100^2-a*100}}$ |\n| $1\\,000$ | ${{eval:1000^2-a*1000}}$ |\n'
          '| $10\\,000$ | ${{eval:10000^2-a*10000}}$ |\n\nQuelle semble être la limite de la '
          'suite ?',
          LIM[0], [LIM[1], LIM[2], LIM[3]],
          ['Les termes deviennent de plus en plus grands, sans s\'arrêter : on conjecture que la '
           'suite tend vers $+\\infty$.'],
          'Les termes se rapprochent-ils d\'un nombre, ou grandissent-ils sans fin ?',
          [var('a', '2..9')]),
    choix('À la calculatrice, on a obtenu quelques termes d\'une suite $(u_n)$.\n\n'
          '| $n$ | $u_n$ |\n|---|---|\n| $10$ | ${{eval:l+b/10;d}}$ |\n'
          '| $100$ | ${{eval:l+b/100;d}}$ |\n| $1\\,000$ | ${{eval:l+b/1000;d}}$ |\n'
          '| $10\\,000$ | ${{eval:l+b/10000;d}}$ |\n\nQuelle semble être la limite de la suite ?',
          '${{l}}$', [LIM[0], LIM[2], LIM[3]],
          ['Les termes se rapprochent de plus en plus de ${{l}}$ : on conjecture que la suite '
           'converge vers ${{l}}$.'],
          'Regarde les premiers chiffres des termes : lesquels ne changent plus ?',
          [var('l', '1..9'), var('b', '1..9')]),
    choix('Les premiers termes d\'une suite $(u_n)$, de $u_0$ à $u_9$, sont représentés '
          'ci-dessous.\n\n```courbe\nx: -1 ; 10\ny: {{eval:-l-1}} ; {{eval:l+1}}\ngrille: 1 ; 1\n'
          'u(0) = {{l}} ; u(n+1) = -1*u(n) pour n de 0 à 9   bleu   nom=u_n\ntaille: moyenne\n'
          'description: Nuage de 10 points dont les ordonnées valent alternativement {{l}} et '
          '-{{l}}.\n```\n\nQuelle semble être la limite de la suite ?',
          LIM[3], [LIM[0], LIM[2], '${{l}}$'],
          ['Les termes valent alternativement ${{l}}$ et $-{{l}}$ : ils ne se rapprochent d\'aucun '
           'nombre et ne grandissent pas sans fin.',
           'On conjecture que la suite **n\'a pas de limite**.'],
          'Les points se rapprochent-ils d\'une même hauteur ?',
          [var('l', '1..4')]),
]
c8s = specs_choix(0, 4, {'a': 3}) + specs_choix(1, 4, {'l': 2, 'b': 3}) \
    + specs_choix(2, 4, {'l': 2})
ecrire('08-conjecturer-une-limite-d-apres-des-valeurs', modele(
    'Conjecturer la limite d\'une suite d\'après des valeurs',
    'Tableau de valeurs (calculatrice) ou nuage de points : conjecturer +∞, une limite finie, ou '
    'pas de limite.',
    c8, c8s, R_231, cours=False))

# =============================================================================================
# D. Suites arithmétiques
# =============================================================================================

# 9 — montrer qu'une suite n'est pas arithmétique (1SPE-213)
d9 = [
    choix('Pour démontrer qu\'une suite $(u_n)$ n\'est **pas** arithmétique, il suffit de…',
          'trouver deux différences de termes consécutifs qui ne sont pas égales, par exemple '
          '$u_1-u_0\\neq u_2-u_1$',
          ['montrer que $u_1-u_0$ n\'est pas nul',
           'montrer que la suite n\'est pas croissante',
           'montrer que $u_0\\neq0$'],
          ['Si la suite était arithmétique, toutes les différences $u_{n+1}-u_n$ seraient égales '
           'à la raison.',
           'Deux différences qui ne sont pas égales suffisent donc : c\'est un contre-exemple.'],
          'Dans une suite arithmétique, que valent toutes les différences $u_{n+1}-u_n$ ?'),
    choix('La suite $(u_n)$ est définie, pour tout entier naturel $n$, par $u_n=n^2$. Quel '
          'argument prouve qu\'elle n\'est pas arithmétique ?',
          '$u_1-u_0=1$ et $u_2-u_1=3$ : ces différences ne sont pas égales.',
          ['$u_1-u_0=1$, qui n\'est pas nul.',
           '$u_{n+1}-u_n=2n+1$ est positif.',
           '$u_0=0$.'],
          ['$u_0=0$, $u_1=1$, $u_2=4$ : $u_1-u_0=1$ et $u_2-u_1=3$.',
           'Deux différences de termes consécutifs différentes : la suite n\'est pas arithmétique.',
           'Une différence positive montre seulement que la suite est croissante.'],
          'Calcule $u_0$, $u_1$ et $u_2$, puis compare les écarts.'),
    choix('Les trois premiers termes d\'une suite sont $u_0={{a}}$, $u_1={{eval:a+r}}$ et '
          '$u_2={{eval:a+2*r+1}}$. Que peut-on conclure ?',
          '$u_1-u_0={{r}}$ et $u_2-u_1={{eval:r+1}}$ : la suite n\'est pas arithmétique.',
          ['$u_1-u_0={{r}}$ : la suite est arithmétique de raison ${{r}}$.',
           'Les termes augmentent : la suite est arithmétique.',
           'On ne peut rien conclure sans la formule de $u_n$.'],
          ['$u_1-u_0={{eval:a+r}}-{{a}}={{r}}$ et $u_2-u_1={{eval:a+2*r+1}}-{{eval:a+r}}={{eval:r+1}}$.',
           'Ces deux différences ne sont pas égales : la suite n\'est pas arithmétique. Trois termes '
           'suffisent pour le prouver, pas pour prouver le contraire.'],
          'Calcule les deux écarts entre termes consécutifs.',
          [var('a', '1..9'), var('r', '2..6')]),
]
d9s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4, {'a': 2, 'r': 3})
ecrire('09-methode-montrer-qu-une-suite-n-est-pas-arithmetique', modele(
    'Méthode : montrer qu\'une suite n\'est pas arithmétique',
    'Un contre-exemple suffit : deux différences de termes consécutifs qui ne sont pas égales.',
    d9, d9s, R_213))

# 10 — carte : terme général d'une suite arithmétique (1SPE-371)
ecrire('10-carte-terme-general-arithmetique', modele(
    'Cours : terme général d\'une suite arithmétique (carte)',
    'Carte de cours : uₙ = u₀ + nr, uₙ = uₚ + (n − p)r.',
    [carte('Quelle est la formule du terme général d\'une suite **arithmétique** de raison $r$ ?',
           ['Pour tout entier naturel $n$, $u_n=u_0+nr$.',
            'Plus généralement, pour tous entiers naturels $n$ et $p$, $u_n=u_p+(n-p)r$ : de $u_p$ '
            'à $u_n$, on ajoute $n-p$ fois la raison.'],
           'Combien de fois ajoute-t-on la raison pour aller de $u_0$ à $u_n$ ?')],
    [], R_371, delay=30, carte=True))

# 11 — B9b : vrai ou faux sur le terme général (v2, v3 de B9) (1SPE-371)
# Version d'avant la coupe (le fichier de B9 ne garde plus que v1 et v4)
B9 = json.loads(subprocess.run(
    ['git', 'show', 'b9980e16dd:scripts/questions/1spe-cours-suites/'
     'B9-cours-vrai-faux-suites-arithmetiques.json'],
    capture_output=True, text=True, check=True).stdout)
b9b = [dict(B9['variations'][1]), dict(B9['variations'][2])]
b9b[0]['hint'] = 'De $u_4$ à $u_{10}$, combien de fois ajoute-t-on la raison ?'
b9b[1]['hint'] = 'De $u_1$ à $u_n$, combien de fois ajoute-t-on la raison ?'
b9bs = specs_vf(0, True) + specs_vf(1, False)
ecrire('11-cours-vrai-faux-terme-general-arithmetique', modele(
    'Cours : vrai ou faux sur le terme général d\'une suite arithmétique',
    'Vrai/faux : u₁₀ − u₄ = 6r ; uₙ = u₁ + nr (né de la coupe de « vrai ou faux sur les suites '
    'arithmétiques »).',
    b9b, b9bs, R_371, delay=30))

# 12 — somme de termes consécutifs d'une suite arithmétique (1SPE-226)
d12 = [
    choix('La somme de termes consécutifs d\'une suite **arithmétique** est égale à…',
          '$\\text{nombre de termes}\\times\\dfrac{\\text{premier terme}+\\text{dernier terme}}{2}$',
          ['$\\text{nombre de termes}\\times\\dfrac{\\text{dernier terme}-\\text{premier terme}}{2}$',
           '$\\dfrac{\\text{premier terme}+\\text{dernier terme}}{2}$',
           '$\\text{nombre de termes}\\times\\text{premier terme}$'],
          ['On ajoute le premier et le dernier terme, on divise par $2$ (c\'est la moyenne des '
           'termes), puis on multiplie par le nombre de termes.'],
          'La moyenne des termes d\'une suite arithmétique est la moyenne du premier et du dernier.'),
    choix('$(u_n)$ est une suite arithmétique. Quelle écriture est égale à '
          '$S=u_{ {{p}} }+u_{ {{eval:p+1}} }+\\cdots+u_{ {{m}} }$ ?',
          '${{eval:m-p+1}}\\times\\dfrac{u_{ {{p}} }+u_{ {{m}} }}{2}$',
          ['${{eval:m-p}}\\times\\dfrac{u_{ {{p}} }+u_{ {{m}} }}{2}$',
           '${{m}}\\times\\dfrac{u_{ {{p}} }+u_{ {{m}} }}{2}$',
           '${{eval:m-p+1}}\\times\\dfrac{u_{ {{m}} }-u_{ {{p}} }}{2}$'],
          ['De $u_{ {{p}} }$ à $u_{ {{m}} }$, il y a ${{m}}-{{p}}+1={{eval:m-p+1}}$ termes.',
           '$S={{eval:m-p+1}}\\times\\dfrac{u_{ {{p}} }+u_{ {{m}} }}{2}$.'],
          'Compte les termes : de $u_{ {{p}} }$ à $u_{ {{m}} }$, il y en a plus que '
          '${{m}}-{{p}}$.',
          [var('p', '2..5'), var('m', '12..20')]),
]
d12s = specs_choix(0, 4) + specs_choix(1, 4, {'p': 3, 'm': 15})
ecrire('12-cours-somme-termes-consecutifs-arithmetique', modele(
    'Cours : quelle formule pour une somme de termes d\'une suite arithmétique ?',
    'Choisir la formule : nombre de termes × (premier + dernier) / 2, et compter les termes.',
    d12, d12s, R_226, delay=30))

# 13 — somme en situation (arithmétique) (1SPE-226)
d13 = [
    variation('Dans une salle de spectacle, le premier rang compte ${{a}}$ sièges, et chaque rang '
              'compte ${{r}}$ sièges de plus que le précédent. La salle a ${{N}}$ rangs.\n\n'
              'Combien de sièges la salle compte-t-elle en tout ?\n\nLa salle compte $?$ sièges.',
              [var('a', '10..20'), var('r', '2..4'), var('N', '15..25')],
              [case('{{eval:N*(2*a+(N-1)*r)/2}}', [
                  erreur('{{eval:(N-1)*(2*a+(N-2)*r)/2}}',
                         'Il y a ${{N}}$ rangs, donc ${{N}}$ termes dans la somme.',
                         'Un terme de moins'),
                  erreur('{{eval:a+(N-1)*r}}',
                         'C\'est le nombre de sièges du dernier rang : il faut additionner tous '
                         'les rangs.', 'Dernier rang seul'),
                  erreur('{{eval:N*(2*a+N*r)/2}}',
                         'Le dernier rang compte ${{a}}+({{N}}-1)\\times{{r}}$ sièges : de rang en '
                         'rang, on ajoute ${{r}}$ seulement ${{eval:N-1}}$ fois.',
                         'Dernier terme faux')])],
              ['Le nombre de sièges des rangs successifs forme une suite arithmétique de premier '
               'terme ${{a}}$ et de raison ${{r}}$. Le dernier rang compte '
               '${{a}}+{{eval:N-1}}\\times{{r}}={{eval:a+(N-1)*r}}$ sièges.',
               '$$S={{N}}\\times\\dfrac{ {{a}}+{{eval:a+(N-1)*r}} }{2}=\\mathbf{ {{eval:N*(2*a+(N-1)*r)/2}} }$$'],
              'Combien de sièges au dernier rang ? Combien de rangs à additionner ?'),
    variation('Pour économiser, Nora verse ${{a}}~\\unit{€}$ sur son compte le premier mois, puis '
              'chaque mois ${{r}}~\\unit{€}$ de plus que le mois précédent.\n\nCombien a-t-elle '
              'versé en tout au bout de $12$ mois ?\n\nElle a versé $?$ €.',
              [var('a', '20|25|30|40|50'), var('r', '5|10')],
              [case('{{eval:12*(2*a+11*r)/2}}', [
                  erreur('{{eval:11*(2*a+10*r)/2}}',
                         'Il y a $12$ versements, donc $12$ termes dans la somme.',
                         'Un terme de moins'),
                  erreur('{{eval:a+11*r}}',
                         'C\'est le versement du douzième mois : il faut additionner les $12$ '
                         'versements.', 'Dernier versement seul'),
                  erreur('{{eval:12*a}}',
                         'Chaque mois, Nora verse ${{r}}~\\unit{€}$ de plus : les versements ne '
                         'sont pas tous égaux.', 'Versements égaux')])],
              ['Les versements forment une suite arithmétique de premier terme ${{a}}$ et de raison '
               '${{r}}$ ; le douzième vaut ${{a}}+11\\times{{r}}={{eval:a+11*r}}$.',
               '$$S=12\\times\\dfrac{ {{a}}+{{eval:a+11*r}} }{2}=\\mathbf{ {{eval:12*(2*a+11*r)/2}} }$$'],
              'Calcule d\'abord le versement du douzième mois.'),
    variation('Pour préparer une course, Malik court ${{a}}~\\unit{km}$ la première semaine, puis '
              'chaque semaine ${{r}}~\\unit{km}$ de plus que la semaine précédente.\n\nQuelle '
              'distance a-t-il parcourue en tout en ${{N}}$ semaines ?\n\nIl a parcouru '
              '$?$ km.',
              [var('a', '3..6'), var('r', '1|2'), var('N', '8..12')],
              [case('{{eval:N*(2*a+(N-1)*r)/2}}', [
                  erreur('{{eval:(N-1)*(2*a+(N-2)*r)/2}}',
                         'Il y a ${{N}}$ semaines, donc ${{N}}$ termes dans la somme.',
                         'Un terme de moins'),
                  erreur('{{eval:a+(N-1)*r}}',
                         'C\'est la distance de la dernière semaine : il faut additionner toutes '
                         'les semaines.', 'Dernière semaine seule'),
                  erreur('{{eval:N*a}}',
                         'Chaque semaine, Malik court ${{r}}~\\unit{km}$ de plus : les distances '
                         'ne sont pas toutes égales.', 'Distances égales')])],
              ['Les distances hebdomadaires forment une suite arithmétique de premier terme ${{a}}$ '
               'et de raison ${{r}}$ ; la dernière vaut ${{a}}+{{eval:N-1}}\\times{{r}}={{eval:a+(N-1)*r}}$.',
               '$$S={{N}}\\times\\dfrac{ {{a}}+{{eval:a+(N-1)*r}} }{2}=\\mathbf{ {{eval:N*(2*a+(N-1)*r)/2}} }$$'],
              'Calcule d\'abord la distance de la dernière semaine.'),
]
V13 = [{'a': 12, 'r': 2, 'N': 20}, {'a': 30, 'r': 5}, {'a': 4, 'r': 2, 'N': 10}]
d13s = [
    spec('20 rangs, de 12 à 50 : 620', 0, '620', 'correct', V13[0]),
    spec('Un terme de moins', 0, '570', 'incorrect', V13[0],
         'Il y a $20$ rangs, donc $20$ termes dans la somme.'),
    spec('Dernier rang seul', 0, '50', 'incorrect', V13[0],
         'C\'est le nombre de sièges du dernier rang : il faut additionner tous les rangs.'),
    spec('Dernier terme faux', 0, '640', 'incorrect', V13[0],
         'Le dernier rang compte $12+(20-1)\\times2$ sièges : de rang en rang, on ajoute $2$ '
         'seulement $19$ fois.'),
    spec('12 versements, de 30 à 85 : 690', 1, '690', 'correct', V13[1]),
    spec('Un terme de moins', 1, '605', 'incorrect', V13[1],
         'Il y a $12$ versements, donc $12$ termes dans la somme.'),
    spec('Versements égaux', 1, '360', 'incorrect', V13[1],
         'Chaque mois, Nora verse $5~\\unit{€}$ de plus : les versements ne sont pas tous égaux.'),
    spec('10 semaines, de 4 à 22 km : 130', 2, '130', 'correct', V13[2]),
    spec('Dernière semaine seule', 2, '22', 'incorrect', V13[2],
         'C\'est la distance de la dernière semaine : il faut additionner toutes les semaines.'),
    spec('Distances égales', 2, '40', 'incorrect', V13[2],
         'Chaque semaine, Malik court $2~\\unit{km}$ de plus : les distances ne sont pas toutes '
         'égales.'),
]
ecrire('13-somme-en-situation-arithmetique', modele(
    'Somme de termes d\'une suite arithmétique en situation',
    'Reconnaître une somme de termes consécutifs dans une situation (sièges, versements, distances) '
    'et la calculer.',
    d13, d13s, R_226, level=2, delay=120, cours=False))

# =============================================================================================
# E. Suites géométriques
# =============================================================================================

# 14 — montrer qu'une suite n'est pas géométrique (1SPE-216)
e14 = [
    choix('Pour démontrer qu\'une suite $(u_n)$, à termes non nuls, n\'est **pas** géométrique, il '
          'suffit de…',
          'trouver deux quotients de termes consécutifs qui ne sont pas égaux, par exemple '
          '$\\dfrac{u_1}{u_0}\\neq\\dfrac{u_2}{u_1}$',
          ['montrer que $\\dfrac{u_1}{u_0}\\neq1$',
           'montrer que la suite n\'est pas croissante',
           'montrer que la suite est arithmétique'],
          ['Si la suite était géométrique, tous les quotients $\\dfrac{u_{n+1}}{u_n}$ seraient '
           'égaux à la raison.',
           'Deux quotients qui ne sont pas égaux suffisent : c\'est un contre-exemple.'],
          'Dans une suite géométrique, que valent tous les quotients $\\dfrac{u_{n+1}}{u_n}$ ?'),
    choix('La suite $(u_n)$ est définie, pour tout entier naturel $n$, par $u_n=n+1$. Quel argument '
          'prouve qu\'elle n\'est pas géométrique ?',
          '$\\dfrac{u_1}{u_0}=2$ et $\\dfrac{u_2}{u_1}=\\dfrac{3}{2}$ : ces quotients ne sont pas '
          'égaux.',
          ['$\\dfrac{u_1}{u_0}=2$, qui n\'est pas égal à $1$.',
           'Elle est croissante.',
           '$u_{n+1}-u_n=1$ : elle est arithmétique, donc elle ne peut pas être géométrique.'],
          ['$u_0=1$, $u_1=2$, $u_2=3$ : $\\dfrac{u_1}{u_0}=2$ et $\\dfrac{u_2}{u_1}=\\dfrac{3}{2}$.',
           'Deux quotients différents : la suite n\'est pas géométrique.',
           'Être arithmétique n\'empêche pas d\'être géométrique : une suite constante non nulle est '
           'les deux à la fois.'],
          'Calcule $u_0$, $u_1$ et $u_2$, puis compare les quotients.'),
    choix('Pour étudier une suite $(u_n)$, on veut calculer $\\dfrac{u_{n+1}}{u_n}$. Que faut-il '
          'savoir d\'abord ?',
          'Que $u_n\\neq0$ pour tout entier naturel $n$.',
          ['Que la suite est croissante.',
           'Que $u_0=1$.',
           'Que $u_{n+1}>u_n$ pour tout entier naturel $n$.'],
          ['On ne peut pas diviser par $0$ : le quotient n\'a de sens que si $u_n\\neq0$.',
           'Une suite qui s\'annule, par exemple $u_n=n$ avec $u_0=0$, ne se traite pas par le '
           'quotient à partir du rang $0$.'],
          'Par quel nombre ne peut-on jamais diviser ?'),
]
e14s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4)
ecrire('14-methode-montrer-qu-une-suite-n-est-pas-geometrique', modele(
    'Méthode : montrer qu\'une suite n\'est pas géométrique',
    'Un contre-exemple suffit : deux quotients de termes consécutifs différents ; uₙ ≠ 0 avant de '
    'diviser.',
    e14, e14s, R_216))

# 15 — carte : terme général d'une suite géométrique (1SPE-373)
ecrire('15-carte-terme-general-geometrique', modele(
    'Cours : terme général d\'une suite géométrique (carte)',
    'Carte de cours : uₙ = u₀qⁿ, uₙ = uₚqⁿ⁻ᵖ.',
    [carte('Quelle est la formule du terme général d\'une suite **géométrique** de raison $q$ ?',
           ['Pour tout entier naturel $n$, $u_n=u_0\\times q^n$.',
            'Plus généralement, pour tous entiers naturels $n\\geqslant p$, $u_n=u_p\\times q^{n-p}$ : '
            'de $u_p$ à $u_n$, on multiplie $n-p$ fois par la raison.'],
           'Combien de fois multiplie-t-on par la raison pour aller de $u_0$ à $u_n$ ?')],
    [], R_373, delay=30, carte=True))

# 16 — vrai ou faux sur le terme général d'une suite géométrique (1SPE-373)
e16 = [
    vrai_faux('Si $(u_n)$ est géométrique de raison $q$, alors $u_n=u_1\\times q^n$.', False,
              [' : de $u_1$ à $u_n$, on multiplie $n-1$ fois par la raison, donc '
               '$u_n=u_1\\times q^{n-1}$. C\'est $u_n=u_0\\times q^n$ qui part de $u_0$.'],
              'De $u_1$ à $u_n$, combien de fois multiplie-t-on par $q$ ?'),
    vrai_faux('Si $(u_n)$ est géométrique de raison $q$, alors $u_{10}=u_4\\times q^6$.', True,
              [' : de $u_4$ à $u_{10}$, on multiplie $6$ fois par la raison.'],
              'De $u_4$ à $u_{10}$, combien de fois multiplie-t-on par $q$ ?'),
    vrai_faux('Si $(u_n)$ est géométrique de raison $q$, alors $u_{ {{b}} }=u_{ {{a}} }\\times '
              'q^{ {{eval:b-a}} }$.', True,
              [' : de $u_{ {{a}} }$ à $u_{ {{b}} }$, on multiplie ${{b}}-{{a}}={{eval:b-a}}$ fois par '
               'la raison.'],
              'Compte les multiplications par $q$ entre les deux termes.',
              [var('a', '1..5'), var('b', '7..12')]),
]
e16s = specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, True, {'a': 2, 'b': 9})
ecrire('16-cours-vrai-faux-terme-general-geometrique', modele(
    'Cours : vrai ou faux sur le terme général d\'une suite géométrique',
    'Vrai/faux : uₙ = u₁qⁿ ; u₁₀ = u₄q⁶ ; u_b = u_a q^(b−a).',
    e16, e16s, R_373, delay=30))

# 17 — somme de termes consécutifs d'une suite géométrique (1SPE-227)
e17 = [
    choix('La somme de termes consécutifs d\'une suite **géométrique** de raison $q\\neq1$ est '
          'égale à…',
          '$\\text{premier terme}\\times\\dfrac{1-q^{\\text{nombre de termes}}}{1-q}$',
          ['$\\text{premier terme}\\times\\dfrac{1-q^{\\text{nombre de termes}-1}}{1-q}$',
           '$\\text{dernier terme}\\times\\dfrac{1-q^{\\text{nombre de termes}}}{1-q}$',
           '$\\text{premier terme}\\times\\dfrac{1-q}{1-q^{\\text{nombre de termes}}}$'],
          ['On met le premier terme en facteur : il reste $1+q+\\cdots+q^{N-1}$, avec $N$ le nombre '
           'de termes, égal à $\\dfrac{1-q^N}{1-q}$.'],
          'Mets le premier terme en facteur : quelle somme reste-t-il ?'),
    choix('$(u_n)$ est une suite géométrique de raison $q\\neq1$. Quelle écriture est égale à '
          '$S=u_{ {{p}} }+u_{ {{eval:p+1}} }+\\cdots+u_{ {{m}} }$ ?',
          '$u_{ {{p}} }\\times\\dfrac{1-q^{ {{eval:m-p+1}} }}{1-q}$',
          ['$u_{ {{p}} }\\times\\dfrac{1-q^{ {{eval:m-p}} }}{1-q}$',
           '$u_0\\times\\dfrac{1-q^{ {{eval:m-p+1}} }}{1-q}$',
           '$u_{ {{m}} }\\times\\dfrac{1-q^{ {{eval:m-p+1}} }}{1-q}$'],
          ['De $u_{ {{p}} }$ à $u_{ {{m}} }$, il y a ${{m}}-{{p}}+1={{eval:m-p+1}}$ termes, et le '
           'premier est $u_{ {{p}} }$.',
           '$S=u_{ {{p}} }\\times\\dfrac{1-q^{ {{eval:m-p+1}} }}{1-q}$.'],
          'Quel est le premier terme de la somme, et combien y a-t-il de termes ?',
          [var('p', '2..5'), var('m', '9..15')]),
]
e17s = specs_choix(0, 4) + specs_choix(1, 4, {'p': 2, 'm': 9})
ecrire('17-cours-somme-termes-consecutifs-geometrique', modele(
    'Cours : quelle formule pour une somme de termes d\'une suite géométrique ?',
    'Choisir la formule : premier terme × (1 − q^N) / (1 − q), N = nombre de termes.',
    e17, e17s, R_227, delay=30))

# 18 — somme en situation (géométrique) (1SPE-227)
e18 = [
    variation('On pose un grain de riz sur la première case d\'un échiquier, $2$ sur la deuxième, '
              '$4$ sur la troisième, et ainsi de suite : on double à chaque case.\n\nCombien de '
              'grains y a-t-il en tout sur les ${{k}}$ premières cases ?\n\nIl y a $?$ grains.',
              [var('k', '8..12')],
              [case('{{eval:2^k-1}}', [
                  erreur('{{eval:2^(k+1)-1}}',
                         'Il y a ${{k}}$ cases, donc ${{k}}$ termes : la dernière porte '
                         '$2^{ {{eval:k-1}} }$ grains.', 'Un terme de trop'),
                  erreur('{{eval:2^(k-1)}}',
                         'C\'est le nombre de grains de la dernière case : il faut additionner '
                         'toutes les cases.', 'Dernière case seule'),
                  erreur('{{eval:2^k}}',
                         '$1+2+\\cdots+2^{ {{eval:k-1}} }=\\dfrac{1-2^{ {{k}} }}{1-2}=2^{ {{k}} }-1$ : '
                         'n\'oublie pas le $-1$.', 'Oubli du −1')])],
              ['Les nombres de grains forment une suite géométrique de premier terme $1$ et de '
               'raison $2$ : la case $k$ porte $2^{k-1}$ grains.',
               '$$S=1\\times\\dfrac{1-2^{ {{k}} }}{1-2}=2^{ {{k}} }-1=\\mathbf{ {{eval:2^k-1}} }$$'],
              'Combien de termes ? Quel est le premier, quelle est la raison ?'),
    variation('Un club compte ${{a}}$ nouveaux inscrits la première semaine. Chaque semaine, le '
              'nombre de nouveaux inscrits est le triple de celui de la semaine précédente.\n\n'
              'Combien de nouveaux inscrits le club a-t-il en tout au bout de ${{n}}$ semaines ?'
              '\n\nIl y a $?$ nouveaux inscrits.',
              [var('a', '2..5'), var('n', '5..7')],
              [case('{{eval:a*(3^n-1)/2}}', [
                  erreur('{{eval:a*(3^(n+1)-1)/2}}',
                         'Il y a ${{n}}$ semaines, donc ${{n}}$ termes : la dernière semaine '
                         'compte ${{a}}\\times3^{ {{eval:n-1}} }$ inscrits.', 'Un terme de trop'),
                  erreur('{{eval:a*3^(n-1)}}',
                         'C\'est le nombre d\'inscrits de la dernière semaine : il faut additionner '
                         'toutes les semaines.', 'Dernière semaine seule'),
                  erreur('{{eval:a*(3^n-1)}}',
                         'Tu as oublié de diviser par $2$ : $\\dfrac{1-3^n}{1-3}=\\dfrac{3^n-1}{2}$.', 'Division oubliée')])],
              ['Les nouveaux inscrits forment une suite géométrique de premier terme ${{a}}$ et de '
               'raison $3$.',
               '$$S={{a}}\\times\\dfrac{1-3^{ {{n}} }}{1-3}={{a}}\\times\\dfrac{3^{ {{n}} }-1}{2}=\\mathbf{ {{eval:a*(3^n-1)/2}} }$$'],
              'Combien de termes ? Quel est le premier, quelle est la raison ?'),
    variation('Une usine produit ${{P}}$ pièces le premier mois. Chaque mois, sa production est '
              'divisée par $2$.\n\nCombien de pièces a-t-elle produites en tout en $6$ mois ?\n\n'
              'Elle a produit $?$ pièces.',
              [var('P', '3200|6400|12800')],
              [case('{{eval:P*63/32}}', [
                  erreur('{{eval:P*127/64}}',
                         'Il y a $6$ mois, donc $6$ termes : le dernier est '
                         '${{P}}\\times0{,}5^5$.', 'Un terme de trop'),
                  erreur('{{eval:P/32}}',
                         'C\'est la production du sixième mois : il faut additionner les $6$ mois.',
                         'Dernier mois seul'),
                  erreur('{{eval:P*63/64}}',
                         'Tu as oublié de diviser par $1-0{,}5=0{,}5$.', 'Division oubliée')])],
              ['Les productions mensuelles forment une suite géométrique de premier terme ${{P}}$ '
               'et de raison $0{,}5$.',
               '$$S={{P}}\\times\\dfrac{1-0{,}5^6}{1-0{,}5}=\\mathbf{ {{eval:P*63/32}} }$$'],
              'Combien de termes ? Quel est le premier, quelle est la raison ?'),
]
e18s = [
    spec('10 cases : 1 023', 0, '1023', 'correct', {'k': 10}),
    spec('Un terme de trop', 0, '2047', 'incorrect', {'k': 10},
         'Il y a $10$ cases, donc $10$ termes : la dernière porte $2^9$ grains.'),
    spec('Dernière case seule', 0, '512', 'incorrect', {'k': 10},
         'C\'est le nombre de grains de la dernière case : il faut additionner toutes les cases.'),
    spec('Oubli du −1', 0, '1024', 'incorrect', {'k': 10},
         '$1+2+\\cdots+2^{ 9 }=\\dfrac{1-2^{ 10 }}{1-2}=2^{ 10 }-1$ : n\'oublie pas le $-1$.'),
    spec('3 inscrits, 5 semaines : 363', 1, '363', 'correct', {'a': 3, 'n': 5}),
    spec('Dernière semaine seule', 1, '243', 'incorrect', {'a': 3, 'n': 5},
         'C\'est le nombre d\'inscrits de la dernière semaine : il faut additionner toutes les '
         'semaines.'),
    spec('Division oubliée', 1, '726', 'incorrect', {'a': 3, 'n': 5},
         'Tu as oublié de diviser par $2$ : $\\dfrac{1-3^n}{1-3}=\\dfrac{3^n-1}{2}$.'),
    spec('6 400 pièces, 6 mois : 12 600', 2, '12\\,600', 'correct', {'P': 6400}),
    spec('Un terme de trop', 2, '12700', 'incorrect', {'P': 6400},
         'Il y a $6$ mois, donc $6$ termes : le dernier est $6400\\times0{,}5^5$.'),
    spec('Division oubliée', 2, '6300', 'incorrect', {'P': 6400},
         'Tu as oublié de diviser par $1-0{,}5=0{,}5$.'),
]
ecrire('18-somme-en-situation-geometrique', modele(
    'Somme de termes d\'une suite géométrique en situation',
    'Reconnaître une somme de termes consécutifs dans une situation (échiquier, inscriptions, '
    'production) et la calculer.',
    e18, e18s, R_227, level=2, delay=120, cours=False))

# =============================================================================================
# F. Modéliser une évolution
# =============================================================================================

# 19 — croissance linéaire ou exponentielle (1SPE-379)
f19 = [
    choix('Une grandeur augmente chaque année de la **même quantité**. La suite de ses valeurs '
          'annuelles est…',
          'arithmétique', ['géométrique', 'ni arithmétique ni géométrique',
                           'arithmétique ou géométrique, selon la quantité'],
          ['Ajouter chaque année la même quantité $r$ : $u_{n+1}=u_n+r$, c\'est une suite '
           'arithmétique de raison $r$.'],
          'Écris le passage d\'une année à la suivante : $u_{n+1}=\\ldots$'),
    choix('Une suite arithmétique de raison positive modélise une croissance…',
          'linéaire', ['exponentielle', 'quadratique', 'qui ralentit jusqu\'à s\'arrêter'],
          ['Les points $(n\\,;u_n)$ d\'une suite arithmétique sont alignés : la croissance est '
           'linéaire, on ajoute la même quantité à chaque étape.'],
          'Comment sont placés les points $(n\\,;u_n)$ d\'une suite arithmétique ?'),
    choix('Une grandeur augmente chaque année du **même pourcentage**. La suite de ses valeurs '
          'annuelles est…',
          'géométrique', ['arithmétique', 'ni arithmétique ni géométrique',
                          'arithmétique ou géométrique, selon le pourcentage'],
          ['Augmenter de $t\\,\\%$, c\'est multiplier par $1+\\dfrac{t}{100}$ : '
           '$u_{n+1}=\\left(1+\\dfrac{t}{100}\\right)u_n$, c\'est une suite géométrique.'],
          'Augmenter de $t\\,\\%$ revient à multiplier par quel nombre ?'),
    choix('Une suite géométrique de premier terme positif et de raison $q>1$ modélise une '
          'croissance…',
          'exponentielle', ['linéaire', 'quadratique', 'qui ralentit jusqu\'à s\'arrêter'],
          ['À chaque étape, la grandeur est multipliée par le même nombre $q>1$ : les '
           'augmentations sont de plus en plus grandes, la croissance est exponentielle.'],
          'Les augmentations successives restent-elles les mêmes, ou grandissent-elles ?'),
]
f19s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4) + specs_choix(3, 4)
ecrire('19-cours-croissance-lineaire-ou-exponentielle', modele(
    'Cours : croissance linéaire ou exponentielle',
    'Accroissement constant ↔ arithmétique ↔ linéaire ; taux constant ↔ géométrique ↔ exponentielle.',
    f19, f19s, R_379, delay=30))

# 20 — carte : accroissement constant, taux constant (1SPE-230)
ecrire('20-carte-accroissement-ou-taux-constant', modele(
    'Cours : accroissement constant, taux constant',
    'Carte de cours : quelle suite modélise une évolution à accroissement constant ? à taux '
    'constant ?',
    [carte('Quelle suite modélise une évolution à **accroissement constant** ? à **taux '
           'constant** ?',
           ['Accroissement constant (on ajoute chaque fois la même quantité $r$) : suite '
            '**arithmétique** de raison $r$, croissance linéaire.',
            'Taux constant (on augmente chaque fois de $t\\,\\%$) : suite **géométrique** de raison '
            '$1+\\dfrac{t}{100}$, croissance exponentielle si $t>0$.'],
           'Ajoute-t-on la même quantité, ou multiplie-t-on par le même nombre ?')],
    [], R_230, delay=30, carte=True))

# 21 — différences ou quotients ? (1SPE-379)
f21 = [
    choix('On a relevé une grandeur plusieurs années de suite. Pour savoir si une suite '
          '**arithmétique** convient pour la modéliser, on calcule…',
          'les différences entre deux valeurs consécutives',
          ['les quotients de deux valeurs consécutives',
           'la moyenne des valeurs',
           'la différence entre la dernière et la première valeur'],
          ['Une suite arithmétique ajoute chaque fois la même quantité : on vérifie que les '
           'différences entre valeurs consécutives sont (à peu près) égales.'],
          'Qu\'est-ce qui reste constant dans une suite arithmétique ?'),
    choix('On a relevé une grandeur plusieurs années de suite. Pour savoir si une suite '
          '**géométrique** convient pour la modéliser, on calcule…',
          'les quotients de deux valeurs consécutives',
          ['les différences entre deux valeurs consécutives',
           'la moyenne des valeurs',
           'le quotient de la dernière valeur par la première'],
          ['Une suite géométrique multiplie chaque fois par le même nombre : on vérifie que les '
           'quotients de valeurs consécutives sont (à peu près) égaux.'],
          'Qu\'est-ce qui reste constant dans une suite géométrique ?'),
    choix('On a relevé une grandeur quatre années de suite. Les différences entre valeurs '
          'consécutives valent ${{a}}$, ${{eval:a+b}}$ et ${{eval:a+2*b+1}}$ ; les quotients valent '
          '$1{,}{{t}}$, $1{,}{{t}}$ et $1{,}{{t}}$. Quel modèle choisir ?',
          'une suite géométrique de raison $1{,}{{t}}$',
          ['une suite arithmétique de raison ${{a}}$',
           'une suite arithmétique de raison ${{eval:a+b}}$',
           'aucune suite : les différences changent'],
          ['Les différences ne sont pas constantes : le modèle arithmétique ne convient pas.',
           'Les quotients sont constants : on choisit une suite géométrique de raison $1{,}{{t}}$.'],
          'Qu\'est-ce qui est constant : les différences ou les quotients ?',
          [var('a', '10..30'), var('b', '2..5'), var('t', '1..9')]),
]
f21s = specs_choix(0, 4) + specs_choix(1, 4) + specs_choix(2, 4, {'a': 20, 'b': 3, 't': 2})
ecrire('21-methode-differences-ou-quotients', modele(
    'Méthode : modéliser des relevés, différences ou quotients ?',
    'Choisir le calcul qui teste un modèle : différences (arithmétique), quotients (géométrique).',
    f21, f21s, R_379))

# 22 — modéliser une situation par une suite (étapes) (1SPE-230)
f22 = [
    ranger('Un abonnement coûte ${{a}}~\\unit{€}$ la première année, puis augmente de '
           '${{r}}~\\unit{€}$ chaque année. On veut exprimer le prix $u_n$ au bout de $n$ années. '
           'Remets les étapes dans l\'ordre.',
           ['Repérer l\'évolution : chaque année, on ajoute ${{r}}~\\unit{€}$.',
            'Reconnaître le type de suite : arithmétique.',
            'Donner le premier terme et la raison : $u_0={{a}}$ et $r={{r}}$.',
            'Exprimer $u_n$ en fonction de $n$ : $u_n={{a}}+{{r}}n$.'],
           ['On lit l\'évolution dans l\'énoncé, on en déduit le type de suite, ses paramètres, '
            'puis la formule.'],
           'La formule vient-elle avant ou après avoir reconnu le type de suite ?',
           [var('a', '100..200'), var('r', '5..20')]),
    ranger('Une ville compte ${{p}}$ habitants, et sa population augmente de ${{t}}\\,\\%$ par an. '
           'On veut exprimer la population $u_n$ au bout de $n$ années. Remets les étapes dans '
           'l\'ordre.',
           ['Repérer l\'évolution : chaque année, la population augmente de ${{t}}\\,\\%$.',
            'Reconnaître le type de suite : géométrique.',
            'Donner le premier terme et la raison : $u_0={{p}}$ et $q=1{,}0{{t}}$.',
            'Exprimer $u_n$ en fonction de $n$ : $u_n={{p}}\\times1{,}0{{t}}^n$.'],
           ['On lit l\'évolution dans l\'énoncé, on en déduit le type de suite, ses paramètres, '
            'puis la formule.'],
           'La formule vient-elle avant ou après avoir reconnu le type de suite ?',
           [var('p', '20000|30000|50000'), var('t', '1..9')]),
]
f22s = specs_ranger(0, ordre('22-0'), {'a': 150, 'r': 10}) \
    + specs_ranger(1, ordre('22-1'), {'p': 30000, 't': 2})
ecrire('22-methode-modeliser-une-situation-etapes', modele(
    'Méthode : modéliser une situation par une suite (étapes)',
    'Ranger les étapes : évolution, type de suite, premier terme et raison, expression de uₙ.',
    f22, f22s, R_230))

# 23 — trouver un seuil (1SPE-237)
f23 = [
    choix('$(u_n)$ est la suite arithmétique de premier terme $u_0={{a}}$ et de raison $r={{r}}$. '
          'On cherche le plus petit entier $n$ tel que $u_n>{{A}}$. Sans faire le calcul : comment '
          's\'y prendre ?',
          'On résout l\'inéquation ${{a}}+{{r}}n>{{A}}$.',
          ['On calcule $u_{ {{A}} }$.',
           'On résout l\'équation ${{a}}\\times{{r}}^n={{A}}$.',
           'On ne peut le trouver qu\'avec un algorithme.'],
          ['$u_n={{a}}+{{r}}n$ : la condition $u_n>{{A}}$ est une inéquation du premier degré, '
           'qu\'on résout directement.',
           'On prend ensuite le plus petit entier qui la vérifie.'],
          'Écris $u_n$ en fonction de $n$ : quel genre d\'inéquation obtiens-tu ?',
          [var('a', '10..50'), var('r', '3..9'), var('A', '200|300|500')]),
    choix('$(u_n)$ est la suite géométrique de premier terme $u_0={{a}}$ et de raison '
          '$q=1{,}{{t}}$. On cherche le plus petit entier $n$ tel que $u_n>{{A}}$. En 1re, comment '
          's\'y prendre ?',
          'On calcule les termes successifs (tableau de valeurs ou algorithme) jusqu\'à dépasser '
          '${{A}}$.',
          ['On résout l\'inéquation ${{a}}+1{,}{{t}}\\,n>{{A}}$.',
           'On calcule $\\dfrac{ {{A}} }{1{,}{{t}}}$.',
           'On calcule $u_{ {{A}} }$.'],
          ['$u_n={{a}}\\times1{,}{{t}}^n$ : on ne sait pas encore résoudre $1{,}{{t}}^n>\\ldots$ par '
           'le calcul.',
           'On calcule donc les termes de proche en proche, à la calculatrice (tableau de valeurs) '
           'ou avec un algorithme de seuil, jusqu\'au premier qui dépasse ${{A}}$.'],
          'Peut-on isoler $n$ quand il est en exposant ?',
          [var('a', '100|200|500'), var('t', '1..5'), var('A', '1000|2000|5000')]),
    choix('Pour trouver le plus petit entier $n$ tel que $u_n>{{A}}$ avec un algorithme, quelle '
          'boucle utilise-t-on ?',
          'une boucle « tant que $u\\leqslant{{A}}$ », qui calcule le terme suivant et augmente $n$ '
          'de $1$',
          ['une boucle « tant que $u>{{A}}$ », qui calcule le terme suivant',
           'une boucle « pour $n$ allant de $0$ à ${{A}}$ », qui affiche chaque terme',
           'aucune boucle : on calcule $u_{ {{A}} }$'],
          ['On répète le calcul **tant que** le seuil n\'est pas dépassé, c\'est-à-dire tant que '
           '$u\\leqslant{{A}}$.',
           'Quand la boucle s\'arrête, $n$ est le premier rang où $u_n>{{A}}$.'],
          'La boucle doit continuer tant que la condition cherchée n\'est pas encore vraie.',
          [var('A', '100|500|1000')]),
]
f23s = specs_choix(0, 4, {'a': 20, 'r': 5, 'A': 300}) \
    + specs_choix(1, 4, {'a': 200, 't': 2, 'A': 2000}) + specs_choix(2, 4, {'A': 500})
ecrire('23-methode-trouver-un-seuil', modele(
    'Méthode : trouver un seuil, par le calcul ou par un algorithme ?',
    'Suite arithmétique → inéquation ; suite géométrique → tableau de valeurs ou algorithme ; '
    'boucle « tant que ».',
    f23, f23s, R_237))

# 24 — comparer deux évolutions (1SPE-379)
f24 = [
    variation('Une entreprise propose deux évolutions d\'un salaire de départ de ${{S}}~\\unit{€}$ :'
              '\n\n- offre A : $+{{a}}~\\unit{€}$ par an ;\n- offre B : $+{{t}}\\,\\%$ par an.\n\n'
              'Quel est le salaire au bout de $10$ ans avec chaque offre ? Arrondis à l\'euro.\n\n'
              'Offre A : $?$ € ; offre B : $?$ €.',
              [var('S', '1800|2000|2200|2400'), var('a', '40|50|60|80'), var('t', '2|3|4')],
              [case('{{eval:S+10*a}}', [
                  erreur('{{eval:S+9*a}}', 'Au bout de $10$ ans, on a ajouté $10$ fois '
                         '${{a}}~\\unit{€}$.', 'Une année de moins'),
                  erreur('{{eval:10*a}}', 'Il faut ajouter les augmentations au salaire de départ.',
                         'Salaire de départ oublié'),
                  erreur('{{eval:round(S*(1+a/100)^10)}}', 'L\'offre A ajoute ${{a}}~\\unit{€}$ par an, '
                         'pas ${{a}}\\,\\%$.', 'Pourcentage au lieu d\'euros')], precision=0),
               case('{{eval:round(S*(1+t/100)^10)}}', [
                   erreur('{{eval:round(S*(1+t/100)^9)}}', 'Au bout de $10$ ans, on a multiplié '
                          '$10$ fois par $1{,}0{{t}}$.', 'Une année de moins'),
                   erreur('{{eval:S+10*S*t/100}}', 'Le pourcentage s\'applique chaque année au '
                          'salaire de l\'année, pas au salaire de départ : on multiplie $10$ fois '
                          'par $1{,}0{{t}}$.', 'Évolution linéaire'),
                   erreur('{{eval:round(S*(1+t/10)^10)}}', 'Augmenter de ${{t}}\\,\\%$, c\'est '
                          'multiplier par $1{,}0{{t}}$, pas par $1{,}{{t}}$.',
                          'Mauvais coefficient')], precision=0)],
              ['Offre A : suite arithmétique de raison ${{a}}$, $u_{10}={{S}}+10\\times{{a}}='
               '\\mathbf{ {{eval:S+10*a}} }$.',
               'Offre B : suite géométrique de raison $1{,}0{{t}}$, $v_{10}={{S}}\\times1{,}0{{t}}^{10}'
               '\\approx\\mathbf{ {{eval:round(S*(1+t/100)^10)}} }$.'],
              'Pour chaque offre : suite arithmétique ou géométrique ? Quel premier terme, quelle '
              'raison ?'),
    variation('Deux villages comptent chacun ${{P}}$ habitants. La population du village A augmente '
              'de ${{h}}$ habitants par an ; celle du village B augmente de ${{t}}\\,\\%$ par an.'
              '\n\nCombien chaque village compte-t-il d\'habitants au bout de $15$ ans ? Arrondis à '
              'l\'unité.\n\nVillage A : $?$ ; village B : $?$.',
              [var('P', '1000|1500|2000'), var('h', '20|30|40'), var('t', '2|3')],
              [case('{{eval:P+15*h}}', [
                  erreur('{{eval:P+14*h}}', 'Au bout de $15$ ans, on a ajouté $15$ fois ${{h}}$ '
                         'habitants.', 'Une année de moins'),
                  erreur('{{eval:15*h}}', 'Il faut ajouter les augmentations à la population de '
                         'départ.', 'Population de départ oubliée'),
                  erreur('{{eval:round(P*(1+h/100)^15)}}', 'Le village A gagne ${{h}}$ habitants par an, '
                         'pas ${{h}}\\,\\%$.', 'Pourcentage au lieu d\'habitants')], precision=0),
               case('{{eval:round(P*(1+t/100)^15)}}', [
                   erreur('{{eval:round(P*(1+t/100)^14)}}', 'Au bout de $15$ ans, on a multiplié '
                          '$15$ fois par $1{,}0{{t}}$.', 'Une année de moins'),
                   erreur('{{eval:P+15*P*t/100}}', 'Le pourcentage s\'applique chaque année à la '
                          'population de l\'année : on multiplie $15$ fois par $1{,}0{{t}}$.',
                          'Évolution linéaire'),
                   erreur('{{eval:round(P*(1+t/10)^15)}}', 'Augmenter de ${{t}}\\,\\%$, c\'est '
                          'multiplier par $1{,}0{{t}}$, pas par $1{,}{{t}}$.',
                          'Mauvais coefficient')], precision=0)],
              ['Village A : suite arithmétique, $u_{15}={{P}}+15\\times{{h}}=\\mathbf{ {{eval:P+15*h}} }$.',
               'Village B : suite géométrique, $v_{15}={{P}}\\times1{,}0{{t}}^{15}\\approx'
               '\\mathbf{ {{eval:round(P*(1+t/100)^15)}} }$.'],
              'Pour chaque village : suite arithmétique ou géométrique ?'),
    variation('Un capital de ${{S}}~\\unit{€}$ peut être placé de deux façons :\n\n- placement A : '
              '$+{{a}}~\\unit{€}$ par an ;\n- placement B : $+{{t}}\\,\\%$ par an, intérêts '
              'composés.\n\nAu bout de $20$ ans, de combien d\'euros le placement B dépasse-t-il '
              'le placement A ? Arrondis à l\'euro.\n\nLe placement B dépasse le placement A de '
              '$?$ €.',
              [var('S', '1000|2000|3000'), var('a', '30|40|50'), var('t', '3|4|5')],
              [case('{{eval:round(S*(1+t/100)^20)-(S+20*a)}}', [
                  erreur('{{eval:round(S*(1+t/100)^20)}}', 'C\'est la valeur du placement B : '
                         'retranche encore celle du placement A.', 'Valeur de B seule'),
                  erreur('{{eval:round(S*(1+t/100)^20)-20*a}}', 'Le placement A vaut '
                         '${{S}}+20\\times{{a}}$ : n\'oublie pas le capital de départ.',
                         'Capital de A oublié'),
                  erreur('{{eval:round(S*(1+t/100)^19)-(S+19*a)}}', 'Au bout de $20$ ans, on a '
                         'compté $20$ années pour chaque placement.', 'Une année de moins')],
                   precision=0)],
              ['Placement A : ${{S}}+20\\times{{a}}={{eval:S+20*a}}$.',
               'Placement B : ${{S}}\\times1{,}0{{t}}^{20}\\approx{{eval:round(S*(1+t/100)^20)}}$.',
               'Écart : ${{eval:round(S*(1+t/100)^20)}}-{{eval:S+20*a}}='
               '\\mathbf{ {{eval:round(S*(1+t/100)^20)-(S+20*a)}} }$.'],
              'Calcule la valeur de chaque placement au bout de $20$ ans.',
              ['S*(1+t/100)^20 > S+20*a+50']),
]
V24 = [{'S': 2000, 'a': 50, 't': 3}, {'P': 1000, 'h': 30, 't': 2}, {'S': 2000, 'a': 40, 't': 4}]
f24s = [
    spec('2 000 €, +50 € ou +3 % : 2 500 et 2 688', 0, ['2500', '2688'], 'correct', V24[0]),
    spec('Une année de moins pour A', 0, ['2450', '2688'], 'incorrect', V24[0],
         'Au bout de $10$ ans, on a ajouté $10$ fois $50~\\unit{€}$.'),
    spec('Évolution linéaire pour B', 0, ['2500', '2600'], 'incorrect', V24[0],
         'Le pourcentage s\'applique chaque année au salaire de l\'année, pas au salaire de '
         'départ : on multiplie $10$ fois par $1{,}03$.'),
    spec('1 000 habitants, +30 ou +2 % : 1 450 et 1 346', 1, ['1450', '1346'], 'correct', V24[1]),
    spec('Population de départ oubliée pour A', 1, ['450', '1346'], 'incorrect', V24[1],
         'Il faut ajouter les augmentations à la population de départ.'),
    spec('Une année de moins pour B', 1, ['1450', '1319'], 'incorrect', V24[1],
         'Au bout de $15$ ans, on a multiplié $15$ fois par $1{,}02$.'),
    spec('2 000 €, +40 € ou +4 % : 4 382 − 2 800 = 1 582', 2, '1582', 'correct', V24[2]),
    spec('Valeur de B seule', 2, '4382', 'incorrect', V24[2],
         'C\'est la valeur du placement B : retranche encore celle du placement A.'),
    spec('Capital de A oublié', 2, '3582', 'incorrect', V24[2],
         'Le placement A vaut $2000+20\\times40$ : n\'oublie pas le capital de départ.'),
]
ecrire('24-comparer-deux-evolutions', modele(
    'Comparer une évolution linéaire et une évolution exponentielle',
    '+a par an ou +t % par an : valeurs au bout de n ans, écart entre les deux.',
    f24, f24s, R_379, level=2, delay=180, cours=False))
