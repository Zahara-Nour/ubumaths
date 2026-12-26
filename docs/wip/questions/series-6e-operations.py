"""Écrit les 14 modèles neufs du chantier series-6e-operations (6e, « Prévoir avant de calculer :
opérations sur les décimaux ») dans scripts/questions/6e-series-operations/.

Phase 0 validée par David le 2026-12-13 : docs/wip/series-6e-operations-progress.md, section
« Lot des modèles : phase 0 », groupes A à I.

Formes (comme le lot series-6e-decimaux) :
- Cours : cartes à retourner (C1, C3, C5 : `courseCard`, modèles à part, non évaluables) et
  vrai/faux (C2, C4, C6 : `melanger: non`, Vrai = 0, Faux = 1), marqueur `courseQuestion`.
- Méthodes : choix simple de la démarche, sans calcul (case choix mélangée, la bonne proposition écrite
  en premier, index 0), ou étapes à ranger (M4 : `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
Un coup de pouce par variation, qui ne donne jamais la réponse. Aucune case à saisie : pas d'erreur
prévue à écrire (cases choix et ranger), les pièges sont les propositions fausses.

Rangement : chaque modèle sous le nœud de son point (relevé en prod le 2026-12-13).
Décimaux écrits avec un point dans `$…$` (rendus avec la virgule), espaces fines `\\,` dès 4 chiffres.

Usage : python3 docs/wip/questions/series-6e-operations.py scripts/questions/6e-series-operations
"""
import json
import os
import sys

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-tspe-vecteurs)
# ---------------------------------------------------------------------------------------------


def spec(desc, vi, answers, status, variables=None):
    return {'description': desc, 'variationIndex': vi,
            'variables': {k: str(v) for k, v in (variables or {}).items()},
            'answers': answers if isinstance(answers, list) else [answers],
            'expected': {'status': status}}


def modele(title, noeud, point, level, variations, specs, description, cours=False,
           carte=False, delay=30):
    options = {}
    if cours:
        options['courseQuestion'] = True
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['6'], 'level': level, 'delay': delay,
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




N_CALC = 'Nombres et calculs > Décimaux : calculs'
N_ADD = N_CALC + ' > addition'
N_SOUS = N_CALC + ' > soustraction'
N_MULT = N_CALC + ' > multiplication'
N_ARR = 'Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur'

PRIM = r'\textcolor{{{color:primary.0}}}'


def P(x):
    """Mise en valeur dans une formule : P('3.47') → \\textcolor{…}{3.47}."""
    return PRIM + '{' + x + '}'


# Ordre affiché des étapes à ranger (ranger-attendus.ts, specs à variables fixées).
ORDRE_M4 = ['3', '0', '1', '2']


# =============================================================================================
# A. Additionner et soustraire · Cours
# =============================================================================================

# C1 — carte, 6-114
VERSO_C1 = [
    r'On écrit les nombres en colonnes, **les virgules les unes sous les autres** : les chiffres de'
    r' même rang (unités sous unités, dixièmes sous dixièmes…) sont alignés.',
    r'On peut **ajouter des zéros à droite** de la partie décimale pour avoir autant de chiffres :'
    r' $15=15.0$, $15.2=15.20$.',
    r'On calcule de droite à gauche, avec les retenues, et la **virgule du résultat** se place sous'
    r' les autres : $12.7+3.85=' + P('16.55') + '$.']
ajouter('C1-cours-carte-poser-addition-soustraction', modele(
    'Cours : poser une addition ou une soustraction de nombres décimaux', N_ADD, '6-114', 1,
    [carte_v('Comment poser une addition ou une soustraction de nombres décimaux ?', VERSO_C1,
             'Pense au rang de chaque chiffre : unités, dixièmes, centièmes.'),
     carte_v('Pour poser $12.7+3.85$ ou $15-3.6$, que faut-il aligner ? Que faire quand un nombre a'
             ' moins de chiffres après la virgule ?', VERSO_C1,
             'Un zéro à droite de la partie décimale ne change pas le nombre.')],
    [], 'Carte de cours : virgules alignées, chiffres de même rang en colonne, zéros ajoutés à droite,'
    ' virgule du résultat', cours=True, carte=True))

# C2 — vrai ou faux, 6-198
H_C2 = 'Pense au rang de chaque chiffre : unités sous unités, dixièmes sous dixièmes.'
ajouter('C2-cours-vrai-faux-addition-soustraction', modele(
    'Cours : vrai ou faux sur l\'addition et la soustraction de décimaux', N_SOUS, '6-198', 1,
    [vrai_faux('Pour poser l\'addition $12.7+3.85$, on aligne les derniers chiffres des deux nombres.',
               False,
               [r'On aligne les **virgules** : le $7$ (dixièmes) de $12.7$ se place sous le $8$'
                r' (dixièmes) de $3.85$, pas sous le $5$ (centièmes).',
                r'$12.70+3.85=' + P('16.55') + '$.'], H_C2),
     vrai_faux('Pour calculer $15-3.6$, on peut écrire $15$ sous la forme $15.0$.', True,
               [r'$15$, c\'est $15$ unités et $0$ dixième : $15=15.0$. On pose alors $15.0-3.6='
                + P('11.4') + '$.'], H_C2),
     vrai_faux('${{a}}.{{b}}+{{c}}.{{d}}={{eval:a+c}}.{{eval:b+d}}$', False,
               [r'On n\'additionne pas les parties entières et les parties décimales à part :'
                r' ${{b}}$ dixièmes et ${{d}}$ dixièmes font ${{eval:b+d}}$ dixièmes, soit $1$ unité'
                r' et ${{eval:b+d-10}}$ dixièmes.',
                r'${{a}}.{{b}}+{{c}}.{{d}}=' + P('{{eval:(10*a+b+10*c+d)/10;d}}') + '$.'], H_C2,
               [('a', '1..8'), ('c', '1..8'), ('b', '2..9'), ('d', '2..9')], ['b+d>=11'])],
    specs_vf(0, False) + specs_vf(1, True) + specs_vf(2, False, {'a': 4, 'b': 5, 'c': 2, 'd': 8}),
    'Vrai ou faux : virgules alignées (pas les derniers chiffres), un entier écrit avec une virgule,'
    ' parties additionnées à part (nombres tirés)', cours=True, delay=30))


# =============================================================================================
# B. Additionner et soustraire · Méthodes
# =============================================================================================

# M1 — choix, 6-114
H_M1 = 'Cherche deux nombres dont les dixièmes font $10$ dixièmes ensemble.'
ajouter('M1-methode-regrouper-somme-entiere', modele(
    'Méthode : choisir les termes à regrouper dans une somme de décimaux', N_ADD, '6-114', 1,
    [choix('Pour calculer ${{a}}.{{b}}+{{c}}.{{d}}+{{f}}.{{eval:10-b}}$ astucieusement, quels'
           ' nombres regrouper d\'abord ?',
           '${{a}}.{{b}}$ et ${{f}}.{{eval:10-b}}$',
           ['${{a}}.{{b}}$ et ${{c}}.{{d}}$, les deux premiers',
            '${{c}}.{{d}}$ et ${{f}}.{{eval:10-b}}$, les deux derniers'],
           [r'${{b}}$ dixièmes et ${{eval:10-b}}$ dixièmes font $10$ dixièmes, soit $1$ unité :'
            r' ${{a}}.{{b}}+{{f}}.{{eval:10-b}}=' + P('{{eval:a+f+1}}') + '$, un entier.',
            r'Il reste à calculer ${{eval:a+f+1}}+{{c}}.{{d}}={{eval:a+f+1+c}}.{{d}}$.'], H_M1,
           [('a', '1..9'), ('b', '1..9'), ('c', '1..9'), ('d', '1..9'), ('f', '1..9')],
           ['b!=5', 'd!=b', 'b+d!=10']),
     choix('Pour calculer ${{a}}.{{b}}+{{c}}.{{d}}+{{g}}.{{eval:10-d}}+{{f}}.{{eval:10-b}}$'
           ' astucieusement, comment regrouper les nombres ?',
           '${{a}}.{{b}}$ avec ${{f}}.{{eval:10-b}}$, et ${{c}}.{{d}}$ avec ${{g}}.{{eval:10-d}}$',
           ['${{a}}.{{b}}$ avec ${{c}}.{{d}}$, et ${{g}}.{{eval:10-d}}$ avec ${{f}}.{{eval:10-b}}$',
            '${{a}}.{{b}}$ avec ${{g}}.{{eval:10-d}}$, et ${{c}}.{{d}}$ avec ${{f}}.{{eval:10-b}}$'],
           [r'On regroupe les nombres dont les dixièmes font $10$ dixièmes ensemble.',
            r'${{a}}.{{b}}+{{f}}.{{eval:10-b}}={{eval:a+f+1}}$ et ${{c}}.{{d}}+{{g}}.{{eval:10-d}}'
            r'={{eval:c+g+1}}$, donc la somme vaut $' + P('{{eval:a+f+c+g+2}}') + '$.'], H_M1,
           [('a', '1..9'), ('b', '1..9'), ('c', '1..9'), ('d', '1..9'), ('f', '1..9'),
            ('g', '1..9')], ['b!=5', 'd!=5', 'b!=d', 'b+d!=10'])],
    specs_choix(0, 'les deux dont la somme est entière', ['les deux premiers', 'les deux derniers'],
                {'a': 3, 'b': 7, 'c': 5, 'd': 8, 'f': 6})
    + specs_choix(1, 'deux paires entières', ['dans l\'ordre', 'paires croisées'],
                  {'a': 3, 'b': 7, 'c': 5, 'd': 4, 'f': 2, 'g': 1}),
    'Choix de la démarche : regrouper les termes dont la somme est un entier (3 et 4 termes, nombres'
    ' tirés ; pièges : les deux premiers, les deux derniers, paires croisées)', delay=45))

# M2 — choix, 6-198
H_M2 = '$1.9$, c\'est $2$ moins $0.1$.'
ajouter('M2-methode-compenser-1-9', modele(
    'Méthode : ajouter ou soustraire 1,9 de tête en compensant', N_SOUS, '6-198', 1,
    [choix('Pour calculer ${{a}}.{{b}}+1.9$ de tête, que faire ?',
           'Ajouter $2$, puis retirer $0.1$',
           ['Ajouter $2$, puis ajouter $0.1$', 'Ajouter $1$, puis ajouter $9$',
            'Ajouter $2$, puis retirer $1$'],
           [r'$1.9=2-0.1$ : ajouter $1.9$, c\'est ajouter $2$ puis retirer $0.1$, qu\'on a ajouté en'
            r' trop.',
            r'${{a}}.{{b}}+2={{eval:a+2}}.{{b}}$, puis ${{eval:a+2}}.{{b}}-0.1=' + P(
                '{{eval:(10*a+b+19)/10;d}}') + '$.'], H_M2,
           [('a', '11..89'), ('b', '2..9')]),
     choix('Pour calculer ${{a}}.{{b}}-1.9$ de tête, que faire ?',
           'Retirer $2$, puis ajouter $0.1$',
           ['Retirer $2$, puis retirer $0.1$', 'Retirer $1$, puis retirer $9$',
            'Retirer $2$, puis ajouter $1$'],
           [r'$1.9=2-0.1$ : retirer $1.9$, c\'est retirer $2$ puis rajouter $0.1$, qu\'on a retiré en'
            r' trop.',
            r'${{a}}.{{b}}-2={{eval:a-2}}.{{b}}$, puis ${{eval:a-2}}.{{b}}+0.1=' + P(
                '{{eval:(10*a+b-19)/10;d}}') + '$.'], H_M2,
           [('a', '11..89'), ('b', '0..8')])],
    specs_choix(0, 'ajouter 2 puis retirer 0,1', ['+2 puis +0,1', '+1 puis +9', '+2 puis −1'],
                {'a': 24, 'b': 6})
    + specs_choix(1, 'retirer 2 puis ajouter 0,1', ['−2 puis −0,1', '−1 puis −9', '−2 puis +1'],
                  {'a': 24, 'b': 6}),
    'Choix de la démarche : + 1,9 et − 1,9 de tête par compensation (± 2 puis ∓ 0,1 ; pièges : sens'
    ' de la compensation, 1 puis 9)', delay=45))


# =============================================================================================
# C. Multiplier par 0,1 ; 0,01 ; 0,001 · Cours
# =============================================================================================

# C3 — carte, 6-116
VERSO_C3 = [
    r'Multiplier par $0.1$, c\'est **diviser par $10$** ; par $0.01$, diviser par $100$ ; par'
    r' $0.001$, diviser par $1\,000$.',
    r'Dans le tableau des rangs, **chaque chiffre recule** de $1$, $2$ ou $3$ rangs vers la droite :'
    r' $45.6\times0.01=' + P('0.456') + '$ (le $4$ des dizaines devient le $4$ des dixièmes).',
    r'Le résultat est **plus petit** que le nombre de départ.']
ajouter('C3-cours-carte-multiplier-par-0-1', modele(
    'Cours : multiplier par 0,1 ; 0,01 ; 0,001', N_CALC, '6-116', 1,
    [carte_v('Que fait-on quand on multiplie un nombre par $0.1$ ? par $0.01$ ? par $0.001$ ?',
             VERSO_C3, 'Pense à ce que vaut $0.1$ : un dixième.'),
     carte_v('Que devient chaque chiffre de $45.6$ quand on calcule $45.6\\times0.01$ ?', VERSO_C3,
             'Multiplier par $0.01$, c\'est prendre un centième du nombre.')],
    [], 'Carte de cours : multiplier par 0,1 ; 0,01 ; 0,001, c\'est diviser par 10 ; 100 ; 1 000, les'
    ' chiffres reculent de rang', cours=True, carte=True))

# C4 — vrai ou faux, 6-115
H_C4 = 'Multiplier par $0.1$, c\'est diviser par $10$.'
ajouter('C4-cours-vrai-faux-multiplier-par-0-1', modele(
    'Cours : vrai ou faux sur la multiplication par 0,1 ; 0,01 ; 0,001', N_MULT, '6-115', 1,
    [vrai_faux('Multiplier un nombre (non nul) par $0.1$ le rend plus grand.', False,
               [r'Multiplier par $0.1$, c\'est diviser par $10$ : le résultat est **plus petit**.'
                r' Par exemple, $8\times0.1=' + P('0.8') + '$.'], H_C4),
     vrai_faux('${{n}}\\times0.01={{eval:n/100;d}}$', True,
               [r'Multiplier par $0.01$, c\'est diviser par $100$ : chaque chiffre recule de $2$'
                r' rangs. ${{n}}\times0.01=' + P('{{eval:n/100;d}}') + '$.'], H_C4,
               [('n', '12..98')], ['mod(n,10)!=0']),
     vrai_faux('${{a}}.{{b}}\\times0.1={{a}}.0{{b}}$', False,
               [r'Multiplier par $0.1$, c\'est diviser par $10$ : **chaque chiffre** recule d\'un'
                r' rang, le ${{a}}$ des unités devient le ${{a}}$ des dixièmes.',
                r'${{a}}.{{b}}\times0.1=' + P('0.{{a}}{{b}}') + '$.'], H_C4,
               [('a', '2..9'), ('b', '1..9')])],
    specs_vf(0, False) + specs_vf(1, True, {'n': 45}) + specs_vf(2, False, {'a': 3, 'b': 2}),
    'Vrai ou faux : × 0,1 rend plus petit, × 0,01 d\'un entier, × 0,1 ne fait pas qu\'insérer un zéro'
    ' (nombres tirés)', cours=True, delay=30))


# =============================================================================================
# D. Multiplier par 0,1 ; 0,01 ; 0,001 · Méthodes
# =============================================================================================

# M3 — choix, 6-115
H_M3 = 'Multiplier par $0.01$, c\'est prendre un centième du nombre.'
ajouter('M3-methode-multiplier-par-0-01', modele(
    'Méthode : multiplier un décimal par 0,01 ou par 0,001', N_MULT, '6-115', 1,
    [choix('Pour calculer ${{a}}.{{b}}\\times0.01$, que faire ?',
           'Reculer chaque chiffre de $2$ rangs, comme pour diviser par $100$',
           ['Avancer chaque chiffre de $2$ rangs, comme pour multiplier par $100$',
            'Écrire deux zéros à la fin du nombre', 'Écrire $0.01$ devant le nombre'],
           [r'Multiplier par $0.01$, c\'est **diviser par $100$** : le résultat est plus petit.',
            r'Chaque chiffre recule de $2$ rangs : ${{a}}.{{b}}\times0.01=' + P(
                '{{eval:(10*a+b)/1000;d}}') + '$.'], H_M3,
           [('a', '11..99'), ('b', '1..9')]),
     choix('Pour calculer ${{a}}.{{b}}\\times0.001$, que faire ?',
           'Reculer chaque chiffre de $3$ rangs, comme pour diviser par $1\\,000$',
           ['Avancer chaque chiffre de $3$ rangs, comme pour multiplier par $1\\,000$',
            'Écrire trois zéros à la fin du nombre', 'Écrire $0.001$ devant le nombre'],
           [r'Multiplier par $0.001$, c\'est **diviser par $1\,000$** : le résultat est plus petit.',
            r'Chaque chiffre recule de $3$ rangs : ${{a}}.{{b}}\times0.001=' + P(
                '{{eval:(10*a+b)/10000;d}}') + '$.'], 'Multiplier par $0.001$, c\'est prendre un'
           ' millième du nombre.', [('a', '101..999'), ('b', '1..9')])],
    specs_choix(0, 'reculer de 2 rangs', ['avancer', 'deux zéros', '0,01 devant'],
                {'a': 34, 'b': 5})
    + specs_choix(1, 'reculer de 3 rangs', ['avancer', 'trois zéros', '0,001 devant'],
                  {'a': 345, 'b': 6}),
    'Choix de la démarche : × 0,01 et × 0,001, les chiffres reculent de 2 ou 3 rangs (pièges :'
    ' avancer, ajouter des zéros, écrire 0,01 devant)', delay=45))


# =============================================================================================
# E. Produit de deux décimaux · Cours
# =============================================================================================

# C5 — carte, 6-118
VERSO_C5 = [
    r'On **multiplie sans les virgules**, comme deux entiers : $23\times14=322$.',
    r'Le produit a **autant de chiffres après la virgule que les deux facteurs ensemble** : $2.3$ en'
    r' a $1$, $1.4$ en a $1$, donc $2.3\times1.4=' + P('3.22') + '$. On n\'aligne pas les virgules.',
    r'C\'est l\'aire, en $\text{m}^2$, d\'un rectangle de $2.3~\text{m}$ sur $1.4~\text{m}$.'
    r' On contrôle avec un ordre de grandeur : $2\times1=2$, proche de $3.22$.']
ajouter('C5-cours-carte-produit-de-decimaux', modele(
    'Cours : multiplier deux nombres décimaux', N_MULT, '6-118', 1,
    [carte_v('Comment calcule-t-on le produit de deux nombres décimaux, par exemple $2.3\\times1.4$ ?',
             VERSO_C5, 'Commence par oublier les virgules.'),
     carte_v('Combien le produit $2.3\\times1.4$ a-t-il de chiffres après la virgule ? Pourquoi ?',
             VERSO_C5, 'Compte les chiffres après la virgule de chaque facteur.')],
    [], 'Carte de cours : multiplier sans les virgules, nombre de décimales du produit, lien avec'
    ' l\'aire d\'un rectangle, contrôle par un ordre de grandeur', cours=True, carte=True))

# C6 — vrai ou faux, 6-117
H_C6 = 'Pense à l\'aire d\'un rectangle, ou compte les chiffres après la virgule.'
ajouter('C6-cours-vrai-faux-produit-de-decimaux', modele(
    'Cours : vrai ou faux sur le produit de deux décimaux', N_MULT, '6-117', 1,
    [vrai_faux('Un produit est toujours plus grand que chacun de ses facteurs.', False,
               [r'Multiplier par un nombre plus petit que $1$ donne un résultat plus petit :'
                r' $8\times0.5=' + P('4') + r'$, et $4<8$.',
                r'La multiplication n\'est pas seulement une addition répétée.'], H_C6),
     vrai_faux('$0.{{a}}\\times0.{{b}}=0.{{eval:a*b}}$', False,
               [r'${{a}}\times{{b}}={{eval:a*b}}$, et le produit a $1+1=2$ chiffres après la virgule.',
                r'$0.{{a}}\times0.{{b}}=' + P('{{eval:a*b/100;d}}') + '$.'], H_C6,
               [('a', '2..4'), ('b', '2..4')]),
     vrai_faux('${{a}}.5\\times{{n}}={{n}}\\times{{a}}.5$', True,
               [r'On peut changer l\'ordre des facteurs d\'un produit : le résultat ne change pas.',
                r'Les deux valent $' + P('{{eval:(10*a+5)*n/10;d}}') + '$ : c\'est l\'aire d\'un'
                r' rectangle de ${{a}}.5$ sur ${{n}}$, tourné d\'un quart de tour.'], H_C6,
               [('a', '1..9'), ('n', '2..9')]),
     vrai_faux('Pour poser la multiplication $3.2\\times1.5$, on aligne les virgules.', False,
               [r'On pose $32\times15$ **sans s\'occuper des virgules**, aligné à droite :'
                r' $32\times15=480$.',
                r'On place ensuite la virgule : $1+1=2$ chiffres après la virgule, $3.2\times1.5='
                + P('4.8') + '$.'], H_C6)],
    specs_vf(0, False) + specs_vf(1, False, {'a': 2, 'b': 3}) + specs_vf(2, True, {'a': 2, 'n': 4})
    + specs_vf(3, False),
    'Vrai ou faux : un produit n\'agrandit pas toujours, 0,2 × 0,3, ordre des facteurs, ne pas aligner'
    ' les virgules (nombres tirés)', cours=True, delay=30))


# =============================================================================================
# F. Produit de deux décimaux · Méthodes
# =============================================================================================

# M4 — étapes à ranger, 6-118
ajouter('M4-methode-etapes-produit-de-decimaux', modele(
    'Méthode : les étapes du calcul d\'un produit de deux décimaux', N_MULT, '6-118', 2,
    [ranger('Pour calculer $2.4\\times1.35$, range les étapes dans l\'ordre.',
            ['Calculer $24\\times135=3\\,240$, sans les virgules.',
             'Compter les chiffres après la virgule des deux facteurs : $1+2=3$.',
             'Placer la virgule : $3.240$, soit $3.24$.',
             'Contrôler avec un ordre de grandeur : $2\\times1=2$, proche de $3.24$.'],
            [r'On multiplie d\'abord **sans les virgules** : $24\times135=3\,240$.',
             r'$2.4$ a $1$ chiffre après la virgule, $1.35$ en a $2$ : le produit en a $3$, donc'
             r' $2.4\times1.35=' + P('3.24') + '$.',
             r'Pour finir, on vérifie que le résultat est vraisemblable : $2\times1=2$.'],
            'Commence par le calcul sans les virgules ; le contrôle vient à la fin.')],
    specs_ranger(0, ORDRE_M4),
    'Étapes à ranger : calculer 2,4 × 1,35 (produit sans virgule, compter les décimales, placer la'
    ' virgule, contrôler par un ordre de grandeur)', delay=60))


# =============================================================================================
# G. Calculer astucieusement · Méthodes
# =============================================================================================

# M5 — choix, 6-118
H_M5 = 'Cherche deux facteurs dont le produit est un nombre rond.'
GROUPES_M5 = [('0.5', '2', '1'), ('0.25', '4', '1'), ('2.5', '4', '10')]
VARIATIONS_M5 = []
for g, h, r in GROUPES_M5:
    VARIATIONS_M5.append(choix(
        'Pour calculer $' + g + r'\times{{a}}.{{b}}\times' + h + '$ astucieusement, que faire'
        ' d\'abord ?',
        'Calculer $' + g + r'\times' + h + '=' + r + '$',
        ['Calculer $' + g + r'\times{{a}}.{{b}}$, de gauche à droite',
         r'Calculer ${{a}}.{{b}}\times' + h + '$',
         'Poser la multiplication $' + g + r'\times{{a}}.{{b}}$'],
        [r'On peut changer l\'ordre des facteurs et les regrouper comme on veut.',
         '$' + g + r'\times' + h + '=' + r + r'$, donc $' + g + r'\times{{a}}.{{b}}\times' + h + '='
         + r + r'\times{{a}}.{{b}}=' + P('{{eval:(10*a+b)*' + r + '/10;d}}') + '$.'], H_M5,
        [('a', '2..9'), ('b', '1..9')], ['10*a+b!=25']))
ajouter('M5-methode-regrouper-facteurs', modele(
    'Méthode : choisir les facteurs à regrouper dans un produit', N_MULT, '6-118', 1,
    VARIATIONS_M5,
    specs_choix(0, '0,5 × 2 d\'abord', ['gauche à droite', 'a × 2', 'poser'], {'a': 7, 'b': 3})
    + specs_choix(1, '0,25 × 4 d\'abord', ['gauche à droite', 'a × 4', 'poser'], {'a': 7, 'b': 3})
    + specs_choix(2, '2,5 × 4 d\'abord', ['gauche à droite', 'a × 4', 'poser'], {'a': 7, 'b': 3}),
    'Choix de la démarche : regrouper 0,5 × 2, 0,25 × 4, 2,5 × 4 dans un produit de trois facteurs'
    ' (pièges : de gauche à droite, l\'autre paire, poser)', delay=45))


# =============================================================================================
# H. Ordres de grandeur · Méthodes
# =============================================================================================

# Nombres de M6 et M7 : x = X/10 (X = 100 m − 10 k + b, proche de 10 m) ; y = Y/10 (Y = 10 c + d,
# proche de c).
VAR_OG = [('m', '2..9'), ('k', '1..3'), ('b', '1..9'), ('c', '3..9'), ('d', '1..3'),
          ('X', 'eval:100*m-10*k+b'), ('Y', 'eval:10*c+d'), ('x', 'eval:X/10;d'),
          ('y', 'eval:Y/10;d'), ('P', 'eval:X*Y')]
H_OG = 'Remplace chaque nombre par un nombre rond proche, facile à calculer de tête.'

# M6 — choix, 6-119
ajouter('M6-methode-calcul-de-controle', modele(
    'Méthode : choisir le calcul qui donne un ordre de grandeur', N_ARR, '6-119', 1,
    [choix('Pour contrôler le résultat de ${{x}}\\times{{y}}$ par un ordre de grandeur, par quel'
           ' calcul le remplacer ?',
           '${{eval:10*m}}\\times{{c}}$',
           ['${{eval:10*m-10}}\\times{{c}}$', '${{X}}\\times{{Y}}$',
            '${{eval:10*m-k}}\\times{{y}}$'],
           [r'${{x}}$ est proche de ${{eval:10*m}}$ et ${{y}}$ est proche de ${{c}}$.',
            r'Ordre de grandeur : $' + P('{{eval:10*m}}\\times{{c}}') + '={{eval:10*m*c}}$.'
            r' ${{X}}\times{{Y}}$ oublie les virgules ; ${{eval:10*m-k}}\times{{y}}$ reste difficile'
            r' à calculer de tête.'], H_OG, VAR_OG),
     choix('Pour contrôler le résultat de ${{x}}+{{y}}$ par un ordre de grandeur, par quel calcul le'
           ' remplacer ?',
           '${{eval:10*m}}+{{c}}$',
           ['${{eval:10*m-10}}+{{c}}$', '${{X}}+{{Y}}$', '${{eval:10*m}}\\times{{c}}$'],
           [r'${{x}}$ est proche de ${{eval:10*m}}$ et ${{y}}$ est proche de ${{c}}$.',
            r'Ordre de grandeur : $' + P('{{eval:10*m}}+{{c}}') + '={{eval:10*m+c}}$. On garde'
            r' l\'opération : une somme reste une somme.'], H_OG, VAR_OG)],
    specs_choix(0, '40 × 5', ['30 × 5', 'sans virgules', 'pas arrondi'],
                {'m': 4, 'k': 2, 'b': 7, 'c': 5, 'd': 2})
    + specs_choix(1, '40 + 5', ['30 + 5', 'sans virgules', 'opération changée'],
                  {'m': 4, 'k': 2, 'b': 7, 'c': 5, 'd': 2}),
    'Choix de la démarche : remplacer 38,7 × 5,2 par 40 × 5, 38,7 + 5,2 par 40 + 5 (nombres tirés ;'
    ' pièges : mauvais arrondi, virgules oubliées, nombre gardé, opération changée)', delay=45))

# M7 — choix, 6-119
ajouter('M7-methode-resultat-vraisemblable', modele(
    'Méthode : juger un résultat avec un ordre de grandeur', N_ARR, '6-119', 2,
    [choix('Léo calcule ${{x}}\\times{{y}}$ et trouve ${{eval:P/1000;d}}$. Que penser de son'
           ' résultat ?',
           'Il est faux : le produit est proche de ${{eval:10*m}}\\times{{c}}={{eval:10*m*c}}$',
           ['Il est juste : il a bien $3$ chiffres après la virgule',
            'Il est juste : les chiffres sont les bons',
            'On ne peut pas savoir sans poser la multiplication'],
           [r'Ordre de grandeur : ${{x}}\approx{{eval:10*m}}$ et ${{y}}\approx{{c}}$, donc le'
            r' produit est proche de ${{eval:10*m*c}}$.',
            r'${{eval:P/1000;d}}$ en est très loin : la virgule est mal placée. En fait'
            r' ${{x}}\times{{y}}=' + P('{{eval:P/100;d}}') + '$ ($1+1=2$ chiffres après la virgule).'],
           H_OG, VAR_OG, ['mod(P,10)!=0']),
     choix('Léo calcule ${{x}}\\times{{y}}$ et trouve ${{eval:P/100;d}}$. Que penser de son'
           ' résultat ?',
           'Il est vraisemblable : le produit est proche de ${{eval:10*m}}\\times{{c}}={{eval:10*m*c}}$',
           ['Il est faux : un produit de décimaux est plus petit que ses facteurs',
            'Il est faux : il devrait avoir $3$ chiffres après la virgule',
            'On ne peut pas savoir sans poser la multiplication'],
           [r'Ordre de grandeur : ${{x}}\approx{{eval:10*m}}$ et ${{y}}\approx{{c}}$, donc le'
            r' produit est proche de ${{eval:10*m*c}}$.',
            r'${{eval:P/100;d}}$ en est proche : le résultat est $' + PRIM + r'{\text{vraisemblable}}$.'
            r' Il a bien $1+1=2$ chiffres après la virgule.'],
           H_OG, VAR_OG, ['mod(P,10)!=0'])],
    specs_choix(0, 'faux, ordre de grandeur', ['3 décimales', 'bons chiffres', 'impossible à savoir'],
                {'m': 4, 'k': 2, 'b': 7, 'c': 5, 'd': 2})
    + specs_choix(1, 'vraisemblable', ['plus petit', '3 décimales', 'impossible à savoir'],
                  {'m': 4, 'k': 2, 'b': 7, 'c': 5, 'd': 2}),
    'Choix : juger 38,7 × 5,2 = 20,124 (faux) ou 201,24 (vraisemblable) avec l\'ordre de grandeur'
    ' 40 × 5 (nombres tirés)', delay=45))


# =============================================================================================
# I. Résoudre des problèmes · Méthodes
# =============================================================================================

# M8 — choix, 6-120
H_M8 = 'Que ferais-tu avec des nombres entiers : $3~\\text{€}$ le kilogramme, $2~\\text{kg}$ ?'
ajouter('M8-methode-choisir-l-operation', modele(
    'Méthode : choisir l\'opération dans un problème de produit de décimaux', N_MULT, '6-120', 2,
    [choix('Le kilogramme de pommes coûte $3.2~\\text{€}$. Léa achète $1.5~\\text{kg}$ de pommes.'
           ' Pour trouver le prix qu\'elle paie, que calcule-t-on ?',
           '$3.2\\times1.5$', ['$3.2+1.5$', '$3.2\\div1.5$', '$3.2-1.5$'],
           [r'Avec des entiers : $2~\text{kg}$ à $3~\text{€}$ le kilogramme coûtent $3\times2$.',
            r'C\'est la même opération avec des décimaux : on calcule $' + P('3.2\\times1.5')
            + r'$.'], H_M8),
     choix('Un tapis rectangulaire mesure $2.4~\\text{m}$ sur $1.6~\\text{m}$. Pour trouver son aire,'
           ' que calcule-t-on ?',
           '$2.4\\times1.6$', ['$2.4+1.6$', '$2\\times(2.4+1.6)$', '$2.4\\div1.6$'],
           [r'L\'aire d\'un rectangle est le produit de sa longueur par sa largeur, même quand elles'
            r' sont décimales : $' + P('2.4\\times1.6') + r'$.',
            r'$2\times(2.4+1.6)$ est son **périmètre**, pas son aire.'],
           'L\'aire d\'un rectangle de $3~\\text{m}$ sur $2~\\text{m}$ est $3\\times2$.'),
     choix('Le jus d\'orange coûte $2.5~\\text{€}$ le litre. Inès en achète $0.8~\\text{L}$. Pour'
           ' trouver le prix qu\'elle paie, que calcule-t-on ?',
           '$2.5\\times0.8$',
           ['$2.5\\div0.8$, car elle achète moins d\'un litre', '$2.5-0.8$', '$2.5+0.8$'],
           [r'Avec des entiers : $3~\text{L}$ à $2~\text{€}$ le litre coûtent $2\times3$. On garde la'
            r' même opération : $' + P('2.5\\times0.8') + '$.',
            r'Le résultat sera plus petit que $2.5$, parce qu\'on multiplie par un nombre plus petit'
            r' que $1$ : multiplier n\'agrandit pas toujours.'],
           'Que ferais-tu pour $3~\\text{L}$ à $2~\\text{€}$ le litre ?')],
    specs_choix(0, 'prix × masse', ['somme', 'quotient', 'différence'])
    + specs_choix(1, 'longueur × largeur', ['somme', 'périmètre', 'quotient'])
    + specs_choix(2, 'prix × volume < 1', ['quotient', 'différence', 'somme']),
    'Choix de l\'opération : prix au kilogramme × masse, aire d\'un rectangle, prix au litre × volume'
    ' inférieur à 1 L (pièges : +, −, ÷, périmètre)', delay=45))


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
