"""Écrit les 14 modèles neufs du chantier series-4e-relatifs (4e, « Prévoir le signe : multiplier et
diviser les relatifs ») dans scripts/questions/4e-series-relatifs/.

Phase 0 validée par David le 2026-12-18 : docs/archive/wip/series-4e-relatifs-progress.md, section
« Lot des modèles : phase 0 », groupes A à L.

Formes (comme le lot series-5e-priorites) :
- Cours : cartes à retourner (C1, C5 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (`melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche, sans calcul (bonne proposition écrite en premier, index 0).
  Intention `method`.
- Démonstration D1 : étapes à ranger (ordre affiché relevé par scripts/questions/ranger-attendus.ts).
  Intention `proof`.
- Algorithme AL1 : choix de la condition. Intention `algorithm`.
- A1 (consigne d'exercice `Calcule.`) et P1 (phrases à trou) : une case, trois erreurs prévues,
  vérifiées par script sur TOUS les tirages (controles_applications) : aucune n'égale la bonne réponse,
  deux erreurs d'une même case ne tombent jamais sur le même nombre.
Un coup de pouce par variation, qui ne donne jamais la réponse. Variables sans `e` ni `i`.

Rangement = nœud du point : 4-001 → « produit », 4-002 → « quotient », 4-082 → « sommes », 4-003 →
« Relatifs : calculs », 4-004 et 4-073 → « écriture d'une expression », 4-065 → « instructions
conditionnelles ».

Usage : python3 docs/wip/questions/series-4e-relatifs.py scripts/questions/4e-series-relatifs
"""
import json
import os
import re
import sys
from fractions import Fraction

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'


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
         'description': description, 'grades': ['4'], 'level': 1, 'delay': delay,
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


N_PROD = 'Nombres et calculs > Relatifs : calculs > produit'
N_QUOT = 'Nombres et calculs > Relatifs : calculs > quotient'
N_SOMM = 'Nombres et calculs > Relatifs : calculs > sommes'
N_CALC = 'Nombres et calculs > Relatifs : calculs'
N_ECRI = "Nombres et calculs > Entiers : priorités opératoires > écriture d'une expression"
N_COND = 'Algorithmique > Variables et instructions > instructions conditionnelles'

AB = [('a', '2..9'), ('b', '2..9')]


def specs_auto(vi, env, fn, messages):
    """Specs d'une case : la bonne réponse et chaque erreur prévue, valeurs calculées par `fn`."""
    juste, erreurs = fn(env)
    return specs_cases(vi, env, [juste], [list(zip(erreurs, messages))])


# =============================================================================================
# A. Multiplier · Cours (4-001)
# =============================================================================================

VERSO_C1 = [
    r'Deux nombres de **même signe** : le produit (ou le quotient) est **positif**. Deux nombres de'
    r' **signes contraires** : il est **négatif**.',
    r'On multiplie (ou on divise) ensuite les **distances à zéro** : $(-3) \times 4 = -12$ ;'
    r' $(-3) \times (-4) = 12$ ; $(-12) \div 4 = -3$.',
    r'Avec plusieurs facteurs non nuls : un nombre **pair** de facteurs négatifs donne un produit'
    r' **positif**, un nombre **impair** un produit **négatif**.',
    r'Si l\'un des facteurs est nul, le produit est **nul**.']
ajouter('01-C1-carte-multiplier-diviser', modele(
    'Carte : multiplier et diviser des relatifs', '4-001', N_PROD,
    [carte_v(r'Comment trouve-t-on le signe d\'un produit ou d\'un quotient de nombres relatifs ?',
             VERSO_C1, r'Pense à $(-3) \times 4$, puis à $(-3) \times (-4)$.')],
    [], 'Carte de cours : règle des signes du produit et du quotient, distances à zéro, nombre pair'
    ' ou impair de facteurs négatifs, facteur nul', intent='course', carte=True))

ajouter('02-C2-vrai-faux-signe-produit', modele(
    'Cours : signe d\'un produit de relatifs, vrai ou faux', '4-001', N_PROD,
    [vrai_faux('Le produit de deux nombres négatifs est un nombre négatif.', False,
               [r'Deux nombres de même signe ont un produit **positif** : $(-2) \times (-5) = 10$.'],
               r'Essaie avec $(-2) \times (-5)$.'),
     vrai_faux(r'$(-{{a}}) \times {{b}} = {{a}} \times (-{{b}})$', True,
               [r'Dans les deux produits, un seul facteur est négatif : les deux sont négatifs.',
                r'Les distances à zéro sont les mêmes : $(-{{a}}) \times {{b}} = {{a}} \times (-{{b}})'
                r' = -{{eval:a*b}}$.'],
               r'Calcule chaque membre : d\'abord son signe, puis sa distance à zéro.', AB, ['a!=b']),
     vrai_faux(r'Le produit $(-{{a}}) \times (-{{b}}) \times (-{{c}})$ est un nombre positif.', False,
               [r'Il y a **trois** facteurs négatifs : un nombre impair, donc le produit est'
                r' **négatif**.',
                r'$(-{{a}}) \times (-{{b}}) \times (-{{c}}) = -{{eval:a*b*c}}$'],
               r'Compte les facteurs négatifs.', AB + [('c', '2..9')]),
     vrai_faux(r'Pour tout nombre $a$, le produit $(-1) \times a$ est l\'opposé de $a$.', True,
               [r'Multiplier par $-1$ change le signe et garde la distance à zéro :'
                r' $(-1) \times 7 = -7$ et $(-1) \times (-7) = 7$.'],
               r'Essaie avec $a = 7$, puis avec $a = -7$.')],
    specs_vf(0, False) + specs_vf(1, True, {'a': 3, 'b': 5}) + specs_vf(2, False, {'a': 2, 'b': 3, 'c': 4})
    + specs_vf(3, True),
    'Vrai ou faux : produit de deux négatifs, (−a) × b = a × (−b), trois facteurs négatifs,'
    ' (−1) × a opposé de a', intent='course', delay=20))

# =============================================================================================
# B. Multiplier · Méthodes (4-001)
# =============================================================================================

ajouter('03-M1-methode-signe-produit', modele(
    'Méthode : signe d\'un produit de relatifs, par quoi commencer ?', '4-001', N_PROD,
    [choix(r'Pour trouver le signe de $(-{{a}}) \times {{b}} \times (-{{c}}) \times (-{{d}}) \times'
           r' {{f}}$, on commence par…',
           'compter les facteurs négatifs.',
           ['regarder le signe du premier facteur.',
            'compter les facteurs positifs.',
            r'compter tous les signes $-$ et $\times$ du calcul.'],
           [r'Le signe d\'un produit dépend du **nombre de facteurs négatifs** : pair, il est positif ;'
            r' impair, il est négatif.',
            r'Ici, il y a trois facteurs négatifs : le produit est négatif.'],
           r'Qu\'est-ce qui change le signe d\'un produit ?',
           AB + [('c', '2..9'), ('d', '2..9'), ('f', '2..9')]),
     choix(r'Pour trouver le signe de $(-{{a}}) \times {{b}} \times 0 \times (-{{c}})$, on remarque'
           r' d\'abord que…',
           r'l\'un des facteurs est nul : le produit est nul.',
           ['il y a deux facteurs négatifs : le produit est positif.',
            'le premier facteur est négatif : le produit est négatif.',
            'il y a plus de facteurs positifs que de négatifs : le produit est positif.'],
           [r'Un produit dont l\'un des facteurs est $0$ est égal à $0$ : il n\'est ni positif ni'
            r' négatif au sens strict.',
            r'$(-{{a}}) \times {{b}} \times 0 \times (-{{c}}) = 0$'],
           r'Regarde bien chaque facteur.', AB + [('c', '2..9')]),
     choix(r'Pour calculer $(-{{a}}) \times (-{{b}})$, on commence par…',
           r'trouver le signe du produit, puis calculer ${{a}} \times {{b}}$.',
           [r'calculer ${{a}} \times {{b}}$, puis écrire un signe $-$ devant.',
            r'additionner les signes : « moins et moins donnent moins ».',
            r'calculer $-{{a}} - {{b}}$.'],
           [r'Les deux facteurs sont négatifs : de même signe, leur produit est **positif**.',
            r'Puis on multiplie les distances à zéro : $(-{{a}}) \times (-{{b}}) = {{eval:a*b}}$.'],
           r'D\'abord le signe, ensuite la distance à zéro.', AB)],
    specs_choix(0, 'compter les facteurs négatifs', ['premier facteur', 'facteurs positifs',
                                                     'tous les signes'],
                {'a': 2, 'b': 3, 'c': 4, 'd': 5, 'f': 6})
    + specs_choix(1, 'produit nul', ['deux négatifs', 'premier négatif', 'plus de positifs'],
                  {'a': 2, 'b': 3, 'c': 4})
    + specs_choix(2, 'le signe puis a × b', ['signe − devant', 'moins et moins', 'somme'],
                  {'a': 4, 'b': 6}),
    'Choix de la démarche : compter les facteurs négatifs ; un facteur nul donne un produit nul ;'
    ' le signe d\'abord, puis les distances à zéro', intent='method', delay=20))

# =============================================================================================
# C. Multiplier · Démonstrations (4-001)
# =============================================================================================

ORDRE_D1 = {0: ['3', '0', '1', '2'], 1: ['3', '0', '1', '2']}  # relevé par ranger-attendus.ts
VAR_D1 = {0: {'a': 3, 'b': 4}, 1: {}}


def etapes_d1(a, b, ab, moins_ab):
    return [rf'${b} + (-{b}) = 0$, donc $(-{a}) \times ({b} + (-{b})) = 0$.',
            rf'Par distributivité : $(-{a}) \times {b} + (-{a}) \times (-{b}) = 0$.',
            rf'Or $(-{a}) \times {b} = {moins_ab}$ (un seul facteur est négatif), donc'
            rf' ${moins_ab} + (-{a}) \times (-{b}) = 0$.',
            rf'$(-{a}) \times (-{b})$ est donc l\'opposé de ${moins_ab}$ : $(-{a}) \times (-{b}) = {ab}$.']


_E0 = etapes_d1('{{a}}', '{{b}}', '{{eval:a*b}}', '-{{eval:a*b}}')
_E1 = etapes_d1('1', '1', '1', '-1')
_d1 = modele(
    'Démonstration : le produit de deux négatifs est positif', '4-001', N_PROD,
    [ranger(r'Range les étapes qui démontrent que $(-{{a}}) \times (-{{b}}) = {{eval:a*b}}$.',
            _E0, ['On part d\'une somme nulle, puis on développe.'] + _E0,
            r'Commence par une somme de deux nombres opposés.', AB),
     ranger(r'Range les étapes qui démontrent que $(-1) \times (-1) = 1$.',
            _E1, ['On part d\'une somme nulle, puis on développe.'] + _E1,
            r'Commence par une somme de deux nombres opposés.')],
    [], 'Étapes à ranger : (−a) × (b + (−b)) = 0, distributivité, (−a) × b = −ab, donc (−a) × (−b) ='
    ' ab ; et (−1) × (−1) = 1', intent='proof', delay=60)
ajouter('04-D1-demonstration-produit-negatifs', _d1)

# =============================================================================================
# D. Diviser · Cours (4-002)
# =============================================================================================

ajouter('05-C3-vrai-faux-signe-quotient', modele(
    'Cours : signe d\'un quotient de relatifs, vrai ou faux', '4-002', N_QUOT,
    [vrai_faux('Le quotient de deux nombres négatifs est un nombre positif.', True,
               [r'Deux nombres de même signe ont un quotient **positif** : $(-12) \div (-3) = 4$.'],
               r'Essaie avec $(-12) \div (-3)$.'),
     vrai_faux(r'$(-{{p}}) \div {{b}} = {{a}}$', False,
               [r'$-{{p}}$ et ${{b}}$ sont de signes contraires : le quotient est **négatif**.',
                r'$(-{{p}}) \div {{b}} = -{{a}}$'],
               r'Quel est le signe du quotient ?', AB + [('p', '{{eval:a*b}}')]),
     vrai_faux('Le quotient de deux nombres relatifs suit la même règle des signes que leur produit.',
               True,
               [r'Même signe : positif ; signes contraires : négatif, pour le produit comme pour le'
                r' quotient.'],
               r'Compare $(-12) \times 3$ et $(-12) \div 3$.')],
    specs_vf(0, True) + specs_vf(1, False, {'a': 5, 'b': 4, 'p': 20}) + specs_vf(2, True),
    'Vrai ou faux : quotient de deux négatifs, (−ab) ÷ b, même règle que le produit',
    intent='course', delay=20))

# =============================================================================================
# E. Somme de deux opposés · Cours (4-082)
# =============================================================================================

X_DEC = [('X', '11..99'), ('x', 'eval:X/10;d')]
ajouter('06-C4-vrai-faux-opposes', modele(
    'Cours : nombres opposés, vrai ou faux', '4-082', N_SOMM,
    [vrai_faux(r'$-{{x}} + {{x}} = 0$', True,
               [r'$-{{x}}$ et ${{x}}$ sont **opposés** : leur somme est nulle.'],
               r'Que vaut la somme de deux nombres opposés ?', X_DEC, ['mod(X,10)!=0']),
     vrai_faux(r'L\'opposé de $-{{a}}$ est ${{a}}$.', True,
               [r'$-{{a}} + {{a}} = 0$ : $-{{a}}$ et ${{a}}$ sont opposés.'],
               r'Quel nombre faut-il ajouter à $-{{a}}$ pour obtenir $0$ ?', [('a', '2..20')]),
     vrai_faux(r'Quel que soit le nombre $a$, le nombre $-a$ est négatif.', False,
               [r'$-a$ est l\'**opposé** de $a$ : si $a = -5$, alors $-a = 5$, qui est positif.'],
               r'Essaie avec $a = -5$.')],
    specs_vf(0, True, {'X': 75, 'x': '7.5'}) + specs_vf(1, True, {'a': 7}) + specs_vf(2, False),
    'Vrai ou faux : −x + x = 0, l\'opposé de −a, −a n\'est pas toujours négatif',
    intent='course', delay=20))

# =============================================================================================
# F. Tester un signe · Algorithmes (4-065)
# =============================================================================================

ajouter('07-AL1-condition-signe-produit', modele(
    'Condition qui teste le signe d\'un produit', '4-065', N_COND,
    [choix('Un programme demande deux nombres, `nombre1` et `nombre2`. Il doit dire « Négatif » quand'
           ' leur produit est négatif. Quelle condition faut-il écrire ?',
           '`nombre1 × nombre2 < 0`',
           ['`nombre1 × nombre2 > 0`', '`nombre1 < 0`', '`nombre1 < 0 et nombre2 < 0`'],
           [r'Un nombre est négatif quand il est **inférieur à** $0$ : on teste'
            r' `nombre1 × nombre2 < 0`.',
            r'`nombre1 < 0` ne suffit pas : si `nombre2` est négatif aussi, le produit est positif.'
            r' Et deux nombres négatifs ont un produit positif.'],
           r'Que vérifie-t-on pour savoir qu\'un nombre est négatif ?'),
     choix('Un programme demande deux nombres, `nombre1` et `nombre2` (non nuls). Il doit dire'
           ' « Positif » quand leur quotient est positif. Quelle condition faut-il écrire ?',
           '`nombre1 ÷ nombre2 > 0`',
           ['`nombre1 ÷ nombre2 < 0`', '`nombre1 > 0`', '`nombre1 > 0 et nombre2 > 0`'],
           [r'Un nombre est positif quand il est **supérieur à** $0$ : on teste'
            r' `nombre1 ÷ nombre2 > 0`.',
            r'`nombre1 > 0 et nombre2 > 0` oublie un cas : deux nombres négatifs ont aussi un'
            r' quotient positif.'],
           r'Pense au cas où les deux nombres sont négatifs.')],
    specs_choix(0, 'produit < 0', ['produit > 0', 'nombre1 < 0', 'les deux négatifs'])
    + specs_choix(1, 'quotient > 0', ['quotient < 0', 'nombre1 > 0', 'les deux positifs']),
    'Choisir la condition qui teste le signe d\'un produit (< 0) ou d\'un quotient (> 0) ; pièges :'
    ' le sens de l\'inégalité, un seul nombre testé, « les deux négatifs »',
    intent='algorithm', delay=30))

# =============================================================================================
# G. Enchaîner des opérations · Cours (4-003)
# =============================================================================================

VERSO_C5 = [
    r'Les **priorités** ne changent pas : d\'abord les parenthèses, puis $\times$ et $\div$, puis'
    r' $+$ et $-$.',
    r'À priorité égale, on calcule **de gauche à droite**.',
    r'À chaque opération, on applique la règle des signes.',
    r'$$\begin{align} (-2) + 3 \times (-4) &= (-2) + (-12) \\ &= -14 \end{align}$$',
    r'$$\begin{align} (-12) \div (-3) \times 2 &= 4 \times 2 \\ &= 8 \end{align}$$']
ajouter('08-C5-carte-enchainer-relatifs', modele(
    'Carte : enchaîner des opérations avec des relatifs', '4-003', N_CALC,
    [carte_v(r'Dans quel ordre calcule-t-on $(-2) + 3 \times (-4)$ ?', VERSO_C5,
             r'Les règles de priorité sont-elles différentes avec des nombres négatifs ?')],
    [], 'Carte de cours : priorités inchangées, de gauche à droite à priorité égale, règle des'
    ' signes à chaque opération ; exemples', intent='course', carte=True))

ajouter('09-C6-vrai-faux-priorites-relatifs', modele(
    'Cours : priorités avec des relatifs, vrai ou faux', '4-003', N_CALC,
    [vrai_faux(r'Pour calculer $(-{{a}}) + {{b}} \times (-{{c}})$, on commence par $(-{{a}}) + {{b}}$.',
               False,
               [r'La multiplication passe avant l\'addition : on commence par ${{b}} \times (-{{c}})$.',
                r'$$\begin{align} (-{{a}}) + {{b}} \times (-{{c}}) &= (-{{a}}) + (-{{eval:b*c}}) \\'
                r' &= -{{eval:a+b*c}} \end{align}$$'],
               r'Quelle opération est prioritaire ?', AB + [('c', '2..9')]),
     vrai_faux(r'$(-{{p}}) \div {{b}} \times (-{{c}}) = {{k}}$', False,
               [r'À priorité égale, on calcule de gauche à droite : d\'abord $(-{{p}}) \div {{b}}$.',
                r'$$\begin{align} (-{{p}}) \div {{b}} \times (-{{c}}) &= (-{{eval:c*k}}) \times (-{{c}}) \\'
                r' &= {{eval:c*c*k}} \end{align}$$'],
               r'Dans quel sens fait-on une division et une multiplication qui se suivent ?',
               [('b', '2..5'), ('c', '2..5'), ('k', '2..5'), ('p', '{{eval:b*c*k}}')]),
     vrai_faux(r'$(-{{a}} - {{b}}) \times {{c}} = -{{eval:(a+b)*c}}$', True,
               [r'On calcule d\'abord la parenthèse : $-{{a}} - {{b}} = -{{eval:a+b}}$.',
                r'Puis $(-{{eval:a+b}}) \times {{c}} = -{{eval:(a+b)*c}}$ (signes contraires).'],
               r'Commence par la parenthèse.', AB + [('c', '2..9')]),
     vrai_faux(r'${{a}} - (-{{b}}) \times {{c}} = {{eval:(a+b)*c}}$', False,
               [r'La multiplication passe avant la soustraction : $(-{{b}}) \times {{c}} = -{{eval:b*c}}$.',
                r'$$\begin{align} {{a}} - (-{{b}}) \times {{c}} &= {{a}} - (-{{eval:b*c}}) \\'
                r' &= {{eval:a+b*c}} \end{align}$$'],
               r'Quelle opération est prioritaire ?', AB + [('c', '2..5')])],
    specs_vf(0, False, {'a': 2, 'b': 3, 'c': 4}) + specs_vf(1, False, {'b': 2, 'c': 2, 'k': 2, 'p': 8})
    + specs_vf(2, True, {'a': 5, 'b': 3, 'c': 2}) + specs_vf(3, False, {'a': 4, 'b': 3, 'c': 2}),
    'Vrai ou faux : × avant +, ÷ et × de gauche à droite, parenthèse d\'abord, − (−b) × c',
    intent='course', delay=20))

# =============================================================================================
# H. Enchaîner des opérations · Méthodes (4-003)
# =============================================================================================

ajouter('10-M2-methode-enchainement-relatifs', modele(
    'Méthode : enchaînement de relatifs, par quoi commencer ?', '4-003', N_CALC,
    [choix(r'Pour calculer ${{a}} - {{b}} \times (-{{c}})$, on commence par…',
           r'${{b}} \times (-{{c}})$',
           [r'${{a}} - {{b}}$', r'${{a}} \times (-{{c}})$', 'chercher le signe du résultat'],
           [r'La multiplication passe avant la soustraction : on commence par ${{b}} \times (-{{c}})$.'],
           r'Quelle opération est prioritaire ?', AB + [('c', '2..9')]),
     choix(r'Pour calculer $(-{{a}} + {{b}}) \times (-{{c}})$, on commence par…',
           r'$-{{a}} + {{b}}$',
           [r'${{b}} \times (-{{c}})$', r'$(-{{a}}) \times (-{{c}})$', 'chercher le signe du résultat'],
           [r'Ce qui est entre parenthèses se calcule en premier : $-{{a}} + {{b}}$.'],
           r'Que calcule-t-on avant tout le reste ?', AB + [('c', '2..9')], ['a!=b']),
     choix(r'Pour calculer $(-{{p}}) \div {{b}} \times (-{{c}})$, on commence par…',
           r'$(-{{p}}) \div {{b}}$',
           [r'${{b}} \times (-{{c}})$', r'$(-{{p}}) \times (-{{c}})$', 'chercher le signe du résultat'],
           [r'Division et multiplication ont la même priorité : on va de gauche à droite.',
            r'On commence donc par $(-{{p}}) \div {{b}}$.'],
           r'Dans quel sens fait-on deux opérations de même priorité ?',
           [('b', '2..5'), ('c', '2..5'), ('k', '2..5'), ('p', '{{eval:b*k}}')])],
    specs_choix(0, 'b × (−c)', ['a − b', 'a × (−c)', 'le signe'], {'a': 7, 'b': 4, 'c': 3})
    + specs_choix(1, '−a + b', ['b × (−c)', '(−a) × (−c)', 'le signe'], {'a': 6, 'b': 2, 'c': 5})
    + specs_choix(2, '(−p) ÷ b', ['b × (−c)', '(−p) × (−c)', 'le signe'],
                  {'b': 4, 'c': 2, 'k': 6, 'p': 24}),
    'Choix du calcul à faire en premier : a − b × (−c), (−a + b) × (−c), (−p) ÷ b × (−c) ; pièges :'
    ' le calcul de gauche, le signe d\'abord', intent='method', delay=20))

# =============================================================================================
# I. Enchaîner des opérations · Applications (4-003)
# =============================================================================================

M_GD = ('Tu as calculé de gauche à droite sans respecter les priorités : la multiplication passe'
        ' avant l\'addition.')
M_SIGNE = 'Tu t\'es trompé sur le signe d\'un produit : revois la règle des signes.'
M_PLUS = 'Tu as additionné au lieu de multiplier.'
M_PAR = 'Tu as oublié les parenthèses : ce qui est entre parenthèses se calcule en premier.'
M_PARSIGNE = ('Tu t\'es trompé sur un signe : la parenthèse et le facteur sont-ils de même signe ou'
              ' de signes contraires ?')
M_DEMI = 'Tu n\'as multiplié qu\'un seul terme de la parenthèse.'
M_MM = 'Tu as lu « − (−…) » comme « − » : soustraire un nombre négatif revient à ajouter son opposé.'
M_SIGNE1 = 'Tu t\'es trompé sur le signe du premier produit : un seul de ses facteurs est négatif.'
M_GD2 = ('Tu as calculé de gauche à droite sans respecter les priorités : les deux produits passent'
         ' avant la soustraction.')
M_DG = ('Tu as calculé de droite à gauche : à priorité égale, on calcule de gauche à droite, donc la'
        ' division d\'abord.')
M_SIGNE2 = 'Tu t\'es trompé sur le signe : il y a deux nombres négatifs dans ce calcul.'
M_ARRET = 'Tu as oublié la dernière multiplication.'


def A1_v0(t):
    a, b, c = t['a'], t['b'], t['c']
    return (-a - b * c, [(-a + b) * (-c), -a + b * c, -a + b - c])


def A1_v1(t):
    a, b, c = t['a'], t['b'], t['c']
    return ((-a + b) * (-c), [-a + b * (-c), (a - b) * (-c), a * c + b])


def A1_v2(t):
    a, b, c, d = t['a'], t['b'], t['c'], t['d']
    return (-a * b + c * d, [-a * b - c * d, a * b + c * d, (-a * b - c) * (-d)])


def A1_v3(t):
    b, c, m = t['b'], t['c'], t['m']
    return (c * c * m, [m, -c * c * m, -c * m])


A1_DOMAINES = {
    0: ([('a', '2..9'), ('b', '2..9'), ('c', '2..9')], ['b!=c', 'a*(c+1)!=2*b*c']),
    1: ([('a', '2..9'), ('b', '2..9'), ('c', '2..9')], ['a!=b', 'b*(c-1)!=2*a*c', 'a*(c-1)!=2*b*c']),
    2: ([('a', '2..9'), ('b', '2..9'), ('c', '2..9'), ('d', '2..9')], []),
    3: ([('b', '2..5'), ('c', '2..4'), ('m', '2..3'), ('p', '{{eval:b*c*m}}')], []),
}
A1_FN = {0: A1_v0, 1: A1_v1, 2: A1_v2, 3: A1_v3}
A1_MSG = {0: [M_GD, M_SIGNE, M_PLUS], 1: [M_PAR, M_PARSIGNE, M_DEMI], 2: [M_MM, M_SIGNE1, M_GD2],
          3: [M_DG, M_SIGNE2, M_ARRET]}
A1_SPEC = {0: {'a': 2, 'b': 3, 'c': 4}, 1: {'a': 7, 'b': 3, 'c': 2},
           2: {'a': 3, 'b': 4, 'c': 5, 'd': 2}, 3: {'b': 2, 'c': 3, 'm': 2, 'p': 12}}

ajouter('11-A1-calculer-enchainement-relatifs', modele(
    'Calculer un enchaînement d\'opérations avec des relatifs', '4-003', N_CALC,
    [saisies(r'$$(-{{a}}) + {{b}} \times (-{{c}}) = ?$$',
             [('{{eval:-a-b*c}}', [
                 E('{{eval:(b-a)*(-c)}}', M_GD, 'de gauche à droite'),
                 E('{{eval:-a+b*c}}', M_SIGNE, 'signe du produit'),
                 E('{{eval:-a+b-c}}', M_PLUS, '× lu comme +')])],
             [r'La multiplication passe avant l\'addition.',
              r'$$\begin{align} (-{{a}}) + {{b}} \times (-{{c}}) &= (-{{a}}) + (-{{eval:b*c}}) \\'
              r' &= {{eval:-a-b*c}} \end{align}$$'],
             r'Commence par la multiplication, avec la règle des signes.',
             *A1_DOMAINES[0]),
     saisies(r'$$(-{{a}} + {{b}}) \times (-{{c}}) = ?$$',
             [('{{eval:(b-a)*(-c)}}', [
                 E('{{eval:-a-b*c}}', M_PAR, 'parenthèses oubliées'),
                 E('{{eval:(a-b)*(-c)}}', M_PARSIGNE, 'signe'),
                 E('{{eval:a*c+b}}', M_DEMI, 'un seul terme multiplié')])],
             [r'On calcule d\'abord la parenthèse, puis le produit avec la règle des signes.',
              r'$$\begin{align} (-{{a}} + {{b}}) \times (-{{c}}) &= ({{eval:b-a}}) \times (-{{c}}) \\'
              r' &= {{eval:(b-a)*(-c)}} \end{align}$$'],
             r'Commence par ce qui est entre parenthèses.',
             *A1_DOMAINES[1]),
     saisies(r'$$(-{{a}}) \times {{b}} - {{c}} \times (-{{d}}) = ?$$',
             [('{{eval:-a*b+c*d}}', [
                 E('{{eval:-a*b-c*d}}', M_MM, '− (−) lu comme −'),
                 E('{{eval:a*b+c*d}}', M_SIGNE1, 'signe du premier produit'),
                 E('{{eval:(a*b+c)*d}}', M_GD2, 'de gauche à droite')])],
             [r'On calcule d\'abord les deux produits, puis la soustraction.',
              r'$$\begin{align} (-{{a}}) \times {{b}} - {{c}} \times (-{{d}}) &= (-{{eval:a*b}}) -'
              r' (-{{eval:c*d}}) \\ &= -{{eval:a*b}} + {{eval:c*d}} \\ &= {{eval:-a*b+c*d}}'
              r' \end{align}$$'],
             r'Calcule chaque produit avec la règle des signes, puis la soustraction.',
             *A1_DOMAINES[2]),
     saisies(r'$$(-{{p}}) \div {{b}} \times (-{{c}}) = ?$$',
             [('{{eval:c*c*m}}', [
                 E('{{m}}', M_DG, 'de droite à gauche'),
                 E('{{eval:-c*c*m}}', M_SIGNE2, 'signe'),
                 E('{{eval:-c*m}}', M_ARRET, 'dernière multiplication oubliée')])],
             [r'Division et multiplication ont la même priorité : on va de gauche à droite.',
              r'$$\begin{align} (-{{p}}) \div {{b}} \times (-{{c}}) &= (-{{eval:c*m}}) \times (-{{c}}) \\'
              r' &= {{eval:c*c*m}} \end{align}$$'],
             r'Commence par la division.',
             *A1_DOMAINES[3])],
    [s for k in range(4) for s in specs_auto(k, A1_SPEC[k], A1_FN[k], A1_MSG[k])],
    'Calculer (−a) + b × (−c), (−a + b) × (−c), (−a) × b − c × (−d), (−p) ÷ b × (−c) ; erreurs'
    ' prévues : priorités, signes, − (−) lu comme −, de droite à gauche',
    instruction='Calcule.', delay=45))

# =============================================================================================
# J. Enchaîner des opérations · Problèmes (4-003)
# =============================================================================================

M_P0A = ('Tu as soustrait la baisse d\'une heure avant de multiplier : la température baisse de'
         ' la même quantité chaque heure, calcule d\'abord la baisse totale.')
M_P0B = 'Tu as oublié le signe : la température finale est en dessous de zéro.'
M_P0C = 'Tu n\'as compté la baisse que pour une seule heure.'
M_P1A = 'Tu as compté une perte de points pour chaque bonne réponse, au lieu de chaque mauvaise.'
M_P1B = 'Une mauvaise réponse enlève des points : il faut les soustraire, pas les ajouter.'
M_P1C = 'Tu as retiré des points pour toutes les questions, même les bonnes réponses.'
M_P2A = 'Tu as calculé la somme des températures : il faut encore la diviser par le nombre de jours.'
M_P2B = 'Tu t\'es trompé sur le signe : la somme des températures est négative.'
M_P2C = 'Tu as compté les températures négatives comme des positives.'


def P1_v0(t):
    a, b, n = t['a'], t['b'], t['n']
    return (a - b * n, [(a - b) * n, b * n - a, a - b])


def P1_v1(t):
    N, k = t['N'], t['k']
    return (3 * k - 2 * (N - k), [3 * k - 2 * k, 3 * k + 2 * (N - k), 3 * k - 2 * N])


def P1_v2(t):
    a, b, c, d, f = t['a'], t['b'], t['c'], t['d'], t['f']
    s = -a + b - c - d + f
    return (Fraction(s, 5), [s, Fraction(-s, 5), Fraction(a + b + c + d + f, 5)])


P1_DOMAINES = {
    0: ([('a', '2..9'), ('b', '2..6'), ('n', '3..8')], ['a<b*n', 'a!=b', 'a*(n+1)!=2*b*n', 'b*(n+1)!=2*a']),
    1: ([('N', '10..20'), ('k', '2..9')], ['k<N', '5*k!=2*N', 'N!=2*k']),
    2: ([('a', '2..9'), ('b', '1..6'), ('c', '2..9'), ('d', '1..8'), ('f', '1..6')],
        ['a+c+d>b+f', 'mod(a+c+d-b-f,5)==0']),
}
P1_FN = {0: P1_v0, 1: P1_v1, 2: P1_v2}
P1_MSG = {0: [M_P0A, M_P0B, M_P0C], 1: [M_P1A, M_P1B, M_P1C], 2: [M_P2A, M_P2B, M_P2C]}
P1_SPEC = {0: {'a': 5, 'b': 3, 'n': 4}, 1: {'N': 20, 'k': 6},
           2: {'a': 8, 'b': 3, 'c': 5, 'd': 4, 'f': 4}}

ajouter('12-P1-problemes-relatifs', modele(
    'Problèmes : températures et scores avec des relatifs', '4-003', N_CALC,
    [saisies(r'Le matin, la température est de ${{a}}~\unit{°C}$. Elle baisse ensuite de ${{b}}~\unit{°C}$'
             r' par heure pendant ${{n}}$ heures.' '\n\n'
             r'À la fin, la température est de $?~\unit{°C}$.',
             [('{{eval:a-b*n}}', [
                 E('{{eval:(a-b)*n}}', M_P0A, '(a − b) × n'),
                 E('{{eval:b*n-a}}', M_P0B, 'signe oublié'),
                 E('{{eval:a-b}}', M_P0C, 'une seule heure')])],
             [r'La baisse totale est de ${{b}} \times {{n}} = {{eval:b*n}}~\unit{°C}$.',
              r'$${{a}} - {{b}} \times {{n}} = {{a}} - {{eval:b*n}} = {{eval:a-b*n}}$$',
              r'À la fin, la température est de ${{eval:a-b*n}}~\unit{°C}$.'],
             r'De combien de degrés la température a-t-elle baissé en tout ?',
             *P1_DOMAINES[0]),
     saisies(r'Un QCM compte ${{N}}$ questions. Une bonne réponse rapporte $3$ points, une mauvaise'
             r' en enlève $2$. Un élève répond à toutes les questions et en réussit ${{k}}$.' '\n\n'
             r'Son score est de $?$ points.',
             [('{{eval:5*k-2*N}}', [
                 E('{{k}}', M_P1A, '−2 par bonne réponse'),
                 E('{{eval:k+2*N}}', M_P1B, 'points ajoutés'),
                 E('{{eval:3*k-2*N}}', M_P1C, '−2 pour toutes')])],
             [r'L\'élève a ${{eval:N-k}}$ mauvaises réponses.',
              r'$${{k}} \times 3 + {{eval:N-k}} \times (-2) = {{eval:3*k}} + (-{{eval:2*(N-k)}})'
              r' = {{eval:5*k-2*N}}$$',
              r'Son score est de ${{eval:5*k-2*N}}$ points.'],
             r'Combien de mauvaises réponses a-t-il données ?',
             *P1_DOMAINES[1]),
     saisies(r'À midi, on a relevé la température pendant cinq jours : $-{{a}}$, ${{b}}$, $-{{c}}$,'
             r' $-{{d}}$ et ${{f}}~\unit{°C}$.' '\n\n'
             r'La température moyenne est de $?~\unit{°C}$.',
             [('{{eval:(b+f-a-c-d)/5}}', [
                 E('{{eval:b+f-a-c-d}}', M_P2A, 'somme non divisée'),
                 E('{{eval:(a+c+d-b-f)/5}}', M_P2B, 'signe'),
                 E('{{eval:(a+b+c+d+f)/5}}', M_P2C, 'négatifs comptés positifs')])],
             [r'On additionne les cinq températures : $-{{a}} + {{b}} + (-{{c}}) + (-{{d}}) + {{f}} ='
              r' {{eval:b+f-a-c-d}}$.',
              r'On divise par le nombre de jours : ${{eval:b+f-a-c-d}} \div 5 = {{eval:(b+f-a-c-d)/5}}$.',
              r'La température moyenne est de ${{eval:(b+f-a-c-d)/5}}~\unit{°C}$.'],
             r'Une moyenne, c\'est la somme des valeurs divisée par leur nombre.',
             *P1_DOMAINES[2], decimal=True)],
    [s for k in range(3) for s in specs_auto(k, P1_SPEC[k], P1_FN[k], P1_MSG[k])],
    'Problèmes : température qui baisse chaque heure, score d\'un QCM avec points négatifs,'
    ' moyenne de températures ; erreurs prévues : priorités, signes, une seule heure, somme non'
    ' divisée', delay=60))

# =============================================================================================
# K. Lire et écrire un calcul · Cours (4-004)
# =============================================================================================

ajouter('13-C7-vrai-faux-nommer-calcul', modele(
    'Cours : nommer un calcul, vrai ou faux', '4-004', N_ECRI,
    [vrai_faux(r'$(-{{a}} + {{b}}) \times {{c}}$ est un produit.', True,
               [r'On calcule d\'abord la parenthèse, puis on multiplie : la **dernière** opération est'
                r' une multiplication, c\'est donc un **produit**.'],
               r'Quelle est la dernière opération effectuée ?', AB + [('c', '2..9')]),
     vrai_faux(r'${{a}} + {{b}} \times {{c}}$ est un produit.', False,
               [r'On multiplie d\'abord, puis on additionne : la **dernière** opération est une'
                r' addition, c\'est donc une **somme**.'],
               r'Quelle est la dernière opération effectuée ?', AB + [('c', '2..9')]),
     vrai_faux(r'« Le quotient de ${{a}}$ par la somme de ${{b}}$ et ${{c}}$ » s\'écrit'
               r' ${{a}} \div {{b}} + {{c}}$.', False,
               [r'La somme est le diviseur : il faut des parenthèses, ${{a}} \div ({{b}} + {{c}})$.',
                r'${{a}} \div {{b}} + {{c}}$ est une somme : la division se ferait d\'abord.'],
               r'Quelle est la dernière opération de ${{a}} \div {{b}} + {{c}}$ ?',
               [('a', '12..60'), ('b', '2..9'), ('c', '2..9')])],
    specs_vf(0, True, {'a': 5, 'b': 2, 'c': 3}) + specs_vf(1, False, {'a': 5, 'b': 2, 'c': 3})
    + specs_vf(2, False, {'a': 24, 'b': 2, 'c': 4}),
    'Vrai ou faux : (−a + b) × c est un produit, a + b × c une somme, « le quotient de a par la somme'
    ' de b et c »', intent='course', delay=20))

# =============================================================================================
# L. Lire et écrire un calcul · Méthodes (4-073)
# =============================================================================================

ajouter('14-M3-methode-lire-ecrire-calcul', modele(
    'Méthode : lire ou écrire un calcul, que chercher d\'abord ?', '4-073', N_ECRI,
    [choix(r'Pour nommer le calcul $({{a}} - {{b}}) \div {{c}}$, on cherche d\'abord…',
           'la dernière opération effectuée.',
           ['la première opération écrite, de gauche à droite.',
            'l\'opération entre parenthèses.',
            'le plus grand nombre du calcul.'],
           [r'Un calcul porte le nom de sa **dernière** opération.',
            r'Ici, on soustrait d\'abord, puis on divise : c\'est un **quotient**, le quotient de la'
            r' différence de ${{a}}$ et ${{b}}$ par ${{c}}$.'],
           r'Quelle opération fait-on en dernier ?',
           [('a', '10..30'), ('b', '2..9'), ('c', '2..9')]),
     choix(r'Pour écrire « le produit de ${{a}}$ par la différence de ${{b}}$ et ${{c}}$ », il faut…',
           r'des parenthèses autour de ${{b}} - {{c}}$.',
           [r'aucune parenthèse : ${{a}} \times {{b}} - {{c}}$.',
            r'des parenthèses autour de ${{a}} \times {{b}}$.',
            r'des parenthèses autour de ${{a}}$.'],
           [r'La phrase commence par « le produit » : la dernière opération est la multiplication.',
            r'La différence doit donc se calculer avant : ${{a}} \times ({{b}} - {{c}})$.'],
           r'Quelle opération la phrase nomme-t-elle en premier ?',
           [('a', '2..9'), ('b', '10..20'), ('c', '2..9')])],
    specs_choix(0, 'la dernière opération', ['la première', 'la parenthèse', 'le plus grand'],
                {'a': 20, 'b': 5, 'c': 3})
    + specs_choix(1, 'parenthèses autour de b − c', ['aucune', 'autour de a × b', 'autour de a'],
                  {'a': 4, 'b': 12, 'c': 5}),
    'Choix de la démarche : nommer un calcul par sa dernière opération ; écrire « le produit de a'
    ' par la différence de b et c » avec des parenthèses', intent='method', delay=20))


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
    for nom, dom, fns in (('A1', A1_DOMAINES, A1_FN), ('P1', P1_DOMAINES, P1_FN)):
        for k, (variables, conditions) in dom.items():
            tirs = [(env, fns[k](env)) for env in enumerer(variables, conditions)]
            assert tirs, (nom, k)
            n += controle(f'{nom}-v{k}', tirs)
    print('tirages vérifiés (A1, P1) :', n)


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




# Ordres affichés des étapes de D1 (ranger-attendus.ts) : specs écrites une fois relevés.
for _nom, _m in MODELES:
    if _nom.startswith('04-D1') and all(ORDRE_D1.values()):
        _m['testSpecs'] = specs_ranger(0, ORDRE_D1[0], VAR_D1[0]) + specs_ranger(1, ORDRE_D1[1], VAR_D1[1])

controles_applications()
for nom, m in MODELES:
    ecrire(nom, m)
print(len(MODELES), 'modèles écrits dans', DOSSIER)
