"""Écrit les 17 modèles neufs du chantier series-5e-relatifs (5e, « Aller sous zéro : les nombres
relatifs ») dans scripts/questions/5e-series-relatifs/.

Phase 0 validée par David le 2026-12-18 : docs/wip/series-5e-relatifs-progress.md, section
« Lot des modèles : phase 0 », groupes A à E (C1 à C8, M1 à M6, A1, P1, P2).

Formes (comme le lot series-5e-priorites) :
- Cours : cartes à retourner (C1, C3, C5, C7 : `courseCard`, modèles à part, non évaluables) et
  vrai/faux (C2, C4, C6, C8 : `melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche (bonne proposition écrite en premier, index 0), ou étapes à
  ranger (M3, M6 : ordre affiché relevé par scripts/questions/ranger-attendus.ts). Intention `method`.
- A1 : deux cases, erreurs prévues vérifiées par script sur TOUS les tirages.
- P1, P2 : choix (et un rangement de nombres pour P2 v2). Pas d'intention.
Un coup de pouce par variation, qui ne donne jamais la réponse. Jamais `courseQuestion`.

Rangement : 5-012, 5-013 → « Nombres et calculs > Relatifs : sens et écritures > définition » ;
5-015 → « … > Relatifs : sens et écritures » ; 5-016, 5-121 → « … > droite graduée » ; 5-017,
5-122 → « … > ordre » ; 5-047, 5-128 → « Géométrie > Repérage et déplacements > coordonnées dans le
plan ».

Usage : python3 docs/wip/questions/series-5e-relatifs.py scripts/questions/5e-series-relatifs
"""
import json
import os
import re
import sys
from fractions import Fraction

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_REL = 'Nombres et calculs > Relatifs : sens et écritures'
N_DEF = N_REL + ' > définition'
N_DROITE = N_REL + ' > droite graduée'
N_ORDRE = N_REL + ' > ordre'
N_REP = 'Géométrie > Repérage et déplacements > coordonnées dans le plan'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-6e-volumes)
# ---------------------------------------------------------------------------------------------

def spec(desc, vi, answers, status, variables=None, message=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in (variables or {}).items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    return s


def modele(title, point, noeud, variations, specs, description, intent=None, carte=False,
           delay=30, instruction=None):
    options = {}
    if intent:
        options['intent'] = intent
    if carte:
        options['courseCard'] = True
    m = {'rangement': {'noeud': noeud, 'point': point}, 'title': title,
         'description': description, 'grades': ['5'], 'level': 1, 'delay': delay,
         'status': 'draft'}
    if instruction:
        m['exerciseInstruction'] = instruction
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
    """Case choix simple, mélangée : la bonne réponse est écrite en premier (index 0)."""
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


def saisies(enonce, cases, steps, hint, variables=None, conditions=None, decimal=False):
    """Cases à saisie : `cases` = [(réponse attendue, [erreurs prévues])]."""
    blanks = []
    for a, errs in cases:
        b = {'expectedAnswer': a, 'expectedErrors': errs}
        if decimal:
            b['acceptDecimal'] = True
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


def resoudre(texte, variables):
    """Message tel que le juge le rend sous les variables de la spec : {{v}} et {{eval:…}}."""
    env = {k: int(v) for k, v in variables.items() if str(v).lstrip('-').isdigit()}

    def ev(m):
        r = eval(m.group(1).replace('^', '**'), {}, dict(env))
        return str(int(r)) if float(r).is_integer() else str(r)
    texte = re.sub(r'\{\{eval:([^}]*)\}\}', ev, texte)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: str(variables[m.group(1)]), texte)


def fmt(x):
    """Nombre (Fraction) → texte de la réponse tapée : entier ou décimal avec un point."""
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    d = x.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    assert d == 1, x
    n = 0
    while (x * 10 ** n).denominator != 1:
        n += 1
    return f'{float(x):.{n}f}'


def specs_cases(vi, variables, justes, erreurs_par_case):
    """Une spec `incorrect` par erreur prévue : la case fautive, les autres justes."""
    out = [spec('Réponse juste : ' + ', '.join(fmt(j) for j in justes), vi,
                [fmt(j) for j in justes], 'correct', variables)]
    for i, erreurs in enumerate(erreurs_par_case):
        for valeur, message in erreurs:
            reponses = [fmt(j) for j in justes]
            reponses[i] = fmt(valeur)
            message = resoudre(message, variables)
            out.append(spec(f'Case {i + 1}, erreur prévue : ' + message, vi, reponses,
                            'incorrect', variables, message))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


ORD = '{{if:a==1|premier|{{if:a==2|deuxième|troisième}}}}'

# =============================================================================================
# A. Signe, opposé, distance à zéro (5-012, 5-013)
# =============================================================================================

VERSO_C1 = [
    r'Un **nombre relatif** s\'écrit avec un **signe** ($+$ ou $-$) et une **distance à zéro**.',
    r'Les nombres **positifs** sont au-dessus de zéro, les nombres **négatifs** au-dessous. $0$ est à la'
    r' fois positif et négatif ; « **strictement** » positif ou négatif exclut $0$.',
    r'L\'**opposé** d\'un nombre a la même distance à zéro et le signe contraire : l\'opposé de $3{,}5$ est'
    r' $-3{,}5$, celui de $-3{,}5$ est $3{,}5$.',
    r'La **distance à zéro** de $-7$ est $7$ : c\'est le nombre sans son signe.']
ajouter('01-C1-cours-carte-nombres-relatifs', modele(
    'Cours : les nombres relatifs', '5-012', N_DEF,
    [carte_v(r'Qu\'est-ce qu\'un nombre relatif ? Que sont son opposé et sa distance à zéro ?', VERSO_C1,
             r'Pense à un thermomètre : que repère $-3$ ?')],
    [], 'Carte de cours : signe et distance à zéro ; positif, négatif, strictement ; opposé de 3,5 ;'
    ' distance à zéro de −7', intent='course', carte=True))

ajouter('02-C2-vrai-faux-oppose-distance', modele(
    'Cours : vrai ou faux sur l\'opposé et la distance à zéro', '5-013', N_DEF,
    [vrai_faux(r'L\'opposé de $-{{a}}$ est ${{a}}$.', True,
               [r'Un nombre et son opposé ont la même distance à zéro et des signes contraires.',
                r'L\'opposé de $-{{a}}$ est donc ${{a}}$.'],
               r'L\'opposé change-t-il la distance à zéro, ou le signe ?', [('a', '2..30')]),
     vrai_faux(r'$0$ est un nombre strictement positif.', False,
               [r'« Strictement positif » veut dire « positif et différent de $0$ ».',
                r'$0$ est positif et négatif, mais il n\'est ni strictement positif, ni strictement négatif.'],
               r'Que veut dire le mot « strictement » ?'),
     vrai_faux(r'La distance à zéro de $-{{a}}$ est $-{{a}}$.', False,
               [r'Une distance n\'est jamais négative.',
                r'$-{{a}}$ est à ${{a}}$ unités de zéro : sa distance à zéro est ${{a}}$.'],
               r'Une distance peut-elle être négative ?', [('a', '2..30')]),
     vrai_faux(r'Un nombre et son opposé ont la même distance à zéro.', True,
               [r'L\'opposé ne change que le signe.',
                r'Par exemple, ${{a}}$ et $-{{a}}$ sont tous les deux à ${{a}}$ unités de zéro.'],
               r'Sur la droite graduée, où sont ${{a}}$ et $-{{a}}$ par rapport à $0$ ?', [('a', '2..9')])],
    specs_vf(0, True, {'a': 4}) + specs_vf(1, False) + specs_vf(2, False, {'a': 7})
    + specs_vf(3, True, {'a': 5}),
    'Vrai ou faux : opposé de −a, 0 strictement positif, distance à zéro de −a, même distance à zéro'
    ' pour un nombre et son opposé', intent='course', delay=20))

# =============================================================================================
# B. Des nombres sous zéro (5-015)
# =============================================================================================

ajouter('03-P1-probleme-que-veut-dire-ce-nombre', modele(
    'Problème : que veut dire ce nombre relatif ?', '5-015', N_REL,
    [choix(r'Un plongeur est à l\'altitude $-{{a}}~\unit{m}$. Cela veut dire qu\'il est :',
           r'à ${{a}}~\unit{m}$ sous la surface de la mer',
           [r'à ${{a}}~\unit{m}$ au-dessus de la surface de la mer',
            r'à ${{a}}~\unit{m}$ du fond de la mer', r'à ${{a}}~\unit{m}$ de la plage'],
           [r'Le niveau de la mer est l\'altitude $0$.',
            r'Une altitude négative est sous ce niveau : le plongeur est à ${{a}}~\unit{m}$ sous la surface.'],
           r'Quelle altitude a la surface de la mer ?', [('a', '3..40')]),
     choix(r'Dans un immeuble, le rez-de-chaussée est l\'étage $0$. L\'ascenseur affiche $-{{a}}$.'
           r' Il est :',
           'au ' + ORD + ' sous-sol',
           ['au ' + ORD + ' étage', r'${{a}}$ étages sous le dernier étage', 'au rez-de-chaussée'],
           [r'Les étages au-dessus du rez-de-chaussée ont des numéros positifs, ceux d\'en dessous des'
            r' numéros négatifs.',
            r'$-{{a}}$ est donc le ' + ORD + ' sous-sol.'],
           r'Le signe $-$ dit-il « au-dessus » ou « au-dessous » du rez-de-chaussée ?', [('a', '1..3')]),
     choix(r'Le thermomètre affiche $-{{a}}~\unit{°C}$. Cela veut dire que :',
           r'il fait ${{a}}$ degrés au-dessous de zéro',
           [r'il fait ${{a}}$ degrés au-dessus de zéro', r'il fait ${{a}}$ degrés de moins qu\'hier',
            r'il fait $0$ degré'],
           [r'Le thermomètre repère les températures à partir de $0~\unit{°C}$.',
            r'Une température négative est au-dessous de zéro : il fait ${{a}}$ degrés au-dessous de zéro.'],
           r'Que repère le $0$ du thermomètre ?', [('a', '2..15')])],
    specs_choix(0, 'sous la surface', ['au-dessus', 'du fond', 'de la plage'], {'a': 12})
    + specs_choix(1, 'sous-sol', ['étage', 'sous le dernier étage', 'rez-de-chaussée'], {'a': 2})
    + specs_choix(2, 'au-dessous de zéro', ['au-dessus', 'moins qu\'hier', '0 degré'], {'a': 3}),
    'Choix : ce que veut dire une altitude, un étage, une température négative ; pièges : au-dessus,'
    ' du fond, de la plage ; étage ; moins qu\'hier', delay=30))

# =============================================================================================
# C. Droite graduée (5-016, 5-121)
# =============================================================================================

VERSO_C3 = [
    r'Une **droite graduée** a une **origine** (le point d\'abscisse $0$), une **unité** et un **sens** :'
    r' les nombres augmentent vers la droite.',
    r'Les nombres **négatifs** sont à **gauche** de $0$, les positifs à droite.',
    r'Chaque point est repéré par un nombre, son **abscisse**.',
    r'Les points d\'abscisses $3$ et $-3$ sont à la même distance de l\'origine, de part et d\'autre.',
    r'$-2{,}5$ est entre $-3$ et $-2$ : on part de $0$, on va jusqu\'à $-2$, puis encore d\'une demi-unité'
    r' vers la gauche.',
    '```line\nstart: -4\nend: 4\nstep: 0.5\nmajor: 2\nlabels: -3, -2, 0, 1, 3\npoints: A=-2.5\n```']
ajouter('04-C3-cours-carte-droite-graduee', modele(
    'Cours : la droite graduée et les nombres relatifs', '5-016', N_DROITE,
    [carte_v(r'Où placer les nombres négatifs sur une droite graduée ?', VERSO_C3,
             r'Dans quel sens les nombres augmentent-ils ?')],
    [], 'Carte de cours : origine, unité, sens ; négatifs à gauche ; abscisse ; 3 et −3 de part et'
    ' d\'autre ; −2,5 entre −3 et −2', intent='course', carte=True))

ajouter('05-C4-vrai-faux-droite-graduee', modele(
    'Cours : vrai ou faux sur la droite graduée et les relatifs', '5-016', N_DROITE,
    [vrai_faux(r'Sur une droite graduée, $-{{a}}$ est à droite de $-{{b}}$.', True,
               [r'$-{{b}}$ est plus loin de $0$, vers la gauche, que $-{{a}}$.',
                r'$-{{a}}$ est donc à droite de $-{{b}}$.'],
               r'Lequel des deux est le plus loin de $0$ ?', [('a', '1..8'), ('b', '{{eval:a+1}}..9')]),
     vrai_faux(r'Le point d\'abscisse $-{{a}}{,}5$ est entre $-{{a}}$ et $-{{eval:a+1}}$.', True,
               [r'$-{{a}}{,}5$ est à ${{a}}{,}5$ unités de $0$, vers la gauche.',
                r'On dépasse $-{{a}}$ d\'une demi-unité : on est entre $-{{a}}$ et $-{{eval:a+1}}$.'],
               r'Pars de $0$ et va vers la gauche : quel entier dépasses-tu ?', [('a', '1..6')]),
     vrai_faux(r'Sur une droite graduée, $-1{,}5$ est plus près de $0$ que $-1$.', False,
               [r'$-1{,}5$ est à $1{,}5$ unité de $0$, $-1$ à $1$ unité.',
                r'C\'est donc $-1$ qui est le plus près de $0$.'],
               r'Compare leurs distances à zéro.'),
     vrai_faux(r'Les points $A(-{{a}})$ et $B({{a}})$ sont à la même distance de l\'origine.', True,
               [r'$-{{a}}$ et ${{a}}$ sont opposés : ils ont la même distance à zéro, ${{a}}$.',
                r'$A$ et $B$ sont de part et d\'autre de l\'origine, à ${{a}}$ unités chacun.'],
               r'Quelle est la distance à zéro de chacun ?', [('a', '2..9')])],
    specs_vf(0, True, {'a': 2, 'b': 5}) + specs_vf(1, True, {'a': 2}) + specs_vf(2, False)
    + specs_vf(3, True, {'a': 4}),
    'Vrai ou faux : −a à droite de −b (a < b), −a,5 entre −a et −(a+1), −1,5 plus près de 0 que −1,'
    ' A(−a) et B(a) à même distance de l\'origine', intent='course', delay=20))

_M1_AUTRES = ['Je compte les traits depuis le bord gauche de la droite.',
              'Je lis le nombre écrit le plus proche de $A$.',
              'Je compte les traits vers la droite à partir de $0$.']
_M1_STEPS = [r'Les graduations ne valent pas toujours $1$ : on regarde d\'abord en combien de parts l\'unité,'
             r' de $0$ à $1$, est partagée.',
             r'Ensuite seulement, on compte les graduations de $0$ jusqu\'à $A$, dans le bon sens.']
ajouter('06-M1-methode-lire-abscisse-par-quoi-commencer', modele(
    'Méthode : lire une abscisse, par quoi commencer', '5-016', N_DROITE,
    [choix('Pour lire l\'abscisse du point $A$, que fais-tu d\'abord ?\n\n```line\nstart: -4\nend: 4\n'
           'step: 0.5\nmajor: 2\nlabels: 0, 1\npoints: A={{eval:-k/2;d}}\n```',
           'Je cherche ce que vaut une graduation, entre $0$ et $1$.', _M1_AUTRES, _M1_STEPS,
           r'Une graduation vaut-elle forcément $1$ ?', [('k', '3..7')], ['mod(k,2)==1']),
     choix('Pour lire l\'abscisse du point $A$, que fais-tu d\'abord ?\n\n```line\nstart: -3\nend: 3\n'
           'step: 0.25\nmajor: 4\nlabels: 0, 1\npoints: A={{eval:-k/4;d}}\n```',
           'Je cherche ce que vaut une graduation, entre $0$ et $1$.', _M1_AUTRES, _M1_STEPS,
           r'Une graduation vaut-elle forcément $1$ ?', [('k', '3..11')], ['mod(k,2)==1'])],
    specs_choix(0, 'ce que vaut une graduation', ['bord gauche', 'nombre le plus proche', 'vers la droite'],
                {'k': 5})
    + specs_choix(1, 'ce que vaut une graduation', ['bord gauche', 'nombre le plus proche',
                                                    'vers la droite'], {'k': 7}),
    'Choix : pour lire une abscisse, chercher d\'abord ce que vaut une graduation (droite en demis, en'
    ' quarts) ; pièges : compter depuis le bord, lire le nombre le plus proche, compter vers la droite',
    intent='method', delay=30))

ajouter('07-M2-methode-entre-quels-entiers', modele(
    'Méthode : entre quels entiers placer un relatif', '5-121', N_DROITE,
    [choix(r'Pour placer $-{{a}}{,}{{b}}$ sur une droite graduée, entre quels entiers le cherches-tu ?',
           r'Entre $-{{eval:a+1}}$ et $-{{a}}$.',
           [r'Entre ${{a}}$ et ${{eval:a+1}}$.', r'Entre $-{{a}}$ et $-{{eval:a-1}}$.',
            r'Entre $-{{a}}$ et $0$.'],
           [r'$-{{a}}{,}{{b}}$ est négatif : on le cherche à gauche de $0$.',
            r'Sa distance à zéro, ${{a}}{,}{{b}}$, est entre ${{a}}$ et ${{eval:a+1}}$ : il est entre'
            r' $-{{eval:a+1}}$ et $-{{a}}$.'],
           r'Est-il à gauche ou à droite de $0$ ? À combien d\'unités de $0$ ?',
           [('a', '2..8'), ('b', '1..9')], ['b!=5']),
     choix(r'Pour placer $-0{,}{{b}}$ sur une droite graduée, entre quels entiers le cherches-tu ?',
           r'Entre $-1$ et $0$.',
           [r'Entre $0$ et $1$.', r'Entre $-2$ et $-1$.', r'Il n\'est entre aucun entier.'],
           [r'$-0{,}{{b}}$ est négatif : on le cherche à gauche de $0$.',
            r'Sa distance à zéro, $0{,}{{b}}$, est plus petite que $1$ : il est entre $-1$ et $0$.'],
           r'Est-il à gauche ou à droite de $0$ ? À moins d\'une unité de $0$ ?', [('b', '1..9')]),
     choix(r'Pour placer $-{{a}}{,}5$ sur une droite graduée, entre quels entiers le cherches-tu ?',
           r'Entre $-{{eval:a+1}}$ et $-{{a}}$.',
           [r'Entre ${{a}}$ et ${{eval:a+1}}$.', r'Entre $-{{a}}$ et $-{{eval:a-1}}$.',
            r'Entre $-{{a}}$ et $0$.'],
           [r'$-{{a}}{,}5$ est négatif : on le cherche à gauche de $0$.',
            r'Il est au milieu de $-{{eval:a+1}}$ et $-{{a}}$.'],
           r'Est-il à gauche ou à droite de $0$ ? À combien d\'unités de $0$ ?', [('a', '2..8')])],
    specs_choix(0, 'entre −(a+1) et −a', ['entre a et a+1', 'entre −a et −(a−1)', 'entre −a et 0'],
                {'a': 2, 'b': 7})
    + specs_choix(1, 'entre −1 et 0', ['entre 0 et 1', 'entre −2 et −1', 'aucun'], {'b': 4})
    + specs_choix(2, 'entre −(a+1) et −a', ['entre a et a+1', 'entre −a et −(a−1)', 'entre −a et 0'],
                  {'a': 5}),
    'Choix : entre quels entiers placer −a,b, −0,b, −a,5 ; pièges : entre a et a+1, entre −a et'
    ' −(a−1), entre −a et 0', intent='method', delay=30))

_m3 = modele(
    'Méthode : les étapes pour placer un relatif', '5-121', N_DROITE,
    [ranger(r'Pour placer $-{{a}}{,}{{b}}$ sur une droite graduée en dixièmes, range les étapes dans'
            r' l\'ordre.',
            [r'Repérer l\'origine $0$.',
             r'Aller de ${{a}}$ unités vers la gauche, jusqu\'à $-{{a}}$.',
             r'Avancer encore de ${{b}}$ dixièmes vers la gauche.'],
            [r'On part de l\'origine.',
             r'$-{{a}}{,}{{b}}$ est négatif : on va vers la gauche, d\'abord jusqu\'à $-{{a}}$.',
             r'Puis on compte ${{b}}$ graduations de plus vers la gauche.'],
            r'Où commence-t-on ? Dans quel sens va-t-on ?', [('a', '2..6'), ('b', '1..9')]),
     ranger(r'Pour placer $-0{,}{{b}}$ sur une droite graduée en dixièmes, range les étapes dans'
            r' l\'ordre.',
            [r'Repérer l\'origine $0$.',
             r'Repérer $-1$, une unité à gauche de $0$.',
             r'Compter ${{b}}$ dixièmes vers la gauche à partir de $0$.'],
            [r'On part de l\'origine.',
             r'$-0{,}{{b}}$ est entre $-1$ et $0$ : on repère $-1$.',
             r'Puis on compte ${{b}}$ graduations vers la gauche à partir de $0$.'],
            r'Où commence-t-on ? Dans quel sens va-t-on ?', [('b', '1..9')])],
    [], 'Étapes à ranger pour placer −a,b et −0,b sur une droite graduée en dixièmes', intent='method',
    delay=45)
ajouter('08-M3-methode-etapes-placer-relatif', _m3)

# =============================================================================================
# D. Comparer et ranger (5-017, 5-122)
# =============================================================================================

VERSO_C5 = [
    r'Un nombre **négatif** est plus petit qu\'un nombre **positif** : $-8 < 2$.',
    r'De deux nombres négatifs, le plus petit est celui qui a la **plus grande distance à zéro** : il est le'
    r' plus à gauche sur la droite graduée.',
    r'$-7 < -3$ car $7 > 3$ ; $-2{,}5 < -2{,}15$ car $2{,}5 > 2{,}15$.']
ajouter('09-C5-cours-carte-comparer-relatifs', modele(
    'Cours : comparer deux nombres relatifs', '5-017', N_ORDRE,
    [carte_v(r'Comment compare-t-on deux nombres relatifs ? Lequel est le plus petit : $-7$ ou $-3$ ?',
             VERSO_C5, r'Lequel est le plus à gauche sur la droite graduée ?')],
    [], 'Carte de cours : négatif < positif ; de deux négatifs, le plus petit a la plus grande distance'
    ' à zéro ; −7 < −3 ; −2,5 < −2,15', intent='course', carte=True))

ajouter('10-C6-vrai-faux-comparer-relatifs', modele(
    'Cours : vrai ou faux sur la comparaison des relatifs', '5-017', N_ORDRE,
    [vrai_faux(r'$-{{b}} < -{{a}}$', True,
               [r'Les deux nombres sont négatifs : le plus petit a la plus grande distance à zéro.',
                r'${{b}} > {{a}}$, donc $-{{b}} < -{{a}}$.'],
               r'Lequel est le plus loin de $0$ ?', [('a', '1..8'), ('b', '{{eval:a+1}}..12')]),
     vrai_faux(r'${{x}} < {{y}}$', False,
               [r'Les deux nombres sont négatifs : le plus petit a la plus grande distance à zéro.',
                r'${{eval:-y;d}} > {{eval:-x;d}}$, donc ${{y}} < {{x}}$ : l\'affirmation est fausse. On'
                r' compare les dixièmes, pas le nombre de chiffres.'],
               r'Compare leurs distances à zéro, chiffre par chiffre.',
               [('a', '1..9'), ('b', '1..8'), ('x', 'eval:-(100*a+10*b+5)/100;d'),
                ('y', 'eval:-(10*a+b+1)/10;d')]),
     vrai_faux(r'$-{{a}} < 0 < {{b}}$', True,
               [r'Un nombre négatif est plus petit que $0$, et $0$ plus petit qu\'un nombre positif.'],
               r'Où sont ces trois nombres sur la droite graduée ?', [('a', '2..20'), ('b', '2..20')]),
     vrai_faux(r'De deux nombres négatifs, le plus grand est celui qui a la plus grande distance à zéro.',
               False,
               [r'C\'est le contraire : plus un nombre négatif est loin de $0$, plus il est petit.',
                r'Par exemple $-7 < -3$, alors que $7 > 3$.'],
               r'Compare $-7$ et $-3$ sur la droite graduée.')],
    specs_vf(0, True, {'a': 3, 'b': 7}) + specs_vf(1, False, {'a': 3, 'b': 2})
    + specs_vf(2, True, {'a': 5, 'b': 4}) + specs_vf(3, False),
    'Vrai ou faux : −b < −a (b > a), −a,b5 < −a,(b+1) (faux), −a < 0 < b, « le plus grand a la plus'
    ' grande distance à zéro » (faux)', intent='course', delay=20))

_M4_AUTRES = ['Leurs chiffres : celui qui a le plus grand chiffre est le plus grand.',
              'Leur nombre de chiffres : le plus long est le plus grand.',
              'Rien : on ne peut pas comparer deux nombres négatifs.']
ajouter('11-M4-methode-comparer-negatifs', modele(
    'Méthode : comparer deux nombres négatifs', '5-017', N_ORDRE,
    [choix(r'Pour comparer $-{{a}}$ et $-{{b}}$, que regardes-tu ?',
           'Leurs distances à zéro : la plus grande donne le plus petit nombre.', _M4_AUTRES,
           [r'Deux nombres négatifs se comparent par leurs distances à zéro.',
            r'${{b}} > {{a}}$, donc $-{{b}}$ est le plus petit : $-{{b}} < -{{a}}$.'],
           r'Lequel est le plus à gauche sur la droite graduée ?',
           [('a', '2..8'), ('b', '{{eval:a+1}}..15')]),
     choix(r'Pour comparer ${{x}}$ et ${{y}}$, que regardes-tu ?',
           'Leurs distances à zéro : la plus grande donne le plus petit nombre.', _M4_AUTRES,
           [r'Deux nombres négatifs se comparent par leurs distances à zéro.',
            r'${{eval:-x;d}} > {{eval:-y;d}}$, donc ${{x}} < {{y}}$.'],
           r'Lequel est le plus à gauche sur la droite graduée ?',
           [('a', '1..9'), ('c', '6..9'), ('d', '1..4'), ('x', 'eval:-(10*a+c)/10;d'),
            ('y', 'eval:-(100*a+10*d+5)/100;d')])],
    specs_choix(0, 'distances à zéro', ['plus grand chiffre', 'plus de chiffres', 'impossible'],
                {'a': 3, 'b': 7})
    + specs_choix(1, 'distances à zéro', ['plus grand chiffre', 'plus de chiffres', 'impossible'],
                  {'a': 3, 'c': 7, 'd': 2}),
    'Choix : comparer deux négatifs par leurs distances à zéro (entiers ; −3,7 et −3,25) ; pièges :'
    ' le plus grand chiffre, le plus de chiffres, impossible', intent='method', delay=30))

M_A1_INV_G = ('Tu as inversé les bornes : à gauche du signe <, il faut le plus petit des deux entiers,'
              ' celui qui est le plus loin de zéro.')
M_A1_INV_D = ('Tu as inversé les bornes : à droite du signe <, il faut le plus grand des deux entiers,'
              ' celui qui est le plus près de zéro.')
M_A1_OPP = ('Tu as encadré l\'opposé du nombre : il est négatif, les deux entiers qui l\'encadrent'
            ' aussi.')
M_A1_OPP0 = ('Tu as encadré l\'opposé du nombre : il est négatif, il est donc plus petit que zéro.')


def A1_v0(env):
    a, b = env['a'], env['b']
    return [(-(a + 1), [-a, a]), (-a, [-(a + 1), a + 1])]


def A1_v1(env):
    return [(-1, [0]), (0, [-1, 1])]


A1_DOMAINES = {0: ([('a', '1..9'), ('b', '1..9')], []), 1: ([('b', '1..9')], [])}
ajouter('12-A1-encadrer-relatif-entiers-consecutifs', modele(
    'Encadrer un relatif entre deux entiers consécutifs', '5-017', N_ORDRE,
    [saisies('Encadre ce nombre par deux nombres entiers qui se suivent.\n\n$$? < {{x}} < ?$$',
             [('{{eval:-a-1}}', [E('{{eval:-a}}', M_A1_INV_G, 'bornes inversées'),
                                 E('{{a}}', M_A1_OPP, 'encadrement de l\'opposé')]),
              ('{{eval:-a}}', [E('{{eval:-a-1}}', M_A1_INV_D, 'bornes inversées'),
                               E('{{eval:a+1}}', M_A1_OPP, 'encadrement de l\'opposé')])],
             [r'${{x}}$ est négatif, à ${{a}}{,}{{b}}$ unités de zéro : il est entre $-{{eval:a+1}}$ et'
              r' $-{{a}}$.',
              r'Le plus petit des deux est $-{{eval:a+1}}$, le plus loin de zéro.',
              r'$$\textcolor{{{color:primary.0}}}{-{{eval:a+1}} < {{x}} < -{{a}}}$$'],
             r'Place le nombre sur une droite graduée : quels entiers sont juste à sa gauche et juste à sa'
             r' droite ?',
             A1_DOMAINES[0][0] + [('x', 'eval:-(10*a+b)/10;d')], None, decimal=False),
     saisies('Encadre ce nombre par deux nombres entiers qui se suivent.\n\n$$? < {{x}} < ?$$',
             [('-1', [E('0', M_A1_INV_G, 'bornes inversées')]),
              ('0', [E('-1', M_A1_INV_D, 'bornes inversées'), E('1', M_A1_OPP0,
                                                                 'encadrement de l\'opposé')])],
             [r'${{x}}$ est négatif, à moins d\'une unité de zéro : il est entre $-1$ et $0$.',
              r'$$\textcolor{{{color:primary.0}}}{-1 < {{x}} < 0}$$'],
             r'Place le nombre sur une droite graduée : quels entiers sont juste à sa gauche et juste à sa'
             r' droite ?',
             A1_DOMAINES[1][0] + [('x', 'eval:-b/10;d')], None)],
    specs_cases(0, {'a': 4, 'b': 3}, [-5, -4], [[(-4, M_A1_INV_G), (4, M_A1_OPP)],
                                                [(-5, M_A1_INV_D), (5, M_A1_OPP)]])
    + specs_cases(1, {'b': 6}, [-1, 0], [[(0, M_A1_INV_G)], [(-1, M_A1_INV_D), (1, M_A1_OPP0)]]),
    'Encadrer −a,b et −0,b par deux entiers consécutifs ; erreurs prévues : bornes inversées,'
    ' encadrement de l\'opposé', delay=45))

VILLES = r'Ce matin, il fait ${{t}}~\unit{°C}$ à Brest, $-{{a}}~\unit{°C}$ à Oslo et $-{{b}}~\unit{°C}$ à Moscou.'
_p2 = modele(
    'Problème : comparer des relatifs en contexte', '5-122', N_ORDRE,
    [choix(VILLES + ' La ville où il fait le plus froid est :', 'Moscou', ['Oslo', 'Brest'],
           [r'Le plus froid, c\'est la température la plus petite.',
            r'$-{{b}} < -{{a}} < {{t}}$ : il fait le plus froid à Moscou.'],
           r'Quelle température est la plus à gauche sur un thermomètre couché ?',
           [('t', '2..12'), ('a', '2..9'), ('d', '1..6'), ('b', '{{eval:a+d}}')]),
     choix(r'Trois plongeurs sont sous l\'eau : Alix à l\'altitude $-{{a}}~\unit{m}$, Noé à $-{{c}}~\unit{m}$'
           r' et Sami à $-{{b}}~\unit{m}$. Le plus profond est :', 'Noé', ['Alix', 'Sami'],
           [r'Le plus profond a l\'altitude la plus petite, la plus grande distance à zéro.',
            r'$-{{c}} < -{{b}} < -{{a}}$ : Noé est le plus profond.'],
           r'Plus on descend, plus l\'altitude est… ?',
           [('a', '3..9'), ('d', '1..5'), ('f', '1..5'), ('b', '{{eval:a+d}}'), ('c', '{{eval:a+d+f}}')]),
     tirage({'statement': 'Voici les températures relevées à midi pendant cinq jours. Range-les de la plus'
             ' froide à la plus chaude.\n\n```ranger\nsigne: <\n- ${{eval:-q}}~\\unit{°C}$\n'
             '- ${{t}}~\\unit{°C}$\n- ${{eval:-(2*p+1)/2;d}}~\\unit{°C}$\n- ${{eval:1/2;d}}~\\unit{°C}$\n'
             '- ${{eval:-p}}~\\unit{°C}$\n```',
             'variables': [], 'conditions': [],
             'correction': {'steps': [
                 r'Les températures négatives sont les plus froides ; de deux négatives, la plus froide'
                 r' est la plus loin de zéro.',
                 r'$$\textcolor{{{color:primary.0}}}{ {{eval:-(2*p+1)/2;d}} < {{eval:-p}} < {{eval:-q}}'
                 r' < {{eval:1/2;d}} < {{t}} }$$']},
             'hint': r'Commence par les températures négatives : laquelle est la plus loin de zéro ?'},
            [('p', '4..8'), ('q', '1..3'), ('t', '2..9')], None)],
    [], 'Comparer en contexte : la ville la plus froide, le plongeur le plus profond (choix), ranger des'
    ' températures (rangement)', delay=45)
ajouter('13-P2-probleme-comparer-en-contexte', _p2)

# =============================================================================================
# E. Coordonnées d'un point (5-047, 5-128)
# =============================================================================================

VERSO_C7 = [
    r'Un **repère** du plan a une **origine** $O$, un **axe des abscisses** (horizontal) et un **axe des'
    r' ordonnées** (vertical).',
    r'Un point est repéré par ses **coordonnées** : d\'abord l\'**abscisse**, lue sur l\'axe horizontal,'
    r' puis l\'**ordonnée**, lue sur l\'axe vertical.',
    r'$A(3\,;\,-2)$ : $3$ unités vers la droite, $2$ unités vers le bas.',
    r'Un point de l\'axe des abscisses a une ordonnée nulle ; un point de l\'axe des ordonnées a une'
    r' abscisse nulle.',
    '```courbe\nx: -4 ; 4\ny: -4 ; 4\ngrille: 1 ; 1\npoints: A(3 ; -2)\ntaille: petite\n'
    'description: Repère gradué de 1 en 1 et le point A de coordonnées 3 et −2.\n```']
ajouter('14-C7-cours-carte-repere-plan', modele(
    'Cours : le repère du plan', '5-047', N_REP,
    [carte_v(r'Comment lit-on les coordonnées d\'un point dans un repère ? Que veut dire $A(3\,;\,-2)$ ?',
             VERSO_C7, r'Laquelle des deux coordonnées écrit-on en premier ?')],
    [], 'Carte de cours : origine, axes des abscisses et des ordonnées ; abscisse d\'abord ; A(3 ; −2) ;'
    ' points sur les axes', intent='course', carte=True))

ajouter('15-C8-vrai-faux-repere-plan', modele(
    'Cours : vrai ou faux sur le repère du plan', '5-047', N_REP,
    [vrai_faux(r'Le point $A({{a}}\,;\,-{{b}})$ est en dessous de l\'axe des abscisses.', True,
               [r'L\'ordonnée de $A$ est négative.',
                r'Une ordonnée négative place le point en dessous de l\'axe des abscisses.'],
               r'Quelle coordonnée dit « au-dessus » ou « en dessous » ?', [('a', '1..6'), ('b', '1..6')]),
     vrai_faux(r'Le point $B(0\,;\,{{b}})$ est sur l\'axe des abscisses.', False,
               [r'L\'abscisse de $B$ est nulle : $B$ est sur l\'axe des **ordonnées**.',
                r'Un point de l\'axe des abscisses a une **ordonnée** nulle.'],
               r'Laquelle des deux coordonnées est nulle ?', [('b', '1..6')]),
     vrai_faux(r'Dans $A({{a}}\,;\,{{b}})$, le nombre ${{a}}$ se lit sur l\'axe vertical.', False,
               [r'La première coordonnée est l\'abscisse : elle se lit sur l\'axe **horizontal**.',
                r'${{b}}$, l\'ordonnée, se lit sur l\'axe vertical.'],
               r'Quelle coordonnée écrit-on en premier ?', [('a', '1..6'), ('b', '1..6')], ['a!=b']),
     vrai_faux(r'Le point $C(-{{a}}\,;\,{{b}})$ est à gauche de l\'axe des ordonnées.', True,
               [r'L\'abscisse de $C$ est négative.',
                r'Une abscisse négative place le point à gauche de l\'axe des ordonnées.'],
               r'Quelle coordonnée dit « à gauche » ou « à droite » ?', [('a', '1..6'), ('b', '1..6')])],
    specs_vf(0, True, {'a': 3, 'b': 2}) + specs_vf(1, False, {'b': 4})
    + specs_vf(2, False, {'a': 3, 'b': 5}) + specs_vf(3, True, {'a': 2, 'b': 3}),
    'Vrai ou faux : A(a ; −b) sous l\'axe des abscisses, B(0 ; b) sur l\'axe des abscisses (faux),'
    ' abscisse lue sur l\'axe vertical (faux), C(−a ; b) à gauche de l\'axe des ordonnées',
    intent='course', delay=20))

ajouter('16-M5-methode-sens-placer-point', modele(
    'Méthode : dans quel sens partir pour placer un point', '5-128', N_REP,
    [choix(r'Pour placer le point $A(-{{a}}\,;\,{{b}})$, que fais-tu ?',
           r'Depuis l\'origine, je vais de ${{a}}$ unités vers la gauche, puis de ${{b}}$ vers le haut.',
           [r'Depuis l\'origine, je vais de ${{a}}$ unités vers le bas, puis de ${{b}}$ vers la droite.',
            r'Depuis l\'origine, je vais de ${{b}}$ unités vers la gauche, puis de ${{a}}$ vers le haut.',
            r'Depuis l\'origine, je vais de ${{a}}$ unités vers la droite, puis de ${{b}}$ vers le haut.'],
           [r'L\'abscisse $-{{a}}$ se lit sur l\'axe horizontal : négative, elle envoie vers la gauche.',
            r'L\'ordonnée ${{b}}$ se lit sur l\'axe vertical : positive, elle envoie vers le haut.'],
           r'Quelle coordonnée se lit sur l\'axe horizontal ? Que dit son signe ?',
           [('a', '1..5'), ('b', '1..5')], ['a!=b']),
     choix(r'Pour placer le point $A({{a}}\,;\,-{{b}})$, que fais-tu ?',
           r'Depuis l\'origine, je vais de ${{a}}$ unités vers la droite, puis de ${{b}}$ vers le bas.',
           [r'Depuis l\'origine, je vais de ${{a}}$ unités vers la gauche, puis de ${{b}}$ vers le bas.',
            r'Depuis l\'origine, je vais de ${{b}}$ unités vers la droite, puis de ${{a}}$ vers le bas.',
            r'Depuis l\'origine, je vais de ${{a}}$ unités vers le bas, puis de ${{b}}$ vers la droite.'],
           [r'L\'abscisse ${{a}}$ se lit sur l\'axe horizontal : positive, elle envoie vers la droite.',
            r'L\'ordonnée $-{{b}}$ se lit sur l\'axe vertical : négative, elle envoie vers le bas.'],
           r'Quelle coordonnée se lit sur l\'axe horizontal ? Que dit son signe ?',
           [('a', '1..5'), ('b', '1..5')], ['a!=b'])],
    specs_choix(0, 'gauche puis haut', ['bas puis droite', 'coordonnées échangées', 'droite puis haut'],
                {'a': 3, 'b': 2})
    + specs_choix(1, 'droite puis bas', ['gauche puis bas', 'coordonnées échangées', 'bas puis droite'],
                  {'a': 4, 'b': 1}),
    'Choix : sens de déplacement pour placer A(−a ; b) et A(a ; −b) ; pièges : axes échangés,'
    ' coordonnées échangées, signe oublié', intent='method', delay=30))

_m6 = modele(
    'Méthode : les étapes pour lire des coordonnées', '5-047', N_REP,
    [ranger(r'Pour lire les coordonnées d\'un point $A$ dans un repère, range les étapes dans l\'ordre.',
            [r'Repérer l\'origine et ce que vaut une graduation sur chaque axe.',
             r'Depuis $A$, aller verticalement jusqu\'à l\'axe des abscisses et lire l\'abscisse.',
             r'Depuis $A$, aller horizontalement jusqu\'à l\'axe des ordonnées et lire l\'ordonnée.',
             r'Écrire $A(\text{abscisse}\,;\,\text{ordonnée})$.'],
            [r'Les deux axes ne sont pas toujours gradués de la même façon : on les regarde d\'abord.',
             r'On lit l\'abscisse sur l\'axe horizontal, puis l\'ordonnée sur l\'axe vertical.',
             r'On écrit toujours l\'abscisse en premier.'],
            r'Que faut-il savoir des axes avant de lire quoi que ce soit ?')],
    [], 'Étapes à ranger pour lire les coordonnées d\'un point : graduations, abscisse, ordonnée,'
    ' écriture', intent='method', delay=45)
ajouter('17-M6-methode-etapes-lire-coordonnees', _m6)


# =============================================================================================
# Étapes à ranger : ordre affiché relevé par ranger-attendus.ts sous les variables des specs
# =============================================================================================

ORDRES = {
    'M3': {0: (['2', '0', '1'], {'a': 3, 'b': 4}), 1: (['2', '0', '1'], {'b': 6})},
    'M6': {0: (['3', '0', '1', '2'], {})},
    'P2': {2: (['4', '0', '1', '2', '3'], {'p': 5, 'q': 2, 't': 7})},
}


def specs_temperatures(vi, juste, variables):
    """Rangement de nombres : l'ordre juste, puis les deux négatifs entiers échangés."""
    faux = list(juste)
    faux[1], faux[2] = faux[2], faux[1]
    return [spec('Ordre juste', vi, juste, 'correct', variables),
            spec('Erreur : deux températures échangées', vi, faux, 'incorrect', variables)]


def poser_specs_ranger():
    for nom, m in MODELES:
        if nom.startswith('08-M3'):
            m['testSpecs'] = sum((specs_ranger(vi, o, v) for vi, (o, v) in ORDRES['M3'].items() if o), [])
        if nom.startswith('17-M6'):
            m['testSpecs'] = sum((specs_ranger(vi, o, v) for vi, (o, v) in ORDRES['M6'].items() if o), [])
        if nom.startswith('13-P2'):
            o, v = ORDRES['P2'][2]
            m['testSpecs'] = (
                specs_choix(0, 'Moscou', ['Oslo', 'Brest'], {'t': 5, 'a': 4, 'd': 3})
                + specs_choix(1, 'Noé', ['Alix', 'Sami'], {'a': 4, 'd': 2, 'f': 3})
                + (specs_temperatures(2, o, v) if o else []))


# =============================================================================================
# Contrôles par script (A1 : tous les tirages)
# =============================================================================================

def controles_applications():
    n = 0
    for k, fn in ((0, A1_v0), (1, A1_v1)):
        dom, _ = A1_DOMAINES[k]
        noms = [d[0] for d in dom]
        import itertools
        plages = [range(int(e.split('..')[0]), int(e.split('..')[1]) + 1) for _, e in dom]
        for valeurs in itertools.product(*plages):
            env = dict(zip(noms, valeurs))
            for juste, erreurs in fn(env):
                assert all(x != juste for x in erreurs), (k, env, juste, erreurs)
                assert len(set(erreurs)) == len(erreurs), (k, env, erreurs)
                n += 1
    print('cases vérifiées (A1, tous les tirages) :', n)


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
    ancien = {}
    if os.path.exists(chemin):
        ancien = json.load(open(chemin, encoding='utf-8'))
    if 'id' in ancien:
        m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


controles_applications()
poser_specs_ranger()
for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
