"""Écrit les 24 modèles neufs du chantier series-6e-pourcentages (6e, « Calculer une part : fractions et
pourcentages ») dans scripts/questions/6e-series-pourcentages/.

Phase 0 validée par David le 2026-12-14 : docs/archive/wip/series-6e-pourcentages-progress.md, section « Lot des
modèles : phase 0 » (composition : docs/wip/questions/series-6e-pourcentages-composition.py).

Formes (comme le lot series-6e-proportionnalite) :
- Cours : cartes à retourner (C1, C3, C5, C7, C9, C11, C13 : `courseCard`, modèles à part, non évaluables)
  et vrai/faux (C2, C4, C6, C8, C10, C12, C14 : `melanger: non`, Vrai = 0, Faux = 1), marqueur `courseQuestion`.
- Méthodes : choix simple de la démarche, sans calcul (case choix mélangée, la bonne proposition écrite en
  premier, index 0).
Un coup de pouce par variation, qui ne donne jamais la réponse. Aucune case à saisie : pas d'erreur prévue à
écrire, le piège de chaque proposition fausse est dit dans la correction. Dénominateurs « l'un multiple de
l'autre » seulement (BO 6e) ; pourcentages « cas simples ».

Usage : python3 docs/wip/questions/series-6e-pourcentages.py scripts/questions/6e-series-pourcentages
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'



# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-6e-proportionnalite)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': status}}


def modele(title, noeud, point, variations, specs, description, cours=False, carte=False,
           delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['6'], 'level': 1, 'delay': delay,
         'status': 'draft'}
    if options:
        m['options'] = options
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


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


PRIM = r'\textcolor{{{color:primary.0}}}'


def P(x):
    """Mise en valeur dans une formule : P('35') → \\textcolor{…}{35}."""
    return PRIM + '{' + x + '}'


def F(n, d):
    """Fraction affichée : F('{{a}}', '{{b}}') → \\dfrac{{{a}}}{{{b}}}."""
    return r'\dfrac{' + n + '}{' + d + '}'


N_FQ = "Nombres et calculs > Fractions : calculs > fraction d'une quantité"
N_MUL = 'Nombres et calculs > Fractions : calculs > multiplication'
N_ADD = 'Nombres et calculs > Fractions : calculs > addition et soustraction'
N_FC = 'Nombres et calculs > Fractions : calculs'
N_DEF = 'Proportionnalité > Pourcentages > définition'
N_FF = 'Nombres et calculs > Décimaux : numération > forme fractionnaire'
N_CALC = 'Proportionnalité > Pourcentages > calculs de pourcentages'

PC = r'\,\%'
EUR = r'~\unit{€}'
AB = F('{{a}}', '{{b}}')
PQ = F('{{p}}', '{{q}}')
CD = F('{{c}}', '{{d}}')


# =============================================================================================
# A. Fraction d'un nombre · Cours (6-131)
# =============================================================================================

VERSO_C1 = [
    r'« **de** » se traduit par une **multiplication** : $\dfrac{3}{4}$ de $20$, c\'est'
    r' $\dfrac{3}{4} \times 20$.',
    r'De tête, on prend d\'abord **le quart** de $20$, puis **$3$ fois** ce quart :'
    r' $(20 \div 4) \times 3 = 5 \times 3 = ' + P('15') + '$.',
    r'« La moitié de », « le tiers de », « le quart de », c\'est $\dfrac{1}{2}$ de, $\dfrac{1}{3}$ de,'
    r' $\dfrac{1}{4}$ de.',
    r'Quand le nombre n\'est pas un multiple du dénominateur, le résultat reste une fraction :'
    r' $\dfrac{3}{4}$ de $7$, c\'est $\dfrac{3 \times 7}{4} = \dfrac{21}{4}$.']
ajouter('C1-cours-carte-fraction-d-un-nombre', modele(
    "Cours : prendre une fraction d'un nombre", N_FQ, '6-131',
    [carte_v(r'Comment calcule-t-on $\dfrac{3}{4}$ de $20$ ? Et $\dfrac{3}{4}$ de $7$ ?', VERSO_C1,
             'Par quelle opération traduit-on le mot « de » ?')],
    [], "Carte de cours : « de » = ×, le quart puis 3 fois, moitié / tiers / quart, résultat fraction"
    " quand le nombre n'est pas un multiple du dénominateur", cours=True, carte=True))

ajouter('C2-cours-vrai-faux-fraction-d-un-nombre', modele(
    "Vrai ou faux : la fraction d'un nombre", N_FQ, '6-131',
    [vrai_faux('Calculer $' + AB + '$ de ${{n}}$, c\'est calculer $' + AB + r' \times {{n}}$.', True,
               [r'Le mot « de » se traduit par une ' + '$' + P(r'\text{multiplication}') + '$ : $' + AB
                + r'$ de ${{n}}$ $= ' + AB + r' \times {{n}}$.'],
               'Par quelle opération traduit-on le mot « de » ?',
               [('b', '3..8'), ('a', '1..{{eval:b-1}}'), ('n', '2..30')]),
     vrai_faux('$' + AB + '$ de ${{n}}$ est plus grand que ${{n}}$.', False,
               [r'$' + AB + r'$ est plus petit que $1$ : on prend seulement ${{a}}$ parts sur ${{b}}$ de'
                r' ${{n}}$, donc ' + '$' + P(r'\text{moins}') + r'$ que ${{n}}$.',
                r'$' + AB + r'$ de ${{n}}$ $= ({{n}} \div {{b}}) \times {{a}} = {{eval:n*a/b}}$.'],
               'La fraction est-elle plus petite ou plus grande que $1$ ?',
               [('b', '3..8'), ('a', '1..{{eval:b-1}}'), ('k', '2..9'), ('n', 'eval:b*k')]),
     vrai_faux(r'$\dfrac{1}{{{q}}}$ de ${{n}}$, c\'est ${{n}} \div {{q}}$.', True,
               [r'Prendre $\dfrac{1}{{{q}}}$ de ${{n}}$, c\'est partager ${{n}}$ en ${{q}}$ parts égales'
                r' et en prendre une : ${{n}} \div {{q}} = ' + P('{{eval:n/q}}') + '$.'],
               'En combien de parts égales partage-t-on ?',
               [('q', '2..9'), ('k', '2..9'), ('n', 'eval:q*k')])],
    specs_vf(0, True, {'b': 4, 'a': 3, 'n': 20}) + specs_vf(1, False, {'b': 4, 'a': 3, 'k': 5, 'n': 20})
    + specs_vf(2, True, {'q': 3, 'k': 4, 'n': 12}),
    "Vrai ou faux : « de » = ×, a/b de n (a < b) est plus petit que n, 1/q de n = n ÷ q (nombres tirés)",
    cours=True))


# =============================================================================================
# B. Fraction d'un nombre · Méthodes (6-131)
# =============================================================================================

ajouter('M1-methode-fraction-d-un-nombre-de-tete', modele(
    "Méthode : calculer une fraction d'un nombre de tête", N_FQ, '6-131',
    [choix('Pour calculer $' + AB + '$ de ${{n}}$ de tête, que fait-on ?',
           'On divise ${{n}}$ par ${{b}}$, puis on multiplie le résultat par ${{a}}$',
           ['On multiplie ${{n}}$ par ${{b}}$, puis on divise le résultat par ${{a}}$',
            'On divise ${{n}}$ par ${{a}}$, puis on multiplie le résultat par ${{b}}$',
            'On ajoute $' + AB + '$ à ${{n}}$'],
           [r'$' + AB + r'$ de ${{n}}$ : on partage ${{n}}$ en ${{b}}$ parts égales'
            r' (${{n}} \div {{b}} = {{k}}$), puis on prend ${{a}}$ de ces parts'
            r' (${{k}} \times {{a}} = ' + P('{{eval:k*a}}') + '$).',
            r'Le dénominateur dit en combien de parts on partage, le numérateur combien on en prend :'
            r' échanger les deux, ou ajouter, ne donne pas la fraction du nombre.'],
           'Que dit le dénominateur ? Et le numérateur ?',
           [('b', '3..6'), ('a', '2..{{eval:b-1}}'), ('k', '3..9'), ('n', 'eval:b*k')])],
    specs_choix(0, 'diviser puis multiplier', ['× b puis ÷ a', '÷ a puis × b', 'ajouter'],
                {'b': 5, 'a': 3, 'k': 8, 'n': 40}),
    "Choix de la démarche : diviser par le dénominateur puis multiplier par le numérateur (pièges :"
    " l'inverse, échanger, ajouter), nombres tirés", delay=45))

ajouter('M2-methode-fraction-d-un-nombre-non-entier', modele(
    "Méthode : une fraction d'un nombre qui n'est pas un multiple du dénominateur", N_FQ, '6-131',
    [choix('On veut calculer $' + PQ + '$ de ${{n}}$, mais ${{n}}$ n\'est pas un multiple de ${{q}}$.'
           ' Comment donne-t-on le résultat ?',
           'Par la fraction $' + F(r'{{p}} \times {{n}}', '{{q}}') + '$',
           ['On ne peut pas : ${{n}}$ ne se partage pas en ${{q}}$ parts égales',
            'On remplace ${{n}}$ par le multiple de ${{q}}$ le plus proche',
            'Par la fraction $' + F('{{p}}', r'{{q}} \times {{n}}') + '$'],
           [r'$' + PQ + r'$ de ${{n}}$ $= ' + PQ + r' \times {{n}} = ' + F(r'{{p}} \times {{n}}', '{{q}}')
            + ' = ' + P(F('{{eval:p*n}}', '{{q}}')) + '$ : le résultat est une fraction, ce n\'est pas'
            r' grave.',
            r'Un nombre se partage toujours en parts égales ; on ne change pas le nombre de l\'énoncé ;'
            r' et on multiplie le **numérateur** par ${{n}}$, pas le dénominateur.'],
           'Traduis « de » par une multiplication.',
           [('q', '3..9'), ('p', '1..{{eval:q-1}}'), ('n', '2..20')], ['mod(n,q)!=0'])],
    specs_choix(0, 'la fraction p × n / q', ['impossible', 'arrondir', 'q × n en bas'],
                {'q': 4, 'p': 3, 'n': 7}),
    "Choix : 3/4 de 7 = 21/4, une fraction (pièges : impossible, arrondir, 3/(4 × 7)), nombres tirés",
    delay=45))


# =============================================================================================
# C. Multiplier une fraction par un entier · Cours (6-136)
# =============================================================================================

VERSO_C3 = [
    r'On multiplie le **numérateur** par l\'entier ; le **dénominateur ne change pas** :'
    r' $\dfrac{2}{5} \times 3 = \dfrac{2 \times 3}{5} = ' + P(r'\dfrac{6}{5}') + '$.',
    r'L\'ordre ne compte pas : $3 \times \dfrac{2}{5} = \dfrac{2}{5} \times 3$.',
    r'$7 \times \dfrac{1}{4}$, ce sont $7$ quarts : $\dfrac{7}{4}$.',
    r'Quand l\'entier est un multiple du dénominateur, on peut diviser d\'abord :'
    r' $\dfrac{5}{6} \times 12 = 5 \times (12 \div 6) = 5 \times 2 = 10$.']
ajouter('C3-cours-carte-fraction-fois-entier', modele(
    'Cours : multiplier une fraction par un entier', N_MUL, '6-136',
    [carte_v(r'Comment calcule-t-on $\dfrac{2}{5} \times 3$ ? Et $\dfrac{5}{6} \times 12$ ?', VERSO_C3,
             'Que deviennent le numérateur et le dénominateur ?')],
    [], "Carte de cours : a/b × n = (a × n)/b, le dénominateur ne change pas, ordre indifférent,"
    " 7 × 1/4 = 7 quarts, diviser d'abord quand n est un multiple de b", cours=True, carte=True))

ajouter('C4-cours-vrai-faux-fraction-fois-entier', modele(
    'Vrai ou faux : multiplier une fraction par un entier', N_MUL, '6-136',
    [vrai_faux('$' + AB + r' \times {{n}} = ' + F(r'{{a}} \times {{n}}', r'{{b}} \times {{n}}') + '$', False,
               [r'On multiplie seulement le **numérateur** : $' + AB + r' \times {{n}} = '
                + P(F('{{eval:a*n}}', '{{b}}')) + '$.',
                r'En multipliant aussi le dénominateur, on retrouve $' + AB + r'$ : le nombre n\'a pas été'
                r' multiplié.'],
               'Le dénominateur change-t-il ?',
               [('b', '3..9'), ('a', '1..{{eval:b-1}}'), ('n', '2..9')]),
     vrai_faux(r'${{n}} \times \dfrac{1}{{{b}}} = \dfrac{{{n}}}{{{b}}}$', True,
               [r'${{n}} \times \dfrac{1}{{{b}}}$, ce sont ${{n}}$ fois $\dfrac{1}{{{b}}}$ : '
                + '$' + P(r'\dfrac{{{n}}}{{{b}}}') + '$.'],
               'Combien de fois prend-on $\\dfrac{1}{{{b}}}$ ?',
               [('b', '2..9'), ('n', '2..12')], ['n!=b']),
     vrai_faux('$' + AB + r' \times {{n}} = {{n}} \times ' + AB + '$', True,
               [r'Dans une multiplication, on peut ' + '$' + P(r'\text{échanger}') + r'$ les facteurs :'
                r' le résultat est le même.'],
               'L\'ordre des facteurs compte-t-il dans une multiplication ?',
               [('b', '3..9'), ('a', '1..{{eval:b-1}}'), ('n', '2..9')])],
    specs_vf(0, False, {'b': 5, 'a': 2, 'n': 3}) + specs_vf(1, True, {'b': 4, 'n': 7})
    + specs_vf(2, True, {'b': 5, 'a': 2, 'n': 3}),
    "Vrai ou faux : on ne multiplie pas le dénominateur, n × 1/b = n/b, ordre des facteurs (nombres tirés)",
    cours=True))


# =============================================================================================
# D. Additionner et soustraire des fractions · Cours (6-135, 6-205)
# =============================================================================================

VERSO_C5 = [
    r'**Même dénominateur** : on ajoute (ou on retranche) les numérateurs et on **garde** le'
    r' dénominateur : $\dfrac{2}{7} + \dfrac{3}{7} = \dfrac{5}{7}$.',
    r'**Un dénominateur multiple de l\'autre** : on réécrit d\'abord l\'autre fraction avec le même'
    r' dénominateur : $\dfrac{2}{3} + \dfrac{1}{6} = \dfrac{4}{6} + \dfrac{1}{6} = ' + P(r'\dfrac{5}{6}')
    + '$.',
    r'On **n\'ajoute jamais les dénominateurs** : $\dfrac{1}{3} + \dfrac{1}{3}$ fait deux tiers, pas'
    r' deux sixièmes.',
    r'Un entier s\'écrit aussi en fraction : $2 = \dfrac{6}{3}$, donc'
    r' $2 - \dfrac{1}{3} = \dfrac{6}{3} - \dfrac{1}{3} = \dfrac{5}{3}$.']
ajouter('C5-cours-carte-additionner-fractions', modele(
    'Cours : additionner et soustraire des fractions', N_ADD, '6-135',
    [carte_v(r'Comment calcule-t-on $\dfrac{2}{3} + \dfrac{1}{6}$ ? Et $2 - \dfrac{1}{3}$ ?', VERSO_C5,
             'Que faut-il que les deux fractions aient en commun ?')],
    [], "Carte de cours : même dénominateur, un dénominateur multiple de l'autre, jamais ajouter les"
    " dénominateurs, un entier en fraction", cours=True, carte=True))

ajouter('C6-cours-vrai-faux-additionner-fractions', modele(
    'Vrai ou faux : additionner et soustraire des fractions', N_ADD, '6-135',
    [vrai_faux('$' + F('{{a}}', '{{d}}') + ' + ' + F('{{c}}', '{{d}}') + ' = '
               + F('{{eval:a+c}}', '{{eval:2*d}}') + '$', False,
               [r'On garde le dénominateur : $' + F('{{a}}', '{{d}}') + ' + ' + F('{{c}}', '{{d}}') + ' = '
                + P(F('{{eval:a+c}}', '{{d}}')) + '$.',
                r'${{a}}$ parts plus ${{c}}$ parts de même taille font ${{eval:a+c}}$ parts de cette taille :'
                r' la taille des parts ne change pas.'],
               'Les parts changent-elles de taille quand on les ajoute ?',
               [('d', '3..9'), ('a', '1..{{eval:d-1}}'), ('c', '1..{{eval:d-1}}')]),
     vrai_faux('$' + AB + ' + ' + CD + ' = ' + F('{{eval:a*m}}', '{{d}}') + ' + ' + CD + '$', True,
               [r'$' + AB + ' = ' + F(r'{{a}} \times {{m}}', r'{{b}} \times {{m}}') + ' = '
                + P(F('{{eval:a*m}}', '{{d}}')) + r'$ : on a réécrit $' + AB + r'$ avec le dénominateur'
                r' ${{d}}$.'],
               'Par combien multiplie-t-on ${{b}}$ pour obtenir ${{d}}$ ?',
               [('b', '2..5'), ('m', '2..3'), ('d', 'eval:b*m'), ('a', '1..{{eval:b-1}}'),
                ('c', '1..{{eval:d-1}}')]),
     vrai_faux('${{n}} - ' + CD + ' = ' + F('{{eval:n*d-c}}', '{{d}}') + '$', True,
               [r'${{n}} = ' + F('{{eval:n*d}}', '{{d}}') + r'$, donc ${{n}} - ' + CD + ' = '
                + F('{{eval:n*d}}', '{{d}}') + ' - ' + CD + ' = ' + P(F('{{eval:n*d-c}}', '{{d}}')) + '$.'],
               'Écris ${{n}}$ avec le dénominateur ${{d}}$.',
               [('n', '1..3'), ('d', '2..9'), ('c', '1..{{eval:d-1}}')])],
    specs_vf(0, False, {'d': 7, 'a': 2, 'c': 3})
    + specs_vf(1, True, {'b': 3, 'm': 2, 'd': 6, 'a': 2, 'c': 1})
    + specs_vf(2, True, {'n': 2, 'd': 3, 'c': 1}),
    "Vrai ou faux : on n'ajoute pas les dénominateurs, réécrire avec le dénominateur multiple, n − c/d"
    " (nombres tirés)", cours=True))


# =============================================================================================
# E. Additionner et soustraire des fractions · Méthodes (6-135, 6-205)
# =============================================================================================

VARS_M3 = [('b', '2..5'), ('m', '2..3'), ('d', 'eval:b*m'), ('a', '1..{{eval:b-1}}'),
           ('c', '1..{{eval:d-1}}')]


def m3(signe, conditions):
    return choix('Pour calculer $' + AB + ' ' + signe + ' ' + CD + '$, que faut-il faire d\'abord ?',
                 'Écrire $' + AB + '$ avec le dénominateur ${{d}}$',
                 [('Ajouter' if signe == '+' else 'Soustraire') + ' les numérateurs entre eux et les'
                  ' dénominateurs entre eux',
                  'Écrire $' + CD + '$ avec le dénominateur ${{b}}$',
                  ('Ajouter' if signe == '+' else 'Soustraire') + ' les numérateurs et garder le'
                  ' dénominateur ${{d}}$'],
                 [r'${{d}} = {{b}} \times {{m}}$ : ${{d}}$ est un multiple de ${{b}}$. On écrit d\'abord $'
                  + AB + ' = ' + P(F('{{eval:a*m}}', '{{d}}')) + r'$, puis on '
                  + ('ajoute' if signe == '+' else 'soustrait') + r' les numérateurs.',
                  r'On ne touche jamais aux dénominateurs en les ' + ('ajoutant' if signe == '+'
                                                                       else 'soustrayant')
                  + r' ; $' + CD + r'$ ne s\'écrit pas avec le dénominateur ${{b}}$ ; et sans même'
                  r' dénominateur, on ne peut pas ' + ('ajouter' if signe == '+' else 'soustraire')
                  + ' les numérateurs.'],
                 'Lequel des deux dénominateurs est un multiple de l\'autre ?', VARS_M3, conditions)


ajouter('M3-methode-meme-denominateur', modele(
    'Méthode : additionner ou soustraire des fractions de dénominateurs différents', N_ADD, '6-135',
    [m3('+', ['mod(c,m)!=0']), m3('-', ['mod(c,m)!=0', 'a*m>c'])],
    specs_choix(0, 'réécrire a/b', ['num. et dén.', 'réécrire c/d', 'garder d'],
                {'b': 3, 'm': 2, 'd': 6, 'a': 2, 'c': 1})
    + specs_choix(1, 'réécrire a/b', ['num. et dén.', 'réécrire c/d', 'garder d'],
                  {'b': 3, 'm': 2, 'd': 6, 'a': 2, 'c': 1}),
    "Choix de la démarche : réécrire a/b avec le dénominateur d, multiple de b, en somme et en"
    " différence (pièges : num. et dén., réécrire c/d, garder d), nombres tirés", delay=45))

ajouter('M4-methode-entier-moins-fraction', modele(
    "Méthode : soustraire une fraction d'un entier", N_ADD, '6-205',
    [choix('Pour calculer ${{n}} - ' + CD + '$, que faut-il faire d\'abord ?',
           'Écrire ${{n}}$ sous la forme d\'une fraction de dénominateur ${{d}}$',
           ['Retrancher ${{c}}$ à ${{n}}$',
            'Retrancher ${{c}}$ au dénominateur ${{d}}$',
            'Retrancher ${{n}}$ au numérateur ${{c}}$'],
           [r'${{n}} = ' + P(F('{{eval:n*d}}', '{{d}}')) + r'$ : avec le même dénominateur, on retranche'
            r' les numérateurs, ${{n}} - ' + CD + ' = ' + F('{{eval:n*d-c}}', '{{d}}') + '$.',
            r'${{n}}$ unités ne sont pas ${{n}}$ parts de taille $' + F('1', '{{d}}') + r'$ : on ne'
            r' retranche pas ${{c}}$ à ${{n}}$, et on ne touche pas au dénominateur.'],
           'Combien de parts de taille $\\dfrac{1}{{{d}}}$ y a-t-il dans ${{n}}$ ?',
           [('n', '1..3'), ('d', '2..9'), ('c', '1..{{eval:d-1}}')], ['c!=n'])],
    specs_choix(0, 'n en fraction', ['n − c', 'd − c', 'c − n'], {'n': 2, 'd': 3, 'c': 1}),
    "Choix de la démarche : écrire l'entier avec le dénominateur d (pièges : n − c, toucher au"
    " dénominateur, c − n), nombres tirés", delay=45))


# =============================================================================================
# F. Problèmes de fractions · Méthodes (6-137, 6-138)
# =============================================================================================

VARS_PB = [('q', '3..6'), ('p', '2..{{eval:q-1}}'), ('k', '3..8'), ('N', 'eval:q*k'),
           ('b', '2..5'), ('m', '2..3'), ('d', 'eval:b*m'), ('a', '1..{{eval:b-1}}'),
           ('c', '1..{{eval:d-1}}')]
COND_PB = ['a*m+c<d']
CALC_FOIS = '$' + PQ + r' \times {{N}}$'
CALC_PLUS = '$' + AB + ' + ' + CD + '$'
CALC_RESTE = '$1 - ' + AB + '$'
CALC_DIV = '$' + r'{{N}} \div ' + PQ + '$'

ajouter('M5-methode-quel-calcul-probleme', modele(
    'Méthode : quel calcul pour un problème de fractions', N_FC, '6-137',
    [choix('Dans une classe de ${{N}}$ élèves, les $' + PQ + '$ sont demi-pensionnaires. Combien d\'élèves'
           ' sont demi-pensionnaires ?\n\nQuel calcul répond à la question ?',
           CALC_FOIS, ['$' + PQ + ' + {{N}}$', '${{N}} - ' + PQ + '$', CALC_DIV],
           [r'On cherche les $' + PQ + r'$ **de** ${{N}}$ élèves : « de » se traduit par $' + P(r'\times')
            + r'$, on calcule ' + CALC_FOIS + '.',
            r'On n\'ajoute ni ne retranche une fraction à un nombre d\'élèves, et on ne divise pas.'],
           'Traduis « les … de … » par une opération.', VARS_PB, COND_PB),
     choix('Hugo peint les $' + AB + '$ d\'un mur en rouge et les $' + CD + '$ en bleu. Quelle fraction du'
           ' mur est peinte ?\n\nQuel calcul répond à la question ?',
           CALC_PLUS, ['$1 - ' + AB + ' - ' + CD + '$', '$' + CD + ' - ' + AB + '$',
                       '$' + AB + r' \times ' + CD + '$'],
           [r'La partie peinte, c\'est la partie rouge ' + '$' + P('+') + r'$ la partie bleue : '
            + CALC_PLUS + '.',
            r'$1 - ' + AB + ' - ' + CD + r'$ donnerait la partie **non** peinte ; une différence ou un'
            r' produit ne réunit pas les deux parties.'],
           'La partie peinte est-elle faite de plusieurs morceaux ?', VARS_PB, COND_PB),
     choix('Inès dépense les $' + AB + '$ de son argent. Quelle fraction de son argent lui reste-t-il ?'
           '\n\nQuel calcul répond à la question ?',
           CALC_RESTE, ['$' + AB + '$', '$' + AB + ' + 1$', r'$\dfrac{{{b}}}{{{a}}}$'],
           [r'Tout son argent, c\'est $1$ (le tout). Elle en dépense $' + AB + r'$ : il reste $1 '
            + P('-') + ' ' + AB + '$.',
            r'$' + AB + r'$ est ce qu\'elle dépense, pas ce qui reste ; ajouter $1$ ou renverser la'
            r' fraction ne donne pas le reste.'],
           'Quelle fraction représente tout son argent ?', VARS_PB, COND_PB)],
    specs_choix(0, 'produit', ['somme', 'différence', 'quotient'],
                {'q': 4, 'p': 3, 'k': 7, 'N': 28, 'b': 5, 'm': 2, 'd': 10, 'a': 2, 'c': 1})
    + specs_choix(1, 'somme', ['le reste', 'différence', 'produit'],
                  {'q': 4, 'p': 3, 'k': 7, 'N': 28, 'b': 5, 'm': 2, 'd': 10, 'a': 2, 'c': 1})
    + specs_choix(2, '1 − a/b', ['a/b', 'a/b + 1', 'renversée'],
                  {'q': 4, 'p': 3, 'k': 7, 'N': 28, 'b': 3, 'm': 2, 'd': 6, 'a': 1, 'c': 1}),
    "Choix du calcul : une part d'un tout (×), deux parts réunies (+), ce qui reste (1 − a/b), nombres"
    " tirés", delay=45))

ENONCE_FOIS = ('Un club compte ${{N}}$ membres ; les $' + PQ + '$ sont des filles. Combien le club'
               ' compte-t-il de filles ?')
ENONCE_PLUS = ('Léa lit les $' + AB + '$ d\'un livre le matin et les $' + CD + '$ le soir. Quelle fraction'
               ' du livre a-t-elle lue ?')
ENONCE_RESTE = 'Les $' + AB + '$ d\'un gâteau ont été mangés. Quelle fraction du gâteau reste-t-il ?'
ENONCE_MANQUE = ('Un club compte des filles et des garçons ; les $' + PQ + '$ sont des filles. Combien le'
                 ' club compte-t-il de filles ?')


def m6(calcul, bonne, autres, explication):
    return choix('Quel énoncé se résout par le calcul ' + calcul + ' ?', bonne, autres,
                 [r'Le calcul ' + calcul + ' ' + explication,
                  r'Dans l\'énoncé du club sans nombre de membres, il manque une donnée : on ne peut pas'
                  r' répondre.'],
                 'Que fait le calcul : prendre une part, réunir deux parts, ou chercher ce qui reste ?',
                 VARS_PB, COND_PB)


ajouter('M6-methode-quel-enonce-pour-un-calcul', modele(
    'Méthode : quel énoncé pour un calcul de fractions', N_FC, '6-138',
    [m6(CALC_FOIS, ENONCE_FOIS, [ENONCE_PLUS, ENONCE_RESTE, ENONCE_MANQUE],
        'prend une ' + '$' + P(r'\text{part}') + r'$ d\'un nombre : les $' + PQ + r'$ **de** ${{N}}$'
        r' membres.'),
     m6(CALC_PLUS, ENONCE_PLUS, [ENONCE_FOIS, ENONCE_RESTE, ENONCE_MANQUE],
        '$' + P(r'\text{réunit}') + r'$ deux parts d\'un même tout : ce que Léa lit le matin et le soir.'),
     m6(CALC_RESTE, ENONCE_RESTE, [ENONCE_FOIS, ENONCE_PLUS, ENONCE_MANQUE],
        r'cherche ce qui ' + '$' + P(r'\text{reste}') + r'$ du tout ($1$, le gâteau entier) quand on en'
        r' enlève une part.')],
    specs_choix(0, 'énoncé du produit', ['somme', 'reste', 'donnée manquante'],
                {'q': 4, 'p': 3, 'k': 7, 'N': 28, 'b': 5, 'm': 2, 'd': 10, 'a': 2, 'c': 1})
    + specs_choix(1, 'énoncé de la somme', ['produit', 'reste', 'donnée manquante'],
                  {'q': 4, 'p': 3, 'k': 7, 'N': 28, 'b': 5, 'm': 2, 'd': 10, 'a': 2, 'c': 1})
    + specs_choix(2, 'énoncé du reste', ['produit', 'somme', 'donnée manquante'],
                  {'q': 4, 'p': 3, 'k': 7, 'N': 28, 'b': 5, 'm': 2, 'd': 10, 'a': 2, 'c': 1}),
    "Choix de l'énoncé qui se résout par un calcul donné (×, +, 1 − a/b ; piège : une donnée manque),"
    " pour inventer des problèmes ; nombres tirés", delay=60))


# =============================================================================================
# G. Sens d'un pourcentage · Cours (6-105, 6-139)
# =============================================================================================

VERSO_C7 = [
    r'$p\,\%$ se lit « $p$ **pour cent** » : c\'est $\dfrac{p}{100}$, « $p$ **sur** $100$ ».',
    r'« $30\,\%$ des élèves sont demi-pensionnaires » : sur $100$ élèves, $' + P('30') + '$ le sont.',
    r'$100\,\%$, c\'est **le tout** ; $50\,\%$, **la moitié** ; $25\,\%$, **le quart** ; $10\,\%$,'
    r' **le dixième**.']
ajouter('C7-cours-carte-pourcentage', modele(
    'Cours : un pourcentage', N_DEF, '6-105',
    [carte_v(r'Que veut dire « $30\,\%$ des élèves sont demi-pensionnaires » ? Que valent $100\,\%$,'
             r' $50\,\%$, $25\,\%$ ?', VERSO_C7, 'Que veut dire « pour cent » ?')],
    [], "Carte de cours : p % = p/100, « p sur 100 », exemple des élèves, 100 % le tout, 50 % la moitié,"
    " 25 % le quart, 10 % le dixième", cours=True, carte=True))

ajouter('C8-cours-vrai-faux-pourcentage', modele(
    'Vrai ou faux : le sens d\'un pourcentage', N_DEF, '6-105',
    [vrai_faux('${{p}}' + PC + '$ des élèves d\'un collège sont demi-pensionnaires : cela veut dire que,'
               ' sur $100$ élèves, ${{p}}$ sont demi-pensionnaires.', True,
               [r'${{p}}' + PC + r'$, c\'est « ${{p}}$ ' + '$' + P(r'\text{sur } 100') + '$ » : sur $100$'
                r' élèves, ${{p}}$ sont demi-pensionnaires.'],
               'Que veut dire « pour cent » ?', [('p', '2..99')]),
     vrai_faux('$100' + PC + '$ des élèves de la classe ont rendu leur devoir : tous les élèves l\'ont'
               ' rendu.', True,
               [r'$100' + PC + r'$, c\'est $100$ sur $100$ : ' + '$' + P(r'\text{le tout}') + '$, tous les'
                r' élèves.'],
               'Combien d\'élèves sur $100$ ?'),
     vrai_faux(r'$50' + PC + r' = \dfrac{1}{50}$', False,
               [r'$50' + PC + r' = \dfrac{50}{100} = ' + P(r'\dfrac{1}{2}') + r'$ : c\'est la moitié.',
                r'$\dfrac{1}{50}$, c\'est $2' + PC + '$.'],
               'Écris $50\\,\\%$ comme une fraction sur $100$.')],
    specs_vf(0, True, {'p': 30}) + specs_vf(1, True) + specs_vf(2, False),
    "Vrai ou faux : p % = p sur 100 (p tiré), 100 % = le tout, 50 % n'est pas 1/50", cours=True))


# =============================================================================================
# H. Virgule, fraction, pourcentage · Cours et Méthodes (6-106)
# =============================================================================================

VERSO_C9 = [
    r'Un même nombre s\'écrit de plusieurs façons : $0{,}25 = \dfrac{25}{100} = \dfrac{1}{4} = 25' + PC
    + '$.',
    r'À connaître : $\dfrac{1}{2} = 0{,}5 = 50' + PC + r'$ ; $\dfrac{3}{4} = 0{,}75 = 75' + PC
    + r'$ ; $\dfrac{1}{10} = 0{,}1 = 10' + PC + r'$ ; $\dfrac{3}{2} = 1 + \dfrac{1}{2} = 1{,}5 = 150' + PC
    + '$.',
    r'Nombre mixte : $2 + \dfrac{3}{10} = 2{,}3$.',
    r'Pour écrire un nombre en pourcentage, on le **multiplie par $100$** : $0{,}07 = ' + P(r'7\,\%') + '$.']
ajouter('C9-cours-carte-ecritures-d-un-nombre', modele(
    'Cours : écriture à virgule, fraction, pourcentage', N_FF, '6-106',
    [carte_v(r'Écris $0{,}25$ sous forme de fraction et de pourcentage. Que valent $\dfrac{1}{2}$,'
             r' $\dfrac{3}{4}$ et $\dfrac{3}{2}$ ?', VERSO_C9,
             'Combien de centièmes dans $0{,}25$ ?')],
    [], "Carte de cours : 0,25 = 25/100 = 1/4 = 25 %, égalités à connaître, nombre mixte, × 100 pour"
    " écrire en pourcentage", cours=True, carte=True))

ajouter('C10-cours-vrai-faux-ecritures', modele(
    'Vrai ou faux : écritures d\'un nombre', N_FF, '6-106',
    [vrai_faux('$0{,}{{n}} = {{n}}' + PC + '$', False,
               [r'$0{,}{{n}} = \dfrac{{{n}}}{10} = \dfrac{{{eval:10*n}}}{100}$ : c\'est $'
                + P(r'{{eval:10*n}}\,\%') + '$.',
                r'${{n}}' + PC + r' = 0{,}0{{n}}$.'],
               'Combien de centièmes dans $0{,}{{n}}$ ?', [('n', '1..9')]),
     vrai_faux(r'$\dfrac{3}{4} = 0{,}75 = 75' + PC + '$', True,
               [r'$\dfrac{3}{4} = \dfrac{75}{100} = 0{,}75$, et $\dfrac{75}{100} = ' + P(r'75\,\%') + '$.'],
               'Écris $\\dfrac{3}{4}$ avec le dénominateur $100$.'),
     vrai_faux(r'${{a}} + \dfrac{{{b}}}{10} = {{a}}{,}{{b}}$', True,
               [r'$\dfrac{{{b}}}{10}$, ce sont ${{b}}$ dixièmes : le chiffre des dixièmes est ' + '$' + P('{{b}}')
                + '$.'],
               'Que vaut $\\dfrac{1}{10}$ en écriture à virgule ?', [('a', '1..9'), ('b', '1..9')])],
    specs_vf(0, False, {'n': 3}) + specs_vf(1, True) + specs_vf(2, True, {'a': 2, 'b': 3}),
    "Vrai ou faux : 0,n n'est pas n %, 3/4 = 0,75 = 75 %, a + b/10 = a,b (nombres tirés)", cours=True))

ajouter('M7-methode-fraction-en-pourcentage', modele(
    'Méthode : écrire une fraction en pourcentage', N_FF, '6-106',
    [choix('Pour écrire $' + F('{{a}}', '{{d}}') + '$ en pourcentage, que fait-on ?',
           'On écrit une fraction égale de dénominateur $100$',
           ['On écrit ${{a}}' + PC + '$', 'On calcule $100 \\div {{a}}$',
            'On ajoute $100$ au numérateur'],
           [r'$' + F('{{a}}', '{{d}}') + ' = ' + F(r'{{a}} \times {{eval:100/d}}', r'{{d}} \times {{eval:100/d}}')
            + ' = ' + F('{{eval:a*100/d}}', '100') + r'$, c\'est $' + P(r'{{eval:a*100/d}}\,\%') + '$.',
            r'Un pourcentage est une fraction **sur $100$** : le numérateur seul ne suffit pas, et on ne'
            r' change pas une fraction en ajoutant.'],
           'Que veut dire « pour cent » ?',
           [('d', '2|4|5|20|25|50'), ('a', '1..{{eval:d-1}}')])],
    specs_choix(0, 'dénominateur 100', ['a %', '100 ÷ a', '+ 100'], {'d': 4, 'a': 3}),
    "Choix de la démarche : fraction égale de dénominateur 100 (pièges : a %, 100 ÷ a, ajouter 100),"
    " nombres tirés", delay=45))

ajouter('M8-methode-decimal-en-pourcentage', modele(
    'Méthode : écrire un nombre décimal en pourcentage', N_FF, '6-106',
    [choix('Pour écrire $0{,}{{n}}$ en pourcentage, que fait-on ?',
           'On le multiplie par $100$',
           ['On le divise par $100$', 'On écrit $\\%$ juste après lui', 'On le multiplie par $10$'],
           [r'$0{,}{{n}} = \dfrac{{{n}}}{100}$, ce sont ${{n}}$ centièmes : on multiplie par $' + P('100')
            + r'$, $0{,}{{n}} = {{n}}' + PC + '$.',
            r'Diviser ou multiplier par $10$ donne un autre nombre ; écrire $0{,}{{n}}' + PC + r'$, c\'est'
            r' $100$ fois plus petit.'],
           'Combien de centièmes dans $0{,}{{n}}$ ?', [('n', '11..99')], ['mod(n,10)!=0'])],
    specs_choix(0, '× 100', ['÷ 100', '% après', '× 10'], {'n': 35}),
    "Choix de la démarche : multiplier par 100 (pièges : ÷ 100, % ajouté, × 10), nombre tiré", delay=45))


# =============================================================================================
# I. Appliquer un pourcentage · Cours et Méthodes (6-141)
# =============================================================================================

VERSO_C11 = [
    r'$p\,\%$ de $N$, c\'est $\dfrac{p}{100} \times N$ : $20\,\%$ de $30$ $= \dfrac{20}{100} \times 30 = 6$.',
    r'De tête : $50\,\%$, c\'est **la moitié** ; $25\,\%$, **le quart** ; $10\,\%$, **diviser par'
    r' $10$** ; $75\,\%$, **trois quarts**.',
    r'On peut **décomposer** : $60\,\%$ de $40$ $= 50\,\%$ de $40 + 10\,\%$ de $40 = 20 + 4 = ' + P('24')
    + '$.',
    r'Une réduction de $20\,\%$ sur $30~\text{€}$ : on retire $20\,\%$ de $30~\text{€}$, soit $6~\text{€}$ ;'
    r' on paie $24~\text{€}$.']
ajouter('C11-cours-carte-appliquer-un-pourcentage', modele(
    'Cours : appliquer un pourcentage', N_CALC, '6-141',
    [carte_v(r'Comment calcule-t-on $20\,\%$ de $30$ ? Et $60\,\%$ de $40$ de tête ?', VERSO_C11,
             'Que veut dire « pour cent » ?')],
    [], "Carte de cours : p % de N = p/100 × N, 50 / 25 / 10 / 75 % de tête, décomposer 60 % = 50 % +"
    " 10 %, réduction", cours=True, carte=True))

ajouter('C12-cours-vrai-faux-appliquer-un-pourcentage', modele(
    'Vrai ou faux : appliquer un pourcentage', N_CALC, '6-141',
    [vrai_faux('$10' + PC + '$ de ${{N}}$, c\'est ${{N}} \\div 10$.', True,
               [r'$10' + PC + r'$ de ${{N}}$ $= \dfrac{10}{100} \times {{N}} = \dfrac{1}{10} \times {{N}}'
                r' = {{N}} \div 10 = ' + P('{{eval:N/10;d}}') + '$.'],
               'Simplifie $\\dfrac{10}{100}$.', [('N', '20..400')]),
     vrai_faux('${{p}}' + PC + '$ de ${{N}}$, c\'est ${{N}} - {{p}}$.', False,
               [r'${{p}}' + PC + r'$ de ${{N}}$ $= \dfrac{{{p}}}{100} \times {{N}} = ' + P('{{eval:p*N/100}}')
                + r'$, pas ${{N}} - {{p}} = {{eval:N-p}}$.',
                r'On ne retranche pas le pourcentage : on prend ${{p}}$ parts sur $100$.'],
               'Que veut dire « ${{p}}$ pour cent » ?', [('p', '10|20|25|50'), ('N', '200|300|400|500')]),
     vrai_faux('Un jeu coûte ${{P}}' + EUR + '$. Avec une réduction de ${{p}}' + PC + '$, on le paie'
               ' ${{eval:P-p}}' + EUR + '$.', False,
               [r'La réduction est ${{p}}' + PC + r'$ **de** ${{P}}~\text{€}$ : $\dfrac{{{p}}}{100} \times'
                r' {{P}} = {{eval:p*P/100}}~\text{€}$.',
                r'On paie ${{P}} - {{eval:p*P/100}} = ' + P(r'{{eval:P-p*P/100}}~\text{€}') + '$, pas'
                r' ${{eval:P-p}}~\text{€}$.'],
               'Calcule d\'abord le montant de la réduction.', [('P', '20|40|60|80'), ('p', '10|20|25|50')])],
    specs_vf(0, True, {'N': 70}) + specs_vf(1, False, {'p': 20, 'N': 300})
    + specs_vf(2, False, {'P': 40, 'p': 25}),
    "Vrai ou faux : 10 % = ÷ 10, p % de N n'est pas N − p, une réduction de p % ne retire pas p €"
    " (nombres tirés)", cours=True))


def m9(pourcent, bonne, autres, explication):
    return choix('Pour calculer $' + pourcent + PC + '$ de ${{N}}$ de tête, quel calcul fait-on ?',
                 bonne, autres,
                 [explication,
                  r'On ne retranche pas le pourcentage, on ne divise ni ne multiplie par lui : $'
                  + pourcent + PC + r'$, c\'est $' + pourcent + '$ parts sur $100$.'],
                 'À quelle fraction simple correspond $' + pourcent + '\\,\\%$ ?', [('k', '5..40'),
                                                                                   ('N', 'eval:4*k')])


ajouter('M9-methode-pourcentage-de-tete', modele(
    'Méthode : calculer un pourcentage usuel de tête', N_CALC, '6-141',
    [m9('50', r'${{N}} \div 2$', [r'${{N}} - 50$', r'${{N}} \div 50$', r'${{N}} \times 50$'],
        r'$50\,\% = \dfrac{50}{100} = \dfrac{1}{2}$ : c\'est la moitié, ${{N}} ' + P(r'\div 2') + '$.'),
     m9('25', r'${{N}} \div 4$', [r'${{N}} - 25$', r'${{N}} \div 25$', r'${{N}} \times 25$'],
        r'$25\,\% = \dfrac{25}{100} = \dfrac{1}{4}$ : c\'est le quart, ${{N}} ' + P(r'\div 4') + '$.'),
     m9('75', r'$({{N}} \div 4) \times 3$', [r'${{N}} - 75$', r'${{N}} \div 75$', r'$({{N}} \div 3) \times 4$'],
        r'$75\,\% = \dfrac{75}{100} = \dfrac{3}{4}$ : trois quarts, $({{N}} \div 4) ' + P(r'\times 3') + '$.')],
    specs_choix(0, 'moitié', ['− 50', '÷ 50', '× 50'], {'k': 10, 'N': 40})
    + specs_choix(1, 'quart', ['− 25', '÷ 25', '× 25'], {'k': 10, 'N': 40})
    + specs_choix(2, 'trois quarts', ['− 75', '÷ 75', 'quart et tiers échangés'], {'k': 10, 'N': 40}),
    "Choix du calcul : 50 % = ÷ 2, 25 % = ÷ 4, 75 % = ÷ 4 × 3 (pièges : − p, ÷ p, × p), N tiré",
    delay=45))


# =============================================================================================
# J. Exprimer une proportion en pourcentage · Cours et Méthodes (6-140)
# =============================================================================================

VERSO_C13 = [
    r'La **proportion** d\'une partie dans un tout, c\'est $\dfrac{\text{partie}}{\text{tout}}$ :'
    r' $12$ élèves sur $50$, c\'est $\dfrac{12}{50}$.',
    r'Pour l\'écrire en pourcentage, on cherche une fraction égale **sur $100$** :'
    r' $\dfrac{12}{50} = \dfrac{24}{100} = ' + P(r'24\,\%') + '$.',
    r'Sur $200$ : on divise par $2$, $\dfrac{30}{200} = \dfrac{15}{100} = 15\,\%$.',
    r'Ce n\'est **pas** la partie suivie de $\%$ : $12$ sur $50$ n\'est pas $12\,\%$.']
ajouter('C13-cours-carte-proportion-en-pourcentage', modele(
    'Cours : exprimer une proportion en pourcentage', N_CALC, '6-140',
    [carte_v(r'Dans une classe de $50$ élèves, $12$ font du judo. Quel pourcentage des élèves font du'
             r' judo ? Comment le trouve-t-on ?', VERSO_C13, 'Écris la proportion comme une fraction.')],
    [], "Carte de cours : proportion = partie / tout, fraction égale sur 100, tout de 200, piège"
    " « 12 sur 50 = 12 % »", cours=True, carte=True))

ajouter('C14-cours-vrai-faux-proportion', modele(
    'Vrai ou faux : proportion et pourcentage', N_CALC, '6-140',
    [vrai_faux('${{a}}$ élèves sur ${{d}}$, c\'est ${{a}}' + PC + '$ des élèves.', False,
               [r'${{a}}$ sur ${{d}}$, c\'est $' + F('{{a}}', '{{d}}') + ' = '
                + F('{{eval:a*100/d}}', '100') + r'$, soit $' + P(r'{{eval:a*100/d}}\,\%') + '$.',
                r'${{a}}' + PC + r'$ voudrait dire ${{a}}$ sur $100$, or le tout n\'est pas $100$.'],
               'Le tout vaut-il $100$ ?', [('d', '20|25|50'), ('a', '2..{{eval:d-1}}')]),
     vrai_faux('$1$ sur $4$, c\'est $25' + PC + '$.', True,
               [r'$\dfrac{1}{4} = \dfrac{25}{100} = ' + P(r'25\,\%') + '$.'],
               'Écris $\\dfrac{1}{4}$ avec le dénominateur $100$.'),
     vrai_faux('${{eval:10*k}}$ sur $1\\,000$, c\'est ${{k}}' + PC + '$.', True,
               [r'$\dfrac{{{eval:10*k}}}{1\,000} = \dfrac{{{k}}}{100}$ (on divise par $10$) : c\'est $'
                + P(r'{{k}}\,\%') + '$.'],
               'Divise le numérateur et le dénominateur par $10$.', [('k', '1..99')])],
    specs_vf(0, False, {'d': 25, 'a': 15}) + specs_vf(1, True) + specs_vf(2, True, {'k': 37}),
    "Vrai ou faux : a sur d n'est pas a %, 1 sur 4 = 25 %, 10k sur 1 000 = k % (nombres tirés)", cours=True))

ajouter('M10-methode-proportion-en-pourcentage', modele(
    'Méthode : exprimer une proportion en pourcentage', N_CALC, '6-140',
    [choix('Dans une classe de ${{d}}$ élèves, ${{a}}$ font du judo. Pour exprimer cette proportion en'
           ' pourcentage, que fait-on ?',
           'On multiplie ${{a}}$ et ${{d}}$ par ${{eval:100/d}}$ pour avoir une fraction de dénominateur'
           ' $100$',
           ['On écrit ${{a}}' + PC + '$', 'On calcule ${{d}} - {{a}}$', 'On divise ${{a}}$ par $100$'],
           [r'La proportion est $' + F('{{a}}', '{{d}}') + r'$ ; on multiplie en haut et en bas par'
            r' ${{eval:100/d}}$ : $' + F('{{eval:a*100/d}}', '100') + ' = ' + P(r'{{eval:a*100/d}}\,\%')
            + '$.',
            r'${{a}}' + PC + r'$ voudrait dire ${{a}}$ sur $100$ ; ${{d}} - {{a}}$ compte les élèves qui ne'
            r' font pas de judo ; diviser par $100$ donne un autre nombre.'],
           'Écris la proportion comme une fraction.', [('d', '20|25|50'), ('a', '1..{{eval:d-1}}')])],
    specs_choix(0, 'dénominateur 100', ['a %', 'd − a', '÷ 100'], {'d': 25, 'a': 9}),
    "Choix de la démarche : fraction égale sur 100 (pièges : a %, d − a, ÷ 100), nombres tirés",
    delay=45))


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


for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)

