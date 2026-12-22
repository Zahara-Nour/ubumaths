"""Écrit les 20 modèles neufs du chantier series-6e-fractions (6e, « Mesurer ce qui ne tombe pas juste : les
fractions ») dans scripts/questions/6e-series-fractions/.

Phase 0 validée par David le 2026-12-14 : docs/archive/wip/series-6e-fractions-progress.md, section
« Lot des modèles : phase 0 », groupes A à F.

Formes (comme les lots series-6e-*) :
- Cours : cartes à retourner (C1, C3, C6, C8 : `courseCard`, modèles à part, non évaluables) et
  vrai/faux (C2, C4, C5, C7, C9 : `melanger: non`, Vrai = 0, Faux = 1), marqueur `courseQuestion`.
- Méthodes : choix simple de la démarche, sans calcul (case choix mélangée, la bonne proposition écrite
  en premier, index 0), ou étapes à ranger (M4 : `signe: aucun`, ordre affiché relevé par
  scripts/questions/ranger-attendus.ts).
- P1, A1 : cases à saisie, trois erreurs prévues par case, avec leur message.
Un coup de pouce par variation, qui ne donne jamais la réponse.

Rangement : chaque modèle sous le nœud de son point (relevé en prod le 2026-12-13).
Décimaux écrits avec un point dans `$…$` (rendus avec la virgule).

Usage : python3 docs/wip/questions/series-6e-fractions.py scripts/questions/6e-series-fractions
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


def saisie(enonce, attendu, erreurs, steps, hint, variables=None, conditions=None, forme_fraction=False):
    """Case à saisie ; erreurs = [(réponse, message, étiquette)]."""
    blank = {'expectedAnswer': attendu,
             'expectedErrors': [{'label': l, 'answer': a, 'message': m} for a, m, l in erreurs]}
    if forme_fraction:
        blank['requiredForm'] = {'pattern': 'u:integer / w:integer'}
    return tirage({'statement': enonce, 'variables': [], 'conditions': [], 'blanks': [blank],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def specs_saisie(vi, juste, erreurs, variables):
    """juste = réponse d'élève ; erreurs = [(réponse d'élève, message)]."""
    out = [spec('Réponse juste : ' + juste, vi, juste, 'correct', variables)]
    for rep, msg in erreurs:
        s = spec('Erreur prévue : ' + rep, vi, rep, 'incorrect', variables)
        s['expected']['expectedErrorMessage'] = msg
        out.append(s)
    return out


def fr(n, d):
    return '\\frac{' + str(n) + '}{' + str(d) + '}'


N_DEF = 'Nombres et calculs > Fractions : sens et écritures > définition'
N_DEC = 'Nombres et calculs > Fractions : sens et écritures > forme décimale'
N_ARR = 'Nombres et calculs > Décimaux : numération > arrondis et ordres de grandeur'
N_DRO = 'Nombres et calculs > Fractions : sens et écritures > droite graduée'
N_EGA = 'Nombres et calculs > Fractions : sens et écritures > égalité de fractions'
N_ORD = 'Nombres et calculs > Fractions : sens et écritures > ordre'

PRIM = r'\textcolor{{{color:primary.0}}}'


def P(x):
    return PRIM + '{' + x + '}'


F_AB = r'\frac{{{a}}}{{{b}}}'

# Ordre affiché des étapes à ranger de M4 (ranger-attendus.ts, specs à variables fixées).
ORDRE_M4 = {0: ['3', '0', '1', '2'], 1: ['3', '0', '1', '2']}


# =============================================================================================
# A. Fraction et division
# =============================================================================================

VERSO_C1 = [
    r'La fraction $\frac{a}{b}$ est le **quotient** de $a$ par $b$ : $\frac{a}{b}=a\div b$.',
    r'C\'est le nombre qui, **multiplié par $b$, donne $a$** : $4\times' + P(r'\frac{3}{4}') + r'=3$.',
    r'$\frac{3}{4}$, ce sont $3$ quarts d\'unité, mais aussi **le quart de $3$** : on partage $3$ unités'
    r' en $4$ parts égales.',
    r'$\frac{7}{4}=7\div4=' + P('1.75') + r'$ : une fraction peut être plus grande que $1$.']
ajouter('C1-cours-carte-fraction-quotient', modele(
    'Cours : la fraction, un quotient', N_DEF, '6-126', 1,
    [carte_v('Que veut dire l\'écriture $\\frac{3}{4}$, en 6e ? Quel lien avec la division ?', VERSO_C1,
             'Pense à la division $3\\div4$.'),
     carte_v('Quel nombre, multiplié par $4$, donne $3$ ?', VERSO_C1,
             'Ce nombre n\'est pas entier : c\'est un quotient.')],
    [], 'Carte de cours : a/b = a ÷ b, b × a/b = a, 3/4 est le quart de 3, une fraction peut dépasser 1',
    cours=True, carte=True))

H_C2 = 'Une fraction est un quotient : le numérateur est divisé par le dénominateur.'
VAR_C2 = [('b', '3..9'), ('a', '1..{{eval:b-1}}')]
ajouter('C2-cours-vrai-faux-fraction-quotient', modele(
    'Cours : vrai ou faux sur la fraction quotient', N_DEF, '6-126', 1,
    [vrai_faux('${{b}}\\times' + F_AB + '={{a}}$', True,
               [r'$' + F_AB + r'$ est le nombre qui, multiplié par ${{b}}$, donne ${{a}}$.',
                r'Donc ${{b}}\times' + F_AB + '=' + P('{{a}}') + '$.'], H_C2, VAR_C2, ['gcd(a,b)==1']),
     vrai_faux('$' + F_AB + '={{b}}\\div{{a}}$', False,
               [r'Le numérateur est divisé par le dénominateur : $' + F_AB + '=' + P('{{a}}\\div{{b}}')
                + '$.',
                r'${{b}}\div{{a}}$, c\'est $\frac{{{b}}}{{{a}}}$, un autre nombre.'], H_C2, VAR_C2,
               ['gcd(a,b)==1']),
     vrai_faux('Le nombre $' + F_AB + '$ n\'existe pas : on ne peut pas prendre ${{a}}$ parts quand il'
               ' n\'y en a que ${{b}}$.', False,
               [r'$' + F_AB + r'$ est le quotient ${{a}}\div{{b}}$ : il existe, il est plus grand que $1$.',
                r'On peut aussi prendre ${{a}}$ parts de $\frac{1}{{{b}}}$ en utilisant plusieurs unités.'],
               H_C2, [('b', '3..6'), ('a', '{{eval:b+1}}..{{eval:2*b-1}}')], ['gcd(a,b)==1'])],
    specs_vf(0, True, {'b': 4, 'a': 3}) + specs_vf(1, False, {'b': 4, 'a': 3})
    + specs_vf(2, False, {'b': 4, 'a': 7}),
    'Vrai ou faux : b × a/b = a ; a/b n\'est pas b ÷ a ; une fraction plus grande que 1 existe (nombres'
    ' tirés)', cours=True))

ajouter('M1-methode-forme-decimale-par-division', modele(
    'Méthode : trouver la forme décimale d\'une fraction', N_DEF, '6-125', 1,
    [choix('Comment trouver la forme décimale de $' + F_AB + '$ ?',
           'Poser la division ${{a}}\\div{{b}}$',
           ['Écrire ${{a}}.{{b}}$', 'Poser la division ${{b}}\\div{{a}}$', 'Écrire $0.{{a}}{{b}}$'],
           [r'Une fraction est un quotient : $' + F_AB + '=' + P('{{a}}\\div{{b}}') + '$.',
            r'On pose la division : $' + F_AB + r'={{eval:a/b;d}}$.'],
           'La barre de fraction est-elle une virgule ou une division ?',
           [('b', '4|5|8'), ('a', '1..{{eval:b-1}}')], ['gcd(a,b)==1'])],
    specs_choix(0, 'a ÷ b', ['a,b', 'b ÷ a', '0,ab'], {'b': 8, 'a': 3}),
    'Choix : la forme décimale de a/b se trouve en posant a ÷ b (pièges : a,b ; b ÷ a ; 0,ab)', delay=45))

ajouter('M2-methode-egalite-a-trou-quotient', modele(
    'Méthode : trouver le facteur manquant d\'un produit', N_DEF, '6-127', 1,
    [choix('On cherche le nombre manquant : ${{a}}\\times\\ldots={{b}}$. Quel est ce nombre ?',
           '$\\frac{{{b}}}{{{a}}}$, le quotient de ${{b}}$ par ${{a}}$',
           ['$\\frac{{{a}}}{{{b}}}$', '${{eval:a-b}}$, car ${{a}}-{{eval:a-b}}={{b}}$',
            'Il n\'existe pas, car ${{b}}$ est plus petit que ${{a}}$'],
           [r'Par définition, le quotient $\frac{{{b}}}{{{a}}}$ est le nombre qui, multiplié par ${{a}}$,'
            r' donne ${{b}}$.',
            r'Donc ${{a}}\times' + P(r'\frac{{{b}}}{{{a}}}') + r'={{b}}$.'],
           'Quel nombre, multiplié par ${{a}}$, donne ${{b}}$ ? Pense à la définition du quotient.',
           [('a', '3..9'), ('b', '1..{{eval:a-1}}')], ['gcd(a,b)==1', 'a-b!=b'])],
    specs_choix(0, 'b/a', ['a/b', 'a − b', 'n\'existe pas'], {'a': 6, 'b': 5}),
    'Choix : ? tel que a × ? = b est b/a (pièges : a/b, la différence, « il n\'existe pas »)', delay=45))

# P1 — partages, 6-125
E_REN = 'Tu as renversé la fraction : ce qu\'on partage va au numérateur, le nombre de parts au dénominateur.'
E_EUC = ('Tu as donné le quotient entier : le partage n\'est pas fini, la part de chacun est la fraction'
         ' entière.')
E_DIF = 'Tu as soustrait : pour partager en parts égales, on divise.'
E_UNE = ('Tu as donné une seule part d\'une pizza : chacun reçoit une part de chaque pizza.')
VAR_P1 = [('n', '3..7'), ('L', '{{eval:n+1}}..{{eval:3*n-1}}')]
C_P1 = ['gcd(L,n)==1', 'L-n!=floor(L/n)']
ajouter('P1-probleme-partage-fraction', modele(
    'Problème : la part de chacun, sous forme d\'une fraction', N_DEF, '6-125', 2,
    [saisie('On partage équitablement un ruban de ${{L}}~\\unit{m}$ entre ${{n}}$ enfants. Quelle longueur'
            ' reçoit chacun ? Donne-la sous la forme d\'une fraction.\n\n$$?~\\text{m}$$',
            '\\frac{{{L}}}{{{n}}}',
            [('\\frac{{{n}}}{{{L}}}', E_REN, 'Fraction renversée'),
             ('{{eval:floor(L/n)}}', E_EUC, 'Quotient entier'),
             ('{{eval:L-n}}', E_DIF, 'Différence')],
            [r'Chaque enfant reçoit ${{L}}\div{{n}}$ mètres.',
             r'Ce quotient s\'écrit $' + P(r'\frac{{{L}}}{{{n}}}') + r'$ : chacun reçoit'
             r' $\frac{{{L}}}{{{n}}}~\unit{m}$.'],
            'On partage ${{L}}$ en ${{n}}$ parts égales : quelle division ?', VAR_P1, C_P1, True),
     saisie('On partage équitablement ${{p}}$ pizzas identiques entre ${{n}}$ amis. Quelle part de pizza'
            ' reçoit chacun ? Donne-la sous la forme d\'une fraction.\n\n$$?$$',
            '\\frac{{{p}}}{{{n}}}',
            [('\\frac{{{n}}}{{{p}}}', E_REN, 'Fraction renversée'),
             ('\\frac{1}{{{n}}}', E_UNE, 'Une seule part'),
             ('{{eval:n-p}}', E_DIF, 'Différence')],
            [r'Chaque ami reçoit ${{p}}\div{{n}}$ pizza.',
             r'C\'est $' + P(r'\frac{{{p}}}{{{n}}}') + r'$ de pizza : le ${{n}}$-ième de ${{p}}$ pizzas,'
             r' ou ${{p}}$ parts de $\frac{1}{{{n}}}$.'],
            'On partage ${{p}}$ pizzas en ${{n}}$ parts égales : quelle division ?',
            [('n', '3..8'), ('p', '2..{{eval:n-1}}')], ['gcd(p,n)==1', 'n-p!=1'], True),
     saisie('On verse ${{L}}~\\unit{L}$ de jus de fruits, à parts égales, dans ${{n}}$ bouteilles. Combien'
            ' de litres chaque bouteille contient-elle ? Donne la réponse sous la forme d\'une'
            ' fraction.\n\n$$?~\\text{L}$$',
            '\\frac{{{L}}}{{{n}}}',
            [('\\frac{{{n}}}{{{L}}}', E_REN, 'Fraction renversée'),
             ('{{eval:floor(L/n)}}', E_EUC, 'Quotient entier'),
             ('{{eval:L-n}}', E_DIF, 'Différence')],
            [r'Chaque bouteille contient ${{L}}\div{{n}}$ litres.',
             r'Ce quotient s\'écrit $' + P(r'\frac{{{L}}}{{{n}}}') + r'$ : $\frac{{{L}}}{{{n}}}~\unit{L}$'
             r' par bouteille.'],
            'On partage ${{L}}$ litres en ${{n}}$ parts égales : quelle division ?', VAR_P1, C_P1, True)],
    specs_saisie(0, '\\frac{7}{3}', [('\\frac{3}{7}', E_REN), ('2', E_EUC), ('4', E_DIF)],
                 {'n': 3, 'L': 7})
    + specs_saisie(1, '\\frac{3}{5}', [('\\frac{5}{3}', E_REN), ('\\frac{1}{5}', E_UNE), ('2', E_DIF)],
                   {'n': 5, 'p': 3})
    + specs_saisie(2, '\\frac{11}{4}', [('\\frac{4}{11}', E_REN), ('2', E_EUC), ('7', E_DIF)],
                   {'n': 4, 'L': 11}),
    'Saisie : partager un ruban, des pizzas, du jus ; la part de chacun est le quotient, écrit en fraction'
    ' (nombres tirés ; erreurs prévues : fraction renversée, quotient entier, une seule part, différence)',
    delay=60))


# =============================================================================================
# B. Entier, décimal ou non décimal
# =============================================================================================

VERSO_C3 = [
    r'$\frac{a}{b}$ est un **nombre entier** si $b$ divise $a$ : $\frac{12}{4}=' + P('3') + '$.',
    r'C\'est un **nombre décimal** si la division $a\div b$ s\'arrête : $\frac{7}{4}=' + P('1.75') + '$.',
    r'Sinon, c\'est un **nombre non décimal** : $\frac{1}{3}=0.333\ldots$, la division ne s\'arrête'
    r' jamais.',
    r'On en donne alors une **valeur arrondie** : $\frac{1}{3}\approx' + P('0.33') + r'$ au centième. On'
    r' n\'écrit pas $\frac{1}{3}=0.33$.']
ajouter('C3-cours-carte-entier-decimal-non-decimal', modele(
    'Cours : une fraction peut être entière, décimale ou non décimale', N_DEC, '6-130', 1,
    [carte_v('$\\frac{12}{4}$, $\\frac{7}{4}$ et $\\frac{1}{3}$ : lequel est un nombre entier, un nombre'
             ' décimal, un nombre non décimal ?', VERSO_C3, 'Pose les trois divisions.'),
     carte_v('Comment savoir si une fraction est un nombre décimal ? Comment écrire $\\frac{1}{3}$ avec une'
             ' virgule ?', VERSO_C3, 'La division s\'arrête-t-elle ?')],
    [], 'Carte de cours : fraction entière, décimale ou non décimale ; valeur arrondie de 1/3',
    cours=True, carte=True))

H_C4 = 'Pose la division : s\'arrête-t-elle ? tombe-t-elle juste ?'
ajouter('C4-cours-vrai-faux-entier-decimal', modele(
    'Cours : vrai ou faux sur les fractions décimales et non décimales', N_DEC, '6-130', 1,
    [vrai_faux('$\\frac{{{a}}}{3}={{if:a==1|0.33|0.67}}$', False,
               [r'$\frac{{{a}}}{3}={{if:a==1|0.333|0.666}}\ldots$ : la division ne s\'arrête jamais.',
                r'${{if:a==1|0.33|0.67}}$ est une $' + P(r'\text{valeur arrondie}') + r'$ : on écrit'
                r' $\frac{{{a}}}{3}\approx{{if:a==1|0.33|0.67}}$.'], H_C4, [('a', '1..2')]),
     vrai_faux('$\\frac{{{eval:b*q}}}{{{b}}}$ est un nombre entier.', True,
               [r'${{eval:b*q}}=' + '{{b}}' + r'\times{{q}}$ : ${{b}}$ divise ${{eval:b*q}}$.',
                r'$\frac{{{eval:b*q}}}{{{b}}}=' + P('{{q}}') + '$.'], H_C4,
               [('b', '3..9'), ('q', '2..9')]),
     vrai_faux('Une fraction dont le numérateur est plus grand que le dénominateur, comme'
               ' $' + F_AB + '$, est un nombre entier.', False,
               [r'$' + F_AB + '={{a}}\\div{{b}}={{eval:a/b;d}}$ : ce n\'est pas un nombre entier.',
                r'Elle est **plus grande que $1$**, mais elle n\'est entière que si ${{b}}$ divise ${{a}}$.'],
               H_C4, [('b', '2|4|5'), ('a', '{{eval:b+1}}..{{eval:3*b-1}}')], ['mod(a,b)!=0'])],
    specs_vf(0, False, {'a': 1}) + specs_vf(1, True, {'b': 4, 'q': 3})
    + specs_vf(2, False, {'b': 4, 'a': 7}),
    'Vrai ou faux : 1/3 n\'est pas égal à 0,33 ; fraction entière ; plus grand que 1 ne veut pas dire'
    ' entier (nombres tirés)', cours=True))

ajouter('M3-methode-savoir-si-decimal', modele(
    'Méthode : savoir si une fraction est un nombre décimal', N_DEC, '6-130', 1,
    [choix('Comment savoir si $' + F_AB + '$ est un nombre décimal ?',
           'Poser la division ${{a}}\\div{{b}}$ et regarder si elle s\'arrête',
           ['Regarder si ${{a}}$ est plus petit que ${{b}}$', 'Regarder si ${{b}}$ est un nombre pair',
            'C\'est inutile : une fraction n\'est jamais un nombre décimal'],
           [r'$' + F_AB + '$ est le quotient ${{a}}\\div{{b}}$ : on $' + P(r'\text{pose la division}')
            + '$.',
            r'Si elle s\'arrête, c\'est un nombre décimal ; si elle ne s\'arrête jamais, c\'est un'
            r' nombre non décimal. Ici, $' + F_AB + r'={{if:b==4|0.75|0.833\ldots}}$.'],
           'Une fraction est un quotient : quelle opération faire ?',
           [('b', '4|6'), ('a', '{{if:b==4|3|5}}')])],
    specs_choix(0, 'poser la division', ['a < b', 'b pair', 'jamais décimal'], {'b': 6}),
    'Choix : poser la division et regarder si elle s\'arrête (pièges : comparer a et b, parité de b, jamais'
    ' décimal)', delay=45))

ajouter('M4-methode-arrondir-une-fraction', modele(
    'Méthode : les étapes pour arrondir une fraction au centième', N_ARR, '6-112', 2,
    [ranger('Pour donner la valeur arrondie au centième de $\\frac{2}{3}$, range les étapes dans l\'ordre.',
            ['Poser $2\\div3$ jusqu\'aux millièmes : $0.666$.',
             'Regarder le chiffre des millièmes : $6$.',
             'Comme $6\\geq5$, augmenter de $1$ le chiffre des centièmes.',
             'Écrire $\\frac{2}{3}\\approx0.67$.'],
            [r'On pose la division jusqu\'au rang **après** celui demandé : $2\div3=0.666\ldots$',
             r'Le chiffre des millièmes, $6$, est supérieur ou égal à $5$ : on arrondit au-dessus.',
             r'$\frac{2}{3}\approx' + P('0.67') + '$.'],
            'Pour arrondir au centième, quel chiffre faut-il connaître ?'),
     ranger('Pour donner la valeur arrondie au centième de $\\frac{5}{7}$, range les étapes dans l\'ordre.',
            ['Poser $5\\div7$ jusqu\'aux millièmes : $0.714$.',
             'Regarder le chiffre des millièmes : $4$.',
             'Comme $4<5$, garder le chiffre des centièmes.',
             'Écrire $\\frac{5}{7}\\approx0.71$.'],
            [r'On pose la division jusqu\'au rang **après** celui demandé : $5\div7=0.714\ldots$',
             r'Le chiffre des millièmes, $4$, est inférieur à $5$ : on garde le chiffre des centièmes.',
             r'$\frac{5}{7}\approx' + P('0.71') + '$.'],
            'Pour arrondir au centième, quel chiffre faut-il connaître ?')],
    specs_ranger(0, ORDRE_M4[0]) + specs_ranger(1, ORDRE_M4[1]),
    'Étapes à ranger : poser la division jusqu\'aux millièmes, lire le chiffre des millièmes, arrondir'
    ' (2/3 au-dessus, 5/7 au-dessous)', delay=60))


# =============================================================================================
# C. Fractions sur une demi-droite
# =============================================================================================

H_C5 = 'Le dénominateur dit en combien de parts on partage l\'unité ; le numérateur, combien on en compte.'
ajouter('C5-cours-vrai-faux-placer-une-fraction', modele(
    'Cours : vrai ou faux sur les fractions et la demi-droite graduée', N_DRO, '6-128', 1,
    [vrai_faux('$\\frac{{{a}}}{{{b}}}$ se place entre ${{q}}$ et ${{eval:q+1}}$ sur une demi-droite'
               ' graduée.', True,
               [r'${{eval:b*q}}<{{a}}<{{eval:b*q+b}}$, donc $\frac{{{eval:b*q}}}{{{b}}}<' + F_AB
                + r'<\frac{{{eval:b*q+b}}}{{{b}}}$.',
                r'Soit $' + P('{{q}}') + '<' + F_AB + '<' + P('{{eval:q+1}}') + '$.'], H_C5,
               [('b', '3..6'), ('q', '1..3'), ('r', '1..{{eval:b-1}}'), ('a', 'eval:b*q+r')]),
     vrai_faux('Pour placer $\\frac{{{a}}}{{{b}}}$, on partage l\'unité en ${{a}}$ parts égales.', False,
               [r'On partage l\'unité en $' + P('{{b}}') + r'$ parts égales : c\'est le **dénominateur**.',
                r'Puis on compte ${{a}}$ parts depuis $0$.'], H_C5,
               [('b', '3..9'), ('a', '1..{{eval:b-1}}')], ['gcd(a,b)==1']),
     vrai_faux('$\\frac{{{eval:b*q}}}{{{b}}}$ et ${{q}}$ sont repérés par le même point.', True,
               [r'$\frac{{{eval:b*q}}}{{{b}}}={{eval:b*q}}\div{{b}}=' + P('{{q}}') + '$.',
                r'Ce sont deux écritures du même nombre : un seul point.'], H_C5,
               [('b', '2..6'), ('q', '2..4')])],
    specs_vf(0, True, {'b': 4, 'q': 1, 'r': 3}) + specs_vf(1, False, {'b': 3, 'a': 2})
    + specs_vf(2, True, {'b': 3, 'q': 2}),
    'Vrai ou faux : encadrer une fraction entre deux entiers, le dénominateur partage l\'unité, a/b égal à'
    ' un entier (nombres tirés)', cours=True))

ajouter('M5-methode-placer-une-fraction', modele(
    'Méthode : placer une fraction sur une demi-droite graduée', N_DRO, '6-128', 1,
    [choix('Pour placer $' + F_AB + '$ sur une demi-droite graduée, que fait-on ?',
           'On partage l\'unité en ${{b}}$ parts égales, et on en compte ${{a}}$ depuis $0$',
           ['On partage l\'unité en ${{a}}$ parts égales, et on en compte ${{b}}$',
            'On place le point entre ${{a}}$ et ${{eval:a+1}}$',
            'On compte ${{b}}$ graduations après ${{a}}$'],
           [r'Le dénominateur ${{b}}$ dit en combien de parts on partage l\'unité : chaque part vaut'
            r' $\frac{1}{{{b}}}$.',
            r'$' + F_AB + r'$, ce sont $' + P('{{a}}') + r'$ parts de $\frac{1}{{{b}}}$ : on les compte depuis'
            r' $0$. Le point tombe entre ${{q}}$ et ${{eval:q+1}}$.'],
           'Que dit le dénominateur ? Que dit le numérateur ?',
           [('b', '3..6'), ('q', '1..2'), ('r', '1..{{eval:b-1}}'), ('a', 'eval:b*q+r')])],
    specs_choix(0, 'unité en b, compter a', ['unité en a', 'entre a et a + 1', 'b après a'],
                {'b': 4, 'q': 1, 'r': 3}),
    'Choix : partager l\'unité en b et compter a parts (pièges : unité en a, entre a et a + 1, b graduations'
    ' après a)', delay=45))

# A1 — graduer un segment, 6-129
E_PROD = 'Tu as multiplié : une graduation est une part de l\'unité, plus courte que l\'unité.'
E_DIFF = 'Tu as soustrait : pour partager l\'unité en parts égales, on divise.'
E_PARTS = 'Tu as donné le nombre de parts : on demande une longueur en centimètres.'
E_UNEP = 'Tu as donné la longueur d\'une seule part : on demande la distance de plusieurs parts.'
E_OUBLI = 'Tu n\'as pas partagé l\'unité : une part, c\'est l\'unité divisée en parts égales.'
E_SOMME = 'Tu as additionné : l\'unité contient plusieurs parts, chacune de la même longueur.'
E_RECOP = 'Tu as donné la longueur d\'une part : l\'unité en contient plusieurs.'
E_ECART = 'Tu as compté une part de moins : de 0 à 1, il y a autant d\'écarts que de parts.'
NOMS = '{{if:n==2|demis|{{if:n==3|tiers|{{if:n==4|quarts|{{if:n==5|cinquièmes|sixièmes}}}}}}}}'
ajouter('A1-application-graduer-un-segment', modele(
    'Graduer un segment de longueur donnée', N_DRO, '6-129', 2,
    [saisie('Le segment $[AB]$ mesure ${{L}}~\\unit{cm}$ et représente l\'unité. On veut le graduer en '
            + NOMS + '. Tous les combien de centimètres faut-il placer une graduation ?'
            '\n\n$$?~\\text{cm}$$', '{{k}}',
            [('{{eval:L*n}}', E_PROD, 'Produit'), ('{{eval:L-n}}', E_DIFF, 'Différence'),
             ('{{n}}', E_PARTS, 'Nombre de parts')],
            [r'On partage l\'unité, ${{L}}~\unit{cm}$, en ${{n}}$ parts égales.',
             r'${{L}}\div{{n}}=' + P('{{k}}') + r'$ : une graduation tous les ${{k}}~\unit{cm}$.'],
            'En combien de parts égales partage-t-on les ${{L}}~\\unit{cm}$ ?',
            [('n', '2..6'), ('k', '2..5'), ('L', 'eval:n*k')], ['L-n!=k', 'n!=k']),
     saisie('Le segment $[AB]$ mesure ${{L}}~\\unit{cm}$ et représente l\'unité, de $0$ en $A$ à $1$ en $B$.'
            ' À quelle distance de $A$ faut-il placer le point qui repère $\\frac{{{a}}}{{{n}}}$ ?'
            '\n\n$$?~\\text{cm}$$', '{{eval:a*k}}',
            [('{{k}}', E_UNEP, 'Une seule part'), ('{{eval:a*L}}', E_OUBLI, 'Unité non partagée'),
             ('{{eval:a+k}}', E_SOMME, 'Somme')],
            [r'Une part de $\frac{1}{{{n}}}$ mesure ${{L}}\div{{n}}={{k}}~\unit{cm}$.',
             r'$\frac{{{a}}}{{{n}}}$, ce sont ${{a}}$ parts : ${{a}}\times{{k}}=' + P('{{eval:a*k}}')
             + r'~\unit{cm}$ depuis $A$.'],
            'Combien mesure une part de $\\frac{1}{{{n}}}$ ?',
            [('n', '4..5'), ('k', '2..4'), ('L', 'eval:n*k'), ('a', '2..{{eval:n-1}}')],
            ['a*k!=a+k']),
     saisie('On a gradué une demi-droite en partageant l\'unité en ${{n}}$ parts égales : une graduation'
            ' tous les ${{k}}~\\unit{cm}$. Combien mesure l\'unité ?\n\n$$?~\\text{cm}$$', '{{eval:n*k}}',
            [('{{eval:n+k}}', E_SOMME, 'Somme'), ('{{k}}', E_RECOP, 'Une seule part'),
             ('{{eval:(n-1)*k}}', E_ECART, 'Une part de moins')],
            [r'L\'unité contient ${{n}}$ parts de ${{k}}~\unit{cm}$.',
             r'${{n}}\times{{k}}=' + P('{{eval:n*k}}') + r'~\unit{cm}$.'],
            'Combien de parts de ${{k}}~\\unit{cm}$ l\'unité contient-elle ?',
            [('n', '3..6'), ('k', '2..4')], ['n+k!=(n-1)*k'])],
    specs_saisie(0, '4', [('36', E_PROD), ('9', E_DIFF), ('3', E_PARTS)], {'n': 3, 'k': 4})
    + specs_saisie(1, '9', [('3', E_UNEP), ('36', E_OUBLI), ('6', E_SOMME)], {'n': 4, 'k': 3, 'a': 3})
    + specs_saisie(2, '15', [('8', E_SOMME), ('3', E_RECOP), ('12', E_ECART)], {'n': 5, 'k': 3}),
    'Saisie : longueur d\'une graduation, distance d\'un point a/n, longueur de l\'unité (nombres tirés ;'
    ' erreurs prévues : produit, différence, nombre de parts, une seule part, somme, une part de moins)',
    delay=60))


# =============================================================================================
# D. Égalités de fractions
# =============================================================================================

VERSO_C6 = [
    r'On obtient une fraction égale en **multipliant** le numérateur et le dénominateur par un même'
    r' nombre non nul : $\frac{3}{4}=\frac{3\times5}{4\times5}=' + P(r'\frac{15}{20}') + '$.',
    r'Ou en les **divisant** par un même nombre : $\frac{12}{18}=\frac{12\div6}{18\div6}='
    + P(r'\frac{2}{3}') + r'$ (on dit qu\'on **simplifie**).',
    r'Un entier s\'écrit aussi en fraction : $5=\frac{5}{1}=' + P(r'\frac{20}{4}') + '$.',
    r'Ajouter un même nombre en haut et en bas ne donne **pas** une fraction égale : $\frac{2}{3}\neq'
    r'\frac{3}{4}$.']
ajouter('C6-cours-carte-fractions-egales', modele(
    'Cours : écrire des fractions égales', N_EGA, '6-132', 1,
    [carte_v('Comment obtenir une fraction égale à $\\frac{3}{4}$ ?', VERSO_C6,
             'Que peut-on faire au numérateur et au dénominateur en même temps ?'),
     carte_v('Comment simplifier $\\frac{12}{18}$ ?', VERSO_C6,
             'Cherche un nombre qui divise $12$ et $18$.')],
    [], 'Carte de cours : multiplier ou diviser numérateur et dénominateur par un même nombre ; entier en'
    ' fraction ; ajouter ne marche pas', cours=True, carte=True))

H_C7 = 'Pour une fraction égale, on multiplie ou on divise le numérateur et le dénominateur par un même nombre.'
ajouter('C7-cours-vrai-faux-fractions-egales', modele(
    'Cours : vrai ou faux sur les fractions égales', N_EGA, '6-132', 1,
    [vrai_faux('$' + F_AB + '=\\frac{{{eval:a+1}}}{{{eval:b+1}}}$, car on a ajouté $1$ au numérateur et au'
               ' dénominateur.', False,
               [r'Ajouter un même nombre ne donne pas une fraction égale.',
                r'$' + F_AB + r'={{eval:a/b;d}}$ et $\frac{{{eval:a+1}}}{{{eval:b+1}}}={{eval:(a+1)/(b+1);d}}$'
                r' : $' + P(r'\text{ce ne sont pas les mêmes nombres}') + '$.'], H_C7,
               [('b', '2|4|5'), ('a', '1..{{eval:b-1}}')], ['gcd(a,b)==1', 'mod(10000,b+1)==0']),
     vrai_faux('$\\frac{{{eval:k*a}}}{{{eval:k*b}}}=' + F_AB + '$', True,
               [r'On divise le numérateur et le dénominateur par ${{k}}$ :',
                r'$\frac{{{eval:k*a}}}{{{eval:k*b}}}=\frac{{{eval:k*a}}\div{{k}}}{{{eval:k*b}}\div{{k}}}='
                + P(F_AB) + '$.'], H_C7,
               [('b', '3..7'), ('a', '1..{{eval:b-1}}'), ('k', '2..5')], ['gcd(a,b)==1']),
     vrai_faux('${{n}}=\\frac{{{eval:n*d}}}{{{d}}}$', True,
               [r'$\frac{{{eval:n*d}}}{{{d}}}={{eval:n*d}}\div{{d}}=' + P('{{n}}') + '$.',
                r'On peut aussi écrire ${{n}}=\frac{{{n}}}{1}=\frac{{{n}}\times{{d}}}{1\times{{d}}}$.'],
               H_C7, [('n', '2..9'), ('d', '2..9')])],
    specs_vf(0, False, {'b': 4, 'a': 1}) + specs_vf(1, True, {'b': 4, 'a': 3, 'k': 2})
    + specs_vf(2, True, {'n': 5, 'd': 4}),
    'Vrai ou faux : ajouter ne donne pas une fraction égale ; simplifier ; un entier en fraction (nombres'
    ' tirés)', cours=True))

ajouter('M6-methode-completer-egalite-fractions', modele(
    'Méthode : compléter une égalité de fractions', N_EGA, '6-132', 1,
    [choix('Pour compléter $' + F_AB + '=\\frac{\\ldots}{{{D}}}$, que fait-on ?',
           '${{D}}={{b}}\\times{{k}}$, donc on multiplie ${{a}}$ par ${{k}}$',
           ['${{D}}-{{b}}={{eval:D-b}}$, donc on ajoute ${{eval:D-b}}$ à ${{a}}$',
            'On multiplie ${{a}}$ par ${{D}}$', 'On divise ${{D}}$ par ${{a}}$'],
           [r'On cherche par quoi on a multiplié le dénominateur : ${{b}}\times{{k}}={{D}}$.',
            r'On multiplie le numérateur par le même nombre : $' + F_AB + r'=\frac{{{a}}\times{{k}}}'
            r'{{{b}}\times{{k}}}=' + P(r'\frac{{{eval:a*k}}}{{{D}}}') + '$.'],
           'Par quel nombre a-t-on multiplié le dénominateur ?',
           [('b', '3..8'), ('a', '1..{{eval:b-1}}'), ('k', '3..6'), ('D', 'eval:b*k')], ['gcd(a,b)==1'])],
    specs_choix(0, 'multiplier par k', ['ajouter D − b', 'multiplier par D', 'D ÷ a'],
                {'b': 4, 'a': 3, 'k': 5}),
    'Choix : trouver le multiplicateur du dénominateur, l\'appliquer au numérateur (pièges : ajouter la'
    ' différence, multiplier par D, diviser D par a)', delay=45))


# =============================================================================================
# E. Comparer des fractions
# =============================================================================================

VERSO_C8 = [
    r'**Même dénominateur** : la plus grande a le plus grand numérateur. $\frac{5}{9}<' + P(r'\frac{7}{9}')
    + '$.',
    r'**Même numérateur** : la plus grande a le plus **petit** dénominateur (les parts sont plus grandes).'
    r' $' + P(r'\frac{3}{5}') + r'>\frac{3}{7}$.',
    r'**Comparer à $1$** : $\frac{3}{4}<1<\frac{7}{5}$.',
    r'**Sinon**, on écrit les deux fractions avec le même dénominateur : $\frac{2}{3}=\frac{4}{6}$ et'
    r' $\frac{4}{6}<\frac{5}{6}$.']
ajouter('C8-cours-carte-comparer-fractions', modele(
    'Cours : comparer des fractions', N_ORD, '6-133', 1,
    [carte_v('Comment comparer deux fractions de même dénominateur ? de même numérateur ?', VERSO_C8,
             'Pense à la taille des parts et à leur nombre.'),
     carte_v('Comment comparer $\\frac{2}{3}$ et $\\frac{5}{6}$ ?', VERSO_C8,
             'Peut-on écrire $\\frac{2}{3}$ en sixièmes ?')],
    [], 'Carte de cours : même dénominateur, même numérateur, comparer à 1, dénominateur commun',
    cours=True, carte=True))

H_C9 = 'Imagine les parts : leur taille dépend du dénominateur, leur nombre du numérateur.'
ajouter('C9-cours-vrai-faux-comparer-fractions', modele(
    'Cours : vrai ou faux sur la comparaison de fractions', N_ORD, '6-133', 1,
    [vrai_faux('$\\frac{{{a}}}{{{d}}}>\\frac{{{a}}}{{{b}}}$, car ${{d}}>{{b}}$.', False,
               [r'Avec un dénominateur plus grand, les parts sont **plus petites**.',
                r'À numérateur égal : $\frac{{{a}}}{{{d}}}' + P('<') + r'\frac{{{a}}}{{{b}}}$.'], H_C9,
               [('b', '3..6'), ('d', '{{eval:b+1}}..9'), ('a', '1..{{eval:b-1}}')]),
     vrai_faux('$\\frac{{{eval:b+r}}}{{{b}}}>1$', True,
               [r'$1=\frac{{{b}}}{{{b}}}$ et ${{eval:b+r}}>{{b}}$.',
                r'Donc $\frac{{{eval:b+r}}}{{{b}}}' + P('>') + '1$.'], H_C9,
               [('b', '3..9'), ('r', '1..{{eval:b-1}}')]),
     vrai_faux('$' + F_AB + '<\\frac{{{c}}}{{{eval:2*b}}}$', True,
               [r'On écrit $' + F_AB + r'$ en ${{eval:2*b}}$-ièmes : $' + F_AB
                + r'=\frac{{{eval:2*a}}}{{{eval:2*b}}}$.',
                r'${{eval:2*a}}<{{c}}$, donc $' + F_AB + P('<') + r'\frac{{{c}}}{{{eval:2*b}}}$.'], H_C9,
               [('b', '3..5'), ('a', '1..{{eval:b-1}}'), ('c', 'eval:2*a+1')], ['gcd(a,b)==1'])],
    specs_vf(0, False, {'b': 5, 'd': 7, 'a': 3}) + specs_vf(1, True, {'b': 4, 'r': 1})
    + specs_vf(2, True, {'b': 3, 'a': 2}),
    'Vrai ou faux : même numérateur et plus grand dénominateur, comparer à 1, dénominateur double (nombres'
    ' tirés)', cours=True))

M_NUM = 'Comparer les numérateurs'
M_UN = 'Comparer chacune à $1$'
M_COM = 'Écrire les deux fractions avec le même dénominateur'
M_DEN = 'Comparer les dénominateurs'
H_M7 = 'Les dénominateurs sont-ils égaux ? Les fractions sont-elles de part et d\'autre de $1$ ?'
ajouter('M7-methode-comment-comparer', modele(
    'Méthode : choisir comment comparer deux fractions', N_ORD, '6-133', 2,
    [choix('Quelle est la méthode la plus rapide pour comparer $\\frac{{{a}}}{{{b}}}$ et'
           ' $\\frac{{{c}}}{{{b}}}$ ?', M_NUM, [M_UN, M_COM, M_DEN],
           [r'Les deux fractions ont **le même dénominateur** ${{b}}$ : on compare les numérateurs.',
            r'${{eval:min(a,c)}}<{{eval:max(a,c)}}$, donc $\frac{{{eval:min(a,c)}}}{{{b}}}' + P('<')
            + r'\frac{{{eval:max(a,c)}}}{{{b}}}$.'], H_M7,
           [('b', '5..11'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:b-1}}')], ['a!=c']),
     choix('Quelle est la méthode la plus rapide pour comparer $\\frac{{{a}}}{{{b}}}$ et'
           ' $\\frac{{{c}}}{{{d}}}$ ?', M_UN, [M_NUM, M_COM, M_DEN],
           [r'${{a}}<{{b}}$ : $\frac{{{a}}}{{{b}}}<1$ ; ${{c}}>{{d}}$ : $\frac{{{c}}}{{{d}}}>1$.',
            r'Donc $\frac{{{a}}}{{{b}}}' + P('<') + r'\frac{{{c}}}{{{d}}}$, sans aucun calcul.'], H_M7,
           [('b', '3..9'), ('a', '1..{{eval:b-1}}'), ('d', '3..9'), ('c', '{{eval:d+1}}..{{eval:2*d-1}}')],
           ['b!=d', 'gcd(a,b)==1', 'gcd(c,d)==1']),
     choix('Quelle est la méthode la plus rapide pour comparer $\\frac{{{a}}}{{{b}}}$ et'
           ' $\\frac{{{c}}}{{{eval:2*b}}}$ ?', M_COM, [M_NUM, M_UN, M_DEN],
           [r'Les deux fractions sont plus petites que $1$ : comparer à $1$ ne suffit pas.',
            r'On écrit $\frac{{{a}}}{{{b}}}=\frac{{{eval:2*a}}}{{{eval:2*b}}}$, puis on compare'
            r' ${{eval:2*a}}$ et ${{c}}$ : $\frac{{{a}}}{{{b}}}'
            + P('{{if:2*a<c|<|>}}') + r'\frac{{{c}}}{{{eval:2*b}}}$.'], H_M7,
           [('b', '3..6'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:2*b-1}}')],
           ['gcd(a,b)==1', 'mod(c,2)==1'])],
    specs_choix(0, 'numérateurs', ['à 1', 'dénominateur commun', 'dénominateurs'], {'b': 9, 'a': 5, 'c': 7})
    + specs_choix(1, 'à 1', ['numérateurs', 'dénominateur commun', 'dénominateurs'],
                  {'b': 4, 'a': 3, 'd': 5, 'c': 7})
    + specs_choix(2, 'dénominateur commun', ['numérateurs', 'à 1', 'dénominateurs'],
                  {'b': 3, 'a': 2, 'c': 5}),
    'Choix de la méthode : même dénominateur (numérateurs), de part et d\'autre de 1, dénominateur double'
    ' (dénominateur commun) ; nombres tirés', delay=45))


# =============================================================================================
# F. Encadrer et ranger
# =============================================================================================

ajouter('M8-methode-encadrer-une-fraction', modele(
    'Méthode : encadrer une fraction par deux entiers consécutifs', N_ORD, '6-203', 1,
    [choix('Pour encadrer $' + F_AB + '$ par deux nombres entiers consécutifs, que fait-on ?',
           'La division euclidienne ${{a}}=({{b}}\\times{{q}})+{{r}}$, donc ${{q}}<' + F_AB
           + '<{{eval:q+1}}$',
           ['${{a}}-{{b}}={{eval:a-b}}$, donc ${{eval:a-b}}<' + F_AB + '<{{eval:a-b+1}}$',
            'On l\'encadre par ${{b}}$ et ${{a}}$', 'On l\'encadre par $0$ et $1$, comme toute fraction'],
           [r'Combien de fois ${{b}}$ tient-il dans ${{a}}$ ? ${{a}}=({{b}}\times{{q}})+{{r}}$ avec'
            r' ${{r}}<{{b}}$.',
            r'Donc $' + F_AB + r'={{q}}+\frac{{{r}}}{{{b}}}$ : $' + P('{{q}}') + '<' + F_AB + '<'
            + P('{{eval:q+1}}') + '$.'],
           'Combien d\'unités entières y a-t-il dans $' + F_AB + '$ ?',
           [('b', '3..7'), ('q', '2..9'), ('r', '1..{{eval:b-1}}'), ('a', 'eval:b*q+r')],
           ['a-b!=q'])],
    specs_choix(0, 'division euclidienne', ['a − b', 'entre b et a', 'entre 0 et 1'],
                {'b': 5, 'q': 3, 'r': 2}),
    'Choix : la division euclidienne donne les deux entiers (pièges : a − b, entre b et a, entre 0 et 1)',
    delay=45))

ajouter('M9-methode-ranger-nombres-mixtes', modele(
    'Méthode : ranger des fractions et des nombres mixtes', N_ORD, '6-204', 1,
    [choix('Pour ranger ${{q}}+\\frac{1}{{{m}}}$ ; $\\frac{{{n}}}{{{d}}}$ ; ${{q}}+\\frac{1}{{{p}}}$ dans'
           ' l\'ordre croissant, par quoi commencer ?',
           'Écrire chaque nombre comme un entier plus une fraction plus petite que $1$, puis comparer les'
           ' entiers',
           ['Comparer les dénominateurs', 'Ajouter tous les nombres', 'Comparer les numérateurs'],
           [r'$\frac{{{n}}}{{{d}}}={{eval:q-1}}+\frac{{{r}}}{{{d}}}$ : sa partie entière est ${{eval:q-1}}$,'
            r' plus petite que ${{q}}$. C\'est le plus petit.',
            r'Les deux autres ont la même partie entière ${{q}}$ : on compare $\frac{1}{{{m}}}$ et'
            r' $\frac{1}{{{p}}}$. Ordre : $\frac{{{n}}}{{{d}}}' + P('<') + r'{{q}}+\frac{1}{{{p}}}' + P('<')
            + r'{{q}}+\frac{1}{{{m}}}$.'],
           'Quelle est la partie entière de chaque nombre ?',
           [('q', '2..4'), ('d', '3..5'), ('r', '1..{{eval:d-1}}'), ('n', 'eval:(q-1)*d+r'),
            ('m', '2..4'), ('p', '{{eval:m+1}}..6')])],
    specs_choix(0, 'parties entières', ['dénominateurs', 'somme', 'numérateurs'],
                {'q': 2, 'd': 4, 'r': 3, 'm': 3, 'p': 4}),
    'Choix : écrire chaque nombre comme entier + fraction < 1 et comparer les entiers (pièges : dénominateurs,'
    ' somme, numérateurs)', delay=45))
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
