"""Écrit les 21 modèles neufs du chantier series-5e-fractions (5e, « Ajouter des parts différentes : les
fractions ») dans scripts/questions/5e-series-fractions/.

Phase 0 validée par David le 2026-12-19 : docs/wip/series-5e-fractions-progress.md, section « Lot des
modèles : phase 0 », groupes A à D (C1 à C6, M1 à M6, A1 à A6, P1 à P3).

Formes (comme le lot series-5e-multiples) :
- Cours : cartes à retourner (C1, C3, C5 : `courseCard`, modèles à part, non évaluables) et vrai/faux
  (C2, C4, C6 : `melanger: non`, Vrai = 0, Faux = 1). Intention `course`.
- Méthodes : choix SIMPLE de la démarche (bonne proposition écrite en premier, index 0), ou étapes à
  ranger (M2, M3, M5 : ordre affiché relevé par scripts/questions/ranger-attendus.ts). Intention `method`.
- Applications : A1, A2, A5, A6 à saisie (trois erreurs prévues par case) ; A3 signe (choix < = >), A4
  bloc ranger. Problèmes : P1 choix, P2 et P3 à saisie. Pas d'intention.
Un coup de pouce par variation, qui ne donne jamais la réponse. Jamais `courseQuestion`.

Fractions : la réponse juste est IRRÉDUCTIBLE (numérateur et dénominateur divisés par leur pgcd ; la
contrainte `reducedFractions`, active par défaut, juge « forme non optimale » une fraction non simplifiée).
Une erreur prévue est reconnue PAR SA VALEUR (expected-errors.ts) : le contrôle compare donc des valeurs,
sur TOUS les tirages : aucune erreur égale à la bonne réponse, aucune égale à une autre de sa case.

Rangement : 5-025 → « Nombres et calculs > Fractions : sens et écritures > ordre » ; 5-026, 5-123, 5-027 →
« Nombres et calculs > Fractions : calculs > addition et soustraction ».

Usage : python3 docs/wip/questions/series-5e-fractions.py scripts/questions/5e-series-fractions
"""
import json
import math
import os
import re
import sys
from fractions import Fraction

DOSSIER = sys.argv[1]

VRAI_FAUX = '\n\n```choix\nmelanger: non\n- Vrai\n- Faux\n```'
SIGNES = '\n\n```choix\nmelanger: non\n- $<$\n- $=$\n- $>$\n```'
N_OR = 'Nombres et calculs > Fractions : sens et écritures > ordre'
N_AS = 'Nombres et calculs > Fractions : calculs > addition et soustraction'
SOL = r'\textcolor{{{color:primary.0}}}'


# ---------------------------------------------------------------------------------------------
# Briques (celles du lot series-5e-multiples)
# ---------------------------------------------------------------------------------------------

def spec(desc, vi, answers, status, variables=None, message=None, violations=None):
    s = {'description': desc, 'variationIndex': vi,
         'variables': {k: str(v) for k, v in (variables or {}).items()},
         'answers': answers if isinstance(answers, list) else [answers],
         'expected': {'status': status}}
    if message:
        s['expected']['expectedErrorMessage'] = message
    if violations:
        s['expected']['constraintViolations'] = violations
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


def choix_fixe(enonce, bloc, reponse, steps, hint, variables=None, conditions=None):
    """Case choix non mélangée (signe, personnes) : `reponse` = index, éventuellement en {{if}}."""
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': reponse}], 'correction': {'steps': steps},
                   'hint': hint}, variables, conditions)


def vrai_faux(affirmation, vrai, steps, hint, variables=None, conditions=None):
    return tirage({'statement': affirmation + VRAI_FAUX, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': '0' if vrai else '1'}],
                   'correction': {'steps': ['{{solution:html}}. ' + steps[0]] + steps[1:]},
                   'hint': hint}, variables, conditions)


def ranger(enonce, etapes, steps, hint, variables=None, conditions=None, signe='aucun'):
    bloc = f'\n\n```ranger\nsigne: {signe}\n' + ''.join('- ' + e + '\n' for e in etapes) + '```'
    return tirage({'statement': enonce + bloc, 'variables': [], 'conditions': [],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def saisie(enonce, cases, steps, hint, variables=None, conditions=None):
    """`cases` = [(réponse juste, [E(…)])], une par case de l'énoncé."""
    return tirage({'statement': enonce, 'variables': [], 'conditions': [],
                   'blanks': [{'expectedAnswer': j, 'expectedErrors': errs} for j, errs in cases],
                   'correction': {'steps': steps}, 'hint': hint}, variables, conditions)


def E(answer, message, label):
    return {'answer': answer, 'message': message, 'label': label}


def F(num, den):
    """Fraction écrite dans la syntaxe des modèles : num et den sont des expressions."""
    return r'\frac{{{eval:' + num + r'}}}{{{eval:' + den + r'}}}'


def FI(num, den):
    """Fraction IRRÉDUCTIBLE : num et den divisés par leur pgcd."""
    g = f'gcd({num},{den})'
    return F(f'({num})/{g}', f'({den})/{g}')


def specs_choix(vi, juste, erreurs, variables=None):
    out = [spec(juste, vi, '0', 'correct', variables)]
    for k, e in enumerate(erreurs, start=1):
        out.append(spec('Erreur : ' + e, vi, str(k), 'incorrect', variables))
    return out


def specs_vf(vi, vrai, variables=None):
    bonne, fausse = ('0', '1') if vrai else ('1', '0')
    return [spec('Réponse ' + ('Vrai' if vrai else 'Faux'), vi, bonne, 'correct', variables),
            spec('Erreur : ' + ('Faux' if vrai else 'Vrai'), vi, fausse, 'incorrect', variables)]


def specs_ranger(vi, juste, variables=None, desc_faux='deuxième et troisième étapes échangées'):
    """`juste` = places dans l'ordre affiché (ranger-attendus.ts)."""
    faux_un = list(juste)
    faux_un[1], faux_un[2] = faux_un[2], faux_un[1]
    out = [spec("Dans l'ordre", vi, juste, 'correct', variables),
           spec('Erreur : ' + desc_faux, vi, faux_un, 'incorrect', variables)]
    affiche = [str(k) for k in range(len(juste))]
    if affiche != juste and affiche != faux_un:
        out.append(spec('Erreur : ordre affiché recopié', vi, affiche, 'incorrect', variables))
    return out


# ---------------------------------------------------------------------------------------------
# Évaluer réponses, erreurs et conditions TELLES QU'ÉCRITES dans le modèle
# ---------------------------------------------------------------------------------------------

def _gcd(a, b):
    return math.gcd(int(a), int(b))


def _sign(x):
    return (x > 0) - (x < 0)


GLOBALS = {'mod': lambda a, b: a % b, 'abs': abs, 'min': min, 'max': max,
           'floor': lambda a: math.floor(a), 'gcd': _gcd, 'sign': _sign, '__builtins__': {}}
_CACHE = {}


def _code(texte):
    if texte not in _CACHE:
        s = re.sub(r'\{\{eval:([^{}]*?)\}\}', r'(\1)', texte)
        s = re.sub(r'\{\{(\w+)\}\}', r'(\1)', s)
        s = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', s)
        s = s.replace('^', '**').replace('&&', ' and ')
        _CACHE[texte] = compile(s, texte, 'eval')
    return _CACHE[texte]


def valeur(texte, env):
    return Fraction(eval(_code(texte), GLOBALS, env))


def condition(texte, env):
    return bool(eval(_code(texte), GLOBALS, env))


def _plage(expr, env):
    if expr.startswith('eval:'):
        return [valeur(expr[5:], env)]
    if '|' in expr:
        return [Fraction(int(x)) for x in expr.split('|')]
    if '..' in expr:
        lo, hi = expr.split('..')
        return range(int(valeur(lo, env)), int(valeur(hi, env)) + 1)
    return [valeur(expr, env)]


def tirages(variation):
    variables = [(d['name'], d['expression']) for d in variation.get('variables', [])]
    conditions = variation.get('conditions', [])

    def suite(k, env):
        if k == len(variables):
            if all(condition(c, env) for c in conditions):
                yield dict(env)
            return
        nom, expr = variables[k]
        for v in _plage(expr, env):
            env[nom] = Fraction(v)
            yield from suite(k + 1, env)
        env.pop(nom, None)
    yield from suite(0, {})


def env_spec(variation, base):
    env = {}
    for d in variation.get('variables', []):
        n, expr = d['name'], d['expression']
        env[n] = Fraction(base[n]) if n in base else Fraction(_plage(expr, env)[0])
    for c in variation.get('conditions', []):
        assert condition(c, env), (c, base)
    return env


def fmt(x):
    x = Fraction(x)
    assert x.denominator == 1, x
    return str(x.numerator)


def resoudre(texte, env):
    texte = re.sub(r'\{\{eval:([^}]*)\}\}', lambda m: fmt(valeur('{{eval:' + m.group(1) + '}}', env)),
                   texte)
    return re.sub(r'\{\{(\w+)\}\}', lambda m: fmt(env[m.group(1)]), texte)


def specs_saisie(vi, variation, base):
    """Réponse juste (toutes les cases), puis chaque erreur prévue dans sa case, les autres justes."""
    env = env_spec(variation, base)
    blanks = variation['blanks']
    justes = [resoudre(b['expectedAnswer'], env) for b in blanks]
    out = [spec('Réponse juste : ' + ' ; '.join(justes), vi, justes, 'correct', base)]
    for k, b in enumerate(blanks):
        for err in b['expectedErrors']:
            reps = list(justes)
            reps[k] = resoudre(err['answer'], env)
            msg = resoudre(err['message'], env) if len(blanks) == 1 else None
            out.append(spec('Erreur prévue : ' + err['label'], vi, reps, 'incorrect', base, msg))
    return out


MODELES = []


def ajouter(nom, m):
    MODELES.append((nom, m))


# Tirages de deux dénominateurs : « quelconques » = ni multiples l'un de l'autre, pgcd > 1
# (plus petit multiple commun < produit) ; « premiers » = premiers entre eux.
L_BD = 'eval:b*d/gcd(b,d)'
QUELCONQUES = ['gcd(b,d)>1', 'mod(d,b)!=0', 'mod(b,d)!=0']
PREMIERS = ['gcd(b,d)==1']
IRRED = ['gcd(a,b)==1', 'gcd(c,d)==1']


def quelconques(petit='b', grand='d', vmax=5):
    """b = g u, d = g v (u < v premiers entre eux, au moins 2) : ni multiples l'un de l'autre, pgcd g > 1.
    Tirage direct (un filtre sur b et d rate trop souvent : l'appli s'arrête après 100 essais)."""
    return [('g', '2..3'), ('u', '2..4'), ('v', '{{eval:u+1}}..' + str(vmax)), (petit, 'eval:g*u'),
            (grand, 'eval:g*v')]


# =============================================================================================
# A. Mettre deux fractions au même dénominateur (5-025, « ordre »)
# =============================================================================================

VERSO_C1 = [
    r"Un **dénominateur commun** à deux fractions est un **multiple commun** de leurs dénominateurs.",
    r"Si l'un est un multiple de l'autre, c'est le plus grand : pour $\frac{2}{3}$ et $\frac{1}{6}$, c'est"
    r" $6$.",
    r"Sinon, on parcourt la table du plus grand : $6$, $12$… ; $12$ est aussi dans la table de $4$.",
    r"Le produit $4 \times 6 = 24$ convient toujours, mais ce n'est pas toujours le plus petit.",
    r"On multiplie le numérateur **et** le dénominateur par le même nombre : $\frac{3}{4} = \frac{3 \times"
    r" 3}{4 \times 3} = \frac{9}{12}$ et $\frac{5}{6} = \frac{5 \times 2}{6 \times 2} = \frac{10}{12}$."]
ajouter('01-C1-cours-carte-denominateur-commun', modele(
    'Cours : le dénominateur commun de deux fractions', '5-025', N_OR,
    [carte_v(r"Comment écrire $\frac{3}{4}$ et $\frac{5}{6}$ avec un même dénominateur ?", VERSO_C1,
             r"Cherche un nombre qui est dans la table de $4$ et dans celle de $6$.")],
    [], "Carte de cours : dénominateur commun = multiple commun des dénominateurs ; le plus grand s'il est"
    " multiple de l'autre ; produit toujours possible ; multiplier numérateur et dénominateur",
    intent='course', carte=True))

C2_VARS = [('b', '2..9'), ('d', '{{eval:b+1}}..12')]
ajouter('02-C2-vrai-faux-denominateur-commun', modele(
    'Cours : vrai ou faux sur le dénominateur commun', '5-025', N_OR,
    [vrai_faux(r"${{eval:b*d}}$ est un dénominateur commun à $\frac{1}{{{b}}}$ et $\frac{1}{{{d}}}$.", True,
               [r"${{eval:b*d}} = {{b}} \times {{d}}$ est dans la table de ${{b}}$ et dans celle de ${{d}}$ : le"
                r" produit des dénominateurs convient toujours."],
               r"${{eval:b*d}}$ est-il dans la table de ${{b}}$ ? dans celle de ${{d}}$ ?", C2_VARS),
     vrai_faux(r"${{eval:b+d}}$ est un dénominateur commun à $\frac{1}{{{b}}}$ et $\frac{1}{{{d}}}$.", False,
               [r"${{eval:b+d}} = {{b}} + {{d}}$ n'est pas dans la table de ${{d}}$ : additionner les"
                r" dénominateurs ne donne pas un multiple commun."],
               r"${{eval:b+d}}$ est-il dans la table de ${{d}}$ ?", C2_VARS),
     vrai_faux(r"${{eval:b*d}}$ est le plus petit dénominateur commun à $\frac{1}{{{b}}}$ et"
               r" $\frac{1}{{{d}}}$.", False,
               [r"${{eval:b*d/gcd(b,d)}}$ est déjà dans la table de ${{b}}$ et dans celle de ${{d}}$, et il est"
                r" plus petit que ${{eval:b*d}}$.",
                r"Le produit est un dénominateur commun, mais pas toujours le plus petit."],
               r"Parcours la table de ${{d}}$ : lequel est aussi dans celle de ${{b}}$ ?", C2_VARS,
               ['gcd(b,d)>1']),
     vrai_faux(r"${{eval:b*d/gcd(b,d)}}$ est un dénominateur commun à $\frac{1}{{{b}}}$ et"
               r" $\frac{1}{{{d}}}$.", True,
               [r"${{eval:b*d/gcd(b,d)}} = {{b}} \times {{eval:d/gcd(b,d)}} = {{d}} \times {{eval:b/gcd(b,d)}}$ :"
                r" c'est un multiple commun à ${{b}}$ et ${{d}}$."],
               r"${{eval:b*d/gcd(b,d)}}$ est-il dans la table de ${{b}}$ ? dans celle de ${{d}}$ ?", C2_VARS,
               QUELCONQUES)],
    specs_vf(0, True, {'b': 4, 'd': 6}) + specs_vf(1, False, {'b': 4, 'd': 6})
    + specs_vf(2, False, {'b': 4, 'd': 6}) + specs_vf(3, True, {'b': 4, 'd': 6}),
    "Vrai ou faux : le produit est un dénominateur commun ; la somme n'en est pas un ; le produit n'est pas"
    " toujours le plus petit ; le plus petit multiple commun en est un", intent='course'))

M1_STEPS = [r"Un dénominateur commun est un nombre qui est dans la table de ${{b}}$ **et** dans celle de"
            r" ${{d}}$.",
            r"On parcourt la table du plus grand, ${{d}}$ : ${{d}}$ ; ${{eval:2*d}}$ ; ${{eval:3*d}}$… et on"
            r" garde le premier qui est aussi dans la table de ${{b}}$ : ${{eval:b*d/gcd(b,d)}}$.",
            r"La somme ${{eval:b+d}}$ n'est dans aucune des deux tables."]
M1_ENONCE = (r"Pour écrire $\frac{{{a}}}{{{b}}}$ et $\frac{{{c}}}{{{d}}}$ avec le plus petit dénominateur"
             r" commun, lequel choisis-tu ?")
M1_HINT = r"Parcours la table de ${{d}}$ : quel est le premier nombre qui est aussi dans celle de ${{b}}$ ?"
ajouter('03-M1-methode-choisir-denominateur-commun', modele(
    'Méthode : choisir un dénominateur commun', '5-025', N_OR,
    [choix(M1_ENONCE, r"${{d}}$, car ${{d}}$ est un multiple de ${{b}}$.",
           [r"${{eval:b+d}}$, la somme des dénominateurs.", r"${{eval:b*d}}$, le produit des dénominateurs.",
            r"${{b}}$, le plus petit des deux."], M1_STEPS, M1_HINT,
           [('b', '2..6'), ('k', '2..3'), ('d', 'eval:b*k'), ('a', '1..{{eval:b-1}}'),
            ('c', '1..{{eval:d-1}}')], IRRED),
     choix(M1_ENONCE, r"${{eval:b*d}}$, le produit des dénominateurs : aucun multiple commun n'est plus"
           r" petit.",
           [r"${{eval:b+d}}$, la somme des dénominateurs.", r"${{d}}$, le plus grand des deux.",
            r"${{b}}$, le plus petit des deux."], M1_STEPS, M1_HINT,
           [('b', '2..7'), ('d', '{{eval:b+1}}..9'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}')],
           PREMIERS + IRRED),
     choix(M1_ENONCE, r"${{eval:b*d/gcd(b,d)}}$, le premier multiple de ${{d}}$ qui est aussi dans la table"
           r" de ${{b}}$.",
           [r"${{eval:b+d}}$, la somme des dénominateurs.", r"${{d}}$, le plus grand des deux.",
            r"${{b}}$, le plus petit des deux."], M1_STEPS, M1_HINT,
           [('b', '4..10'), ('d', '{{eval:b+1}}..12'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}')],
           QUELCONQUES + IRRED)],
    specs_choix(0, 'le plus grand, multiple de l\'autre', ['somme', 'produit', 'le plus petit'],
                {'b': 3, 'k': 2, 'a': 2, 'c': 1})
    + specs_choix(1, 'le produit', ['somme', 'le plus grand', 'le plus petit'], {'b': 4, 'd': 5, 'a': 3, 'c': 2})
    + specs_choix(2, 'le plus petit multiple commun', ['somme', 'le plus grand', 'le plus petit'],
                  {'b': 4, 'd': 6, 'a': 3, 'c': 5}),
    "Choix : le plus petit dénominateur commun (le plus grand s'il est multiple de l'autre, le produit s'ils"
    " sont premiers entre eux, sinon le premier multiple commun) ; pièges : somme, produit, un des deux",
    intent='method'))

M2_ETAPES = [r"Chercher un multiple commun à ${{b}}$ et ${{d}}$.",
             r"Trouver par combien multiplier chaque dénominateur pour l'obtenir.",
             r"Multiplier le numérateur et le dénominateur de chaque fraction par ce nombre.",
             r"Écrire les deux fractions avec ce dénominateur commun."]
ajouter('04-M2-methode-etapes-meme-denominateur', modele(
    'Méthode : les étapes pour mettre deux fractions au même dénominateur', '5-025', N_OR,
    [ranger(r"Pour écrire $\frac{{{a}}}{{{b}}}$ et $\frac{{{c}}}{{{d}}}$ avec un même dénominateur, range les"
            r" étapes dans l'ordre.", M2_ETAPES,
            [r"${{m}}$ est dans la table de ${{b}}$ et dans celle de ${{d}}$.",
             r"${{m}} = {{b}} \times {{eval:m/b}} = {{d}} \times {{eval:m/d}}$.",
             r"$\frac{{{a}}}{{{b}}} = \frac{{{a}} \times {{eval:m/b}}}{{{b}} \times {{eval:m/b}}} ="
             r" \frac{{{eval:a*m/b}}}{{{m}}}$ et $\frac{{{c}}}{{{d}}} = \frac{{{c}} \times {{eval:m/d}}}{{{d}}"
             r" \times {{eval:m/d}}} = \frac{{{eval:c*m/d}}}{{{m}}}$."],
            r"Que faut-il connaître avant de multiplier ?",
            [('b', '4..10'), ('d', '{{eval:b+1}}..12'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}'),
             ('m', L_BD)], QUELCONQUES + IRRED)],
    [], "Étapes à ranger : multiple commun, facteur de chaque dénominateur, multiplier, écrire",
    intent='method', delay=45))

M_A1_PROD = (r"${{eval:b*d}}$ est bien un dénominateur commun, mais il y en a un plus petit : parcours la"
             r" table de ${{d}}$.")
M_A1_SOMME = (r"Tu as additionné les dénominateurs : ${{eval:b+d}}$ n'est pas dans la table de ${{d}}$.")
M_A1_GRAND = r"${{d}}$ n'est pas dans la table de ${{b}}$ : ce n'est pas un dénominateur commun."
M_A1_DOUBLE = (r"${{eval:2*d}}$ n'est pas dans la table de ${{b}}$ : continue à parcourir la table de"
               r" ${{d}}$.")
A1_STEPS = [r"On parcourt la table de ${{d}}$ : ${{d}}$ ; ${{eval:2*d}}$ ; ${{eval:3*d}}$…",
            r"Le premier nombre qui est aussi dans la table de ${{b}}$ est ${{m}}$ : ${{m}} = {{b}} \times"
            r" {{eval:m/b}} = {{d}} \times {{eval:m/d}}$.",
            r"Le plus petit dénominateur commun est $" + SOL + r"{ {{m}} }$."]
A1_HINT = r"Parcours la table de ${{d}}$ jusqu'à un nombre qui est aussi dans celle de ${{b}}$."
A1_ENONCE = (r"Le plus petit dénominateur commun à $\frac{1}{{{b}}}$ et $\frac{1}{{{d}}}$ est $?$.")
ajouter('05-A1-plus-petit-denominateur-commun', modele(
    'Le plus petit dénominateur commun de deux fractions', '5-025', N_OR,
    [saisie(A1_ENONCE, [('{{m}}', [E('{{eval:b*d}}', M_A1_PROD, 'produit'), E('{{eval:b+d}}', M_A1_SOMME, 'somme'),
                                  E('{{d}}', M_A1_GRAND, 'le plus grand')])],
            A1_STEPS, A1_HINT, [('b', '4..10'), ('d', '{{eval:b+1}}..12'), ('m', L_BD)], QUELCONQUES),
     saisie(A1_ENONCE, [('{{m}}', [E('{{eval:b+d}}', M_A1_SOMME, 'somme'), E('{{d}}', M_A1_GRAND, 'le plus grand'),
                                  E('{{eval:2*d}}', M_A1_DOUBLE, 'double du plus grand')])],
            A1_STEPS, A1_HINT, [('b', '3..8'), ('d', '{{eval:b+1}}..11'), ('m', L_BD)], PREMIERS)],
    [], "Plus petit dénominateur commun de 1/b et 1/d (pgcd > 1 sans multiple ; premiers entre eux) ;"
    " erreurs prévues : produit, somme, le plus grand, son double", instruction='Complète.'))

A2_ENONCE = (r"$$\frac{{{a}}}{{{b}}} = \frac{?}{{{m}}} \qquad \frac{{{c}}}{{{d}}} = \frac{?}{{{m}}}$$")


def a2_case(n, den, autre):
    return ('{{eval:' + n + '*m/' + den + '}}',
            [E('{{eval:' + n + '+m-' + den + '}}',
               r"Tu as ajouté ${{eval:m-" + den + r"}}$ en haut et en bas : il faut **multiplier** le numérateur"
               r" et le dénominateur par le même nombre.", 'ajouter au lieu de multiplier'),
             E('{{eval:' + n + '*m/' + autre + '}}',
               r"Tu as multiplié par ${{eval:m/" + autre + r"}}$, le nombre de l'autre fraction : ici il faut"
               r" multiplier par ${{eval:m/" + den + r"}}$.", "facteur de l'autre fraction"),
             E('{{' + n + '}}', r"Tu as gardé le numérateur : quand on multiplie le dénominateur, on multiplie"
               r" aussi le numérateur.", 'numérateur inchangé')])


A2_STEPS = [r"${{m}} = {{b}} \times {{eval:m/b}}$ : $\frac{{{a}}}{{{b}}} = \frac{{{a}} \times {{eval:m/b}}}{{{b}}"
            r" \times {{eval:m/b}}} = \frac{" + SOL + r"{ {{eval:a*m/b}} }}{{{m}}}$.",
            r"${{m}} = {{d}} \times {{eval:m/d}}$ : $\frac{{{c}}}{{{d}}} = \frac{{{c}} \times {{eval:m/d}}}{{{d}}"
            r" \times {{eval:m/d}}} = \frac{" + SOL + r"{ {{eval:c*m/d}} }}{{{m}}}$."]
A2_HINT = r"Par combien faut-il multiplier ${{b}}$ pour obtenir ${{m}}$ ? Et ${{d}}$ ?"
A2_CASES = [a2_case('a', 'b', 'd'), a2_case('c', 'd', 'b')]
ajouter('06-A2-ecrire-avec-denominateur-commun', modele(
    'Écrire deux fractions avec un dénominateur commun donné', '5-025', N_OR,
    [saisie(A2_ENONCE, A2_CASES, A2_STEPS, A2_HINT,
            [('b', '6..15'), ('d', '{{eval:b+1}}..15'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}'),
             ('m', L_BD)], QUELCONQUES + IRRED + ['m<=60', 'a+m-b!=a*m/d', 'c+m-d!=c*m/b']),
     saisie(A2_ENONCE, A2_CASES, A2_STEPS, A2_HINT,
            [('b', '3..9'), ('d', '{{eval:b+1}}..12'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}'),
             ('m', L_BD)], PREMIERS + IRRED + ['m<=63', 'a+m-b!=a*m/d', 'c+m-d!=c*m/b'])],
    [], "Écrire a/b et c/d avec le dénominateur m donné (dénominateurs de 6 à 15 ; premiers entre eux) ;"
    " erreurs prévues : ajouter au lieu de multiplier, facteur de l'autre fraction, numérateur inchangé",
    instruction='Complète.'))


# =============================================================================================
# B. Comparer des fractions (5-025, « ordre »)
# =============================================================================================

VERSO_C3 = [
    r"**Même dénominateur** : la plus grande est celle qui a le plus grand numérateur. $\frac{5}{7} >"
    r" \frac{2}{7}$.",
    r"**Même numérateur** : la plus grande est celle qui a le plus petit dénominateur. $\frac{8}{12} >"
    r" \frac{8}{21}$.",
    r"**Une plus grande que $1$, l'autre plus petite** : $\frac{8}{3} > 1 > \frac{6}{7}$.",
    r"**Sinon**, on les écrit avec un même dénominateur, puis on compare les numérateurs : $\frac{3}{4} ="
    r" \frac{27}{36}$ et $\frac{7}{18} = \frac{14}{36}$, donc $\frac{3}{4} > \frac{7}{18}$."]
ajouter('07-C3-cours-carte-comparer-des-fractions', modele(
    'Cours : comparer deux fractions de dénominateurs quelconques', '5-025', N_OR,
    [carte_v(r"Comment comparer deux fractions ? Et $\frac{3}{4}$ et $\frac{7}{18}$ ?", VERSO_C3,
             r"Regarde d'abord les dénominateurs, puis les numérateurs : y en a-t-il d'égaux ?")],
    [], "Carte de cours : comparer à même dénominateur, à même numérateur, par rapport à 1, sinon au même"
    " dénominateur (3/4 et 7/18)", intent='course', carte=True))

ajouter('08-C4-vrai-faux-comparer-des-fractions', modele(
    'Cours : vrai ou faux pour comparer des fractions', '5-025', N_OR,
    [vrai_faux(r"De deux fractions, la plus grande est toujours celle qui a le plus grand numérateur.", False,
               [r"$\frac{3}{8}$ a un plus grand numérateur que $\frac{2}{3}$, mais $\frac{3}{8} = \frac{9}{24}$"
                r" et $\frac{2}{3} = \frac{16}{24}$ : $\frac{3}{8} < \frac{2}{3}$.",
                r"Les numérateurs ne suffisent que si les dénominateurs sont égaux."],
               r"Essaie avec $\frac{3}{8}$ et $\frac{2}{3}$."),
     vrai_faux(r"Pour comparer $\frac{{{a}}}{{{b}}}$ et $\frac{{{c}}}{{{d}}}$, on peut les écrire toutes les"
               r" deux avec le dénominateur ${{m}}$.", True,
               [r"${{m}}$ est un multiple de ${{b}}$ et de ${{d}}$ : $\frac{{{a}}}{{{b}}} ="
                r" \frac{{{eval:a*m/b}}}{{{m}}}$ et $\frac{{{c}}}{{{d}}} = \frac{{{eval:c*m/d}}}{{{m}}}$."],
               r"${{m}}$ est-il dans la table de ${{b}}$ ? dans celle de ${{d}}$ ?",
               [('b', '4..10'), ('d', '{{eval:b+1}}..12'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}'),
                ('m', L_BD)], QUELCONQUES + IRRED),
     vrai_faux(r"$\frac{{{a}}}{{{b}}} = \frac{{{eval:k*a}}}{{{eval:k*b}}}$", True,
               [r"On a multiplié le numérateur et le dénominateur par le même nombre, ${{k}}$ : les deux"
                r" fractions sont égales."],
               r"Par quoi passe-t-on de ${{b}}$ à ${{eval:k*b}}$ ? et de ${{a}}$ à ${{eval:k*a}}$ ?",
               [('b', '3..9'), ('a', '1..{{eval:b-1}}'), ('k', '2..7')], ['gcd(a,b)==1'])],
    specs_vf(0, False) + specs_vf(1, True, {'b': 4, 'd': 6, 'a': 3, 'c': 5})
    + specs_vf(2, True, {'b': 3, 'a': 2, 'k': 4}),
    "Vrai ou faux : le plus grand numérateur ne suffit pas ; un multiple commun sert de dénominateur commun ;"
    " a/b = ka/kb", intent='course'))

M3_ETAPES = [r"Chercher un dénominateur commun à ${{b}}$ et ${{d}}$.",
             r"Écrire chaque fraction avec ce dénominateur.",
             r"Comparer les numérateurs.",
             r"Conclure pour $\frac{{{a}}}{{{b}}}$ et $\frac{{{c}}}{{{d}}}$."]
ajouter('09-M3-methode-etapes-comparer', modele(
    'Méthode : les étapes pour comparer deux fractions', '5-025', N_OR,
    [ranger(r"Pour comparer $\frac{{{a}}}{{{b}}}$ et $\frac{{{c}}}{{{d}}}$, range les étapes dans l'ordre.",
            M3_ETAPES,
            [r"Dénominateur commun : ${{m}}$.",
             r"$\frac{{{a}}}{{{b}}} = \frac{{{eval:a*m/b}}}{{{m}}}$ et $\frac{{{c}}}{{{d}}} ="
             r" \frac{{{eval:c*m/d}}}{{{m}}}$.",
             r"${{eval:a*m/b}} {{if:a*d<c*b|<|>}} {{eval:c*m/d}}$, donc $\frac{{{a}}}{{{b}}} {{if:a*d<c*b|<|>}}"
             r" \frac{{{c}}}{{{d}}}$."],
            r"Peut-on comparer les numérateurs tout de suite ?",
            [('b', '4..10'), ('d', '{{eval:b+1}}..12'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}'),
             ('m', L_BD)], QUELCONQUES + IRRED + ['a*d!=c*b'])],
    [], "Étapes à ranger pour comparer : dénominateur commun, écrire, comparer les numérateurs, conclure",
    intent='method', delay=45))

# A3 : les deux fractions plus petites que 1, numérateurs et dénominateurs rangés dans le même sens
# ((a − c)(b − d) > 0) : ni « plus petit numérateur et plus grand dénominateur », qui se voit tout de suite.
A3_STEPS = [r"Dénominateur commun : ${{m}}$.",
            r"$\frac{{{a}}}{{{b}}} = \frac{{{eval:a*m/b}}}{{{m}}}$ et $\frac{{{c}}}{{{d}}} ="
            r" \frac{{{eval:c*m/d}}}{{{m}}}$ : on compare ${{eval:a*m/b}}$ et ${{eval:c*m/d}}$.",
            r"$$\frac{{{a}}}{{{b}}} " + SOL + r"{ {{if:r==0|<|>}} } \frac{{{c}}}{{{d}}}$$"]
A3_COND = IRRED + ['a!=c', '(a-c)*(b-d)>0', 'a*d!=c*b']
ajouter('10-A3-comparer-denominateurs-quelconques', modele(
    'Comparer deux fractions de dénominateurs quelconques', '5-025', N_OR,
    [choix_fixe(r'$$\frac{{{a}}}{{{b}}} \ldots \frac{{{c}}}{{{d}}}$$', SIGNES, '{{r}}', A3_STEPS,
                r"Écris les deux fractions avec un même dénominateur.",
                [('b', '3..9'), ('d', '3..9'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}'),
                 ('m', L_BD), ('r', 'eval:sign(a*d-c*b)+1')], PREMIERS + A3_COND),
     choix_fixe(r'$$\frac{{{a}}}{{{b}}} \ldots \frac{{{c}}}{{{d}}}$$', SIGNES, '{{r}}', A3_STEPS,
                r"Écris les deux fractions avec un même dénominateur, le plus petit possible.",
                [('s', '0..1')] + quelconques('p', 'q') + [('b', 'eval:s*p+(1-s)*q'), ('d', 'eval:s*q+(1-s)*p'),
                 ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}'), ('m', L_BD), ('r', 'eval:sign(a*d-c*b)+1')],
                ['gcd(u,v)==1'] + A3_COND + ['m<=40'])],
    [spec('2/5 < 3/7', 0, '0', 'correct', {'b': 5, 'd': 7, 'a': 2, 'c': 3}),
     spec('Erreur : 2/5 > 3/7', 0, '2', 'incorrect', {'b': 5, 'd': 7, 'a': 2, 'c': 3}),
     spec('Erreur : 2/5 = 3/7', 0, '1', 'incorrect', {'b': 5, 'd': 7, 'a': 2, 'c': 3}),
     spec('5/6 > 7/9', 1, '2', 'correct', {'s': 1, 'g': 3, 'u': 2, 'v': 3, 'a': 5, 'c': 7}),
     spec('Erreur : 5/6 < 7/9 (plus grand numérateur)', 1, '0', 'incorrect',
          {'s': 1, 'g': 3, 'u': 2, 'v': 3, 'a': 5, 'c': 7})],
    "Signe entre deux fractions de dénominateurs quelconques (premiers entre eux ; pgcd > 1), jamais"
    " égales, numérateurs et dénominateurs dans le même sens", instruction='Complète avec le signe qui convient.'))

# A4 : trois fractions de dénominateur D, rangées x < y < z, écrites irréductibles avec des dénominateurs
# tous différents ; les numérateurs réduits ne sont pas rangés dans l'ordre croissant (l'ordre des
# numérateurs n'est pas celui des fractions).
def red(n, D='D'):
    return r'\frac{{{eval:' + n + '/gcd(' + n + ',' + D + r')}}}{{{eval:' + D + '/gcd(' + n + ',' + D + r')}}}'


A4_COND = ['x<y', 'y<z', 'gcd(x,D)>1', 'gcd(y,D)>1', 'gcd(z,D)>1', 'gcd(x,D)!=gcd(y,D)', 'gcd(y,D)!=gcd(z,D)',
           'gcd(x,D)!=gcd(z,D)',
           'max(x/gcd(x,D)-y/gcd(y,D),y/gcd(y,D)-z/gcd(z,D))>=0']
A4_STEPS = [r"On écrit les trois fractions avec le dénominateur ${{D}}$ : $" + red('x') + r" = \frac{{{x}}}{{{D}}}$,"
            r" $" + red('y') + r" = \frac{{{y}}}{{{D}}}$, $" + red('z') + r" = \frac{{{z}}}{{{D}}}$.",
            r"On range les numérateurs : ${{x}} < {{y}} < {{z}}$.",
            r"$$" + SOL + r"{" + red('x') + ' < ' + red('y') + ' < ' + red('z') + r"}$$"]
ajouter('11-A4-ranger-denominateurs-differents', modele(
    'Ranger des fractions de dénominateurs différents', '5-025', N_OR,
    [ranger(r"Range ces nombres dans l'ordre croissant.", ['$' + red('x') + '$', '$' + red('y') + '$',
                                                          '$' + red('z') + '$'],
            A4_STEPS, r"Écris les trois fractions avec le dénominateur ${{D}}$.",
            [('D', '12'), ('x', '2|3|4|6|8'), ('y', '3|4|6|8|9'), ('z', '4|6|8|9|10')], A4_COND,
            signe='<'),
     ranger(r"Range ces nombres dans l'ordre croissant.", ['$' + red('x') + '$', '$' + red('y') + '$',
                                                          '$' + red('z') + '$'],
            A4_STEPS, r"Écris les trois fractions avec le dénominateur ${{D}}$.",
            [('D', '20'), ('x', '2|4|5|6|8|10|12'), ('y', '4|5|6|8|10|12|14|15'), ('z', '5|6|8|10|12|14|15|16|18')], A4_COND,
            signe='<')],
    [], "Ranger trois fractions de dénominateurs différents (dénominateur commun 12 ; 20) ; l'ordre des"
    " numérateurs n'est pas celui des fractions", delay=45))

P1_STEPS = [r"Dénominateur commun : ${{m}}$. $\frac{{{a}}}{{{b}}} = \frac{{{eval:a*m/b}}}{{{m}}}$ et"
            r" $\frac{{{c}}}{{{d}}} = \frac{{{eval:c*m/d}}}{{{m}}}$.",
            r"${{eval:a*m/b}} {{if:a*d>c*b|>|<}} {{eval:c*m/d}}$, donc $\frac{{{a}}}{{{b}}} {{if:a*d>c*b|>|<}}"
            r" \frac{{{c}}}{{{d}}}$."]
P1_VARS = [('b', '3..9'), ('d', '3..12'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}'), ('m', L_BD)]
P1_COND = IRRED + ['b!=d', 'a!=c', '(a-c)*(b-d)>0', 'a*d!=c*b', 'm<=36']
ajouter('12-P1-probleme-qui-en-a-le-plus', modele(
    'Problème : qui en a le plus ?', '5-025', N_OR,
    [choix_fixe(r"Ana a lu les $\frac{{{a}}}{{{b}}}$ de son livre. Hugo a lu les $\frac{{{c}}}{{{d}}}$ du même"
                r" livre. Qui en a lu le plus ?",
                '\n\n```choix\nmelanger: non\n- Ana\n- Hugo\n- Autant l\'un que l\'autre\n```',
                '{{if:a*d>c*b|0|1}}',
                P1_STEPS + [r"C'est {{if:a*d>c*b|Ana|Hugo}} qui en a lu le plus."],
                r"Écris les deux fractions avec un même dénominateur.", P1_VARS, P1_COND),
     choix_fixe(r"Deux bouteilles identiques sont remplies d'eau : la bleue aux $\frac{{{a}}}{{{b}}}$, la"
                r" verte aux $\frac{{{c}}}{{{d}}}$. Laquelle contient le plus d'eau ?",
                '\n\n```choix\nmelanger: non\n- La bleue\n- La verte\n- Elles en contiennent autant\n```',
                '{{if:a*d>c*b|0|1}}',
                P1_STEPS + [r"C'est la {{if:a*d>c*b|bleue|verte}} qui contient le plus d'eau."],
                r"Écris les deux fractions avec un même dénominateur.", P1_VARS, P1_COND)],
    [spec('Ana (3/4 > 2/3)', 0, '0', 'correct', {'b': 4, 'd': 3, 'a': 3, 'c': 2}),
     spec('Erreur : Hugo', 0, '1', 'incorrect', {'b': 4, 'd': 3, 'a': 3, 'c': 2}),
     spec('Erreur : autant', 0, '2', 'incorrect', {'b': 4, 'd': 3, 'a': 3, 'c': 2}),
     spec('La verte (5/8 < 2/3)', 1, '1', 'correct', {'b': 8, 'd': 3, 'a': 5, 'c': 2}),
     spec('Erreur : la bleue (plus grand numérateur)', 1, '0', 'incorrect', {'b': 8, 'd': 3, 'a': 5, 'c': 2})],
    "Problème de comparaison : qui a lu le plus, quelle bouteille contient le plus (dénominateurs"
    " quelconques, options nommées)", delay=45))


# =============================================================================================
# C. Additionner et soustraire des fractions (5-026, 5-123, « addition et soustraction »)
# =============================================================================================

VERSO_C5 = [
    r"**Même dénominateur** : on ajoute (ou on soustrait) les numérateurs et on garde le dénominateur :"
    r" $\frac{3}{5} + \frac{4}{5} = \frac{7}{5}$.",
    r"**Dénominateurs différents** : on écrit d'abord les deux fractions avec un même dénominateur :"
    r" $\frac{2}{3} + \frac{1}{4} = \frac{8}{12} + \frac{3}{12} = \frac{11}{12}$.",
    r"Un **entier** s'écrit comme une fraction : $1 = \frac{3}{3}$, donc $1 - \frac{2}{3} = \frac{3}{3} -"
    r" \frac{2}{3} = \frac{1}{3}$.",
    r"On n'ajoute **jamais** les dénominateurs entre eux. On simplifie le résultat quand on peut."]
ajouter('13-C5-cours-carte-additionner-soustraire', modele(
    'Cours : additionner et soustraire des fractions de dénominateurs quelconques', '5-026', N_AS,
    [carte_v(r"Comment calcule-t-on $\frac{2}{3} + \frac{1}{4}$ ? Et $1 - \frac{2}{3}$ ?", VERSO_C5,
             r"Peut-on ajouter des tiers et des quarts sans les changer ?")],
    [], "Carte de cours : même dénominateur, dénominateurs différents (2/3 + 1/4), entier (1 − 2/3),"
    " jamais ajouter les dénominateurs", intent='course', carte=True))

ajouter('14-C6-vrai-faux-sommes-quelconques', modele(
    'Cours : vrai ou faux sur les sommes de fractions de dénominateurs quelconques', '5-026', N_AS,
    [vrai_faux(r"$\frac{{{a}}}{{{b}}} + \frac{{{c}}}{{{d}}} = \frac{{{eval:a+c}}}{{{eval:b+d}}}$", False,
               [r"On n'ajoute pas les dénominateurs : on écrit d'abord les deux fractions avec un même"
                r" dénominateur.",
                r"$\frac{{{a}}}{{{b}}} + \frac{{{c}}}{{{d}}} = \frac{{{eval:a*d}}}{{{eval:b*d}}} +"
                r" \frac{{{eval:c*b}}}{{{eval:b*d}}} = \frac{{{eval:a*d+c*b}}}{{{eval:b*d}}}$."],
               r"Que vaut $\frac{1}{2} + \frac{1}{2}$ ? Et $\frac{1+1}{2+2}$ ?",
               [('b', '2..7'), ('d', '{{eval:b+1}}..9'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}')],
               PREMIERS + IRRED),
     vrai_faux(r"$\frac{{{a}}}{{{b}}} + \frac{{{c}}}{{{d}}} = \frac{{{eval:a*d}}}{{{eval:b*d}}} +"
               r" \frac{{{eval:c*b}}}{{{eval:b*d}}}$", True,
               [r"On a écrit les deux fractions avec le dénominateur ${{eval:b*d}}$, en multipliant numérateur"
                r" et dénominateur par le même nombre : ${{d}}$ pour la première, ${{b}}$ pour la seconde."],
               r"$\frac{{{a}}}{{{b}}} = \frac{{{eval:a*d}}}{{{eval:b*d}}}$ ? Par combien a-t-on multiplié ?",
               [('b', '2..7'), ('d', '{{eval:b+1}}..9'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}')],
               PREMIERS + IRRED),
     vrai_faux(r"$\frac{{{a}}}{{{b}}} - \frac{{{c}}}{{{d}}} = \frac{{{eval:a-c}}}{{{eval:b-d}}}$", False,
               [r"On ne soustrait pas les dénominateurs : on écrit d'abord les deux fractions avec un même"
                r" dénominateur.",
                r"$\frac{{{a}}}{{{b}}} - \frac{{{c}}}{{{d}}} = \frac{{{eval:a*d}}}{{{eval:b*d}}} -"
                r" \frac{{{eval:c*b}}}{{{eval:b*d}}} = \frac{{{eval:a*d-c*b}}}{{{eval:b*d}}}$."],
               r"Que vaut $\frac{3}{4} - \frac{1}{2}$ ? Et $\frac{3-1}{4-2}$ ?",
               [('d', '2..7'), ('b', '{{eval:d+1}}..9'), ('c', '1..{{eval:d-1}}'), ('a', '{{eval:c+1}}..{{eval:b-1}}')],
               PREMIERS + IRRED + ['a*d>c*b', '(a*d-c*b)*(b-d)!=(a-c)*b*d'])],
    specs_vf(0, False, {'b': 3, 'd': 4, 'a': 2, 'c': 1}) + specs_vf(1, True, {'b': 5, 'd': 4, 'a': 2, 'c': 1})
    + specs_vf(2, False, {'d': 4, 'b': 5, 'c': 1, 'a': 3}),
    "Vrai ou faux : on n'ajoute pas les dénominateurs ; écrire au même dénominateur ; on ne soustrait pas les"
    " dénominateurs", intent='course'))

M4_STEPS = [r"On ne peut ajouter (ou soustraire) que des fractions de même dénominateur.",
            r"${{m}}$ est un multiple de ${{b}}$ et de ${{d}}$ : on écrit d'abord les deux fractions avec ce"
            r" dénominateur.",
            r"${{d}}$ n'est pas dans la table de ${{b}}$ : on ne peut pas écrire $\frac{{{a}}}{{{b}}}$ avec le"
            r" dénominateur ${{d}}$."]
M4_PIEGES = [r"J'écris $\frac{{{a}}}{{{b}}}$ avec le dénominateur ${{d}}$.",
             r"Je multiplie les deux fractions."]
ajouter('15-M4-methode-premiere-etape-somme', modele(
    "Méthode : la première étape d'une somme de fractions", '5-026', N_AS,
    [choix(r"Pour calculer $\frac{{{a}}}{{{b}}} + \frac{{{c}}}{{{d}}}$, que fais-tu d'abord ?",
           r"J'écris les deux fractions avec le dénominateur ${{m}}$.",
           [r"J'additionne les numérateurs entre eux et les dénominateurs entre eux."] + M4_PIEGES,
           M4_STEPS, r"Peut-on ajouter des fractions de dénominateurs différents ?",
           [('b', '4..10'), ('d', '{{eval:b+1}}..12'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}'),
            ('m', L_BD)], QUELCONQUES + IRRED),
     choix(r"Pour calculer $\frac{{{a}}}{{{b}}} - \frac{{{c}}}{{{d}}}$, que fais-tu d'abord ?",
           r"J'écris les deux fractions avec le dénominateur ${{m}}$.",
           [r"Je soustrais les numérateurs entre eux et les dénominateurs entre eux."] + M4_PIEGES,
           M4_STEPS, r"Peut-on soustraire des fractions de dénominateurs différents ?",
           [('b', '3..7'), ('d', '{{eval:b+1}}..9'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}'),
            ('m', L_BD)], PREMIERS + IRRED + ['a*d>c*b'])],
    specs_choix(0, 'même dénominateur', ['tout additionné', 'dénominateur de l\'autre', 'multiplier'],
                {'b': 4, 'd': 6, 'a': 3, 'c': 1})
    + specs_choix(1, 'même dénominateur', ['tout soustrait', 'dénominateur de l\'autre', 'multiplier'],
                  {'b': 3, 'd': 4, 'a': 2, 'c': 1}),
    "Choix : la première étape d'une somme ou d'une différence (même dénominateur) ; pièges : tout ajouter,"
    " le dénominateur de l'autre, multiplier", intent='method'))

M5_ETAPES = [r"Chercher un dénominateur commun à ${{b}}$ et ${{d}}$.",
             r"Écrire chaque fraction avec ce dénominateur.",
             r"Soustraire les numérateurs et garder le dénominateur.",
             r"Simplifier le résultat si on peut."]
ajouter('16-M5-methode-etapes-soustraire', modele(
    'Méthode : les étapes pour soustraire deux fractions', '5-123', N_AS,
    [ranger(r"Pour calculer $\frac{{{a}}}{{{b}}} - \frac{{{c}}}{{{d}}}$, range les étapes dans l'ordre.",
            M5_ETAPES,
            [r"Dénominateur commun : ${{m}}$.",
             r"$\frac{{{a}}}{{{b}}} - \frac{{{c}}}{{{d}}} = \frac{{{eval:a*m/b}}}{{{m}}} -"
             r" \frac{{{eval:c*m/d}}}{{{m}}} = \frac{{{eval:a*m/b-c*m/d}}}{{{m}}}$.",
             r"{{if:gcd(a*m/b-c*m/d,m)>1|On simplifie : $\frac{{{eval:a*m/b-c*m/d}}}{{{m}}} = "
             r"\frac{{{eval:(a*m/b-c*m/d)/gcd(a*m/b-c*m/d,m)}}}{{{eval:m/gcd(a*m/b-c*m/d,m)}}}$.|Le résultat"
             r" ne se simplifie pas.}}"],
            r"Que faut-il faire avant de soustraire les numérateurs ?",
            quelconques() + [('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}'), ('m', L_BD)],
            ['gcd(u,v)==1'] + IRRED + ['a*d>c*b'])],
    [], "Étapes à ranger pour soustraire : dénominateur commun, écrire, soustraire les numérateurs, simplifier",
    intent='method', delay=45))

# A5, A6 : N = numérateur au dénominateur commun m ; réponse N/m irréductible.
A5_N = 'a*m/b+c*m/d'
A6_N = 'a*m/b-c*m/d'
M_TOUT_PLUS = (r"Tu as additionné les numérateurs entre eux et les dénominateurs entre eux : écris d'abord les"
               r" deux fractions avec un même dénominateur.")
M_NUM_PLUS = (r"Tu as changé les dénominateurs sans multiplier les numérateurs : on multiplie le numérateur"
              r" **et** le dénominateur par le même nombre.")
M_PRODUIT = r"Tu as multiplié les deux fractions : ici on les additionne."
M_TOUT_MOINS = (r"Tu as soustrait les numérateurs entre eux et les dénominateurs entre eux : écris d'abord les"
                r" deux fractions avec un même dénominateur.")
M_AJOUT = r"Tu as additionné les deux fractions : ici on les soustrait."


def a56_steps(n, signe):
    return [r"Dénominateur commun : ${{m}}$.",
            r"$\frac{{{a}}}{{{b}}} " + signe + r" \frac{{{c}}}{{{d}}} = \frac{{{eval:a*m/b}}}{{{m}}} " + signe
            + r" \frac{{{eval:c*m/d}}}{{{m}}} = \frac{{{eval:" + n + r"}}}{{{m}}}$.",
            r"$$\frac{{{a}}}{{{b}}} " + signe + r" \frac{{{c}}}{{{d}}} = {{if:gcd(" + n + r",m)>1|\frac{{{eval:"
            + n + r"}}}{{{m}}} = |}}" + SOL + r"{" + FI(n, 'm') + r"}$$"]


A5_ERR = [E(F('a+c', 'b+d'), M_TOUT_PLUS, 'tout additionné'), E(F('a+c', 'm'), M_NUM_PLUS, 'numérateurs inchangés'),
          E(F('a*c', 'b*d'), M_PRODUIT, 'produit')]
A5_COND = IRRED + ['mod(' + A5_N + ',m)!=0', '(a+c)*b*d!=a*c*m']
ajouter('17-A5-additionner-denominateurs-quelconques', modele(
    'Additionner deux fractions de dénominateurs quelconques', '5-026', N_AS,
    [saisie(r'$$\frac{{{a}}}{{{b}}} + \frac{{{c}}}{{{d}}} = ?$$', [(FI(A5_N, 'm'), A5_ERR)], a56_steps(A5_N, '+'),
            r"Écris les deux fractions avec le dénominateur ${{m}}$.",
            [('b', '2..7'), ('d', '{{eval:b+1}}..9'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}'),
             ('m', L_BD)], PREMIERS + A5_COND),
     saisie(r'$$\frac{{{a}}}{{{b}}} + \frac{{{c}}}{{{d}}} = ?$$', [(FI(A5_N, 'm'), A5_ERR)], a56_steps(A5_N, '+'),
            r"Cherche le plus petit dénominateur commun à ${{b}}$ et ${{d}}$.",
            [('b', '4..10'), ('d', '{{eval:b+1}}..12'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}'),
             ('m', L_BD)], QUELCONQUES + A5_COND)],
    [], "Somme de deux fractions de dénominateurs quelconques (premiers entre eux ; pgcd > 1), résultat"
    " irréductible ; erreurs prévues : tout additionné, numérateurs inchangés, produit", instruction='Calcule.'))

A6_ERR = [E(F('a-c', 'b-d'), M_TOUT_MOINS, 'tout soustrait'), E(F('a-c', 'm'), M_NUM_PLUS, 'numérateurs inchangés'),
          E(F(A5_N, 'm'), M_AJOUT, 'additionné')]
A6_COND = IRRED + ['a*d>c*b', 'b>d', A6_N + '!=a-c', '(a-c)*m!=(' + A6_N + ')*(b-d)']
ajouter('18-A6-soustraire-denominateurs-quelconques', modele(
    'Soustraire deux fractions de dénominateurs quelconques', '5-123', N_AS,
    [saisie(r'$$\frac{{{a}}}{{{b}}} - \frac{{{c}}}{{{d}}} = ?$$', [(FI(A6_N, 'm'), A6_ERR)], a56_steps(A6_N, '-'),
            r"Écris les deux fractions avec le dénominateur ${{m}}$.",
            [('d', '2..7'), ('b', '{{eval:d+1}}..9'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}'),
             ('m', L_BD)], PREMIERS + A6_COND),
     saisie(r'$$\frac{{{a}}}{{{b}}} - \frac{{{c}}}{{{d}}} = ?$$', [(FI(A6_N, 'm'), A6_ERR)], a56_steps(A6_N, '-'),
            r"Cherche le plus petit dénominateur commun à ${{b}}$ et ${{d}}$.",
            quelconques('d', 'b', 4) + [('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}'), ('m', L_BD)],
            ['gcd(u,v)==1'] + A6_COND)],
    [], "Différence de deux fractions de dénominateurs quelconques (premiers entre eux ; pgcd > 1), résultat"
    " irréductible ; erreurs prévues : tout soustrait, numérateurs inchangés, addition", instruction='Calcule.'))


# =============================================================================================
# D. Problèmes d'addition et de soustraction de fractions (5-027)
# =============================================================================================

ajouter('19-M6-methode-quel-calcul-probleme-parts', modele(
    'Méthode : quel calcul pour un problème de parts', '5-027', N_AS,
    [choix(r"Lou mange les $\frac{{{a}}}{{{b}}}$ d'une pizza et Sam les $\frac{{{c}}}{{{d}}}$ de la même pizza."
           r" Quel calcul donne la fraction de la pizza qui reste ?",
           r"$1 - \left( \frac{{{a}}}{{{b}}} + \frac{{{c}}}{{{d}}} \right)$",
           [r"$1 - \frac{{{a}}}{{{b}}} + \frac{{{c}}}{{{d}}}$", r"$\frac{{{a}}}{{{b}}} + \frac{{{c}}}{{{d}}}$",
            r"$\frac{{{a}}}{{{b}}} \times \frac{{{c}}}{{{d}}}$"],
           [r"La pizza entière vaut $1$. Lou et Sam en mangent ensemble $\frac{{{a}}}{{{b}}} +"
            r" \frac{{{c}}}{{{d}}}$.",
            r"Il reste $1$ moins ce qu'ils ont mangé ensemble : les parenthèses sont nécessaires.",
            r"$1 - \frac{{{a}}}{{{b}}} + \frac{{{c}}}{{{d}}}$ enlève la part de Lou mais **ajoute** celle de"
            r" Sam."],
           r"Combien vaut la pizza entière ? Que faut-il lui enlever ?",
           [('b', '2..6'), ('d', '{{eval:b+1}}..8'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}')],
           IRRED + ['a*d+c*b<b*d']),
     choix(r"Paul a parcouru les $\frac{{{a}}}{{{b}}}$ d'un trajet, Léa les $\frac{{{c}}}{{{d}}}$ du même"
           r" trajet. Quel calcul donne l'avance de Paul sur Léa ?",
           r"$\frac{{{a}}}{{{b}}} - \frac{{{c}}}{{{d}}}$",
           [r"$\frac{{{a}}}{{{b}}} + \frac{{{c}}}{{{d}}}$", r"$\frac{{{c}}}{{{d}}} - \frac{{{a}}}{{{b}}}$",
            r"$1 - \frac{{{a}}}{{{b}}}$"],
           [r"L'avance de Paul, c'est l'écart entre ce qu'il a parcouru et ce que Léa a parcouru.",
            r"Paul est devant : on soustrait la part de Léa de la sienne, $\frac{{{a}}}{{{b}}} -"
            r" \frac{{{c}}}{{{d}}}$.",
            r"$1 - \frac{{{a}}}{{{b}}}$, c'est ce qu'il reste à parcourir à Paul."],
           r"Un écart entre deux parts : addition ou soustraction ?",
           [('d', '2..6'), ('b', '{{eval:d+1}}..8'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}')],
           IRRED + ['a*d>c*b'])],
    specs_choix(0, '1 − (somme)', ['sans parenthèses', 'somme', 'produit'], {'b': 3, 'd': 4, 'a': 1, 'c': 1})
    + specs_choix(1, 'différence', ['somme', 'à l\'envers', 'reste de Paul'], {'d': 3, 'b': 4, 'a': 3, 'c': 2}),
    "Choix du calcul : ce qui reste après deux parts, 1 − (a/b + c/d) ; l'écart entre deux parts, a/b − c/d",
    intent='method'))

P2_N = 'a*m/b-c*m/d'
P2_ERR = [E(F('a-c', 'b-d'), r"Tu as soustrait les numérateurs entre eux et les dénominateurs entre eux :"
            r" écris d'abord les deux fractions avec un même dénominateur.", 'tout soustrait'),
          E(F(A5_N, 'm'), r"Tu as additionné les deux fractions : l'écart entre deux parts est une"
            r" soustraction.", 'additionné'),
          E(F('d-c', 'd'), r"$1 - \frac{{{c}}}{{{d}}}$, c'est la part qui reste : on cherche l'écart entre"
            r" les deux parts.", '1 − c/d')]
P2_STEPS = [r"On cherche l'écart : $\frac{{{a}}}{{{b}}} - \frac{{{c}}}{{{d}}}$.",
            r"Dénominateur commun : ${{m}}$. $\frac{{{a}}}{{{b}}} - \frac{{{c}}}{{{d}}} ="
            r" \frac{{{eval:a*m/b}}}{{{m}}} - \frac{{{eval:c*m/d}}}{{{m}}} = \frac{{{eval:" + P2_N + r"}}}{{{m}}}$.",
            r"$$\frac{{{a}}}{{{b}}} - \frac{{{c}}}{{{d}}} = {{if:gcd(" + P2_N + r",m)>1|\frac{{{eval:" + P2_N
            + r"}}}{{{m}}} = |}}" + SOL + r"{" + FI(P2_N, 'm') + r"}$$"]
P2_VARS = [('d', '2..8'), ('b', '{{eval:d+1}}..10'), ('a', '1..{{eval:b-1}}'), ('c', '1..{{eval:d-1}}'),
           ('m', L_BD)]
P2_COND = IRRED + ['a*d>c*b', 'm<=40', 'mod(b,d)!=0', '(a-c)*d!=(d-c)*(b-d)',
                   '(a-c)*m!=(' + P2_N + ')*(b-d)', '(' + P2_N + ')*d!=(d-c)*m']
ajouter('20-P2-probleme-de-combien-de-plus', modele(
    'Problème : de combien de plus ?', '5-027', N_AS,
    [saisie(r"Paul a parcouru les $\frac{{{a}}}{{{b}}}$ d'un trajet. Léa a parcouru {{if:c==1||les }}"
            r"$\frac{{{c}}}{{{d}}}$ du même trajet.\n\nPaul a une avance de $?$ du trajet sur Léa.",
            [(FI(P2_N, 'm'), P2_ERR)], P2_STEPS, r"L'avance, c'est l'écart entre les deux parts.",
            P2_VARS, P2_COND),
     saisie(r"Un réservoir était rempli aux $\frac{{{a}}}{{{b}}}$ de sa capacité. Après l'arrosage du jardin,"
            r" il est rempli {{if:c==1|au|aux}} $\frac{{{c}}}{{{d}}}$ de sa capacité.\n\nL'arrosage a utilisé"
            r" $?$ de la capacité du réservoir.",
            [(FI(P2_N, 'm'), P2_ERR)], P2_STEPS, r"L'eau utilisée, c'est l'écart entre avant et après.",
            P2_VARS, P2_COND)],
    [], "Écart entre deux parts (avance sur un trajet, eau utilisée), résultat irréductible ; erreurs"
    " prévues : tout soustrait, addition, 1 − c/d", delay=60))

# P3 : trois parts a/p, 1/q, 1/r d'un tout ; reste R = 1 − (a/p + 1/q + 1/r), au dénominateur P = p q r.
P3_N = 'p*q*r-a*q*r-p*r-p*q'
P3_S = 'a*q*r+p*r+p*q'
P3_ERR = [E(F(P3_S, 'p*q*r'), r"Tu as calculé ce qui est utilisé : il reste $1$ moins cette fraction.",
            'somme des trois parts'),
          E(F('p-a', 'p'), r"Tu n'as enlevé que la première part : il faut enlever les trois.",
            '1 − la première part'),
          E(F('p+q+r-a-2', 'p+q+r'), r"Tu as additionné les numérateurs entre eux et les dénominateurs entre"
            r" eux : écris d'abord les trois fractions avec un même dénominateur.", 'tout additionné')]


P3_SM = 'a*M/p+M/q+M/r'


def p3_steps(tout):
    return [r"Dénominateur commun à ${{p}}$, ${{q}}$ et ${{r}}$ : ${{M}}$.",
            r"Les trois parts ensemble : $\frac{{{a}}}{{{p}}} + \frac{1}{{{q}}} + \frac{1}{{{r}}} ="
            r" \frac{{{eval:a*M/p}}}{{{M}}} + \frac{{{eval:M/q}}}{{{M}}} + \frac{{{eval:M/r}}}{{{M}}} ="
            r" \frac{{{eval:" + P3_SM + r"}}}{{{M}}}$.",
            r"Il reste $1 - \frac{{{eval:" + P3_SM + r"}}}{{{M}}} = \frac{{{eval:M-(" + P3_SM + r")}}}{{{M}}}$.",
            r"Il reste $" + SOL + r"{" + FI('M-(' + P3_SM + ')', 'M') + r"}$ " + tout + '.']


P3_COND = [P3_N + '>0', 'p*q*r/gcd(' + P3_N + ',p*q*r)<=60', 'gcd(a,p)==1', 'q!=r', 'p!=q', 'p!=r', '(' + P3_N + ')*2!=p*q*r',
           '(' + P3_S + ')*p!=(p-a)*p*q*r', '(' + P3_S + ')*(p+q+r)!=(p+q+r-a-2)*p*q*r',
           '(p-a)*(p+q+r)!=(p+q+r-a-2)*p', '(' + P3_N + ')*(p+q+r)!=(p+q+r-a-2)*p*q*r']
ajouter('21-P3-probleme-ce-qui-reste-trois-parts', modele(
    'Problème : ce qui reste après trois parts', '5-027', N_AS,
    [saisie(r"Une famille dépense {{if:a==1||les }}$\frac{{{a}}}{{{p}}}$ de son budget pour le loyer,"
            r" $\frac{1}{{{q}}}$ pour les courses et $\frac{1}{{{r}}}$ pour les loisirs.\n\nIl reste $?$ du"
            r" budget.", [(FI(P3_N, 'p*q*r'), P3_ERR)], p3_steps('du budget'),
            r"Additionne les trois parts, puis enlève-les au budget entier, $1$.",
            [('p', '3|4|5'), ('a', '1..2'), ('q', '4|6|8'), ('r', '8|10|12'), ('L', 'eval:p*q/gcd(p,q)'),
             ('M', 'eval:L*r/gcd(L,r)')], P3_COND),
     saisie(r"Dans une journée, Noé dort {{if:a==1||les }}$\frac{{{a}}}{{{p}}}$ du temps, passe"
            r" $\frac{1}{{{q}}}$ du temps au collège et $\frac{1}{{{r}}}$ à manger.\n\nIl lui reste $?$ de"
            r" la journée.", [(FI(P3_N, 'p*q*r'), P3_ERR)], p3_steps('de la journée'),
            r"Additionne les trois parts, puis enlève-les à la journée entière, $1$.",
            [('p', '3|8'), ('a', '1..3'), ('q', '4|6'), ('r', '12|24'), ('L', 'eval:p*q/gcd(p,q)'),
             ('M', 'eval:L*r/gcd(L,r)')],
            P3_COND + ['(p-3)*(a-3)==0', '(p-8)*(a-1)==0'])],
    [], "Ce qui reste d'un tout après trois parts (budget, journée), résultat irréductible ; erreurs prévues :"
    " somme des parts, 1 − la première, tout additionné", delay=60))


# =============================================================================================
# Specs des saisies et des étapes à ranger ; contrôles ; écriture
# =============================================================================================

SPECS_SAISIES = {
    '05-A1': [{'b': 4, 'd': 6}, {'b': 3, 'd': 5}],
    '06-A2': [{'b': 6, 'd': 8, 'a': 5, 'c': 3}, {'b': 4, 'd': 7, 'a': 3, 'c': 2}],
    '17-A5': [{'b': 5, 'd': 4, 'a': 2, 'c': 1}, {'b': 6, 'd': 8, 'a': 5, 'c': 3}],
    '18-A6': [{'d': 3, 'b': 4, 'a': 3, 'c': 1}, {'g': 2, 'u': 3, 'v': 4, 'a': 7, 'c': 1}],
    '20-P2': [{'d': 3, 'b': 4, 'a': 3, 'c': 2}, {'d': 4, 'b': 6, 'a': 5, 'c': 1}],
    '21-P3': [{'p': 4, 'a': 1, 'q': 6, 'r': 8}, {'p': 3, 'a': 1, 'q': 4, 'r': 24}],
}

# Ordres affichés (ranger-attendus.ts, sous les variables de la spec), relevés le 2026-12-19.
E4 = {'b': 4, 'd': 6, 'a': 3, 'c': 5, 'm': 12}
ORDRES = {'04-M2': {0: (['3', '0', '1', '2'], E4, 'deuxième et troisième étapes échangées')},
          '09-M3': {0: (['3', '0', '1', '2'], E4, 'deuxième et troisième étapes échangées')},
          '16-M5': {0: (['3', '0', '1', '2'], {'g': 2, 'u': 3, 'v': 4, 'a': 5, 'c': 3},
                        'deuxième et troisième étapes échangées')},
          '11-A4': {0: (['2', '0', '1'], {'D': 12, 'x': 3, 'y': 4, 'z': 10}, 'deux fractions échangées'),
                    1: (['2', '0', '1'], {'D': 20, 'x': 4, 'y': 5, 'z': 10}, 'deux fractions échangées')}}


def poser_specs():
    for nom, m in MODELES:
        cle = nom[:5]
        if cle in SPECS_SAISIES:
            m['testSpecs'] = sum((specs_saisie(vi, m['variations'][vi], base)
                                  for vi, base in enumerate(SPECS_SAISIES[cle])), [])
        if cle in ORDRES:
            m['testSpecs'] = sum((specs_ranger(vi, o, v, d) for vi, (o, v, d) in ORDRES[cle].items()), [])


def nd(texte, env):
    """Numérateur et dénominateur d'une réponse \\frac{…}{…} écrite avec des {{eval}}."""
    s = resoudre(texte, env)
    m = re.fullmatch(r'\\frac\{(\d+)\}\{(\d+)\}', s)
    return (int(m.group(1)), int(m.group(2))) if m else None


def controles():
    total = 0
    for nom, m in MODELES:
        for vi, v in enumerate(m['variations']):
            for d in v.get('variables', []):
                assert d['name'] not in ('e', 'i'), (nom, d['name'])
            n_tirages = 0
            for env in tirages(v):
                n_tirages += 1
                for b in v.get('blanks', []):
                    if 'expectedErrors' not in b:
                        continue
                    juste = valeur(b['expectedAnswer'], env)
                    assert 0 < juste < 1000, (nom, vi, env, juste)
                    if '\\frac' in b['expectedAnswer']:
                        n, dd = nd(b['expectedAnswer'], env)
                        assert math.gcd(n, dd) == 1 and dd > 1 and dd <= 99, (nom, vi, env, n, dd)
                    else:
                        fmt(juste)
                    erreurs = []
                    for e in b['expectedErrors']:
                        if '\\frac' in e['answer']:
                            n, dd = nd(e['answer'], env)
                            assert n >= 0 and dd > 0, (nom, vi, env, e['label'], n, dd)
                        erreurs.append(valeur(e['answer'], env))
                    assert all(x != juste for x in erreurs), (nom, vi, env, juste, erreurs)
                    assert len(set(erreurs)) == len(erreurs), (nom, vi, env, erreurs)
                    total += 1
            assert n_tirages > 0, (nom, vi, 'aucun tirage')
            print(f'  {nom} v{vi} : {n_tirages} tirages')
    print('cases à saisie vérifiées (tous les tirages) :', total)


def controles_metier():
    """Vérités mathématiques des tirages."""
    for nom, m in MODELES:
        for vi, v in enumerate(m['variations']):
            for env in tirages(v):
                g = {k: int(x) for k, x in env.items() if x.denominator == 1}
                if 'm' in g and 'b' in g and 'd' in g:
                    assert g['m'] == g['b'] * g['d'] // math.gcd(g['b'], g['d']), (nom, env)
                if nom[:5] == '05-A1' and vi == 0:
                    assert g['m'] < g['b'] * g['d'] and g['m'] != g['d'], env
                if nom[:5] == '10-A3':
                    a, b, c, d = g['a'], g['b'], g['c'], g['d']
                    attendu = 0 if Fraction(a, b) < Fraction(c, d) else 2
                    assert int(env['r']) == attendu and a < b and c < d, env
                if nom[:5] == '11-A4':
                    D = g['D']
                    fr = [Fraction(g[k], D) for k in 'xyz']
                    assert fr == sorted(fr) and len({f.denominator for f in fr}) == 3, env
                    n = [f.numerator for f in fr]
                    assert not (n[0] < n[1] < n[2]), env
                if nom[:5] == '12-P1':
                    assert Fraction(g['a'], g['b']) != Fraction(g['c'], g['d']), env
                if nom[:5] in ('18-A6', '20-P2', '16-M5'):
                    assert Fraction(g['a'], g['b']) > Fraction(g['c'], g['d']), env
                if nom[:5] == '19-M6' and vi == 0:
                    assert Fraction(g['a'], g['b']) + Fraction(g['c'], g['d']) < 1, env
                if nom[:5] == '21-P3':
                    reste = 1 - Fraction(g['a'], g['p']) - Fraction(1, g['q']) - Fraction(1, g['r'])
                    assert reste > 0 and valeur(v['blanks'][0]['expectedAnswer'], env) == reste, env
                for b in v.get('blanks', []):
                    if nom[:5] in ('17-A5', '18-A6', '20-P2'):
                        s = Fraction(g['a'], g['b']) + (1 if nom[:5] == '17-A5' else -1) * Fraction(g['c'], g['d'])
                        assert valeur(b['expectedAnswer'], env) == s, (nom, env)
    print('contrôles métier : OK')


def sans_barre(x):
    if isinstance(x, str):
        return x.replace("\\'", "'").replace('\\n', '\n')
    if isinstance(x, list):
        return [sans_barre(y) for y in x]
    if isinstance(x, dict):
        return {k: sans_barre(v) for k, v in x.items()}
    return x


def ecrire(nom, m):
    os.makedirs(DOSSIER, exist_ok=True)
    chemin = os.path.join(DOSSIER, nom + '.json')
    ancien = json.load(open(chemin, encoding='utf-8')) if os.path.exists(chemin) else {}
    if 'id' in ancien:
        m = {'id': ancien['id'], **m}
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
        f.write('\n')


if __name__ == '__main__':
    MODELES[:] = [(n, sans_barre(m)) for n, m in MODELES]
    controles()
    controles_metier()
    poser_specs()
    assert len(MODELES) == 21, len(MODELES)
    for nom, m in MODELES:
        ecrire(nom, m)
    print(len(MODELES), 'modèles écrits dans', DOSSIER)
