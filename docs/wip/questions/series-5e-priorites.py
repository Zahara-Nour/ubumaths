"""Écrit les 17 modèles neufs du chantier series-5e-priorites (5e, « Calculer dans le bon ordre :
les priorités opératoires ») dans scripts/questions/5e-series-priorites/.

Phase 0 validée par David le 2026-12-18 : docs/wip/series-5e-priorites-progress.md, section
« Lot des modèles : phase 0 », groupes A à D (C1 à C7, M1 à M7, A1 à A3).

Formes (comme les lots series-6e-volumes et series-1gen-independance) :
- Cours : cartes à retourner (C1, C3, C4, C6 : `courseCard`, modèles à part, non évaluables) et
  vrai/faux (C2, C5, C7 : `melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier, index 0),
  ou étapes à ranger (M2 : ordre affiché relevé par scripts/questions/ranger-attendus.ts).
  Intention `method`.
- Applications A1, A2, A3 : cases de nombre, trois erreurs prévues par case, vérifiées par script sur
  TOUS les tirages possibles (controles_applications) : aucune erreur n'égale la bonne réponse, deux
  erreurs d'une même case ne tombent jamais sur le même nombre (conditions de tirage au besoin).
Un coup de pouce par variation, qui ne donne jamais la réponse. Jamais `courseQuestion`.

Choix de rédaction :
- Variable `f` (et non `e`, interdite) pour le diviseur de A1 v2.
- Messages d'erreur prévue sans `$` : le juge réécrit les maths (`$x=-3$` → `$x = -3$`).
- A1 : les trois erreurs sont des procédures fausses, adaptées à chaque expression (de gauche à
  droite, parenthèses oubliées, × lu comme +, ÷ oublié...), car « produit fait avant les parenthèses »
  retombe sur « parenthèses oubliées » pour a + b × (c − d).
- A3 : `Calcule.` est la consigne du modèle entier (une consigne d'exercice est par modèle) ; la
  variation 2 (bouteilles) s'écrit en phrase à trou sous cette consigne. `acceptDecimal` sur toutes
  les cases (quotients à une décimale, erreurs décimales).
- A1 : `acceptDecimal` aussi (l'erreur « de gauche à droite » de v2 est décimale).

Rangement : 5-007 et 5-004 → « Nombres et calculs > Entiers : priorités opératoires » ; 5-006 et
5-116 → « … > écriture d'une expression » ; 5-008 → « Nombres et calculs > Entiers : multiplication >
distributivité » ; 5-003 → « Nombres et calculs > Décimaux : calculs > division ».

Usage : python3 docs/wip/questions/series-5e-priorites.py scripts/questions/5e-series-priorites
"""
import json
import os
import re
import sys
from fractions import Fraction

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
N_PRIO = 'Nombres et calculs > Entiers : priorités opératoires'
N_ECRI = "Nombres et calculs > Entiers : priorités opératoires > écriture d'une expression"
N_DIST = 'Nombres et calculs > Entiers : multiplication > distributivité'
N_DIV = 'Nombres et calculs > Décimaux : calculs > division'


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
                   'correction': {'steps': ['{{solution:html}}' + steps[0]] + steps[1:]},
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


# =============================================================================================
# A. Calculer avec les priorités (5-007, 5-004)
# =============================================================================================

VERSO_C1 = [
    r'On calcule d\'abord ce qui est entre **parenthèses**.',
    r'Puis les **multiplications et les divisions**, puis les **additions et les soustractions**.',
    r'À priorité égale, on calcule **de gauche à droite**.',
    r'$$\begin{align} 20 - 2 \times (3 + 4) &= 20 - 2 \times 7 \\ &= 20 - 14 \\ &= 6 \end{align}$$']
ajouter('01-C1-cours-carte-priorites', modele(
    'Cours : les priorités opératoires', '5-007', N_PRIO,
    [carte_v(r'Dans quel ordre calcule-t-on $20 - 2 \times (3 + 4)$ ?', VERSO_C1,
             r'Quel calcul doit-on faire avant tous les autres ?')],
    [], 'Carte de cours : parenthèses, puis × et ÷, puis + et − ; à priorité égale de gauche à'
    ' droite ; exemple 20 − 2 × (3 + 4) = 6', intent='course', carte=True))

ajouter('02-C2-vrai-faux-priorites', modele(
    'Cours : vrai ou faux sur les priorités opératoires', '5-007', N_PRIO,
    [vrai_faux(r'${{a}} + {{b}} \times {{c}} = {{eval:(a+b)*c}}$', False,
               [r'On fait d\'abord la multiplication, puis l\'addition.',
                r'$${{a}} + {{b}} \times {{c}} = {{a}} + {{eval:b*c}} = {{eval:a+b*c}}$$'],
               r'Laquelle des deux opérations passe en premier ?',
               [('a', '2..9'), ('b', '2..9'), ('c', '2..9')]),
     vrai_faux(r'${{a}} - {{b}} - {{c}} = {{eval:a-b+c}}$', False,
               [r'À priorité égale, on calcule de gauche à droite.',
                r'$${{a}} - {{b}} - {{c}} = {{eval:a-b}} - {{c}} = {{eval:a-b-c}}$$'],
               r'Dans quel sens fait-on deux soustractions qui se suivent ?',
               [('a', '15..30'), ('b', '4..9'), ('c', '2..3')]),
     vrai_faux(r'${{a}} \div {{b}} \times {{c}} = {{eval:k*c}}$', True,
               [r'À priorité égale, on calcule de gauche à droite.',
                r'$${{a}} \div {{b}} \times {{c}} = {{k}} \times {{c}} = {{eval:k*c}}$$'],
               r'Une division et une multiplication ont la même priorité : dans quel sens les fait-on ?',
               [('b', '2..6'), ('k', '2..6'), ('c', '2..6'), ('a', '{{eval:b*k}}')]),
     vrai_faux(r'${{a}} \times ({{b}} + {{c}}) = {{a}} \times {{b}} + {{c}}$', False,
               [r'On calcule d\'abord la parenthèse.',
                r'À gauche : ${{a}} \times ({{b}} + {{c}}) = {{a}} \times {{eval:b+c}} = {{eval:a*(b+c)}}$.'
                r' À droite : ${{a}} \times {{b}} + {{c}} = {{eval:a*b}} + {{c}} = {{eval:a*b+c}}$.'],
               r'Calcule chaque membre dans le bon ordre, puis compare.',
               [('a', '2..9'), ('b', '2..9'), ('c', '2..9')])],
    specs_vf(0, False, {'a': 5, 'b': 3, 'c': 4}) + specs_vf(1, False, {'a': 20, 'b': 8, 'c': 2})
    + specs_vf(2, True, {'b': 4, 'k': 6, 'c': 2}) + specs_vf(3, False, {'a': 3, 'b': 2, 'c': 5}),
    'Vrai ou faux : × avant +, deux soustractions de gauche à droite, ÷ puis × de gauche à droite,'
    ' parenthèse d\'abord ; la correction refait le calcul dans le bon ordre',
    intent='course', delay=20))

# M1 : trois nombres, deux calculs voisins ; le piège est le calcul de gauche, ou « on ne peut pas
# savoir ». Bonne réponse écrite en premier.
ajouter('03-M1-methode-quel-calcul-en-premier', modele(
    'Méthode : quel calcul faire en premier', '5-007', N_PRIO,
    [choix('Dans ce calcul, quel calcul fait-on en premier ?\n\n$${{a}} - {{b}} \\times {{c}}$$',
           r'${{b}} \times {{c}}$', [r'${{a}} - {{b}}$', 'On ne peut pas savoir.'],
           [r'La multiplication a priorité sur la soustraction.',
            r'On commence donc par ${{b}} \times {{c}}$.'],
           r'Rappelle-toi l\'ordre : parenthèses, puis $\times$ et $\div$, puis $+$ et $-$.',
           [('a', '30..60'), ('b', '2..5'), ('c', '2..5')]),
     choix('Dans ce calcul, quel calcul fait-on en premier ?\n\n$${{a}} \\times ({{b}} + {{c}})$$',
           r'${{b}} + {{c}}$', [r'${{a}} \times {{b}}$', 'On ne peut pas savoir.'],
           [r'Ce qui est entre parenthèses se calcule avant tout le reste.',
            r'On commence donc par ${{b}} + {{c}}$.'],
           r'Rappelle-toi l\'ordre : parenthèses, puis $\times$ et $\div$, puis $+$ et $-$.',
           [('a', '2..9'), ('b', '2..9'), ('c', '2..9')]),
     choix('Dans ce calcul, quel calcul fait-on en premier ?\n\n$${{a}} - {{b}} + {{c}}$$',
           r'${{a}} - {{b}}$', [r'${{b}} + {{c}}$', 'On ne peut pas savoir.'],
           [r'La soustraction et l\'addition ont la même priorité : on va de gauche à droite.',
            r'On commence donc par ${{a}} - {{b}}$.'],
           r'Rappelle-toi l\'ordre : parenthèses, puis $\times$ et $\div$, puis $+$ et $-$.',
           [('a', '15..30'), ('b', '4..9'), ('c', '2..9')]),
     choix('Dans ce calcul, quel calcul fait-on en premier ?\n\n$${{a}} \\div {{b}} \\times {{c}}$$',
           r'${{a}} \div {{b}}$', [r'${{b}} \times {{c}}$', 'On ne peut pas savoir.'],
           [r'La division et la multiplication ont la même priorité : on va de gauche à droite.',
            r'On commence donc par ${{a}} \div {{b}}$.'],
           r'Rappelle-toi l\'ordre : parenthèses, puis $\times$ et $\div$, puis $+$ et $-$.',
           [('b', '2..6'), ('k', '2..6'), ('c', '2..6'), ('a', '{{eval:b*k}}')])],
    specs_choix(0, 'b × c', ['a − b', 'on ne peut pas savoir'], {'a': 40, 'b': 3, 'c': 4})
    + specs_choix(1, 'b + c', ['a × b', 'on ne peut pas savoir'], {'a': 5, 'b': 3, 'c': 4})
    + specs_choix(2, 'a − b', ['b + c', 'on ne peut pas savoir'], {'a': 20, 'b': 8, 'c': 5})
    + specs_choix(3, 'a ÷ b', ['b × c', 'on ne peut pas savoir'], {'b': 4, 'k': 6, 'c': 2}),
    'Choix du calcul à faire en premier : a − b × c (b × c), a × (b + c) (b + c), a − b + c (a − b),'
    ' a ÷ b × c (a ÷ b) ; pièges : le calcul de gauche, « on ne peut pas savoir »',
    intent='method', delay=20))

# M2 : étapes à ranger. Ordre affiché relevé par ranger-attendus.ts (voir ORDRE_M2 plus bas).
ORDRE_M2 = {0: ['2', '0', '1'], 1: ['2', '0', '1']}  # relevé par ranger-attendus.ts
VAR_M2 = {0: {'a': 30, 'b': 4, 'c': 2, 'd': 3}, 1: {'a': 30, 'b': 4, 'c': 2, 'd': 3}}
_m2 = modele(
    'Méthode : les étapes d\'un calcul avec priorités', '5-004', N_PRIO,
    [ranger(r'Pour calculer $${{a}} - {{b}} \times ({{c}} + {{d}})$$, range les étapes dans l\'ordre.',
            [r'${{c}} + {{d}} = {{eval:c+d}}$',
             r'${{b}} \times {{eval:c+d}} = {{eval:b*(c+d)}}$',
             r'${{a}} - {{eval:b*(c+d)}} = {{eval:a-b*(c+d)}}$'],
            [r'On calcule d\'abord la parenthèse : ${{c}} + {{d}} = {{eval:c+d}}$.',
             r'Puis la multiplication : ${{b}} \times {{eval:c+d}} = {{eval:b*(c+d)}}$.',
             r'Enfin la soustraction : ${{a}} - {{eval:b*(c+d)}} = {{eval:a-b*(c+d)}}$.'],
            r'Quel calcul passe avant tous les autres ?',
            [('a', '30..50'), ('b', '2..5'), ('c', '2..5'), ('d', '2..5')], ['a>b*(c+d)']),
     ranger(r'Pour calculer $${{a}} - {{b}} \times {{c}} + {{d}}$$, range les étapes dans l\'ordre.',
            [r'${{b}} \times {{c}} = {{eval:b*c}}$',
             r'${{a}} - {{eval:b*c}} = {{eval:a-b*c}}$',
             r'${{eval:a-b*c}} + {{d}} = {{eval:a-b*c+d}}$'],
            [r'Sans parenthèses, on commence par la multiplication : ${{b}} \times {{c}} = {{eval:b*c}}$.',
             r'Puis on va de gauche à droite : ${{a}} - {{eval:b*c}} = {{eval:a-b*c}}$.',
             r'Enfin ${{eval:a-b*c}} + {{d}} = {{eval:a-b*c+d}}$.'],
            r'Il n\'y a pas de parenthèses : qu\'est-ce qui passe en premier ?',
            [('a', '20..40'), ('b', '2..5'), ('c', '2..5'), ('d', '2..9')], ['a>b*c'])],
    [], 'Étapes à ranger : a − b × (c + d) (parenthèse, produit, différence) et a − b × c + d'
    ' (produit, différence, somme)', intent='method', delay=45)
_m2['testSpecs'] = (specs_ranger(0, ORDRE_M2[0], VAR_M2[0]) + specs_ranger(1, ORDRE_M2[1], VAR_M2[1]))
ajouter('04-M2-methode-etapes-priorites', _m2)


def A1_v0(env):
    a, b, c, d = env['a'], env['b'], env['c'], env['d']
    return (a + b * (c - d), [(a + b) * (c - d), a + b * c - d, a + b + (c - d)])


def A1_v1(env):
    a, b, c, d = env['a'], env['b'], env['c'], env['d']
    return ((a + b) * c - d, [(a + b) * (c - d), a + b * c - d, a + b + c - d])


def A1_v2(env):
    a, b, c, d, f, q = env['a'], env['b'], env['c'], env['d'], env['f'], env['q']
    s = c + d
    return (a * b - q, [Fraction(a * b - s, f), a * b - (c + Fraction(d, f)), a * b - s])


M_GD = ('Tu as calculé de gauche à droite sans respecter les priorités : la multiplication se fait'
        ' avant l\'addition et la soustraction.')
M_PAR = ('Tu as oublié les parenthèses : ce qui est entre parenthèses se calcule en premier, avant'
         ' la multiplication.')
M_PLUS = ('Tu as lu le signe de multiplication comme une addition : il faut multiplier, pas'
          ' additionner.')
M_SOUS = ('Tu as fait la soustraction avant la multiplication : multiplie d\'abord, puis soustrais.')
M_GD2 = ('Tu as divisé tout le début du calcul : la division ne porte que sur la parenthèse, et on'
         ' multiplie avant de soustraire.')
M_QUOT = ('Tu as fait la division avant d\'additionner : la parenthèse se calcule en premier, puis'
          ' on divise sa valeur.')
M_OUBLI = 'Tu as oublié de diviser le résultat de la parenthèse.'

A1_DOMAINES = {
    0: ([('a', '2..20'), ('b', '2..9'), ('c', '6..15'), ('d', '2..9')],
        ['c-d>=3', 'a*(c-d-1)!=(b-1)*d']),
    1: ([('a', '3..12'), ('b', '3..9'), ('c', '3..9'), ('d', '2..8')],
        ['c>d', 'a*(c-d-1)!=d*(b-1)']),
    2: ([('q', '2..6'), ('f', '2..5'), ('s', '{{eval:f*q}}'), ('c', '2..{{s}}'),
         ('d', '{{eval:s-c}}'), ('a', '6..9'), ('b', '6..9')],
        ['c<s', 'a*b>s']),
}
ajouter('05-A1-calculer-parentheses-priorites', modele(
    'Calculer avec des parenthèses et des priorités', '5-007', N_PRIO,
    [saisies(r'$${{a}} + {{b}} \times ({{c}} - {{d}}) = ?$$',
             [('{{eval:a+b*(c-d)}}', [
                 E('{{eval:(a+b)*(c-d)}}', M_GD, 'de gauche à droite'),
                 E('{{eval:a+b*c-d}}', M_PAR, 'parenthèses oubliées'),
                 E('{{eval:a+b+(c-d)}}', M_PLUS, '× lu comme +')])],
             [r'On calcule d\'abord la parenthèse, puis la multiplication, puis l\'addition.',
              r'$$\begin{align} {{a}} + {{b}} \times ({{c}} - {{d}}) &= {{a}} + {{b}} \times {{eval:c-d}} \\ '
              r'&= {{a}} + {{eval:b*(c-d)}} \\ &= {{eval:a+b*(c-d)}} \end{align}$$'],
             r'Commence par ce qui est entre parenthèses.',
             A1_DOMAINES[0][0], A1_DOMAINES[0][1], decimal=True),
     saisies(r'$$({{a}} + {{b}}) \times {{c}} - {{d}} = ?$$',
             [('{{eval:(a+b)*c-d}}', [
                 E('{{eval:(a+b)*(c-d)}}', M_SOUS, 'soustraction avant la multiplication'),
                 E('{{eval:a+b*c-d}}', M_PAR, 'parenthèses oubliées'),
                 E('{{eval:a+b+c-d}}', M_PLUS, '× lu comme +')])],
             [r'On calcule d\'abord la parenthèse, puis la multiplication, puis la soustraction.',
              r'$$\begin{align} ({{a}} + {{b}}) \times {{c}} - {{d}} &= {{eval:a+b}} \times {{c}} - {{d}} \\ '
              r'&= {{eval:(a+b)*c}} - {{d}} \\ &= {{eval:(a+b)*c-d}} \end{align}$$'],
             r'Commence par ce qui est entre parenthèses.',
             A1_DOMAINES[1][0], A1_DOMAINES[1][1], decimal=True),
     saisies(r'$${{a}} \times {{b}} - ({{c}} + {{d}}) \div {{f}} = ?$$',
             [('{{eval:a*b-q}}', [
                 E('{{eval:(a*b-s)/f}}', M_GD2, 'de gauche à droite'),
                 E('{{eval:a*b-(c+d/f)}}', M_QUOT, 'quotient avant la parenthèse'),
                 E('{{eval:a*b-s}}', M_OUBLI, 'division oubliée')])],
             [r'On calcule d\'abord la parenthèse, puis le produit et le quotient, puis la soustraction.',
              r'$$\begin{align} {{a}} \times {{b}} - ({{c}} + {{d}}) \div {{f}} &= {{a}} \times {{b}} - {{s}} \div {{f}} \\ '
              r'&= {{eval:a*b}} - {{q}} \\ &= {{eval:a*b-q}} \end{align}$$'],
             r'Commence par ce qui est entre parenthèses.',
             A1_DOMAINES[2][0], A1_DOMAINES[2][1], decimal=True)],
    specs_cases(0, {'a': 5, 'b': 3, 'c': 9, 'd': 4}, [5 + 3 * 5],
                [[(8 * 5, M_GD), (5 + 27 - 4, M_PAR), (5 + 3 + 5, M_PLUS)]])
    + specs_cases(1, {'a': 4, 'b': 3, 'c': 5, 'd': 6}, [(4 + 3) * 5 - 6],
                  [[(7 * (5 - 6), M_SOUS), (4 + 15 - 6, M_PAR), (4 + 3 + 5 - 6, M_PLUS)]])
    + specs_cases(2, {'q': 3, 'f': 2, 'c': 2, 'd': 4, 'a': 7, 'b': 6}, [42 - 3],
                  [[(Fraction(42 - 6, 2), M_GD2), (Fraction(42) - (2 + Fraction(4, 2)), M_QUOT),
                    (42 - 6, M_OUBLI)]]),
    'Calculer avec des parenthèses et des priorités : a + b × (c − d), (a + b) × c − d,'
    ' a × b − (c + d) ÷ f ; erreurs prévues : gauche à droite, parenthèses oubliées, × lu comme +',
    instruction='Calcule.', delay=45))

# =============================================================================================
# B. Écrire un calcul en une ligne (5-006, 5-116)
# =============================================================================================

VERSO_C3 = [
    r'Un calcul porte le nom de sa **dernière** opération : une **somme**, une **différence**, un'
    r' **produit** ou un **quotient**.',
    r'Dans une somme, les nombres que l\'on additionne sont les **termes** ; dans un produit, les'
    r' nombres que l\'on multiplie sont les **facteurs**.',
    r'$3 + 4 \times 5$ est une **somme** : ses termes sont $3$ et $4 \times 5$.',
    r'$(3 + 4) \times 5$ est un **produit** : ses facteurs sont $3 + 4$ et $5$.']
ajouter('06-C3-cours-carte-nommer-un-calcul', modele(
    'Cours : nommer un calcul', '5-006', N_ECRI,
    [carte_v(r'Comment nomme-t-on $3 + 4 \times 5$ et $(3 + 4) \times 5$ ?', VERSO_C3,
             r'Quelle est la dernière opération que l\'on effectue ?')],
    [], 'Carte de cours : un calcul porte le nom de sa dernière opération ; termes, facteurs ;'
    ' 3 + 4 × 5 est une somme, (3 + 4) × 5 un produit', intent='course', carte=True))

ajouter('07-M3-methode-faut-il-des-parentheses', modele(
    'Méthode : faut-il des parenthèses ?', '5-116', N_ECRI,
    [choix(r'Pour écrire en une ligne « ajoute ${{a}}$ à ${{b}}$, puis multiplie le résultat par'
           r' ${{c}}$ », faut-il des parenthèses ?',
           'Oui : sans parenthèses, la multiplication passerait avant l\'addition.',
           ['Non : on écrit les calculs dans l\'ordre où on les lit.',
            'Non : l\'addition passe toujours avant la multiplication.',
            'Oui : une addition s\'écrit toujours entre parenthèses.'],
           [r'On veut faire l\'addition d\'abord, mais la multiplication a priorité.',
            r'Il faut donc des parenthèses : $({{b}} + {{a}}) \times {{c}}$.'],
           r'Écris le calcul sans parenthèses : dans quel ordre le calculerait-on ?',
           [('a', '2..9'), ('b', '2..9'), ('c', '2..9')]),
     choix(r'Pour écrire en une ligne « multiplie ${{a}}$ par ${{b}}$, puis ajoute ${{c}}$ », faut-il'
           r' des parenthèses ?',
           'Non : la multiplication est déjà faite en premier.',
           ['Oui : sans parenthèses, l\'addition passerait avant la multiplication.',
            'Oui : il faut des parenthèses dès qu\'il y a deux opérations.',
            'Non : on calcule toujours de gauche à droite.'],
           [r'On veut faire la multiplication d\'abord, et elle a déjà priorité.',
            r'On écrit simplement ${{a}} \times {{b}} + {{c}}$.'],
           r'Écris le calcul sans parenthèses : dans quel ordre le calculerait-on ?',
           [('a', '2..9'), ('b', '2..9'), ('c', '2..9')]),
     choix(r'Pour écrire en une ligne « soustrais ${{b}}$ de ${{a}}$, puis divise le résultat par'
           r' ${{c}}$ », faut-il des parenthèses ?',
           'Oui : sans parenthèses, la division passerait avant la soustraction.',
           ['Non : on écrit les calculs dans l\'ordre où on les lit.',
            'Non : la soustraction passe toujours avant la division.',
            'Oui : une soustraction s\'écrit toujours entre parenthèses.'],
           [r'On veut faire la soustraction d\'abord, mais la division a priorité.',
            r'Il faut donc des parenthèses : $({{a}} - {{b}}) \div {{c}}$.'],
           r'Écris le calcul sans parenthèses : dans quel ordre le calculerait-on ?',
           [('c', '2..5'), ('k', '2..6'), ('b', '2..9'), ('a', '{{eval:b+c*k}}')])],
    specs_choix(0, 'oui : multiplication avant', ['non : ordre de lecture', 'non : + avant ×',
                                                  'oui : addition toujours entre parenthèses'],
                {'a': 3, 'b': 5, 'c': 2})
    + specs_choix(1, 'non : × déjà en premier', ['oui : + avant ×', 'oui : toujours deux opérations',
                                                 'non : toujours de gauche à droite'],
                  {'a': 3, 'b': 5, 'c': 2})
    + specs_choix(2, 'oui : division avant', ['non : ordre de lecture', 'non : − avant ÷',
                                              'oui : soustraction toujours entre parenthèses'],
                  {'c': 2, 'k': 3, 'b': 4}),
    'Choix : des parenthèses sont-elles nécessaires ? (ajoute puis multiplie : oui ; multiplie puis'
    ' ajoute : non ; soustrais puis divise : oui), chaque réponse avec sa raison',
    intent='method', delay=30))

ajouter('08-M4-methode-quelle-operation-regarder', modele(
    'Méthode : quelle opération regarder pour nommer un calcul', '5-006', N_ECRI,
    [choix(r'Pour dire si $${{a}} \times ({{b}} - {{c}})$$ est une somme, une différence, un produit'
           r' ou un quotient, quelle opération regarde-t-on ?',
           'La dernière opération effectuée.',
           ['La première opération écrite.', 'L\'opération entre parenthèses.',
            'L\'opération la plus prioritaire.'],
           [r'Le calcul porte le nom de sa dernière opération.',
            r'On calcule d\'abord ${{b}} - {{c}}$, et la dernière opération est la multiplication : c\'est'
            r' un produit.'],
           r'Dans quel ordre calcule-t-on ? Quelle opération vient en dernier ?',
           [('a', '2..9'), ('b', '6..9'), ('c', '2..5')]),
     choix(r'Pour dire si $${{a}} + {{b}} \div {{c}}$$ est une somme, une différence, un produit ou un'
           r' quotient, quelle opération regarde-t-on ?',
           'La dernière opération effectuée.',
           ['La dernière opération écrite.', 'La première opération écrite.',
            'L\'opération la plus prioritaire.'],
           [r'Le calcul porte le nom de sa dernière opération.',
            r'On calcule d\'abord ${{b}} \div {{c}}$, et la dernière opération est l\'addition : c\'est'
            r' une somme.'],
           r'Dans quel ordre calcule-t-on ? Quelle opération vient en dernier ?',
           [('c', '2..5'), ('k', '2..6'), ('b', '{{eval:c*k}}'), ('a', '2..9')])],
    specs_choix(0, 'dernière effectuée', ['première écrite', 'entre parenthèses',
                                          'la plus prioritaire'], {'a': 7, 'b': 8, 'c': 3})
    + specs_choix(1, 'dernière effectuée', ['dernière écrite', 'première écrite',
                                            'la plus prioritaire'], {'c': 2, 'k': 4, 'a': 7}),
    'Choix : pour nommer un calcul on regarde la dernière opération effectuée ; pièges : la première'
    ' écrite, celle entre parenthèses, la prioritaire', intent='method', delay=30))

# =============================================================================================
# C. Distributivité (5-008)
# =============================================================================================

VERSO_C4 = [
    r'$k \times (a + b) = k \times a + k \times b$ et $k \times (a - b) = k \times a - k \times b$.',
    r'De gauche à droite, on **développe** ; de droite à gauche, on **factorise**.',
    r'Développer aide à calculer de tête : $7 \times 102 = 7 \times 100 + 7 \times 2 = 700 + 14 = 714$.',
    r'Factoriser aide à calculer astucieusement : $23 \times 7 + 23 \times 3 = 23 \times (7 + 3)'
    r' = 23 \times 10 = 230$.']
ajouter('09-C4-cours-carte-distributivite', modele(
    'Cours : la distributivité', '5-008', N_DIST,
    [carte_v(r'Que dit la distributivité de la multiplication sur l\'addition et la soustraction ?',
             VERSO_C4, r'Comment multiplier un nombre par une somme sans calculer la somme ?')],
    [], 'Carte de cours : k × (a + b) = k × a + k × b et k × (a − b) = k × a − k × b ; développer,'
    ' factoriser ; 7 × 102 = 714 ; 23 × 7 + 23 × 3 = 230', intent='course', carte=True))

ajouter('10-C5-vrai-faux-distributivite', modele(
    'Cours : vrai ou faux sur la distributivité', '5-008', N_DIST,
    [vrai_faux(r'${{a}} \times ({{b}} + {{c}}) = {{a}} \times {{b}} + {{c}}$', False,
               [r'Le facteur ${{a}}$ doit multiplier **chaque** terme de la parenthèse.',
                r'${{a}} \times ({{b}} + {{c}}) = {{a}} \times {{b}} + {{a}} \times {{c}}$, ce qui n\'est'
                r' pas ${{a}} \times {{b}} + {{c}}$.'],
               r'Le facteur de la parenthèse multiplie-t-il tous les termes ?',
               [('a', '2..9'), ('b', '2..9'), ('c', '2..9')]),
     vrai_faux(r'${{a}} \times {{b}} + {{a}} \times {{c}} = {{a}} \times {{eval:b+c}}$', True,
               [r'On factorise : le facteur commun ${{a}}$ multiplie la somme ${{b}} + {{c}}$.',
                r'${{a}} \times {{b}} + {{a}} \times {{c}} = {{a}} \times ({{b}} + {{c}}) = {{a}} \times'
                r' {{eval:b+c}}$.'],
               r'Quel facteur est commun aux deux produits ?',
               [('a', '3..9'), ('b', '2..9'), ('c', '2..9')]),
     vrai_faux(r'${{a}} \times 99 = {{a}} \times 100 - {{a}}$', True,
               [r'$99 = 100 - 1$, donc ${{a}} \times 99 = {{a}} \times (100 - 1)$.',
                r'${{a}} \times (100 - 1) = {{a}} \times 100 - {{a}} \times 1 = {{a}} \times 100 - {{a}}$.'],
               r'Écris $99$ comme une différence.',
               [('a', '3..19')]),
     vrai_faux(r'${{a}} \times {{b}} + {{a}} \times {{c}} = {{a}} \times {{eval:b*c}}$', False,
               [r'On factorise : le facteur commun ${{a}}$ multiplie la **somme** ${{b}} + {{c}}$, pas le'
                r' produit.',
                r'${{a}} \times {{b}} + {{a}} \times {{c}} = {{a}} \times {{eval:b+c}}$, et'
                r' ${{eval:b+c}} \neq {{eval:b*c}}$.'],
               r'Après avoir factorisé, que reste-t-il dans la parenthèse : une somme ou un produit ?',
               [('a', '2..9'), ('b', '2..6'), ('c', '2..6')], ['b+c!=b*c'])],
    specs_vf(0, False, {'a': 5, 'b': 4, 'c': 3}) + specs_vf(1, True, {'a': 6, 'b': 7, 'c': 3})
    + specs_vf(2, True, {'a': 8}) + specs_vf(3, False, {'a': 4, 'b': 3, 'c': 5}),
    'Vrai ou faux : k × (a + b) ≠ k × a + b ; a × b + a × c = a × (b + c) ; a × 99 = a × 100 − a ;'
    ' a × b + a × c ≠ a × (b × c)', intent='course', delay=20))

ajouter('11-M5-methode-factoriser-calcul-astucieux', modele(
    'Méthode : factoriser pour calculer astucieusement', '5-008', N_DIST,
    [choix(r'Pour calculer astucieusement $${{a}} \times {{b}} + {{a}} \times {{eval:10-b}}$$, par'
           r' quelle écriture commence-t-on ?',
           r'${{a}} \times ({{b}} + {{eval:10-b}})$',
           [r'${{a}} \times {{b}} \times {{eval:10-b}}$',
            r'$({{a}} + {{a}}) \times ({{b}} + {{eval:10-b}})$',
            r'${{a}} \times {{b}} + {{eval:10-b}}$'],
           [r'${{a}}$ est le facteur commun aux deux produits : on le met en facteur.',
            r'${{a}} \times ({{b}} + {{eval:10-b}}) = {{a}} \times 10$.'],
           r'Quel nombre se retrouve dans les deux produits ?',
           [('a', '12..48'), ('b', '2..8')], ['b!=5']),
     choix(r'Pour calculer astucieusement $${{a}} \times {{eval:b+10}} - {{a}} \times {{b}}$$, par'
           r' quelle écriture commence-t-on ?',
           r'${{a}} \times ({{eval:b+10}} - {{b}})$',
           [r'${{a}} \times {{eval:b+10}} \times {{b}}$',
            r'$({{a}} - {{a}}) \times ({{eval:b+10}} - {{b}})$',
            r'${{a}} \times {{eval:b+10}} - {{b}}$'],
           [r'${{a}}$ est le facteur commun aux deux produits : on le met en facteur.',
            r'${{a}} \times ({{eval:b+10}} - {{b}}) = {{a}} \times 10$.'],
           r'Quel nombre se retrouve dans les deux produits ?',
           [('a', '12..48'), ('b', '2..8')])],
    specs_choix(0, 'a × (b + c)', ['a × b × c', '(a + a) × (b + c)', 'a × b + c'],
                {'a': 37, 'b': 8}) + specs_choix(
        1, 'a × (b − c)', ['a × b × c', '(a − a) × (b − c)', 'a × b − c'], {'a': 37, 'b': 2}),
    'Choix : factoriser a × b + a × c et a × b − a × c pour obtenir un facteur 10 ; pièges : produit'
    ' de trois facteurs, (a + a) × (b + c), a × b + c', intent='method', delay=30))

ajouter('12-M6-methode-developper-calcul-de-tete', modele(
    'Méthode : développer pour calculer de tête', '5-008', N_DIST,
    [choix(r'Pour calculer de tête $${{k}} \times {{eval:100+d}}$$, par quelle écriture commence-t-on ?',
           r'${{k}} \times 100 + {{k}} \times {{d}}$',
           [r'${{k}} \times 100 + {{d}}$', r'${{k}} \times 10 \times {{d}}$',
            r'${{k}} \times 100 \times {{d}}$'],
           [r'${{eval:100+d}} = 100 + {{d}}$, donc on multiplie ${{k}}$ par $100$ et par ${{d}}$.',
            r'${{k}} \times {{eval:100+d}} = {{k}} \times 100 + {{k}} \times {{d}}$.'],
           r'Écris $' + '{{eval:100+d}}' + r'$ comme une somme avec $100$.',
           [('k', '12..29'), ('d', '2..3')]),
     choix(r'Pour calculer de tête $${{k}} \times 99$$, par quelle écriture commence-t-on ?',
           r'${{k}} \times 100 - {{k}}$',
           [r'${{k}} \times 100 - 1$', r'${{k}} \times 100 + {{k}}$', r'${{k}} \times 10 \times 9$'],
           [r'$99 = 100 - 1$, donc on multiplie ${{k}}$ par $100$ et par $1$ avant de soustraire.',
            r'${{k}} \times 99 = {{k}} \times 100 - {{k}} \times 1 = {{k}} \times 100 - {{k}}$.'],
           r'Écris $99$ comme une différence avec $100$.',
           [('k', '12..29')])],
    specs_choix(0, 'k × 100 + k × d', ['k × 100 + d', 'k × 10 × d', 'k × 100 × d'],
                {'k': 15, 'd': 2})
    + specs_choix(1, 'k × 100 − k', ['k × 100 − 1', 'k × 100 + k', 'k × 10 × 9'], {'k': 15}),
    'Choix : développer k × 102 (k × 100 + k × 2) et k × 99 (k × 100 − k) pour calculer de tête ;'
    ' pièges : k × 100 + 2, k × 10 × 2, k × 100 × 2', intent='method', delay=30))

# A2 : trois erreurs par case, distinctes de la réponse et entre elles (controles_applications)

A2_ERR = {
    0: lambda env: (env['k'] * (10 + env['c']),
                    [env['k'] * 10 + env['c'], env['k'] * 10, 10 + env['k'] * env['c']]),
    1: lambda env: (env['k'] * (100 + env['d']),
                    [env['k'] * 100 + env['d'], env['k'] * 100, 10 * env['k'] + env['k'] * env['d']]),
    2: lambda env: (env['k'] * (100 - env['d']),
                    [env['k'] * 100 + env['k'] * env['d'], env['k'] * 100 - env['d'],
                     10 * env['k'] - env['k'] * env['d']]),
}
A2_DOMAINES = {
    0: ([('k', '12..29'), ('c', '2..9')], ['k*(10-c)!=10']),
    1: ([('k', '12..29'), ('d', '1..2')], []),
    2: ([('k', '12..29'), ('d', '1..2')], []),
}
M_A2_0 = ['Tu as ajouté le deuxième terme sans le multiplier : il faut le multiplier par le facteur, lui aussi.',
          'Tu as oublié le deuxième terme de la somme : il faut aussi le multiplier par le facteur.',
          'Tu as multiplié seulement le deuxième terme : le facteur doit multiplier les deux termes.']
M_A2_1 = ['Tu as ajouté le petit nombre sans le multiplier : il faut le multiplier par le facteur, lui aussi.',
          'Tu as oublié le petit nombre : il faut aussi le multiplier par le facteur.',
          'Tu as remplacé 100 par 10 : décompose bien le nombre avec 100.']
M_A2_2 = ['Tu as ajouté au lieu de retrancher : 99 ou 98 est juste en dessous de 100, on retranche.',
          'Tu as retranché le petit nombre sans le multiplier : il faut le multiplier par le facteur.',
          'Tu as remplacé 100 par 10 : décompose bien le nombre avec 100.']
ajouter('13-A2-calculer-astucieusement-developpant', modele(
    'Calculer astucieusement en développant', '5-008', N_DIST,
    [saisies(r'$${{k}} \times (10 + {{c}}) = ?$$',
             [('{{eval:k*(10+c)}}', [
                 E('{{eval:k*10+c}}', M_A2_0[0], 'second terme non multiplié'),
                 E('{{eval:k*10}}', M_A2_0[1], 'second produit oublié'),
                 E('{{eval:10+k*c}}', M_A2_0[2], 'premier terme non multiplié')])],
             [r'On multiplie ${{k}}$ par chaque terme de la somme.',
              r'$$\begin{align} {{k}} \times (10 + {{c}}) &= {{k}} \times 10 + {{k}} \times {{c}} \\ '
              r'&= {{eval:k*10}} + {{eval:k*c}} \\ &= {{eval:k*(10+c)}} \end{align}$$'],
             r'Multiplie ${{k}}$ par $10$, puis par l\'autre terme, et additionne.',
             A2_DOMAINES[0][0], A2_DOMAINES[0][1]),
     saisies(r'$${{k}} \times {{eval:100+d}} = ?$$',
             [('{{eval:k*(100+d)}}', [
                 E('{{eval:k*100+d}}', M_A2_1[0], 'second produit non calculé'),
                 E('{{eval:k*100}}', M_A2_1[1], 'second produit oublié'),
                 E('{{eval:k*10+k*d}}', M_A2_1[2], '10 au lieu de 100')])],
             [r'${{eval:100+d}} = 100 + {{d}}$ : on multiplie ${{k}}$ par chaque terme.',
              r'$$\begin{align} {{k}} \times {{eval:100+d}} &= {{k}} \times 100 + {{k}} \times {{d}} \\ '
              r'&= {{eval:k*100}} + {{eval:k*d}} \\ &= {{eval:k*(100+d)}} \end{align}$$'],
             r'Décompose le grand nombre avec $100$.',
             A2_DOMAINES[1][0], A2_DOMAINES[1][1]),
     saisies(r'$${{k}} \times {{eval:100-d}} = ?$$',
             [('{{eval:k*(100-d)}}', [
                 E('{{eval:k*100+k*d}}', M_A2_2[0], 'signe inversé'),
                 E('{{eval:k*100-d}}', M_A2_2[1], 'second produit non calculé'),
                 E('{{eval:k*10-k*d}}', M_A2_2[2], '10 au lieu de 100')])],
             [r'${{eval:100-d}} = 100 - {{d}}$ : on multiplie ${{k}}$ par chaque terme.',
              r'$$\begin{align} {{k}} \times {{eval:100-d}} &= {{k}} \times 100 - {{k}} \times {{d}} \\ '
              r'&= {{eval:k*100}} - {{eval:k*d}} \\ &= {{eval:k*(100-d)}} \end{align}$$'],
             r'Décompose le grand nombre avec $100$ et une soustraction.',
             A2_DOMAINES[2][0], A2_DOMAINES[2][1])],
    specs_cases(0, {'k': 15, 'c': 3}, [15 * 13],
                [[(15 * 10 + 3, M_A2_0[0]), (150, M_A2_0[1]), (10 + 45, M_A2_0[2])]])
    + specs_cases(1, {'k': 15, 'd': 2}, [15 * 102],
                  [[(1500 + 2, M_A2_1[0]), (1500, M_A2_1[1]), (150 + 30, M_A2_1[2])]])
    + specs_cases(2, {'k': 15, 'd': 1}, [15 * 99],
                  [[(1500 + 15, M_A2_2[0]), (1500 - 1, M_A2_2[1]), (150 - 15, M_A2_2[2])]]),
    'Calculer astucieusement en développant : k × (10 + c), k × 101 ou 102, k × 99 ou 98 ; erreurs'
    ' prévues : second produit oublié ou non calculé, signe inversé, 10 pour 100',
    instruction='Calcule astucieusement.', delay=45))

# =============================================================================================
# D. Diviser par un décimal (5-003)
# =============================================================================================

VERSO_C6 = [
    r'Pour diviser par un nombre décimal, on multiplie le dividende **et** le diviseur par $10$, $100$…'
    r' pour que le diviseur devienne un nombre entier.',
    r'Le quotient ne change pas.',
    r'$4.5 \div 0.3 = 45 \div 3 = 15$.',
    r'Diviser par $0.1$, c\'est multiplier par $10$ : $6 \div 0.1 = 60$.']
ajouter('14-C6-cours-carte-diviser-par-un-decimal', modele(
    'Cours : diviser par un nombre décimal', '5-003', N_DIV,
    [carte_v(r'Comment calcule-t-on $4.5 \div 0.3$ ?', VERSO_C6,
             r'Comment rendre le diviseur entier sans changer le quotient ?')],
    [], 'Carte de cours : multiplier dividende et diviseur par 10, 100… pour un diviseur entier, le'
    ' quotient ne change pas ; 4,5 ÷ 0,3 = 45 ÷ 3 = 15 ; diviser par 0,1, c\'est multiplier par 10',
    intent='course', carte=True))

ajouter('15-C7-vrai-faux-division-par-un-decimal', modele(
    'Cours : vrai ou faux sur la division par un décimal', '5-003', N_DIV,
    [vrai_faux(r'${{x}} \div {{y}} = {{eval:d*q}} \div {{d}}$', True,
               [r'On multiplie le dividende **et** le diviseur par $10$ : le quotient ne change pas.',
                r'${{x}} \div {{y}} = {{eval:d*q}} \div {{d}} = {{q}}$.'],
               r'Multiplier les deux nombres par $10$ change-t-il le quotient ?',
               [('d', '2..9'), ('q', '2..9'), ('x', '{{eval:d*q/10;d}}'), ('y', '{{eval:d/10;d}}')]),
     vrai_faux(r'Diviser un nombre par ${{y}}$ donne un nombre plus petit.', False,
               [r'Diviser par un nombre plus petit que $1$ donne un nombre **plus grand**.',
                r'Par exemple, $6 \div {{y}} = {{eval:60/d}}$, et ${{eval:60/d}}$ est plus grand que $6$.'],
               r'Essaie avec $6 \div {{y}}$ : combien de fois ${{y}}$ tient-il dans $6$ ?',
               [('d', '1..5'), ('y', '{{eval:d/10;d}}')]),
     vrai_faux(r'${{n}} \div {{eval:1/u;d}} = {{eval:n/u;d}}$', False,
               [r'Diviser par ${{eval:1/u;d}}$, c\'est multiplier par ${{u}}$.',
                r'${{n}} \div {{eval:1/u;d}} = {{n}} \times {{u}} = {{eval:n*u}}$, pas ${{eval:n/u;d}}$.'],
               r'Combien de fois ce petit nombre tient-il dans $1$ ?',
               [('n', '2..9'), ('j', '1..2'), ('u', '{{if:j==1|10|100}}')])],
    specs_vf(0, True, {'d': 9, 'q': 8}) + specs_vf(1, False, {'d': 5})
    + specs_vf(2, False, {'n': 6, 'j': 1}),
    'Vrai ou faux : 7,2 ÷ 0,9 = 72 ÷ 9 ; diviser par 0,5 donne un nombre plus petit ; 6 ÷ 0,1 = 0,6',
    intent='course', delay=20))

ajouter('16-M7-methode-rendre-le-diviseur-entier', modele(
    'Méthode : rendre le diviseur entier', '5-003', N_DIV,
    [choix(r'Pour calculer $${{x}} \div {{y}}$$, que fait-on d\'abord ?',
           r'On multiplie le dividende **et** le diviseur par $100$.',
           [r'On multiplie le dividende **et** le diviseur par $10$.',
            r'On multiplie le dividende **et** le diviseur par $1\,000$.',
            r'On multiplie seulement le diviseur par $100$.'],
           [r'Il faut un diviseur entier : ${{y}} \times 100 = {{d}}$.',
            r'Pour que le quotient ne change pas, on multiplie aussi le dividende par $100$ :'
            r' ${{x}} \times 100 = {{eval:d*t*10}}$.'],
           r'Par quelle puissance de $10$ multiplier ${{y}}$ pour obtenir un entier ?',
           [('d', '2..9'), ('t', '2..9'), ('x', '{{eval:d*t/10;d}}'), ('y', '{{eval:d/100;d}}')],
           ['mod(d*t,10)!=0']),
     choix(r'Pour calculer $${{x}} \div {{y}}$$, que fait-on d\'abord ?',
           r'On multiplie le dividende **et** le diviseur par $10$.',
           [r'On multiplie le dividende **et** le diviseur par $100$.',
            r'On multiplie le dividende **et** le diviseur par $1\,000$.',
            r'On multiplie seulement le diviseur par $10$.'],
           [r'Il faut un diviseur entier : ${{y}} \times 10 = {{d}}$.',
            r'Pour que le quotient ne change pas, on multiplie aussi le dividende par $10$ :'
            r' ${{x}} \times 10 = {{eval:d*q}}$.'],
           r'Par quelle puissance de $10$ multiplier ${{y}}$ pour obtenir un entier ?',
           [('d', '2..9'), ('q', '2..9'), ('x', '{{eval:d*q/10;d}}'), ('y', '{{eval:d/10;d}}')],
           ['mod(d*q,10)!=0'])],
    specs_choix(0, '×100 les deux', ['×10 les deux', '×1000 les deux', 'seulement le diviseur'],
                {'d': 7, 't': 8}) + specs_choix(
        1, '×10 les deux', ['×100 les deux', '×1000 les deux', 'seulement le diviseur'],
        {'d': 6, 'q': 8}),
    'Choix : multiplier le dividende et le diviseur par la même puissance de 10 pour un diviseur'
    ' entier (5,6 ÷ 0,07 : 100 ; 4,8 ÷ 0,6 : 10) ; pièges : l\'autre puissance, 1 000, seulement le'
    ' diviseur', intent='method', delay=30))

M_DIV_E1 = ('Tu as rendu le diviseur entier sans multiplier le dividende : il faut multiplier les deux'
            ' par la même puissance de 10.')
M_DIV_E2 = ('Ton quotient est dix fois trop grand : multiplie le dividende et le diviseur par la même'
            ' puissance de 10, sans en changer.')
M_DIV_E3 = ('Tu as multiplié au lieu de diviser : diviser par un nombre plus petit que 1 donne un'
            ' quotient plus grand que le dividende.')
M_DIV_E3B = ('Diviser par 0,5 n\'est pas diviser par 2 : on cherche combien de fois 0,5 tient dans le'
             ' nombre, donc on multiplie par 2 (par 4 pour 0,25).')
ajouter('17-A3-diviser-par-un-nombre-decimal', modele(
    'Diviser par un nombre décimal', '5-003', N_DIV,
    [saisies(r'$${{x}} \div {{y}} = ?$$',
             [('{{eval:q}}', [
                 E('{{eval:x/d}}', M_DIV_E1, 'diviseur seul rendu entier'),
                 E('{{eval:10*q}}', M_DIV_E2, 'quotient dix fois trop grand'),
                 E('{{eval:x*d/10}}', M_DIV_E3, 'multiplié au lieu de divisé')])],
             [r'On multiplie le dividende et le diviseur par $10$ : ${{x}} \div {{y}} = {{eval:x*10}} \div {{d}}$.',
              r'${{eval:x*10}} \div {{d}} = {{q}}$.'],
             r'Multiplie les deux nombres par la même puissance de $10$.',
             [('d', '2..9'), ('q', '3..40'), ('x', '{{eval:d*q/10;d}}'), ('y', '{{eval:d/10;d}}')],
             ['d!=5', 'mod(d*q,10)<1', 'd*q>=30'], decimal=True),
     saisies(r'$${{x}} \div {{y}} = ?$$',
             [('{{eval:n*m/10;d}}', [
                 E('{{eval:n/10/w}}', M_DIV_E1, 'diviseur seul rendu entier'),
                 E('{{eval:n*m}}', M_DIV_E2, 'quotient dix fois trop grand'),
                 E('{{eval:n/10/m}}', M_DIV_E3B, 'divisé par 2 ou 4')])],
             [r'On multiplie le dividende et le diviseur par ${{r}}$ :'
              r' ${{x}} \div {{y}} = {{eval:n*p}} \div {{w}}$.',
              r'${{eval:n*p}} \div {{w}} = {{eval:n*m/10;d}}$.'],
             r'Multiplie les deux nombres par la même puissance de $10$ pour que le diviseur soit entier.',
             [('z', '1..2'), ('m', '{{eval:2*z}}'), ('w', '{{if:z==1|5|25}}'), ('r', '{{if:z==1|10|100}}'), ('p', '{{if:z==1|1|10}}'),
              ('y', '{{if:z==1|0.5|0.25}}'), ('n', '11..59'), ('x', '{{eval:n/10;d}}')],
             ['mod(n,10)!=0'], decimal=True),
     saisies(r'Un récipient contient ${{V}}~\unit{L}$. On le vide dans des bouteilles de'
             r' ${{c}}~\unit{L}$. Le nombre de bouteilles remplies est $?$.',
             [('{{eval:q}}', [
                 E('{{eval:V/(100*c)}}', M_DIV_E1, 'diviseur seul rendu entier'),
                 E('{{eval:10*q}}', M_DIV_E2, 'quotient dix fois trop grand'),
                 E('{{eval:V*c}}', M_DIV_E3, 'multiplié au lieu de divisé')])],
             [r'Le nombre de bouteilles est ${{V}} \div {{c}}$.',
              r'${{V}} \div {{c}} = {{eval:V*100}} \div {{eval:c*100}} = {{q}}$.'],
             r'Combien de fois une bouteille tient-elle dans le récipient ? Rends le diviseur entier.',
             [('z', '1..2'), ('c', '{{if:z==1|0.75|1.5}}'), ('q', '4..16'), ('V', '{{eval:q*c;d}}')],
             [], decimal=True)],
    [], 'Diviser par un nombre décimal : entier ÷ décimal, décimal ÷ 0,5 ou 0,25, nombre de bouteilles'
    ' de 0,75 L ou 1,5 L ; erreurs prévues : diviseur seul rendu entier, quotient dix fois trop grand,'
    ' multiplié (ou ÷ 2) au lieu de ÷ 0,5',
    instruction='Calcule.', delay=60))


# =============================================================================================
# Contrôles par script
# =============================================================================================

def enumerer(domaines, conditions, derives=()):
    """Tous les tirages d'une liste de domaines `(nom, expression)` et de conditions."""
    def rec(i, env):
        if i == len(domaines):
            if all(eval(c, {'mod': lambda a, b: a % b}, dict(env)) for c in conditions):
                yield dict(env)
            return
        nom, expr = domaines[i]
        e = re.sub(r'\{\{eval:([^}]*)\}\}', r'(\1)', expr)
        e = re.sub(r'\{\{(\w+)\}\}', lambda m: str(env[m.group(1)]), e)
        if '..' in e and not e.startswith('{{'):
            lo, hi = e.split('..')
            for v in range(int(eval(lo, {}, dict(env))), int(eval(hi, {}, dict(env))) + 1):
                env[nom] = v
                yield from rec(i + 1, env)
        else:
            env[nom] = eval(e, {}, dict(env))
            yield from rec(i + 1, env)
    return rec(0, {})


def controle(nom, tirages):
    n = 0
    for env, (juste, erreurs) in tirages:
        juste = Fraction(juste)
        vus = [Fraction(e) for e in erreurs]
        if os.environ.get('DIAG'):
            if any(e == juste for e in vus) or len(set(vus)) != len(vus):
                print('COLLISION', nom, env, juste, vus)
                continue
        assert all(e != juste for e in vus), (nom, env, juste, vus)
        assert len(set(vus)) == len(vus), (nom, env, juste, vus)
        assert juste.denominator == 1 or nom == 'A3-v1', (nom, env, juste)
        assert juste < 10000 and all(e < 10000 for e in vus), (nom, env)
        n += 1
    return n


def controles_applications():
    n = 0
    for k, fn in ((0, A1_v0), (1, A1_v1), (2, A1_v2)):
        dom, cond = A1_DOMAINES[k]
        # dérivés en expression : s, c, d de v2 passent par enumerer (expressions {{eval}})
        tirs = [(env, fn(env)) for env in enumerer(dom, cond)]
        assert tirs, k
        assert all(t[1][0] > 0 for t in tirs)
        n += controle(f'A1-v{k}', tirs)
    for k in (0, 1, 2):
        dom, cond = A2_DOMAINES[k]
        n += controle(f'A2-v{k}', [(env, A2_ERR[k](env)) for env in enumerer(dom, cond)])
    # A3 v0
    tir = []
    for d in range(2, 10):
        for q in range(3, 41):
            if d == 5 or (d * q) % 10 >= 1 or d * q < 30:
                continue
            x = Fraction(d * q, 10)
            tir.append(({'d': d, 'q': q}, (q, [x / d, 10 * q, x * Fraction(d, 10)])))
    n += controle('A3-v0', tir)
    # A3 v1
    tir = []
    for z in (1, 2):
        m = 2 * z
        w = 5 if z == 1 else 25
        for nn in range(11, 60):
            if nn % 10 == 0:
                continue
            tir.append(({'z': z, 'n': nn}, (Fraction(nn * m, 10),
                                            [Fraction(nn, 10 * w), nn * m, Fraction(nn, 10 * m)])))
    n += controle('A3-v1', tir)
    # A3 v2
    tir = []
    for z in (1, 2):
        c = Fraction(3, 4) if z == 1 else Fraction(3, 2)
        for q in range(4, 17):
            V = q * c
            tir.append(({'z': z, 'q': q}, (q, [V / (100 * c), 10 * q, V * c])))
    n += controle('A3-v2', tir)
    print('tirages vérifiés (A1, A2, A3) :', n)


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
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


# A3 : specs une fois les contrôles faits (valeurs fixes des specs)
def specs_a3():
    out = []
    out += specs_cases(0, {'d': 4, 'q': 30}, [30],
                       [[(Fraction(12, 4), M_DIV_E1), (300, M_DIV_E2), (Fraction(12 * 4, 10), M_DIV_E3)]])
    # v1 : z=1, n=26 (x = 2,6 ; y = 0,5 ; réponse 5,2)
    out += specs_cases(1, {'z': 1, 'n': 26}, [Fraction(52, 10)],
                       [[(Fraction(26, 50), M_DIV_E1), (52, M_DIV_E2), (Fraction(26, 20), M_DIV_E3B)]])
    # v2 : z=1 (0,75 L), q=8 (V = 6 L)
    out += specs_cases(2, {'z': 1, 'q': 8}, [8],
                       [[(Fraction(6, 75), M_DIV_E1), (80, M_DIV_E2), (Fraction(6 * 3, 4), M_DIV_E3)]])
    return out


for _nom, _m in MODELES:
    if _nom.startswith('17-A3'):
        _m['testSpecs'] = specs_a3()

controles_applications()
for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
